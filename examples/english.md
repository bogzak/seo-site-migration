# Migration decisions

## Two manuals become one

> Both old manual URLs redirect permanently to the agreed combined page. It returns 200 but covers only the first model. We still service both. Can we sign off?

The HTTP map matches for both old addresses. Restore the second procedure or assign a separate verified replacement. From each old entrance locate the corresponding model and complete its task. Confirm that the first procedure remains available.

## An untested old catalog

> We moved a catalog to another domain. The category opens at the intended new URL. Our crawl contains only that address. Did the move work?

Only direct access to the new URL has been demonstrated. Inspect the old entrance, every recorded next request and the category actually delivered. Where the domain and directory names changed together, check Yandex's intermediate old path on the new host. Link directly from the new menu to the final category.

## A drop on the old property

> A group of landing pages originally received 1,000 Google clicks. In a comparable period after the move, the old property received 240 and the new one received 710. Analytics sessions fell 30 percent. How much did search decline?

If the cohorts match and the reports do not overlap, 950 clicks are accounted for. That is a decrease of 50 clicks, or 5 percent. Investigate the session change separately using tagging, consent and channel evidence. Check seasonality, location, devices and unchanged pages before attributing the difference to the move.

## Did a 304 pass the move?

> A permanent redirect reaches the agreed address. The only recorded response there is a conditional 304. Another move goes through a 302 to a 304.

**One unknown, one mismatch.** Recheck both destinations with an unconditional GET. The first route still lacks a final body and ordinary status. The second has already broken the agreed permanent-hop rule. Check the resulting content and action independently.

## The product is right but the tag is missing

> After a 301 the final request contains `sku=blue&googsrc=ai-uk` and the blue item loads. Analytics sees only `sku`. Should we change the redirect?

Check the URL at the first permitted measurement and after scripts run. Inspect address cleanup, consent and tag configuration against a plain entrance. The observed HTTP route preserved both parameters. Confirming the product alone cannot establish the visit source.
