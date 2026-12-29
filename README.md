# SEO Site Migration

**A release can have more working redirects and a new outage.** Compare every phase against the same list of old addresses. Use this Agent Skill to plan a move, decide whether to accept a release or investigate losses in Google and Yandex. Work from a short list, a CMS export, a mapping proposal or saved responses.

[Examples](examples/english.md) · [Review criteria](references/site-migration.md) · [Input format](references/move-checks.md) · [Browse all SEO skills for Google and Yandex](https://github.com/bogzak/seo-skills)

## Two fixes and a regression

A store changed its domain and catalog names. The first release lost the guide and used a temporary redirect for a permanent card move. After a patch the correct guide and card both load. The help page now returns 503.

Try the [six old URLs](examples/inventory.json) with [first responses](examples/observed.json) and a [retest](examples/retest.json). From this folder, run the optional local check with Python 3.10+ and no extra packages.

```sh
python3 -IB scripts/audit_moves.py examples/inventory.json --responses examples/observed.json --retest examples/retest.json
```

| HTTP agreement | First release | Retest |
|---|---:|---:|
| Matches the rule, including one planned removal | 3 | 4 |
| Contradicts the rule | 2 | 1 |
| Needs evidence from an old entrance | 1 | 1 |

**Hold acceptance.** Restore help and verify the old rare entrance. The two-hop catalog route has a reason. The owner changed both the domain and directory names. Also check the sizes section in a browser. The HTTP comparison cannot prove that `#sizes` works.

For a product entry with a query string, [check the selected item and permitted measurement](references/site-migration.md#when-the-page-loads-but-the-entry-changes) even after a successful HTTP retest.

## Ask for a review

> Compare the two releases. Which old entrances improved, which broke, which can we retire and where are we missing evidence? Give the smallest repair and one test that guards an unaffected route.

For a proposed move, start with the planned changes and intended user actions. No crawler is required. For large inputs use local response lists or OpenLinx SQL output. Keep private maps, unredacted reports and `--details` output local.

## Install

Review the [skill instructions](SKILL.md). From your project directory, run the [skills CLI](https://github.com/vercel-labs/skills) for the agents you use.

```sh
npx skills add bogzak/seo-site-migration --project --agent codex --agent claude-code
npx skills list --project
```

Open a new session. Use `$seo-site-migration` in Codex or `/seo-site-migration` in Claude Code.

For a specific version, open the [releases](https://github.com/bogzak/seo-site-migration/releases), download `seo-site-migration.zip` and verify it against `SHA256SUMS`. Extract the ZIP into an empty folder. Place the entire `seo-site-migration` folder in `.agents/skills/` for Codex or `.claude/skills/` for Claude Code.

For a manual update, save your edits outside the skills directory. Move the previous skill folder out of that directory before installing the new one. Extracting over an old copy can leave retired files in place.

If you extracted the folder next to your project, you can also install it from there.

```sh
npx skills add ../seo-site-migration --project --agent codex --agent claude-code
```

The audit is advisory. It never submits address changes or edits your servers. The combined Markdown works without executable files for a manual review.

[Changes](CHANGELOG.md) · [MIT license](LICENSE)
