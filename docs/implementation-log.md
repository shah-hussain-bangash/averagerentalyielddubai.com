# Implementation log | SEO-001

## Baseline and issue classification
- Search Console: 3,253 impressions, 4 clicks, CTR 0.1%, average position 56.7 during 15 September–14 December 2026.
- Historical December 11 Page indexing report: 11 indexed, 33 excluded (8 categories), including 18 crawled not indexed (old WP assets, AJAX endpoints and a search placeholder), 2 noindex (search/author), legacy feed duplicates and historical 404s. The historical report is not a count of current sitemap pages.
- Manual actions/security: no issues detected. Breadcrumb report dated Dec 15: 2 valid, 0 invalid. Sitemap: 8 discovered pages, success Dec 15. HTTPS report: 0 non-HTTPS URLs.
- Search Console Links report: zero external, 13 internal; left historical as baseline. Google generative AI report: 4 impressions, 0 clicks in 28 days through Dec 14.

## Version 9 — technical repair
- Restore article discovery with redirects (see explicit four routes in the audit script).
- Retain existing destination paths and section anchors; consolidated legacy sitemaps at /sitemap.xml; robots includes sitemap.
- Verify 200 statuses, matching .com canonicals, no noindex directives on eight public pages; metadata, schema, contextual internal links.
- No claim of eliminating all historical exclusions: feeds, assets, admin endpoints and search placeholders are not intended to rank.

## Version 10 — rental yield calculation guide
- Retain existing /blogs/how-to-calculate-rental-yield-dubai/ canonical.
- Added cost/vacancy scenarios, transparent illustrative gross-to-net calculation and contextual links. Strengthened title, description, structured data and blog card.
- Separate examples from market benchmarks and avoid return guarantees.

## Version 11 — answer-first homepage
- Sourced 2026 gross residential benchmark and matched ready-home sales/leases median, with clearly differentiated method/period.
- Added property-type comparisons and links to calculator.
- Confirmed all eight canonical URLs, six legacy redirects, metadata and source references.
- December 16 12:46 PageSpeed baseline: mobile 89 / LCP 3.7 s / TBT 50 ms; desktop 99 / LCP 0.8 s / TBT 10 ms. Both SEO/accessibility/best practices 100.

## Version 12 — performance engineering
1. Convert oversized property assets to responsive WebP and specify dimensions.
2. Preload hero and prioritize LCP resource; defer Google Translate until needed.
3. Load calculator script only on relevant page.
4. Verify calculator and translation, desktop/mobile layout, sitemap/canonical and 301 preservation.
5. Mobile selected hero payload reported 283 KB → 58 KB (79% reduction); desktop 283 KB → 215 KB (24% reduction).
6. Google PageSpeed Dec 16 12:58 report: mobile 99 / LCP 2.0 s / total blocking time 0; desktop 100 / LCP 0.4 s / total blocking time 0. CLS 0 both. No field CWV data.

## Version 13 — ranking intent
- Added source-linked six-community selection of registered one-bedroom benchmark yields (Property Radar analysis of DLD open data, period Dec 2025–Nov 2026).
- Original hypothetical net scenarios clearly state assumptions, not guaranteed returns. Link to calculator; preserve area anchor, metadata, URLs and V12 optimizations.
- Lighthouse public Dec 16 13:11: homepage mobile 99 LCP 2.0s / desktop 100 LCP 0.4s; area guide mobile 100 LCP 1.4s / desktop 100 LCP 0.5s; SEO 100.
- GSC URL Inspection: article indexed, prior crawl Dec 16 4:11 AM (before new release), matching Google-selected canonical; new recrawl request accepted. Google 404 validation started Dec 15 still in progress.

## Off-page outreach and monitoring
12 editorial messages were sent, but no acquired links were verified. Recipients and private correspondence intentionally omitted. Reviews planned Dec 23 (outreach) and Dec 30 (GSC traffic/validation, backlinks, AI indicators). Do not purchase links or claim guaranteed rankings.

## Lessons
- Distinguish migration exclusions from actual indexability defects.
- Lighthouse score is not a ranking score; lab metrics are not field metrics.
- Use time-stamped evidence and compare like-for-like; distinguish sourced averages from hypothetical investment examples.
- The 92% figure is an estimated readiness assessment; remaining results are not under direct control.
