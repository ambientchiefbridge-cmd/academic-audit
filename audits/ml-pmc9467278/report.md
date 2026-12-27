# Audit Report: Myocarditis in SARS-CoV-2 infection vs. COVID-19 vaccination: A systematic review and meta-analysis.

- Work ID: `ml-pmc9467278`
- Track: `ml-compbio`
- DOI: `10.3389/fcvm.2022.951314`
- PMCID: `PMC9467278`
- Journal: Frontiers in cardiovascular medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9467278` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9467278&retmode=xml` (SHA-256: `b6ce0aba27f760b5dec0293f19e3605e488b368546b47b83df90f26d197f04cf`)

The target is a systematic review and random-effects meta-analysis of 22 cohort rows (21 distinct reference numbers, because Barda et al. (18) appears once as a vaccine cohort and once as an infection cohort). Table 1 lists 15 vaccine rows and 10 infection rows. The main-text estimates are a relative risk (RR) of 15 (95% CI 11.09–19.81) for SARS-CoV-2 infection and 2 (95% CI 1.44–2.65) for vaccination, a trim-and-fill vaccine estimate of 1.5 (95% CI 1.11–1.26), and two meta-regression tables (Table 2). The study used R 3.6.2 with the Meta and Metafor packages, and the Methods state that effect sizes were log-transformed. The R code and data named in the Data availability statement were not retrieved, so no pooled estimate was re-fitted. The supplementary figures (S1 and S2) and the forest plots (Figures 2 to 4) were not downloaded; no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The claims checked are the ratio estimates and intervals in the Results text, the abstract, and Table 2. The quotations below are the passages the checks are anchored to. Quotations use the en dash where the source prints one.

- Trim-and-fill sentence (Results): "the overall effect of vaccines on myocarditis would change from 2 (95% CI: 1.44–2.65) to 1.5 (95% CI: 1.11–1.26, Supplementary Figure S1 )".
- Abstract and Results: "[RR: 15 (95% CI: 11.09–19.81, infection group] and RR: 2 (95% CI: 1.44-2.65, vaccine group)".
- Table 2, follow-up row, vaccine studies: "Follow-up (per 7-d increase from vaccination) 8 0.97 (0.71 to 1.13) 0.87 0.0".
- Abstract on time: "A slow decline in the rates of myocarditis was observed as a function of time from vaccination."
- Results on time: "but age and follow-up time were not" (combined vaccine and infection cohorts).

## Deterministic Forensic Verification

Twelve log-ratio midpoint checks were run with the kernel mode log_ratio_ci_midpoint at two decimals and ratio kind RR: all nine rows of Table 2, the trim-and-fill estimate, and the two abstract ratios (15 and 2). Two checks returned the arithmetic-impossibility verdict and ten returned no anomaly. The two flagged checks are chk-01 (Table 2 follow-up row, 0.97 with interval 0.71 to 1.13) and chk-02 (trim-and-fill estimate 1.5 with interval 1.11 to 1.26). Both are sealed as FINDING_CONFIRMED.

Derived values for chk-01: the log-scale midpoint of the printed bounds is 0.896, and the asymmetry z is 0.67 (kernel threshold 0.35). For chk-02: the midpoint is 1.183, and the point estimate lies 0.24 above the printed upper bound. The other eight Table 2 rows have asymmetry z values below 0.1 (derived), so they are centred on the log scale within rounding.

Printed p values were also compared with Wald p values derived from each printed interval, over the rounding bounds of every printed value. Eight of the nine Table 2 rows are consistent with their printed p values, including 1.38 (1.14 to 1.68) with p 0.0009 and 2.94 (1.17 to 7.44) with p 0.02. The exception is the follow-up row: the printed p of 0.87 lies outside the derived range of 0.758 to 0.835 (normal) and 0.80 to 0.84 for t distributions from 1 to 8 degrees of freedom (derived at the printed bounds). The kernel's p test does not flag this case, because its CI includes 1 and the printed p is above alpha, so the p mismatch is recorded here and not sealed.

Table 1 arithmetic was also recomputed from the 25 rows. Sample sizes sum to 55,420,216 for the 15 vaccine rows, 2,479,832 for the 10 infection rows and 57,900,048 in total (derived). Myocarditis counts sum to 709, 134,785 and 135,494 (derived). The text values for median age (49, IQR 38 to 56 across 21 study values) and male share (49%, IQR 43 to 52 across 23 values) reproduce under inclusive quartiles. The 61% (IQR 39 to 87) male share among cases reproduces as the median (60.5) and inclusive quartiles of 18 study values (derived). Hospitalization (1,452) and death (20) totals divided by 135,494 give 1.07% and 0.015%, which match the text. These reproductions are study-level or column-level arithmetic without a kernel mode, so they are reported and not sealed.

Counts of checks: 12 log-ratio checks were run and 12 were sealed; 2 are FINDING_CONFIRMED and 10 are REPRODUCED_CLEAN. The 2-check minimum for REPRODUCED_CLEAN does not apply, because the verdict is FINDING_CONFIRMED.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each counterfactual below is derived from printed values, and the derived numbers are labelled as such. No value was read from a figure image.

For chk-01, if the printed interval is correct, the point estimate would be about 0.90 (derived midpoint 0.896). If the printed point estimate is correct, a log-symmetric interval of the same log width would run from about 0.77 to 1.22 (derived). Under printed rounding, the asymmetry z lies between 0.58 and 0.76 (derived), so the rounding bounds do not close the gap. A single-digit change in the point estimate, from 0.97 to 0.90, would reproduce the midpoint; the paper does not state which value was intended, so the choice is open.

For chk-02, if the printed interval is correct, the centred estimate would be about 1.18 (derived). If the point estimate is correct, a log-symmetric interval of the same width would run from about 1.41 to 1.60 (derived). A one-digit change from 1.5 to 1.15 would bring the value inside the kernel tolerance (no anomaly at 1.15), so a typographical error in that digit cannot be excluded from the paper alone.

Sensitivity to the p value: the printed p of 0.87 corresponds to a z of about 0.16 (derived), while the printed interval gives a z of 0.26 (derived), so the p value and the interval cannot both be exact under any common test on the printed scale.

## Falsification Checks & Alternative Explanations

Alternative one: the intervals use an exact, profile or bootstrap method, which would make them asymmetric on the log scale. The Methods name none of these. They state the log transformation and the variance-based standard error, "Lower = log (lower 95% CI) and upper = log (upper 95% CI), and SE = (upper-lower)/3.92", so the kernel was run with asymmetric_method_disclosed set to false. The other eight Table 2 rows are centred on the log scale, so the same rule reproduces the table.

Alternative two: the intervals are additive (symmetric on the natural scale). This is excluded by the stated log transformation, and the additive midpoint of the bounds 0.71 and 1.13 is 0.92, which still does not match the printed estimate of 0.97.

Alternative three: rounding. The printed values are rounded to two decimals, so the half-step tolerance is 0.005 on each value. Across the full rounding box the asymmetry z for chk-01 stays between 0.58 and 0.76 (derived), and for chk-02 the point estimate is 0.24 beyond the upper bound, far outside any rounding box.

Alternative four: a different estimate is intended for the trim-and-fill row, for example after the Supplementary Figure S1 model. That figure was not downloaded, so this cannot be tested. The Results sentence itself gives the value 1.5 with bounds 1.11 and 1.26, and the printed bounds are the internal evidence.

Alternative five: unstated meta-regression test. The Methods do not name the test, so the p value could follow a z or a t distribution with unstated degrees of freedom. Every such distribution gives a p between about 0.80 and 0.84 for chk-01, so none reproduces 0.87. The p mismatch is therefore not explained by an unstated test in the range tested, and it is recorded as unsealed because no kernel mode tests a p against an interval that includes 1.

Other observations not sealed. The abstract states that "a slow decline in the rates of myocarditis was observed as a function of time from vaccination", but the only vaccine time row (chk-01) has an interval that includes 1 under either reading, and the Results text states that follow-up time was not associated after the combined analysis. The statement is qualitative, so no kernel mode applies; it is reported here and bears on the headline impact of chk-01. The Table 2 age row for vaccine studies gives an R2 of 100 percent with five studies, which is not explained in the paper. The "N studies" column ranges from 5 to 11 across rows, with no footnote for the varying counts.

Table 1 sums that were not sealed. The text gives 55.5 million vaccinated persons and 2.5 million infected persons, while the 15 vaccine rows sum to 55,420,216 (derived), a gap of 79,784 that exceeds the half-unit tolerance of 0.05 million. This is not sealed because the table has no printed total row, and the Israeli vaccine cohorts (Mevorach, 5,000,000; Witberg, 2,500,000; Barda, 884,828) may overlap, so the paper does not establish a partition. The median follow-up is stated as 28 days with IQR 28 to 30, but the follow-up column of 21 values gives a median of 28 and an upper quartile of 42 under inclusive quartiles (46 under exclusive), so the printed upper bound is not reproduced by either method. No kernel mode tests quantiles, so this is unsealed. The hospitalization and death totals match the text only if the column counts every cohort, and two rows report hospitalization or death counts that exceed the myocarditis count of their row (Lagana et al. (28): 1,169 hospitalized against 12 cases; Deng et al. (31): 13 deaths against 14 cases). The column definition is not stated, so the 1.07% and 0.015% figures are not sealed.

Presentation errors, not sealed: the row label "Simone et al. et al. (25)" repeats a word, and the abstract prints one interval with a hyphen and another with an en dash.

## Limitations & Scope of Verdict

The verdict covers the ratio intervals in the main text and in Table 2, the abstract ratios, and the Table 1 arithmetic described above. It does not cover the pooled estimates, which require the forest plots and the archived code. The Methods were checked only as printed; the R code and data (not retrieved) could settle the trim-and-fill and meta-regression questions. Supplementary material was not downloaded. The findings are FINDING_CONFIRMED on the printed values alone, and the headline impact of chk-01 is marked unclear, because the abstract sentence about decline depends on a qualitative reading of a row whose interval includes 1 under either value. The verdict makes no statement about the authors' purpose or about the validity of the underlying studies.
