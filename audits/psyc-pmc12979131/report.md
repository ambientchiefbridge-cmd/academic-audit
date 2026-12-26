# Audit Report: Online racism, online mental health engagement, depression, and suicide risk among Asian American and Pacific Islander and Black American emerging adults.

- Work ID: `psyc-pmc12979131`
- Track: `psych-behavior`
- DOI: `10.3389/fpubh.2026.1745978`
- PMCID: `PMC12979131`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc12979131` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12979131&retmode=xml` (SHA-256: `870d1fa1e7d0aabca047d0f8e24a64cbd86949665848bf7bd63fc6bfd268e1b9`)

The paper is a cross-sectional online survey of 1,224 Black and AAPI emerging adults aged 18 to 29 (Abstract, Method). It reports latent moderated structural equation models in which online mental health engagement (OMHE) moderates the association between online racism (PORS) and seven suicide-related outcomes, separately for the two racial groups. Five tables carry the printed estimates: Table 1 (descriptive statistics), Tables 2 and 4 (odds ratios from logistic models), and Tables 3 and 5 (linear coefficients). Precheck found five tables and six figures; no supplementary file was attached to the cached record, and none was retrieved (not downloaded). Precheck reported no retraction, expression of concern, or registry entry for this article.

## Audited Claims & Verbatim Quotes

The audited claims are the sample sizes stated in the Abstract, Methods and Results, the past-year suicide attempt sample sizes, the odds ratios for sexual orientation quoted in the Results, and the odds ratios whose confidence intervals and p values are both printed in the Results. The verbatim passages used as locators are: "1,553 AAPI" (Abstract, Method); "AAPI ( N = 1,543)" (Table 1 header); "N = 300 for past-year suicide attempts" (Methods, sample sizes paragraph); "N =520, OR = 2.001" (Results, OMHE paragraph); and "Lifetime suicide attempt in Black group: OR = 1.240, 95%CI (1.121, 1.372), p < 0.001; AAPI group: OR = 1.214, 95%CI (1.129, 1.305)" (Results, covariates paragraph), with the lifetime attempt rows of Tables 2 and 4.

## Deterministic Forensic Verification

Rows run: 70 odds-ratio cells in Tables 2 and 4 were scanned with the log-scale CI midpoint kernel; none showed a midpoint anomaly. Two rows whose printed p values appear in the Results text were flagged by the CI and p-decision branch of that kernel; they are explained by the test Mplus reports and are not sealed (see Falsification Checks). Three sample-size pairs and two text-to-table odds ratios were run through the matched-claim kernel. Rows sealed: five claim_consistency matched checks, all FINDING_CONFIRMED. Verdict: FINDING_CONFIRMED.

Confirmed checks:

1. AAPI sample size, Abstract and Methods (1,553) against Table 1 and Results (1,543). The gap is 10 (derived). Integer counts allow a tolerance of 1, so the kernel flags the mismatch. The two values differ in one digit (the tens place). Headline impact: does not affect the printed estimates.
2. AAPI past-year attempt sample, Table 1 (302) against Methods (300). The gap is 2 (derived). Both 169/300 and 170/302 round to the printed 56.3% (derived), so the percentage does not decide between the two denominators. Headline impact: does not affect the printed estimates.
3. AAPI past-year attempt sample, Results (520) against Methods (300). The gap is 220 (derived). The Results attach 520 to the attempt odds ratio of 2.001 printed in Table 4; 520 is also the printed past-year ideation N. Headline impact: unclear.
4. Black sample, sexual orientation on lifetime attempt: the Results print OR 1.240 (1.121, 1.372); Table 2 prints 1.125 [1.030, 1.229]. The Results values equal the Table 2 lifetime suicidal ideation row. Headline impact: does not affect the interaction findings.
5. AAPI sample, sexual orientation on lifetime attempt: the Results print OR 1.214 (1.129, 1.305); Table 4 prints 1.236 [1.149, 1.329]. The Results values equal the Table 4 lifetime suicidal ideation row. Headline impact: does not affect the interaction findings.

Discrepancies seen and not sealed, with the reason:

- Black sample size: the Abstract and Table 1 print 1,224; the Results analysis paragraph prints 1,225. The difference is one count. The kernel's integer tolerance is one, so the matched check passes. The kernel does not flag it, so it is listed here and not sealed.
- Black past-year attempt sample: Table 1 prints N = 241 and the Results print N = 242 (three places). The difference is one count, inside the same tolerance. Table 1's 39.4% reproduces only with 241 (95/241 = 39.42%; 242 gives 39.3% or 39.7%), which suggests the Results figure is the error. Not sealed for the kernel reason above.
- Total sample: the text gives 2,800 complete responses; the two analysed group sizes sum to 2,767 (1,224 + 1,543) or 2,777 (with 1,553). The paper does not state that 2,800 is the analysed total, so the denominator is not determined. Not sealed.
- Printed p values and asterisks against log-scale intervals: the p values printed for the main effects are larger than those implied by the intervals, and several asterisks do not track whether the interval includes 1.0. The odds-ratio-scale Wald test reproduces them, as described under Falsification Checks, so these are not discrepancies.
- Interaction terms: the footnotes state that the PORS x OMHE p values are FDR-adjusted within each group. The unadjusted Wald p values cannot be compared with the printed asterisks, so no interaction check was sealed.
- Tables 3 and 5: no standard errors or t statistics are printed, so regression_consistency tests CI containment only. These are linear coefficients whose reference value is 0, not 1.0. No containment anomaly was found.
- Table 1 percentages are printed without counts for the subsamples. Where the printed N fits, each percentage reproduces (e.g. 33.5% of 1,224 = 410; 19.7% of 1,224 = 241). A GRIM-type test at these sample sizes is not substantive, so no check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row the counterfactual is the printed value that would reproduce the kernel. For the two sample-size pairs, the printed count that would reproduce both places is either 1,543 (Abstract and Methods) or 1,553 (Table 1 and Results). For the past-year attempt pair, 300 or 302 are each internally possible for the percentage; the Results value 520 would reproduce only if the attempt sample were the same as the ideation sample.

For the two sexual orientation odds ratios, the Results sentence would match Tables 2 and 4 if it named lifetime suicidal ideation, or if it quoted 1.125 [1.030, 1.229] and 1.236 [1.149, 1.329]. In every version the estimates are above 1.0 and the intervals exclude 1.0, so the direction of the covariate association is unchanged. Derived values are the sample-size gaps and the 2,767 and 2,777 totals; all other values are printed. No value was read from a figure.

## Falsification Checks & Alternative Explanations

For the sample-size checks the alternative explanation considered was a different analytic sample: the paper does not state one, and the Results use 1,543 for the same models that Table 1 describes, so the printed 1,553 is not reproduced by the analysed sample. For the past-year attempt checks the alternative considered was that the percentage fixes the denominator; it does not, because both 300 and 302 reproduce 56.3%.

For the sexual orientation checks the alternative considered was a second model for the same outcome. None is described, and the quoted estimate and both bounds equal the lifetime suicidal ideation rows exactly.

Two main-effect rows have intervals that exclude 1.0 with p values above 0.05: OR 1.353 (1.012, 1.809), p = 0.078, and OR 1.299 (1.007, 1.677), p = 0.077. A log-scale Wald test gives 0.041 and 0.044 (derived). The Methods name Mplus, which also reports a test of the odds ratio itself, (OR - 1)/SE(OR). With SE(OR) taken as the odds ratio times the log-scale standard error, that test gives 0.078 and 0.077 (derived), equal to the printed values. The same formula gives 0.059 for OR 1.197, 0.023 for OR 2.001, 0.162 for OR 1.407 and 0.003 for OR 1.376, again equal to the printed values. The interval and the p value therefore come from two valid tests on different scales, and these rows are not findings.

## Limitations & Scope of Verdict

The audit used the cached JATS XML and the printed tables and text. Supplementary material was not retrieved (not downloaded), and the LMS model output, the covariance matrix and the raw data are not printed, so the odds-ratio-scale test is inferred from the printed numbers, not read from the output. The unadjusted and adjusted descriptive values in Table 1 cannot be recomputed without the data. Where a value could be checked only by eye, it is listed as unsealed. The verdict covers the five sealed rows only; the other printed estimates were scanned as described above and are reported without a verdict. The verdict is limited to internal arithmetic consistency of the printed numbers and does not assess the substantive conclusions of the paper.
