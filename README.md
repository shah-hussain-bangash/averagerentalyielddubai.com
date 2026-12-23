# SEO-002 | Average Rental Yield Dubai

**Website name:** Average Rental Yield Dubai (averagerentalyielddubai.com)  
**Live website:** [https://averagerentalyielddubai.com/](https://averagerentalyielddubai.com/)  
**Project status:** Version 13 published · 92% estimated SEO implementation readiness · outcome monitoring pending

**Actual evidence:** [Live website screenshot](evidence/screenshots/live-area-guide.png) · [Homepage PageSpeed screenshot](evidence/screenshots/homepage-pagespeed-mobile.png) · [Area guide PageSpeed screenshot](evidence/screenshots/area-guide-pagespeed-mobile.png) · [Search Console evidence](evidence/gsc-baseline-2026-12-16.md) · [SEO readiness report](docs/seo-readiness-assessment.md)

[Portfolio index](https://github.com/shah-hussain-bangash/END-TO-END-SEO-ZENITH-GROUP) · [Live website](https://averagerentalyielddubai.com/) · [Evidence register](evidence/README.md) · [Implementation log](docs/implementation-log.md)

> An end-to-end SEO engineering case study for an existing Dubai property education website. Assessment snapshot: **16 December 2026** (Dubai time). Version 13 published and verified; Google recrawl requested. AI-assisted implementation, verification and documentation.

![Measured performance comparison](evidence/performance-comparison.svg)

The portfolio sequence was revised on 16 December 2026: this is now **SEO-002**. Existing evidence artifacts may retain their original SEO-001 filenames or labels to preserve historical provenance.

## Recruiter review pack

- [Technical SEO case study (Markdown)](docs/SEO-002-Technical-SEO-Case-Study.md) — implementation, before-and-after evidence, and the matched outcome measurement plan.
- [Executive case study PDF](docs/SEO-001-Executive-Case-Study.pdf) — 4 pages, measured before/after, actual screenshots and scope.
- [84-second captioned evidence walkthrough](evidence/SEO-001-Evidence-Walkthrough.mp4) — six visual chapters using real screenshots; no voice narration.
- [Structured data verification](evidence/structured-data-2026-12-16.md) — all eight pages passed JSON-LD syntax and type inventory, [GitHub Actions run #1](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49773302030).
- [Organic search and backlink monitoring plan](evidence/outcome-monitoring.md) — actual outcome evidence still pending.

## Live automated verification — actual proof images

Both public GitHub Actions runs completed successfully on 16 December 2026. The runner displayed a non-blocking Node.js action-version deprecation warning; the checks and artifacts were successful.

### Technical SEO smoke test

[![Actual GitHub Actions public SEO audit success](evidence/screenshots/github-actions-seo-audit-run-1.jpg)](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49772745013)

[Open verified run #1](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49772745013) · [Actual JSON result](evidence/ci/2026-12-16-audit-run-1.json) — eight canonical pages and four specified article redirects passed.

### Structured data syntax and type inventory

[![Actual GitHub Actions structured data success](evidence/screenshots/github-actions-structured-data-run-1.jpg)](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49773302030)

[Open verified run #1](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49773302030) · [Actual JSON result](evidence/ci/2026-12-16-structured-data-run-1.json) — eight pages, no JSON syntax errors. Not a rich-result eligibility test.

## Executive summary

The website appeared in Google but had low rankings and organic clicks. Legacy WordPress URLs remained in historical reports after migration to a hosted Site. The work focused on preserving equity through permanent redirects, resolving crawl and canonical issues, improving evidence-based content, reducing image and script overhead, and establishing a defensible monitoring baseline.

| KPI | Verified baseline | Latest result |
|---|---:|---:|
| Homepage mobile Lighthouse performance | 89/100 (V11) | 99/100 (V12/V13) |
| Homepage desktop Lighthouse performance | 99/100 | 100/100 |
| Homepage mobile LCP | 3.7 s | 2.0 s |
| Homepage desktop LCP | 0.8 s | 0.4 s |
| Mobile total blocking time | 50 ms | 0 ms (V12) |
| Homepage Lighthouse SEO | 100/100 | 100/100 |
| Area guide Lighthouse performance (V13) | Not measured | 100/100 mobile and desktop |
| Area guide LCP (V13) | Not measured | 1.4 s mobile / 0.5 s desktop |
| Current canonical sitemap | — | 8 URLs; all verified indexed in earlier individual GSC inspections |
| Permanent redirects | Broken legacy routes | 6 HTTP 301 redirects verified in release checks |
| Editorial outreach | — | 12 messages sent; **0 confirmed backlinks** at baseline |

**92% estimated SEO readiness** is an illustrative project-completion judgment from the implementation review, not a Google metric, ranking guarantee, domain authority score or measured business result. The remaining work is external-link acquisition, recrawl/validation and measured rankings. Real-user Core Web Vitals were unavailable because of insufficient field data.

## SEO readiness scorecard — 16 December 2026

**Overall: 92% estimated implementation readiness · 8% estimated remaining.** The percentages below are qualitative judgments rather than Google measurements or a validated weighted scoring model.

| SEO category | Estimated completion |
|---|---:|
| Technical SEO | 98% |
| On-page SEO | 98% |
| Content optimization | 98% |
| Website performance | 99% |
| Mobile optimization | 98% |
| Structured data | 98% |
| AEO optimization | 95% |
| GEO optimization | 95% |
| Google indexing and validation | 90% |
| Off-page SEO and backlinks | 65% |
| Ranking measurement | 78% |
| GitHub documentation and evidence | 100% |

[Read the complete assessment with evidence and acceptance checks](docs/seo-readiness-assessment.md).

**Remaining work:** confirm recrawl, monitor matched-period search performance, verify acquired editorial links, and publish updated evidence. Google ranking improvements are not yet measured.

## 1. Diagnose → prioritize → implement → validate → monitor

```mermaid
flowchart LR
 A[Search Console baseline] --> B[Technical audit]
 B --> C[Redirects and canonical repair]
 C --> D[SEO / AEO / GEO content]
 D --> E[PageSpeed optimization]
 E --> F[Release verification]
 F --> G[Recrawl request and monitoring]
 G --> B
```

## 2. Release sequence

| Version | Work completed | Validation |
|---|---|---|
| 9 | Legacy article redirects, canonical and sitemap consolidation, metadata, AEO/GEO, internal links | Current pages served HTTP 200, permanent redirects; sitemap and robots verified |
| 10 | Expanded calculation guide: nine vacancy/cost scenarios, illustrative 8% gross to 6.1% net before financing | Article and internal links verified; sitemap preserved |
| 11 | Sourced 2026 market benchmarks; property-type comparison; calculator links | Eight canonical URLs and six redirects verified |
| 12 | Responsive WebP; width/height; high-priority hero; on-demand translation; homepage-only calculator script | Mobile hero selected payload 283 KB → 58 KB; Google Lighthouse 99 mobile / 100 desktop |
| 13 | Registered one-bedroom community yield comparison, source methodology, illustrative net outcomes and calculator link | Live article captured; Lighthouse 100 mobile/desktop; Google accepted priority recrawl request |

See [detailed implementation log](docs/implementation-log.md) and [metric dataset](evidence/metrics.csv).

## 3. Evidence: public live implementation and test

### Version 13 — data-led content
[Open the live comparison](https://averagerentalyielddubai.com/blogs/dubai-rental-yield-by-area/#registered-one-bedroom-yields)

![Actual public article screenshot, 16 December 2026](evidence/screenshots/live-area-guide.png)

### Google PageSpeed Insights — homepage
[Open original mobile Lighthouse report](https://pagespeed.web.dev/analysis/https-averagerentalyielddubai-com/6n4wx72tm0u59quwyfgi97?form_factor=mobile)

![Actual public homepage Lighthouse screenshot](evidence/screenshots/homepage-pagespeed-mobile.png)

### Google PageSpeed Insights — area guide
[Open original mobile Lighthouse report](https://pagespeed.web.dev/analysis/https-averagerentalyielddubai-com-blogs-dubai-rental-yield-by-area/wrb9rms0ets6ry739mk3gl?form_factor=mobile)

![Actual public area-guide Lighthouse screenshot](evidence/screenshots/area-guide-pagespeed-mobile.png)

## 4. Search performance and authority baseline

Google Search Console web search, 15 September–14 December 2026:

| Metric | Baseline |
|---|---:|
| Impressions | 3,253 |
| Clicks | 4 |
| CTR | 0.1% |
| Average position | 56.7 |
| Dubai rental yield by area | 91 impressions / position 24.2 |
| 28-day Google generative AI features report | 4 impressions / 0 clicks |
| External links reported | 0 |
| Internal links reported | 13 |

These are aggregate figures from the authorized Search Console session. [Three actual, report-only cropped screenshots and observation details](evidence/gsc-baseline-2026-12-16.md) support the sitemap, aggregate performance and historical indexing snapshots; they do not expose the private report links. They precede the final release; **no subsequent ranking increase is claimed**. The 33 exclusions in the historical December 11 indexing report mostly concerned obsolete WordPress URLs, feeds, administrative endpoints, and search placeholders, not 33 current content pages. Google approved the indexing request for the updated canonical area guide on December 16; this is not proof that the new content is already recrawled.

## 5. Verify yourself

The [public audit script](tools/audit_site.py) performs a read-only smoke test of the sitemap, canonical tags, indexability, robots reference and four recorded redirect routes. It does not access private Search Console, check live Google rankings, or replace a full crawler. Two additional historical sitemap redirects were verified in prior release work but are outside the four-route script.

```bash
python tools/audit_site.py --self-test
python tools/audit_site.py
```

The local offline parser self-test passed on 16 December 2026. The [GitHub Actions workflow](.github/workflows/seo-audit.yml) is configured for read-only public-site checks on relevant pushes or manual dispatch, with a JSON artifact retained for 30 days. **[GitHub Actions run #1](https://github.com/shah-hussain-bangash/averagerentalyielddubai.com/actions/runs/49772745013) passed on 16 December 2026**: all 8 canonical pages, robots/sitemap checks and 4 specified article redirects passed. [Actual JSON captured from the run log](evidence/ci/2026-12-16-audit-run-1.json) is retained here; the original run also contains an artifact. The public-host run was executed successfully on GitHub's runner, not from the restricted local workspace. Prior release checks of two historical sitemap redirects remain separate evidence. A future audit can fail if website URLs or redirects change.

## 6. Next checkpoints

- 23 December: check editorial responses and verify only actually acquired links.
- 30 December: compare Google impressions, CTR, positions, indexed URLs, redirect validation and generative AI visibility with this baseline.
- Preserve the working site while waiting for sufficient data; use a new release only for evidence-backed issues.

## Skills demonstrated

Technical SEO · Search Console diagnostics · URL migration and 301s · canonicalization · structured data · web performance engineering · responsive images · data-driven content and source attribution · AEO and GEO · editorial outreach · reproducible QA · evidence governance.

Public portfolio evidence only. No account emails, credentials, client records, uncropped private GSC screenshots, or proprietary website source are included.
