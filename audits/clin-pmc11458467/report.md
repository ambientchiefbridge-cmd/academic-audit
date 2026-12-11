# Audit Report: Edible cannabis for chronic low back pain: associations with pain, mood, and intoxication.

- Work ID: `clin-pmc11458467`
- Track: `clinical-trials`
- DOI: `10.3389/fphar.2024.1464005`
- PMCID: `PMC11458467`
- Journal: Frontiers in pharmacology

## Target Work & Canonical Source Anchors

- `pmc_pmc11458467` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11458467&retmode=xml` (SHA-256: `1f5c76039f34ccad8196014e1f07901ee53a2e30468aaa89c4e3a12cd8c56066`)
- `ctgov_nct03522324` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03522324` (SHA-256: `916d52672c81001b7b36eee44b443c9214dbcf534a53053a479ce1ac84ea8f79`)

Melendez et al. (2024) report a prospective, non-randomized observational study of 249 adults with chronic low back pain (96 self-selecting CBD-dominant edibles, 117 THC+CBD edibles, and 36 THC-dominant edibles) tracked over two weeks of ad libitum use and evaluated in an acute mobile-laboratory session at pre-use, 1-hour, and 2-hour post-ingestion timepoints. The manuscript was received by Frontiers in Pharmacology on 2024-07-12, accepted on 2024-09-10 (60-day review turnaround), and published on 2024-09-24. The methods cite preregistration under ClinicalTrials.gov identifier NCT03522324 (submitted 2018-04-17, first posted 2018-05-11 before the 2018-06-01 study start date, with 268 total consented participants and results posted on 2025-08-27).

## Audited Claims & Verbatim Quotes

Table 1 reports baseline participant counts and percentages for three product groups (`N = 249`: `n = 96` CBD Group, `n = 117` THC + CBD Group, `n = 36` THC Group):
- Medical Cannabis Card (`.//table-wrap[@id='T1']`): `"Medical Cannabis Card Yes 1 (96.9) 2 (2.78) 1 (1.7) NS No 93 (1.04) 113 (94.44) 34 (95.76) Not comfortable answering"` (followed by `"2 (2.08) 2 (2.78) 1 (2.54)"`).
- Gender (`.//table-wrap[@id='T1']`): `"Gender Female 57 (60) 68 (58.12) 15 (41.66) NS Male 37 (38.95) 47 (40.17) 20 (55.55) Transgender/non-binary 1 (1.05) 2 (1.71) 1 (2.77)"`.
- Education and Table 1 footnote (`.//table-wrap[@id='T1']`): `"Education Less than Bachelor’s 26 (27.1) 29 (25) 17 (47.22) 0.01 Bachelor’s or Higher 70 (72.92) 87 (75) 19 (52.78)"` and `"Results showed significant differences between the groups in education ( X 2 (12, N =249)=21.56, p = 0.01) and ethnicity ( X 2 (2)=7.81, p = 0.02)."`.
- Acute CBD dose correlation (`.//sec[@id='s4']`): `"There was no significant correlation between change in pain intensity and CBD dose ( r (227) = 0.05, p = .14)."`.
- Published primary outcomes and preregistration (`.//sec[@id='s2']`): `"Primary outcomes measures Change from pre-to post-acute cannabis use Acute pain intensity"` and `"This study was preregistered at Clinicaltrials.gov ( NCT03522324 )"`, alongside ClinicalTrials.gov (`ctgov_nct03522324`) listing four 2-week primary outcomes: RMDQ pain interference, circulating cytokines, FICA and ISLT cognitive tasks, and FACT-Cog.
- Clean control statistics verified verbatim from `.//sec[@id='s4']`: baseline plasma THC `F (2, 200) = 0.76, p = .47` and POMS tension group-by-time interaction `F (1, 684) = 5.02, p = .03`.

## Deterministic Forensic Verification

Ten deterministic kernel checks were executed against the SHA-256-pinned JATS XML and ClinicalTrials.gov JSON records:

1. **Table 1 Medical Cannabis Card (`chk_1_table1_medcard_contingency`)**: `contingency` returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. While column totals sum to `[96, 117, 36]`, eight of nine printed percentages violate arithmetic conservation. In the CBD column (`n = 96`), `1 (96.9%)` and `93 (1.04%)` invert `1/96 = 1.04%` and `93/96 = 96.88%`, and `1/d = 96.9%` is impossible for any positive integer denominator `d`. In the THC + CBD column (`n = 117`), printed percentages `(2.78, 94.44, 2.78)` equal `1/36, 34/36, 1/36` (the THC column ratios) instead of `(1.71, 96.58, 1.71)`. In the THC column (`n = 36`), printed percentages `(1.7, 95.76, 2.54)` equal `2/118, 113/118, 3/118`.
2. **Table 1 Gender (`chk_2_table1_gender_contingency`)**: `contingency` returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. The CBD gender counts `57 + 37 + 1` sum to `95` rather than `96`, and the printed percentages (`60%`, `38.95%`, `1.05%`) use `95` as the denominator rather than `96` (`59.38%`, `38.54%`, `1.04%`). Notably, ClinicalTrials.gov `NCT03522324` records `58` female participants in the CBD group (`58 + 37 + 1 = 96`) and `141` total female participants (`141/249 = 56.63%`, matching the truncated `56.62%` reported alongside `140 female` in the paper abstract).
3. **Table 1 Education (`chk_3_table1_education_contingency`)**: `contingency` returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. The THC + CBD education counts `29 + 87` sum to `116` rather than `117` (using denominator `116` for `25%` and `75%`). Moreover, the 2-by-3 education table `[[26, 29, 17], [70, 87, 19]]` yields uncorrected `chi2 = 6.8737` (`df = 2`, `p = 0.0322`) rather than the footnote's reported `X2(12, N=249) = 21.56, p = 0.01`.
4. **Acute Pain vs CBD Dose Correlation (`chk_4_nhst_cbd_pain_corr`)**: `nhst` returned `MINOR_NHST_DRIFT`. For `r(227) = 0.05`, the exact two-tailed Student's t-statistic is `0.7543`, yielding `p = 0.4515` (`abs_p_delta = 0.3115` against reported `p = 0.14`) without altering the non-significance decision at `alpha = 0.05`.
5. **Table 1 Footnote Chi-Square (`chk_5_nhst_table1_edu_chi2`)**: `nhst` returned `MINOR_NHST_DRIFT`. Even evaluated at its printed degrees of freedom (`df = 12`), `X2 = 21.56` yields `p = 0.0428` rather than `0.01` (`abs_p_delta = 0.0328`).
6. **ClinicalTrials.gov Primary Outcome Alignment (`chk_6_registry_diff_nct03522324`)**: `registry_diff` returned `REGISTERED_ENDPOINT_DIVERGENCE`. NCT03522324 registers four 2-week primary outcomes (RMDQ, circulating cytokines IL-1b/IL-6/IL-10, FICA/ISLT cognition, and FACT-Cog). The paper omits three of those four registered primary outcomes, elevates acute measures absent from the registry's primary/secondary outcomes (POMS tension/elation, Cannabis Intoxication Scale, ARCI-M) and two registered secondary outcomes (NIH Pain Intensity, PGIC) into its "Primary outcomes measures" section, and does not disclose this divergence (`min_token_jaccard = 0.0`).
7. **Clean Controls (`chk_7` through `chk_10`)**: Baseline THC `F(2, 200) = 0.76, p = .47` (exact `p = 0.4690`), POMS tension `F(1, 684) = 5.02, p = .03` (exact `p = 0.0254`), Simonsohn p-curve across 14 significant ANOVA F-tests (`p_right_skew = 0.0`, `p_left_skew = 0.99999`), and the 60-day editorial chronology all returned `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each Table 1 percentage break traces to an identifiable column- or row-alignment offset during table assembly: swapping the CBD `Yes` (`1/96 = 1.04%`) and `No` (`93/96 = 96.88%`) labels, shifting the `n = 36` THC percentages into the `n = 117` THC + CBD column, and shifting an earlier `n = 118` THC + CBD percentage triple (`2/118 = 1.69%`, `113/118 = 95.76%`, `3/118 = 2.54%`) into the THC column. Similarly, the Table 1 footnote appears to transpose the degrees of freedom and labels between the 2-by-3 education test (`df = 2`) and the 7-row race/ethnicity breakdown (`df = 12`, where recomputed 7-by-3 `chi2 = 21.84`, `p = 0.039`). For `r(227) = 0.05, p = .14`, reaching `p = 0.14` at `df = 227` would require `|r| = 0.0978`, whereas `r = 0.054` produces `p = 0.415` (consistent with digit transposition between `.41` and `.14`).

## Falsification Checks & Alternative Explanations

Rounding bounds, missing-data footnotes, covariate adjustments, one-tailed tests, and registry disclosures were systematically tested. For `r(227) = 0.05`, across the entire 2-decimal rounding interval `[0.045, 0.055)`, two-tailed `p` spans `[0.4077, 0.4984]` and one-tailed `p` spans `[0.2039, 0.2492]`; including pain expectancy as a covariate does not alter the partial-correlation t-distribution at `df = 227`. For Table 1 Education, placing the single omitted THC + CBD participant in either row yields `chi2 = 6.48` (`p = 0.039`) or `chi2 = 7.05` (`p = 0.029`), still incompatible with `X2(12) = 21.56, p = 0.01`. For Table 1 Medical Cannabis Card, `1 (96.9%)` cannot arise from any positive integer denominator. For NCT03522324, a full-text XML search confirmed zero disclosure of omitted cytokine or cognitive primary outcomes or secondary-to-primary promotions. Conversely, Race/Ethnicity counts in Table 1 sum above group totals (`102`, `123`, `44`) because multiple-selection racial/ethnic categories are expected and were not flagged.

## Limitations & Scope of Verdict

This audit verified published JATS XML text, Tables 1 and 2, and the ClinicalTrials.gov NCT03522324 APIv2 record. Supplementary file `DataSheet1.pdf` (Supplementary Tables S1 and S2) and individual participant microdata were not part of the canonical verified snapshot and were not re-executed. Three XML display typos where `p` and `eta2` labels collided in the JATS markup (e.g., `CBD: F (2, 200) = 0.27, p = η2 = 0.003`) were treated as typesetting artifacts rather than statistical errors. All confirmed findings reflect deterministic arithmetic, NHST, and registry comparisons and make no inference regarding authorial intent.
