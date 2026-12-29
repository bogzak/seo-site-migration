"""Compare one approved URL inventory with saved HTTP results. No network access."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from http_routes import PERMANENT, REDIRECTS, check, load, observations, request, trace


def inventory(path):
    plan = load(path)
    check(isinstance(plan, list) and plan, "expected a nonempty inventory list")
    seen = set()
    for i, row in enumerate(plan, 1):
        error = f"inventory row {i}: check action, old_url and expected_url"
        check(isinstance(row, dict), error)
        old, action, target = row.get("old_url"), row.get("action"), row.get("expected_url")
        start = request(old)
        check(old not in seen, f"inventory row {i}: duplicate old_url")
        seen.add(old)
        if action == "move":
            check(request(target) != start, error)
        else:
            check(action in ("keep", "remove", "review") and target is None, error)
    return plan


def fragment_state(row, locations, final):
    """Track a literal Location fragment separately from HTTP acceptance (RFC 9110 section 10.2.2)."""
    if row["action"] not in ("move", "keep"):
        return None
    expected = row.get("expected_url") or row["old_url"]
    if not any("#" in (s or "") for s in (row["old_url"], expected, *locations)):
        return None
    current = row["old_url"].partition("#")[1:]
    for location in locations:
        if not location:
            current = None
        elif "#" in location:
            current = location.partition("#")[1:]
    if current is None or final is None:
        return "unknown"
    return "same" if current == expected.partition("#")[1:] else "different"


def verdict(action, expected, codes, final, problem):
    if action == "review":
        return "review", "needs_decision"
    if problem == "loop":
        return "mismatch", problem
    if not problem and (codes[-1] == 304 or codes[-1] < 200):
        problem = "conditional" if codes[-1] == 304 else "informational"
        codes = codes[:-1]
    if problem:
        if codes:
            if action == "remove":
                return "mismatch", "unexpected_removal_route"
            if action == "keep":
                return "mismatch", "unexpected_redirect"
            if any(code not in PERMANENT for code in codes):
                return "mismatch", "temporary"
        return "unknown", problem
    if action == "remove":
        return ("matched", "removed") if codes in ([404], [410]) else ("mismatch", "unexpected_removal_route")
    if codes[-1] != 200:
        return "mismatch", f"http_{codes[-1]}"
    if action == "keep":
        return ("matched", "kept") if len(codes) == 1 else ("mismatch", "unexpected_redirect")
    if len(codes) == 1:
        return "mismatch", "no_redirect"
    if final != expected:
        return "mismatch", "wrong_target"
    if not all(code in PERMANENT for code in codes[:-1]):
        return "mismatch", "temporary"
    return "matched", "permanent"


def audit(plan, paths, details):
    obs = observations(paths)
    states, reasons, items = [], Counter(), []
    gaps, fragments = Counter(), Counter()
    first = multi = ends = expected_ok = 0
    for i, row in enumerate(plan, 1):
        start = request(row["old_url"])
        expected = request(row["expected_url"]) if row["action"] == "move" else None
        locations = []
        codes, final, problem = trace(start, obs, locations)
        if problem:
            gaps[problem] += 1
        fragment = fragment_state(row, locations, final)
        if fragment:
            fragments[fragment] += 1
        state, reason = verdict(row["action"], expected, codes, final, problem)
        states.append(state)
        reasons[reason] += 1
        first += bool(codes)
        multi += sum(code in REDIRECTS for code in codes) >= 2
        ends += bool(final and codes[-1] == 200)
        expected_ok += bool(expected and final == expected and codes[-1] == 200)
        if details:
            items.append({"row": i, "old_url": row["old_url"], "codes": codes, "final_url": final,
                          "gap_or_loop": problem, "fragment": fragment, "transport": state, "reason": reason})
    out = {"transport": Counter(states), "reasons": reasons, "first_responses": first,
           "gaps_or_loops": gaps, "fragments": fragments,
           "multiple_redirects": multi, "terminal_200": ends, "expected_200": expected_ok}
    if details:
        out["details"] = items
    return out, states


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("inventory", type=Path, help="approved JSON inventory, one row per old URL")
    parser.add_argument("--responses", nargs="+", action="extend", required=True, type=Path,
                        help="disjoint result files from one phase")
    parser.add_argument("--retest", nargs="+", action="extend", type=Path, help="files from a later phase")
    parser.add_argument("--details", action="store_true", help="include private URLs and codes in the output")
    args = parser.parse_args()
    try:
        plan = inventory(args.inventory)
        out = {"rows": len(plan), "requests": len({request(r["old_url"]) for r in plan}),
               "fragment_rows": sum("#" in r["old_url"] or "#" in (r.get("expected_url") or "") for r in plan),
               "actions": Counter(r["action"] for r in plan)}
        out["initial"], first = audit(plan, args.responses, args.details)
        if args.retest:
            out["retest"], later = audit(plan, args.retest, args.details)
            out["changes"] = Counter(f"{a}_to_{b}" for a, b in zip(first, later, strict=True))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
