# Planning, recovery and examples

Read the [release criteria](site-migration.md). Use only the case needed. Send nothing and never change site settings during a review.

## Before launch

Build a table with old address, evidence source and date, material or stable entity ID, action, agreed new entrance or removal, retained user tasks, required search visibility, release group and owner. Include old aliases, campaign parameters, images, files, languages and saved deep links. Check high-impact templates and one exception to each rewrite rule. Run a dry review for collisions, self-loops, chains, accidental wildcard matches and unmatched addresses. Label predictions as untested.

- **No URL changes.** For [a hosting move](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes) or a CMS swap at the same URLs, compare DNS and TLS where relevant, headers, HTML, rendered navigation, files, robots rules, canonicals, page actions and tracking. Check site verification, server capacity and logs on both sides. Test the public version after removing only deployment-specific blocks. Keep a rollback owner. An infrastructure switch alone needs no URL rewrite.
- **New URLs.** If practical separate a domain change, restructuring and redesign. For a [previously owned destination](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) check existing manual actions and URL removal requests before launch. Keep old domains, TLS and redirect capacity working. Use staged tests and a change freeze where useful. Define release criteria with the owner, such as a working checkout path and no new block on retained public pages. Report any missing thresholds explicitly. Do not invent a universal acceptable loss.
- **No crawl.** Deliver an old → expected → required observations table. Use samples from each pattern plus exclusions. Request responses for the old and new addresses, all recorded steps, a dated example of the action and what to check after release. Include a proposal for a retest. A configuration snippet alone cannot prove deployed behaviour.

## After a loss

Compare equivalent periods, weekdays, reporting delays and seasonality by country, engine, device, page type and cohort. Combine **old and new** landing pages by material ID before attributing a loss. A merged URL must count once. When a landing page splits, keep ambiguous visits separate. Report the missing denominator or overlap. With a zero baseline use absolute changes.

1. Check when the change actually went live and whether failures started then. Compare unchanged pages and URLs in the same template. Scope client errors, server failures, access changes, wrong destinations and lost actions. Preserve before/after evidence for the same URLs.
2. Contrast confirmed server requests, search impressions and clicks, sessions and completed actions. Check tagging, redirects that drop campaign parameters, consent changes, measurement gaps and classification. Do not add clicks and sessions. A click loss limited to the old property is inconclusive.
3. Look at dated inspection and search reports for both hosts and each engine. Compare recrawl times and remaining old addresses. Record known coverage limits. Schedule a check relative to a new crawl or a specified release milestone. Describe rollback options and controls only. Do not promise recovery.

## Six old addresses

The owner moved a domain and renamed the catalog directory together. All moves are permanent. Only `/end/` is retired. In the first browser check the correct product loads, but `#sizes` has no matching section. After the patch the section works. Actions work at the other intended destinations with 200. No current search reports are available.

Use the [calculation guide](move-checks.md) or inspect the rows below. With the complete package, save the three blocks to the named files if they are not already under `examples/`.

```bash
python3 -IB scripts/audit_moves.py examples/inventory.json --responses examples/observed.json --retest examples/retest.json
```

`inventory.json`

```json
[
  {"old_url":"https://old.example/catalog/a/#sizes","action":"move","expected_url":"https://new.example/store/a/#sizes"},
  {"old_url":"https://old.example/guide/","action":"move","expected_url":"https://new.example/guide/"},
  {"old_url":"https://old.example/card/","action":"move","expected_url":"https://new.example/card/"},
  {"old_url":"https://old.example/end/","action":"remove"},
  {"old_url":"https://old.example/rare/","action":"move","expected_url":"https://new.example/rare/"},
  {"old_url":"https://old.example/help/","action":"move","expected_url":"https://new.example/help/"}
]
```

`observed.json`

```json
[
  {"url":"https://old.example/catalog/a/","status_code":301,"redirect_location":"https://new.example/catalog/a/","next_url":"https://new.example/catalog/a/"},
  {"url":"https://new.example/catalog/a/","status_code":301,"redirect_location":"https://new.example/store/a/","next_url":"https://new.example/store/a/"},
  {"url":"https://new.example/store/a/","status_code":200},
  {"url":"https://old.example/guide/","status_code":301,"redirect_location":"https://new.example/","next_url":"https://new.example/"},
  {"url":"https://new.example/","status_code":200},
  {"url":"https://old.example/card/","status_code":302,"redirect_location":"https://new.example/card/","next_url":"https://new.example/card/"},
  {"url":"https://new.example/card/","status_code":200},
  {"url":"https://old.example/end/","status_code":410},
  {"url":"https://new.example/rare/","status_code":200},
  {"url":"https://old.example/help/","status_code":301,"redirect_location":"https://new.example/help/","next_url":"https://new.example/help/"},
  {"url":"https://new.example/help/","status_code":200}
]
```

`retest.json`

```json
[
  {"url":"https://old.example/catalog/a/","status_code":301,"redirect_location":"https://new.example/catalog/a/","next_url":"https://new.example/catalog/a/"},
  {"url":"https://new.example/catalog/a/","status_code":301,"redirect_location":"https://new.example/store/a/","next_url":"https://new.example/store/a/"},
  {"url":"https://new.example/store/a/","status_code":200},
  {"url":"https://old.example/guide/","status_code":301,"redirect_location":"https://new.example/guide/","next_url":"https://new.example/guide/"},
  {"url":"https://new.example/guide/","status_code":200},
  {"url":"https://old.example/card/","status_code":301,"redirect_location":"https://new.example/card/","next_url":"https://new.example/card/"},
  {"url":"https://new.example/card/","status_code":200},
  {"url":"https://old.example/end/","status_code":410},
  {"url":"https://new.example/rare/","status_code":200},
  {"url":"https://old.example/help/","status_code":301,"redirect_location":"https://new.example/help/","next_url":"https://new.example/help/"},
  {"url":"https://new.example/help/","status_code":503}
]
```

**Expected reading.** HTTP agreement moves from 3/6 to 4/6, including the planned removal. Two fixes cover the guide and the temporary card redirect. The help route regresses to 503. The direct 200 at the rare destination leaves the old entrance unknown in both phases. The product route matches on both runs. Its missing section is a separate task resolved only in the second browser check. Preserve the two-step migration rule while considering direct links from the new navigation. Hold full acceptance pending the help repair and evidence for the rare entrance. Search outcomes remain open.
