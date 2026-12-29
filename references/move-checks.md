# Compare a fixed list across releases

A table is enough for a few records. Read from the old inventory towards the observations, keeping every unmatched address. For a saved OpenLinx crawl use [coverage checks](openlinx.md) first. Work locally on the original evidence. Never publish raw lists, private URLs or request settings. Apply the [release review](site-migration.md) before sign-off.

## OpenLinx 0.1.0rc1, schema 1

Use `linx sql --crawl <id-or-path> --file <query.sql>` with one query per file, or read-only SQLite. A stopped crawl or capped result cannot represent the whole inventory. Preserve the scope and configuration separately for each run. For full sets, check `truncated` and retrieve the missing rows in a stable order or use a complete local read-only export. Adapt to available columns in reduced copies.

### Fetches for each host

```sql
SELECT u.url, u.status_code, u.fetch_state, u.skip_reason,
       u.blocked_by_robots_txt, u.fetch_error, u.in_redirect_loop,
       u.redirect_location, d.url AS next_url
FROM urls AS u
LEFT JOIN urls AS d ON d.id = u.redirect_url_id
WHERE u.is_internal = 1
ORDER BY u.url
```

The left join preserves the source and any raw Location even if the destination row is missing. An old crawl may record an external destination without requesting it. Use a comparable new-host run to continue from that exact URL. Match by URL across files. Numeric IDs belong to one file. Keep phases separate. A destination requested only by another client or at another release is independent evidence. Never silently fill a gap with it.

### Links left on the new site

```sql
SELECT src.url AS source_url, t.url AS linked_url, t.host AS linked_host,
       t.is_internal, t.status_code AS observed_code, t.fetch_state,
       COUNT(*) AS occurrences
FROM links AS l
JOIN urls AS src ON src.id = l.source_url_id
JOIN urls AS t ON t.id = l.target_url_id
WHERE l.type = 'hyperlink' AND src.is_internal = 1
GROUP BY src.url, t.url, t.host, t.is_internal, t.status_code, t.fetch_state
ORDER BY src.url, t.url
```

Compare the linked URLs with old origins, old paths and redirects. For host changes include external targets even when skipped. A link to a new-host redirect needs a separate count. Keep occurrences, distinct sources and distinct targets apart. Inspect header and markup references, navigation after rendering, canonical and hreflang separately. An empty set covers only the parsed graph.

## Optional offline calculation

Run with Python 3.10+ from the extracted skill directory, or from the `search/` directory of the optional guides. No installation, network or live site is required. In a single Markdown edition use the same steps by hand.

```bash
python3 -IB scripts/audit_moves.py inventory.json --responses old.json new.json --retest later-old.json later-new.json
```

- **Inventory** is a UTF-8 JSON list. Use `{"old_url":"https://old.example/p","action":"move","expected_url":"https://new.example/p"}` for one approved permanent change. Use `keep` for an unchanged URL, `remove` for a direct 404/410, or `review` for a pending decision. Omit `expected_url` for those three. Use one row per distinct full old URL. Several approved moves can share a target. Check partial or split content separately. Use `review` until there is an agreed entrance.
- **Responses** are disjoint files from one comparable phase. Use the complete JSON output of the first SQL query, or a JSON list such as `[{"url":"https://old.example/p","status_code":301,"next_url":"https://new.example/p"},{"url":"https://new.example/p","status_code":200}]`. Use absolute resolved `next_url` for redirects. Retain the raw `redirect_location` for fragment checks. Set `status_code` to null for an unrequested URL and preserve any known `skip_reason` or `fetch_error`. Combine hosts only within a comparable phase. Never silently choose between conflicting observations of the same request. Duplicate keys, overlapping requests and truncated SQL results require review before calculation.
- **Consistency.** If both `redirect_location` and `next_url` are present, compare the [resolved reference](https://www.rfc-editor.org/rfc/rfc3986.html#section-5.2) with the exact next request. Preserve repeated keys, order, empty `?` and double slashes. A recorded request may omit the header fragment. Two different explicit fragments, a changed query or inconsistent fetch states require review before counting. Check crawler normalization and obtain the missing observation. Never rewrite a source row to force a match.
- Keep `scripts/http_routes.py` beside the calculator. Preserve `fetch_state` when a code is missing. `error`, `queued` and `skipped` are different observations. The loop flag applies even if the next request was skipped. A terminal response on the same recorded loop needs review.
- **Retest** is optional. Give fresh results for the same scope. The helper uses one fixed inventory throughout. When owner decisions change, explain the difference and compare the stable cohort separately. Use `--details` only in private for per-row URL, status sequence and outcome. Match back by 1-based row. The compact output has counts only.
- **Units.** Totals are inventory rows, even when two fragment links share a request. `requests` counts distinct initial HTTP keys. The helper omits only the fragment. `first_responses` counts rows with an observed initial response, `terminal_200` all rows ending in 200, `expected_200` moves ending at their expected request with 200, including temporary redirects. `multiple_redirects` includes unfinished chains and loops with at least two observed redirects.
- **Transport.** `matched` covers permanent moves via 301/308 to the expected 200, direct keeps with 200 and intended direct 404/410 removals. `mismatch` is a confirmed departure, `review` needs an owner decision, `unknown` lacks evidence. A known temporary hop can fail the permanent rule while delivery remains unknown. `gaps_or_loops` overlaps these counts. An informational response or [conditional 304](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5) leaves the unconditional outcome open. Retest a normal GET. A prior hop can already violate the approved rule. `changes` compares transport only. A row staying matched may have lost its action.
- **Fragments.** Check the browser even when transport matches. [HTTP Location](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.2) normally carries a fragment forward when a redirect supplies none. `fragments` compares the literal fragment known from the original address and raw headers with the intended one. A missing raw header can leave it unknown. Test actual anchors, the rendered content and any client-side rewriting independently. Do not infer restored traffic, indexing or release approval from any counter.
