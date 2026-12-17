# SEO outcome monitoring — SEO-002

**Scope:** https://averagerentalyielddubai.com/ · V13 released 16 December 2026.  
**Status:** 92% estimated implementation readiness; outcomes remain open.

The project was renumbered on 16 December 2026. Original artifact filenames and labels preserve their historical identifiers.

## Recorded starting point

- Search Console web search: Sep 15–Dec 14, 2026: 3,253 impressions, 4 clicks, 0.1% CTR, average position 56.7.
- Query: Dubai rental yield by area, 91 impressions / average position 24.2 as recorded in baseline.
- Links: zero external links reported at previous review; 12 approved editorial outreach messages sent, no accepted/published link verified.
- Sitemap: 8 discovered URLs, last read Dec 15; historical all-known indexing report last updated Dec 11 (11 indexed, 33 excluded). Different populations.
- [Actual baseline screenshot evidence](gsc-baseline-2026-12-16.md).

## Release follow-up checklist

| Check | Timing | Acceptance criteria | Status |
|---|---|---|---|
| Sitemap and recrawl | 23 Dec / after reports refresh | Google updates current canonical status; retain contemporaneous cropped evidence | Pending |
| Outreach replies | 23 Dec | Verify relevant placement by visiting its public referring page and observing the actual link to target; record URL, date and relevance; report no links if none | Pending |
| Initial organic direction | 30 Dec | Review comparable GSC windows, annotate date and low-volume limitations | Pending |
| 30-day performance comparison | After 15 Jan 2027 data is available | Compare web search Nov 15–Dec 14 with Dec 17–Jan 15 (30 days each); record clicks, impressions, CTR, position, query-level and page-level metrics, matched country/device filters, and indexing status | Pending |
| Refresh portfolio | Following validation | Document actual values, including decreases or zero changes; no invented metrics | Pending |

No before/after keyword increase is claimed. No backlink acquisition is claimed. No guaranteed first-page position, traffic, revenue or salary outcome. Technical checks are separate from business outcomes.

## Matched 30-day results worksheet

Use the same Search Console property, search type, country and device filters for both windows. Export the historical 90-day baseline separately. Wait for the entire pilot window to appear in Search Console, then retain dated, sanitized proof of both exports.

| Measure | Baseline, 15 Nov to 14 Dec 2026 | Follow-up, 17 Dec 2026 to 15 Jan 2027 | Change |
|---|---|---|---|
| Organic clicks | Pending 30-day export | Window pending | — |
| Organic impressions | Pending 30-day export | Window pending | — |
| CTR | Pending 30-day export | Window pending | — |
| Average position | Pending 30-day export | Window pending | — |
| Canonical indexing and priority pages | Pending comparable capture | Window pending | — |
| Confirmed live editorial backlinks | Pending comparable capture | Window pending | — |

Record query and page breakdowns, seasonality or other releases that could affect results, and any decreases or no change. Report lead outcomes only if a verified, approved measurement exists.

## Reproduce the comparison

In Search Console, select **Performance → Search results** and the same property, search type, country and device filters for both windows. Use **Daily** chart granularity and export each window to CSV. Keep the two exports privately and retain separate copies of the chart headline totals and filter settings. Use finalized data for the full follow-up window. See [Google's export guidance](https://support.google.com/webmasters/answer/12919797?hl=en) and [Performance report guidance](https://support.google.com/webmasters/answer/7576553/performance-report-search).

Run the [comparison tool](../tools/compare_gsc_windows.py) from this repository. Replace the filter description with the filters actually used for both exports.

```sh
python3 tools/compare_gsc_windows.py /path/to/baseline/Chart.csv /path/to/follow-up/Chart.csv \
  --filters "Property: averagerentalyielddubai.com; Search: Web; Country: All; Device: All"
```

The tool checks that each export contains all 30 dates exactly once. It reports clicks, impressions, CTR and a daily impression-weighted position estimate. Use the Search Console headline for the primary position figure because exported daily positions may be rounded. Cross-check the aggregate results against the headlines. Query and page trends, indexing changes and editorial backlinks remain separate evidence.

**Preparation status, 17 December 2026.** Local synthetic checks passed for aggregation and rejection of duplicate or incomplete date rows. The existing evidence records the wider historical baseline, and the exact 30-day baseline export still needs to be captured from an authorized Search Console session. The follow-up can be assessed after data through 15 January 2027 is finalized. Publish approved aggregates only.
