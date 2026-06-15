# recomby-geo-exploration-20260615

This repo is a learning experiment by Steven Li based on [ViryaZheng/recomby-geo](https://github.com/ViryaZheng/recomby-geo).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

I added 7 files (about 350 lines of code total):

- `plugins/recomby-geo/skills/seo-geo-optimizer/scripts/tests/__init__.py` — makes test directory a package.
- `plugins/recomby-geo/skills/seo-geo-optimizer/scripts/tests/test_content_optimizer.py` — tests word counting, paragraph/sentence splitting, TL;DR generation.
- `plugins/recomby-geo/skills/seo-geo-optimizer/scripts/tests/test_analyze_content.py` — tests meta tag parser, HTML content extraction (headings, word count, TL;DR detection).
- `plugins/recomby-geo/skills/seo-geo-optimizer/scripts/tests/test_citation_enhancer.py` — tests paragraph extraction, unsupported claim detection, statistic opportunity identification.
- `plugins/recomby-geo/skills/seo-geo-optimizer/scripts/tests/test_entity_extractor.py` — tests person, organization, place entity extraction.
- `plugins/recomby-geo/skills/geo-review-html/scripts/tests/__init__.py` — makes test directory a package.
- `plugins/recomby-geo/skills/geo-review-html/scripts/tests/test_render_html.py` — tests Markdown-to-HTML conversion (paragraphs, bold, links, lists, blockquotes, code blocks, headings, tables) and basic parse_brief behavior.

All tests use only Python's standard library `unittest`. No new dependencies. Tests can be run with `python -m unittest discover` from the respective scripts directory.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/ViryaZheng/recomby-geo).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: ViryaZheng/recomby-geo
Upstream commit at fork time: 04ec35995bf91924a9dd7e89dc06b519048ed4bc
