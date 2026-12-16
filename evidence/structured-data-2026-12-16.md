# Structured data validation — 16 December 2026

[Actual GitHub Actions run #1](https://github.com/shah-hussain-bangash/SEO-001-Average-Rental-Yield-Dubai/actions/runs/49773302030) · [Original output JSON](ci/2026-12-16-structured-data-run-1.json) · [Source code](../tools/audit_structured_data.py)

**Result: PASS.** All eight sitemap pages returned HTTP 200, each contained one parseable JSON-LD block, all contained Schema.org-style type terms, and none had JSON decoding errors. Three local fixture checks also passed on the runner. The GitHub Actions artifact retained the output. This is raw HTML syntax and type inventory only: it is not a complete schema vocabulary validation, an assessment of content compliance, or Google's Rich Results Test.

| Page | JSON-LD blocks | Discovered types | Syntax |
|---|---:|---|---|
| [/](https://averagerentalyielddubai.com/) | 1 | Answer, BreadcrumbList, CreativeWork, FAQPage, ListItem, Place, Question, WebPage, WebSite | PASS |
| [/about-us/](https://averagerentalyielddubai.com/about-us/) | 1 | AboutPage, Answer, BreadcrumbList, FAQPage, ListItem, Question, WebSite | PASS |
| [/blogs/](https://averagerentalyielddubai.com/blogs/) | 1 | BreadcrumbList, CollectionPage, ItemList, ListItem | PASS |
| [/blogs/how-to-calculate-rental-yield-dubai/](https://averagerentalyielddubai.com/blogs/how-to-calculate-rental-yield-dubai/) | 1 | BlogPosting, BreadcrumbList, CreativeWork, ImageObject, ListItem, Organization, Place, WebPage | PASS |
| [/blogs/dubai-rental-yield-by-area/](https://averagerentalyielddubai.com/blogs/dubai-rental-yield-by-area/) | 1 | BlogPosting, BreadcrumbList, CreativeWork, ImageObject, ListItem, Organization, Place, WebPage | PASS |
| [/blogs/dubai-landlord-costs/](https://averagerentalyielddubai.com/blogs/dubai-landlord-costs/) | 1 | BlogPosting, BreadcrumbList, CreativeWork, ImageObject, ListItem, Organization, Place, WebPage | PASS |
| [/blogs/ready-vs-off-plan-rental-income-dubai/](https://averagerentalyielddubai.com/blogs/ready-vs-off-plan-rental-income-dubai/) | 1 | BlogPosting, BreadcrumbList, CreativeWork, ImageObject, ListItem, Organization, Place, WebPage | PASS |
| [/blogs/rental-yield-vs-roi-dubai/](https://averagerentalyielddubai.com/blogs/rental-yield-vs-roi-dubai/) | 1 | BlogPosting, BreadcrumbList, CreativeWork, ImageObject, ListItem, Organization, Place, WebPage | PASS |

Future checks: validate rich-result eligibility where applicable with Google's testing surface; monitor Search Console enhancement reports. No rich result or AI citation is guaranteed.
