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
| E07 | [Public smoke-test script](../tools/audit_site.py) | Reproducible code | Offline parser self-test passed; live script run not claimed |

No private Search Console screenshot is published. Baseline performance and indexing numbers were transcribed from an authorized session; only aggregate site metrics are shown. Raw private account data and editorial email identities/messages are excluded. Public PageSpeed links may expire, and the visual screenshots record point-in-time results. Field Core Web Vitals had no data.
