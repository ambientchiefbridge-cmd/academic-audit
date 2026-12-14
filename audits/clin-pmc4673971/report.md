# Audit Report: Risk Assessment for Sudden Death in Epilepsy: The SUDEP-7 Inventory.

- Work ID: `clin-pmc4673971`
- Track: `clinical-trials`
- DOI: `10.3389/fneur.2015.00252`
- PMCID: `PMC4673971`
- Journal: Frontiers in neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc4673971` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4673971&retmode=xml` (SHA-256: `2855d13112a1640475faec2785fd64e14cc0755de05e51791eeb464ff9777428`)
- `ctgov_nct00871377` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00871377` (SHA-256: `134ca963a96ccecd1a2d0226ece1c3d488ed4ce499506cb25c9e2e505a8c8248`)

The target is a 2015 report that administers a revised SUDEP-7 risk inventory to 25 subjects with drug-resistant epilepsy and relates the score to resting heart rate variability, reported as RMSSD from a one-hour electrocardiogram. Twenty-four of the 25 subjects completed HRV testing. The cached JATS metadata gives received 2015-08-20, accepted 2015-11-16 and published 2015-12-09. The trial registration is NCT00871377, a prospective double-blind crossover fish-oil study. The cached registry record gives a study start of 2008-05 and a first submission of 2009-03-27, about 330 days after the start. This timing is recorded as an observation only. The registry_diff check tests endpoint divergence, and no endpoint divergence was assessed here. The article contains three tables (Table 1 cohort summary by SUDEP-7 quartile, Table 2 score weights, Table 3 two subjects who died) and two figures. No supplement was found. No value in this report was read off a figure image. The only figure-associated numbers come from the figure captions as printed in the text.

## Audited Claims & Verbatim Quotes

Each quotation below was extracted with `python tools/desk.py quote clin-pmc4673971` and matched against the cached JATS XML. Values are shown as printed.

1. Abstract, printed: "The SUDEP Risk Inventory score was inversely correlated with RMSSD (Pearson r = −0.45, p = 0.027)."
2. Results, printed: "The SUDEP-7 score was inversely correlated with RMSSD, one of the three core measures of HRV (Pearson r = 0.43, p -value = 0.035, Figure 1 )."
3. Figure 1 caption, printed: "r = −0.43, p -value = 0.0351."
4. Results, printed: "The SUDEP-7 score was also correlated with duration of epilepsy ( r = 0.69, p < 0.001, Pearson moment correlation, Figure )."
5. Results, printed: "Older age tended to be associated with greater SUDEP-7 score, although this association did not reach statistical significance ( r = 0.24, p = 0.25)."
6. Results, printed: "Age was inversely correlated with RMSSD values, with lower RMSSD values in older subjects ( r = 0.45, p = 0.028)."
7. Abstract, printed: "The correlation between RMSSD and SUDEP-7 tended to persist also after the adjustment for patient age ( r = −0.40, p = 0.05)."
8. Table 1 text, printed: "The mean RMSSD decreased with each increasing quartile of SUDEP-7, p = 0.032, trend test."
9. Results, printed: "The SUDEP-7 score for subject one was 4, and the SUDEP-7 score for subject 13 was 6."
10. Discussion, printed: "One was in the highest quartile (SUDEP-7 score = 7), and the other was in the second highest quartile (SUDEP-7 score = 4)."

Quotations 1 and 9 versus 10 disagree on the scores of the two subjects who died, as described under the falsification section.

## Deterministic Forensic Verification

The 25 subject rows were transcribed from the flattened text of Table 1 (SUDEP-7 score, age, sex, epilepsy duration, seizures per month, RMSSD). One row has RMSSD listed as N/A, which leaves 24 rows with HRV values. Before any correlation was recomputed, the transcription was tested against the printed summary entries. These reproduced exactly: age mean 33.04 (SD 10.3), epilepsy duration mean 21.48 (SD 11.20), seizures per month mean 25.08 (SD 59.35), 15 female and 10 male subjects, and RMSSD standard deviation 11.8 for the pooled 24 values. The four quartile means and standard deviations also reproduce, with counts of 4, 9, 5 and 6 subjects. These values are derived from the printed rows, and they give confidence that the column alignment is correct.

Two checks meet the criteria for a substantive verified check.

Check chk-1 is an nhst recomputation for the SUDEP-7 versus RMSSD correlation. The statistic used is r = -0.4318 at n = 24 with df = 22. This r is derived from the Table 1 rows. It is not a printed value. The recomputed two-sided p is 0.0351, which matches the printed p = 0.0351 in the Figure 1 caption. The verifier returned REPRODUCED_CLEAN with no decision change.

Check chk-2 is a subgroup weighted-mean and pooled-SD conservation test on the four quartile subgroups, using the printed subgroup means and SDs with counts 4, 9, 5 and 6 (total 24). The implied weighted mean is 27.992 against a printed pooled mean of 27.9, a gap of 0.092 that lies within the kernel tolerance of two half-units at one decimal (0.10). The feasible pooled SD range is 11.73 to 11.85, which contains the printed value 11.8. The verifier returned REPRODUCED_CLEAN.

Correlations recomputed from the rows are listed below, with printed values alongside. The derived values are mine. Printed values are as printed in the text.

| Relation | Printed | Derived from Table 1 rows |
| --- | --- | --- |
| SUDEP-7 vs RMSSD, n = 24 | r = -0.45, p = 0.027 (abstract); r = -0.43, p = 0.035 (results and caption) | Pearson r = -0.4318, p = 0.0351; Spearman rho = -0.440, p = 0.031 |
| SUDEP-7 vs epilepsy duration | r = 0.69, p < 0.001 (n not stated) | n = 25: r = 0.625, p = 0.0008; n = 24: r = 0.689, p = 0.0002 |
| SUDEP-7 vs age | r = 0.24, p = 0.25 (n not stated) | n = 25: r = 0.124, p = 0.557; n = 24: r = 0.242, p = 0.255 |
| Age vs RMSSD, n = 24 | r = 0.45, p = 0.028 (sign not given) | r = -0.449, p = 0.0276 |
| SUDEP-7 vs RMSSD adjusted for age, n = 24 | r = -0.40, p = 0.05 (abstract); r = 0.40 (results) | partial r = -0.373, df 21, p = 0.080; adjusted for age and sex, r = -0.297, df 20, p = 0.180 |
| Quartile trend | p = 0.032 | Spearman on quartile index, rho = -0.439, p = 0.0318 (method ambiguous) |

Two of these rows reproduce only on the 24-subject complete-case set. The epilepsy duration and age correlations with SUDEP-7 match the printed values when the subject without RMSSD is removed, but not on all 25 subjects. The paper does not state the n for these correlations. Under the brief, a mismatch that disappears under an undisclosed exclusion is not counted.

Table 1 also contains a SUDEP-7 summary row printed as mean 2.96 and SD 1.59. The 25 printed scores sum to 84, giving a mean of 3.36 and an SD of 1.75 (n - 1). The text gives 3.4 and 1.8. The printed row is contradicted by the table rows and the text, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two derivation chains used above. Chain 1 runs from the Table 1 rows to the derived Pearson r and then to the recomputed p. Chain 2 runs from the printed quartile subgroup values to the implied weighted mean and pooled SD.

Sensitivity of the derived r to rounding was tested by adding a uniform perturbation of plus or minus 0.05 to each of the 24 printed RMSSD values, which is the half-unit of one decimal. Over 20,000 draws the correlation ranged from -0.4334 to -0.4299. No draw reached -0.445. The abstract value of -0.45 therefore does not follow from rounding of the printed RMSSD values. The printed p of 0.0351 is consistent with the rounded printed r of -0.43. Rounding r to -0.43 places the true value between -0.435 and -0.425, which gives p between 0.0336 and 0.0384. The printed p lies inside that interval. The verifier, which uses the rounded -0.43 as its statistic, returned a recomputed p of 0.0360 and flagged the p as not matching at four decimals. This is a rounding effect on r. The significance decision is unchanged, so it is not counted.

For the weighted-mean check, the kernel tolerance of 0.10 is met by a margin of 0.008. Using the unrounded row values gives an overall RMSSD mean of 671.3 divided by 24, or 27.97. The printed 27.9 is consistent with that value only at the edge of the combined rounding bounds, where the feasible range is 27.92 to 27.95. This narrowness is recorded, not counted.

## Falsification Checks & Alternative Explanations

Both counted checks carry a methods quotation. The statistical method stated in the paper is Pearson correlation after confirming linearity, and that is the method used for chk-1. The quartile subgroup description supports chk-2.

Several printed correlations do not reproduce. The age-adjusted SUDEP-7 versus RMSSD correlation is the clearest case. The printed value is r = -0.40 with p = 0.05. Recomputation on the 24 complete cases gives partial r = -0.373 and p = 0.080, and adjustment for age and sex gives r = -0.297 and p = 0.180. Neither adjusted value reaches significance at 0.05, and the paper describes the association as having "tended to persist", so the significance decision is unchanged. The mismatch is recorded and not counted.

The epilepsy duration and age correlations match the printed values on the 24 complete cases, as stated above, so an undisclosed denominator is the most plausible explanation for those mismatches.

The two subjects who died of SUDEP are described inconsistently. The results give scores of 4 and 6, and Table 3 totals 4 and 6 from its item rows (2+0+1+0+0+1+0 and 2+0+1+0+0+1+2). The abstract gives 6 and 4 with percentile positions. The discussion gives 7 for the subject in the highest quartile and 4 for the second highest. The discussion figure of 7 conflicts with the results and Table 3. This is a text-versus-table discrepancy and is not counted as a statistical finding.

The developmental disability comparison (RMSSD 16.3 versus 29.6 ms, p = 0.026) cannot be reconstructed. Table 1 has no column for that factor, so subgroup membership is not identifiable from the rows. The per-factor Wilcoxon comparisons and the bootstrapped non-parametric regression cannot be reconstructed for the same reason.

The SUDEP-7 weights in Table 2 were checked against the printed odds ratios. Each natural-log weight rounds to the printed integer weight. With the stated mutual exclusions, the maximum score is 10, which matches the text.

The cached precheck reports that the citation lookup returned HTTP 429, so the 11 extracted reference DOIs were not verified against an external registry.

## Limitations & Scope of Verdict

The overall verdict REPRODUCED_CLEAN rests on two substantive verified checks, chk-1 and chk-2. It does not state that every printed number in the paper reproduces. Several printed correlations, the abstract value of r = -0.45, and the printed SUDEP-7 summary row do not match the recomputation from the printed rows. These are listed as discrepancies. They are not confirmed findings under the brief.

The derived values depend on transcription of 25 rows from the flattened text of Table 1. The reproduction of the printed means, standard deviations and counts is the validation for that transcription. The stat used in chk-1 is derived from the rows, not printed. The report does not assert that the authors used those rows. It reports that the printed p matches a correlation computed from them.

Not checked: the individual-factor Wilcoxon comparisons, the developmental disability comparison, the bootstrapped regression, the content of Figure 1 and Figure 2 as images, the reference list, and the trial registry outcome measures. No supplementary data were available. No intent, conduct or character is inferred from any of these observations. The verdict is limited to the arithmetic and the internal consistency of the printed values.
