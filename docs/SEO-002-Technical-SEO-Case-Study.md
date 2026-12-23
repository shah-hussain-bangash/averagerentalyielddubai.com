# Average Rental Yield Dubai — Technical SEO Case Study

**Project SEO-002** · Dubai real estate education website · V13 release evidence, 16 December 2026

[Live site](https://averagerentalyielddubai.com/) · [Evidence register](../evidence/README.md) · [Executive PDF](SEO-001-Executive-Case-Study.pdf) · [84-second walkthrough](../evidence/SEO-001-Evidence-Walkthrough.mp4)

## Summary

I repaired legacy URL routing after the website migration, improved homepage loading performance, and added answer-first, source-linked rental yield content. In the documented mobile Lighthouse lab comparison, the homepage score rose from **89 to 99** and Largest Contentful Paint fell from **3.7 s to 2.0 s**. Six legacy URLs were verified as permanent redirects. Search growth and qualified enquiries are still being measured.

## Starting point

Historical Search Console reports included old WordPress routes, redirects and pages that Google had crawled but not indexed. The site needed clear canonical destinations for the current articles, a sitemap that reflected the current URLs, and lighter assets on key pages.

Search Console recorded **4 clicks, 3,253 impressions, 0.1% CTR and average position 56.7** for Web search from **15 September to 14 December 2026**. This historical baseline ends before V13. The successful sitemap read on 15 December returned eight discovered URLs, while the older indexing report included all known URLs. These are different populations. [Source and screenshots](../evidence/gsc-baseline-2026-12-16.md)

## What I implemented

| Workstream | Decision and implementation |
| --- | --- |
| Migration and indexability | Mapped legacy routes to relevant live destinations with permanent redirects. Consolidated the sitemap and checked matching canonicals, robots directives and HTTP responses. |
| Mobile performance | Replaced heavy images with responsive WebP assets, prioritized the hero image, deferred translation until needed, and loaded calculator code only on relevant pages. |
| Search intent and AEO | Put the gross versus net yield answer and calculation method upfront, added cost and vacancy examples, and linked to the calculator and related guides. |
| GEO and source transparency | Added a source-linked one-bedroom area comparison with the period and methodology identified. Kept hypothetical scenarios distinct from sourced benchmarks. |
| Verification | Ran live automated checks for canonical URLs, a representative redirect set and JSON-LD syntax. Kept dated screenshots and machine-readable outputs. |

[Release-by-release implementation log](implementation-log.md)

## Measured results

| Check | Before | After | Scope |
| --- | ---: | ---: | --- |
| Homepage mobile Lighthouse performance | 89/100 | **99/100** | Lab comparison on 16 December |
| Homepage mobile LCP | 3.7 s | **2.0 s** | Lab comparison on 16 December |
| Homepage desktop Lighthouse performance | 99/100 | **100/100** | Lab comparison on 16 December |
| Homepage desktop LCP | 0.8 s | **0.4 s** | Lab comparison on 16 December |
| Selected mobile hero payload | 283 KB | **58 KB** | Reported selected resource, about 79% smaller |
| Legacy routing | Broken legacy routes | **6 permanent redirects verified** | Four specified article redirects also passed in the automated smoke run |
| Technical and structured-data checks | — | **8 canonical pages passed**, **0 JSON-LD parse errors** | Dated public CI checks |

[Metric dataset](../evidence/metrics.csv) · [Homepage test screenshot](../evidence/screenshots/homepage-pagespeed-mobile.png) · [Technical SEO run](../evidence/ci/2026-12-16-audit-run-1.json) · [Structured data run](../evidence/structured-data-2026-12-16.md)

## Outcomes to measure

The release evidence establishes technical changes and point-in-time lab performance. Post-release organic clicks, field Core Web Vitals, rich-result eligibility, AI citations, editorial backlinks and qualified enquiries require separate evidence. Twelve outreach messages were recorded, with zero acquired backlinks verified in the available evidence.

The planned Web-search comparison uses **15 November–14 December 2026** and **17 December 2026–15 January 2027** with matching property, country and device filters. The three-month historical baseline above is context. When both 30-day exports are available, compare clicks, impressions, CTR and position, then inspect priority pages and queries. Report qualified enquiries only after measuring successful submissions and reconciling them with approved CRM records. [Matched-period worksheet and verification steps](../evidence/outcome-monitoring.md)
