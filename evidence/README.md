# Evidence register

Evidence captured or reviewed on 16 December 2026. Original timestamps are Dubai time where applicable.

| ID | Artifact | Kind | Verification |
|---|---|---|---|
| E01 | [Live area guide screenshot](screenshots/live-area-guide.png) | Actual public browser screenshot | [Live anchor](https://averagerentalyielddubai.com/blogs/dubai-rental-yield-by-area/#registered-one-bedroom-yields) |
| E02 | [Homepage mobile screenshot](screenshots/homepage-pagespeed-mobile.png) | Actual Google PageSpeed report screenshot | [Original report](https://pagespeed.web.dev/analysis/https-averagerentalyielddubai-com/6n4wx72tm0u59quwyfgi97?form_factor=mobile) |
| E03 | [Area guide mobile screenshot](screenshots/area-guide-pagespeed-mobile.png) | Actual Google PageSpeed report screenshot | [Original report](https://pagespeed.web.dev/analysis/https-averagerentalyielddubai-com-blogs-dubai-rental-yield-by-area/wrb9rms0ets6ry739mk3gl?form_factor=mobile) |
| E04 | [Metric dataset](metrics.csv) | Dated transcription of observed/reported results | Source column; pre/post release |
| E05 | [Performance visualization](performance-comparison.svg) | Derived visualization of measured lab scores, not a browser screenshot | E04 and E02 |
| E06 | [Implementation log](../docs/implementation-log.md) | Sanitized project work log | Public page, prior release verification, GSC observations |
| E07 | [Public smoke-test script](../tools/audit_site.py) | Reproducible code | Offline parser and live GitHub Actions audit passed (E11) |
| E08 | [Sitemap success](screenshots/gsc-sitemap-2026-12-16.png) | Actual Search Console report crop | Dec 15 submission/read; Success; 8 discovered pages |
| E09 | [Search performance baseline](screenshots/gsc-performance-2026-12-16.png) | Actual Search Console report crop | Web, Sep 15–Dec 14; 4 clicks, 3,253 impressions, CTR 0.1%, position 56.7 |
| E10 | [Historical page indexing summary](screenshots/gsc-indexing-2026-12-16.png) | Actual Search Console report crop | Report last updated Dec 11: 11 indexed, 33 not indexed (all known URLs) |
| E11 | [Live SEO audit output](ci/2026-12-16-audit-run-1.json) | Actual JSON from passing GitHub Actions run | [Run #1](https://github.com/shah-hussain-bangash/SEO-001-Average-Rental-Yield-Dubai/actions/runs/49772745013); 8 canonical pages and 4 article redirects passed |
| E12 | [Structured data live output](ci/2026-12-16-structured-data-run-1.json) | Actual CI JSON | [Passing run](https://github.com/shah-hussain-bangash/SEO-001-Average-Rental-Yield-Dubai/actions/runs/49773302030); 8 pages, 8 JSON-LD blocks, 0 parse errors |
| E13 | [Executive case study](../docs/SEO-001-Executive-Case-Study.pdf) | Derived report using authentic screenshots/verified results | Four pages; measured versus unmeasured outcomes separated |
| E14 | [Evidence walkthrough](SEO-001-Evidence-Walkthrough.mp4) | Captioned montage of authentic evidence | 84 seconds, six chapters, no narration; source E01–E11 |
| E15 | [Outcome monitoring plan](outcome-monitoring.md) | Follow-up schedule, not actual outcome evidence | No ranking uplift or backlinks claimed |
| E16 | [SEO audit run screenshot](screenshots/github-actions-seo-audit-run-1.jpg) | Actual public GitHub Actions run summary screenshot | [Passing audit #1](https://github.com/shah-hussain-bangash/SEO-001-Average-Rental-Yield-Dubai/actions/runs/49772745013) |
| E17 | [Structured data run screenshot](screenshots/github-actions-structured-data-run-1.jpg) | Actual public GitHub Actions run summary screenshot | [Passing JSON-LD check #1](https://github.com/shah-hussain-bangash/SEO-001-Average-Rental-Yield-Dubai/actions/runs/49773302030) |

Both screenshots preserve the displayed non-blocking Node.js runtime deprecation warning. No failed test or missing result was concealed.

On Dec 16, report-only crops E08–E10 were captured from the authorized Search Console property and visually reviewed to exclude account identifiers and other properties. Raw private dashboard screenshots are not published. Raw private account data and editorial email identities/messages are excluded. Public PageSpeed links may expire, and the visual screenshots record point-in-time results. Field Core Web Vitals had no data.
