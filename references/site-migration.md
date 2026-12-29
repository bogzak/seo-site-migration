# Accept a move against the old inventory

## Establish the contract

Identify the hosts, protocols, directories, rollout boundary, important actions, languages, engines, observation dates and who approved each change. Separate planned, active and rolled-back rules. For a partial rollout keep unchanged controls. A routing rule for the entire domain can break a section still on the old site.

Start from the agreed **old** URLs. Preserve dates and provenance from the CMS, old sitemaps, logs, internal links, search reports, referral targets, prior redirects and files. Include historic aliases even when the new navigation never points there. Flag missing sources. With no approved map report observed routes, likely risks and the exact decisions needed. A similar name or an existing redirect alone cannot approve a replacement.

| Intended outcome | Acceptance evidence |
|---|---|
| Keep | The old URL still serves its intended action directly. Include an unaffected variant next to every broad rule. |
| Move permanently | Verify every old entrance reaches its agreed address using permanent server redirects. Also open the destination directly. Check content, language, identifiers, parameters, fragments and the actual action. |
| Merge | Repeat for every source. A common destination needs evidence it covers every retained task. Show losses by task as well as by URL. |
| Split | Map old tasks to new destinations. Test the chosen entrance and every continuation. Where no single equivalent exists, review a useful hub or explicit choices with the owner. Never assign one arbitrary child. |
| Remove without replacement | Verify a direct 404 or 410 as agreed, with helpful recovery if appropriate. Retire outdated references and sitemap entries. A correct removal can still break a reader's journey. |
| Undecided | Keep the row visible. State what the owner must establish, such as a persistent item ID, previous content or retirement decision. |

[Google on site moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) warns about unrelated mass redirects and accepts genuine consolidation. A 200 on the home page can still fail delivery. Label a possible soft 404 separately from a reported one. [Yandex on restructuring](https://yandex.ru/support/webmaster/ru/recommendations/changing-site-structure) allows a genuinely relevant section with similar offers in specific cases. Verify the visitor can still meet the need. A category seldom replaces a promised manual.

## Trace each route

1. Preserve the exact old address and raw `Location`, resolved next request, every status, termination reason and final URL. Track scheme, host, trailing slash, case, query order and repeated keys. Preserve fragments for browser tests. Do not replay confidential URLs or submit transactions.
2. Count first responses, terminal 200s and 200s at the **agreed address** separately. A temporary 302 can deliver the correct result while missing a permanent-move criterion. Separate permanent 301/308, temporary 302/303/307, client-side navigation and unresolved steps. [Google](https://developers.google.com/search/docs/crawling-indexing/301-redirects) and [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/managing-redirects) document redirect handling. Identify intentional temporary rules before recommending changes.
3. **Check why a chain exists.** Google prefers direct redirects. If the domain and directory names change together, [Yandex specifies](https://yandex.ru/support/webmaster/ru/yandex-indexing/moving-site#redirect) `old.example/a/ → new.example/a/ → new.example/b/`. Test all three. Preserve the intentional intermediate route pending a migration decision. For future work consider separating the changes. A domain-only or path-only move does not require this extra step. Shorten dispensable hops without breaking historic entrances.
4. A loop or observed error can fail the test. A missing, skipped or unrecorded hop leaves delivery unknown. Record any confirmed crawler block separately even if a human can enter. Never infer a redirect from the fact that both endpoints exist. Check whether observations from separate runs describe the same release, client, location and settings before connecting them.
5. Check every retained task at the destination. Verify the promised SKU, file version, locale, availability or next action with independent evidence. Titles and HTTP responses alone are insufficient. Compare voluntary redirects from the old site separately from stale links **on the new site**. Update links, alternate annotations, internal references and the current sitemap to intended destinations even where historic routes stay in place.

### When the page loads but the entry changes

Pair a plain link with an approved tagged variant. Check the expected SKU or language independently of referral data. Preserve required parameters through every approved hop. Review sensitive values before any cross-domain transfer. Avoid a rule that forwards all parameters to arbitrary destinations.

For example, [Google's UK AI link](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic#ai-features) may add `googsrc=ai-uk` to an existing query. Compare the first request with the final request and the URL at a permitted page view. If the redirect drops `sku`, the wrong item can load with the tag intact. If it drops only `googsrc`, delivery may pass while attribution becomes uncertain. If both arrive, check script cleanup, consent and the referrer policy before changing redirects. The [HTTP comparison](move-checks.md) cannot observe a browser's later address changes or measurement. Retest each affected criterion and leave intentional privacy restrictions in place.

## Choose the engine branch

For every intended public target check access, status, robots directives, canonical declarations and language alternatives. Confirm the old redirect is reachable. Look for lingering staging blocks, unexpected client-specific behaviour, expired certificates and old-host dependencies. Do not open private content or remove protective rules without establishing who should have access.

- **Google.** [Change of Address](https://support.google.com/webmasters/answer/9370220?hl=en) is for a whole site moving across domains or subdomains. A site can move into a path on a different domain. Never apply a property-wide move to just one old directory. Check ownership of both in one account, the old property at host level and each relevant old host separately. The tool calls for a homepage 301 and recommends 301s for old canonical pages. Check after redirects are live. A path-only change within a host, HTTP → HTTPS alone, www-only change or hosting change without URL changes does not use this tool. Google recommends self-referencing canonicals on the new representative URLs.
- **Yandex.** For a [domain move](https://yandex.ru/support/webmaster/ru/yandex-indexing/moving-site) verify both sites, the old main address, equivalent home and deep-page redirects, robots access and the other addresses in the group. The move guide gives 301 or 302. A 301 fits a permanent move with both tools. Use the separate Webmaster procedures for [HTTPS](https://yandex.ru/support/webmaster/ru/yandex-indexing/https-migration) and [www](https://yandex.ru/support/webmaster/ru/yandex-indexing/www-migration). Path changes within the same site follow the restructuring guide. If a move request is rejected, check the exact reason, including Yandex's canonical troubleshooting guidance, before any narrowly scoped change. Avoid blanket removal of canonical tags.
- **Follow-up.** Google's move guide generally recommends keeping redirects at least a year and as long as possible. Its address tool describes 180 days of processing and at least 180 days of redirects for that procedure. These are different scopes. Do not schedule automatic removal on day 180. Review continuing visitors, links, domain control and certificates. For Yandex verify the new main address and participation in search. An accepted request or HTTP success alone does not establish completion.

## Return a release decision

Use one inventory across phases. Separate **HTTP agreement**, **visitor outcome**, **discovery and access**, and **search records per engine**. For each layer give a denominator and split confirmed results, failures, missing evidence and approved exceptions. State any overlap explicitly. For transport compare matched → mismatch, mismatch → matched, stable results and changes in coverage. List a newly observed failure separately from a proven regression. Preserve failures hidden by an unchanged aggregate.

Report blocking defects under the owner's criteria, unknowns that limit sign-off, nonblocking cleanup and working controls. Give conditional advice where criteria are unknown. Verify old and direct new entrances after fixes. Check dated search reports again after recrawl. For a rollback proposal recheck both directions and prevent loops. A repair to a publisher's link never retires the old URL contract.
