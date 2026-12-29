"""Validate and trace recorded HTTP exchanges offline, preserving literal request keys."""
import json
from urllib.parse import urlsplit


PERMANENT = {301, 308}
REDIRECTS = PERMANENT | {302, 303, 307}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def request(url):
    check(isinstance(url, str) and url and all(c.isprintable() and not c.isspace() and c != "\\"
                                              for c in url), "check URL characters")
    try:
        parts = urlsplit(url)
        host = parts.hostname
        if (parts.scheme in ("https", "http") and host and parts.username is None and
                parts.port != 0 and not parts.netloc.endswith(":") and not host.startswith(".") and
                ".." not in host and "%" not in host):
            return url.partition("#")[0]
    except ValueError:
        pass
    raise ValueError("use absolute HTTP(S) URLs without credentials")


def unique(pairs):
    item = dict(pairs)
    check(len(item) == len(pairs), "duplicate JSON field")
    return item


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        raise ValueError("cannot read UTF-8 JSON") from None


def resolved_request(base, raw):
    """RFC 3986 §5.2 for HTTP(S). Preserve empty query delimiters and interior empty segments."""
    message = "invalid redirect_location"
    check(all(c.isprintable() and not c.isspace() and c != "\\" for c in raw), message)
    reference = raw.partition("#")[0]
    try:
        location = urlsplit(reference)
    except ValueError:
        raise ValueError(message) from None
    local = not (location.scheme or location.netloc)
    path, marker, query = reference.partition("?")
    if local and not path:
        return base.partition("?")[0] + marker + query if marker else base
    origin = urlsplit(base)
    check(not (location.scheme or reference.startswith("//")) or location.netloc, message)
    if local and not path.startswith("/"):
        check(":" not in path.split("/")[0], message)
        path = origin.path.rpartition("/")[0] + "/" + path
    else:
        path = location.path
    if path:
        segments = []
        for segment in path.split("/")[1:]:
            if segment == "..":
                if segments:
                    segments.pop()
            elif segment != ".":
                segments.append(segment)
        if path.endswith(("/.", "/..")):
            segments.append("")
        path = "/" + "/".join(segments)
    scheme = (reference if location.scheme else base).partition(":")[0]
    authority = location.netloc or origin.netloc
    return request(f"{scheme}://{authority}{path}{marker}{query}")


def records(path):
    data = load(path)
    if isinstance(data, dict):
        cols, rows = data.get("columns"), data.get("rows")
        check(data.get("truncated") is False, "obtain untruncated SQL results")
        check(isinstance(cols, list) and all(isinstance(k, str) for k in cols) and
              len(cols) == len(set(cols)) and {"url", "status_code"} <= set(cols), "check SQL headers")
        check(isinstance(rows, list) and all(isinstance(r, list) and len(r) == len(cols) for r in rows),
              "check SQL row widths")
        return (dict(zip(cols, r)) for r in rows)
    check(isinstance(data, list), "expected a list of observations or OpenLinx SQL result")
    return data


def observations(paths):
    result = {}
    for batch, path in enumerate(paths, 1):
        for i, row in enumerate(records(path), 1):
            err = f"response file {batch}, row {i}: "
            check(isinstance(row, dict) and "status_code" in row, err + "missing status_code")
            url = row.get("url")
            check(request(url) == url, err + "remove fragments from HTTP observation keys")
            check(url not in result, err + "duplicate request in one phase, resolve the overlap")
            code, dest = row["status_code"], row.get("next_url")
            check(code is None or type(code) is int and 100 <= code <= 599, err + "check HTTP status")
            if dest is not None:
                check(code in REDIRECTS, err + "next_url requires a redirect")
                request(dest)
            raw = row.get("redirect_location")
            check(raw is None or isinstance(raw, str), err + "check redirect_location")
            if raw and dest:
                check(resolved_request(url, raw) == request(dest),
                      err + "redirect_location conflicts with next_url, check normalization and coverage")
                if "#" in raw and "#" in dest:
                    check(raw.partition("#")[2] == dest.partition("#")[2], err + "conflicting fragments")
            for key in ("blocked_by_robots_txt", "in_redirect_loop"):
                val = row.get(key)
                check(val is None or type(val) in (int, bool) and val in (0, 1), err + "check flags")
            check(not row.get("in_redirect_loop") or code in REDIRECTS, err + "unexpected loop")
            for key in ("skip_reason", "fetch_error"):
                val = row.get(key)
                check(val is None or isinstance(val, str) and (not val or val.strip() and code is None),
                      err + "conflicting status or error")
            state = row.get("fetch_state")
            if row.get("fetch_error"):
                check(not row.get("skip_reason") and state in (None, "error"), err + "conflicting fetch_error")
            if row.get("skip_reason"):
                check(state in (None, "skipped"), err + "conflicting skip_reason")
            if state is not None:
                allowed = ("fetched",) if code is not None else ("error", "skipped", "queued")
                check(row["fetch_state"] in allowed, err + "conflicting fetch_state")
            result[url] = row
    return result


def trace(old, rows, locations):
    """Follow exact observed edges. An omitted or skipped URL cannot supply a response."""
    visited, codes, flagged = set(), [], False
    url = old
    while url in rows:
        if url in visited:
            return codes, None, "loop"
        visited.add(url)
        row = rows[url]
        code = row["status_code"]
        if code is None:
            if flagged:
                return codes, None, "loop"
            state = row.get("fetch_state")
            if row.get("fetch_error") or state == "error":
                return codes, None, "fetch_error"
            if state == "queued":
                return codes, None, "queued"
            if row.get("blocked_by_robots_txt"):
                return codes, None, "robots"
            if row.get("skip_reason") or state == "skipped":
                return codes, None, "skipped"
            return codes, None, "unfetched"
        codes.append(code)
        if code not in REDIRECTS:
            check(not flagged, "recorded loop reaches a non-redirect, check snapshots")
            return codes, url, None
        flagged = flagged or bool(row.get("in_redirect_loop"))
        raw = row.get("redirect_location")
        # A crawler may have stripped a fragment from the resolved request URL.
        if not raw and "#" in (row.get("next_url") or ""):
            raw = row["next_url"]
        locations.append(raw)
        if row.get("next_url") is None:
            return codes, None, "loop" if flagged else "unresolved_redirect"
        url = request(row["next_url"])
    return codes, None, "loop" if flagged else ("missing_hop" if codes else "absent")
