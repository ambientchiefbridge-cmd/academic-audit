# Audit Report: Multi-method investigation of factors influencing amyloid onset and impairment in three cohorts.

- Work ID: `ml-pmc9679170`
- Track: `ml-compbio`
- DOI: `10.1093/brain/awac213`
- PMCID: `PMC9679170`
- Journal: Brain : a journal of neurology

## Target Work & Canonical Source Anchors

- `pmc_pmc9679170` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9679170&retmode=xml` (SHA-256: `5d3fae501d7f44c35e8ed0569d02a2324fbcb41670b67a4ac68ed49328f40fca`)

The paper reports three amyloid PET cohorts (ADNI, BLSA and WRAP), a Table 1 of cohort demographics for the modelling sets and all participants, and a Table 2 comparing ADNI participants who stayed unimpaired with those who became impaired after amyloid positivity (analysis sample n = 595). The audit covered the printed tables and the Results text. The JATS record carries a related-article link of type correction-forward to PMC9924901. That linked notice was not retrieved in this audit.

## Audited Claims & Verbatim Quotes

Table 2 prints the following rows, quoted from the JATS table: "Males 327 (55.0%) 175 (52.7%) 152 (57.8%) 0.22", "APOE e4+ 364 (61.2%) 175 (52.7%) 189 (71.9%) <0.0001" and "White 566 (95.1%) 316 (95.2%) 250 (95.1%) 0.94". The table footnote states the test used: "used t -tests and chi-square tests, respectively." Each row is a comparison between the cognitively normal group (n = 332) and the impaired group (n = 263).

## Deterministic Forensic Verification

Three rows were run and all three were sealed as contingency checks. For each, the 2 x 2 cells were built from the printed counts and the printed row totals. The derived cells are 157 (normal, APOE e4 negative), 74 (impaired, e4 negative), 157 (normal, female), 111 (impaired, female), 16 (normal, non-white) and 13 (impaired, non-white). Each derived value is the printed row total minus the printed count.

Pearson chi-square without continuity correction gave chi-square 22.66 (p = 1.9 x 10^-6) for APOE e4, 1.53 (p = 0.216) for sex and 0.005 (p = 0.945) for white race (all computed). The printed values are below 0.0001, 0.22 and 0.94, so each is consistent with its computed value. The printed percentages in these rows also reproduce from the counts, for example 175/332 = 52.7%, 189/263 = 71.9% and 250/263 = 95.1%.

Table 1 count sums were also reconciled. Every block in the ADNI modelling column and in the all-participant columns sums to its printed N. The BLSA and WRAP modelling-set columns sum to their printed N (142 and 179) but their amyloid-scan percentages do not reproduce on those N. The printed values are counts divided by 207 (BLSA) and by 272 (WRAP), which are the all-participant denominators. Computed on the modelling N, the BLSA scan rows are 27.5, 26.8, 17.6, 9.9, 9.2, 2.1, 3.5, 2.1, 0.7 and 0.7 percent, against printed 18.8, 18.4, 12.1, 6.8, 6.3, 1.4, 2.4, 1.4, 0.5 and 0.5. The WRAP scan rows computed on 179 are 31.3, 53.6, 14.0 and 1.1 percent, against printed 20.6, 35.3, 9.2 and 0.7. The ADNI modelling scan rows reproduce on 739. Because the mismatch disappears under the all-participant denominator, these rows are recorded here and not counted. The BLSA column also has a malformed cell, printed as "0 ()".

Rows run: 3 contingency checks on Table 2, plus the Table 1 count-sum reconciliations described above, which were not sealed. Rows sealed: 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed counts to the three sealed p-values. The sensitivity question is whether a different test convention would have reproduced the printed p-values. For the sex row, the printed 0.22 matches the uncorrected Pearson test (computed p = 0.216, which lies inside the rounding interval 0.215 to 0.225). A Yates continuity-corrected version gives chi-square 1.33 and p = 0.248, which would print as 0.25. The paper does not state a continuity correction, so the uncorrected test is the assumption under which the check passes, and that assumption is stated in the falsification record. The APOE and white race rows do not change decision under either convention.

The printed values of 0.22 and 0.94 were read from the table, the derived values were computed, and no value was read from a figure image.

## Falsification Checks & Alternative Explanations

The stated test is a chi-square test, and the table footnote names it as the method for categorical variables. The continuous rows, such as education with p = 0.18, were not counted. Their means and standard deviations are printed to one decimal, so the rounding intervals on the t statistic are wide, roughly 0.9 to 1.8, and the printed p-value falls inside that range without testing it sharply.

The hazard ratios and confidence intervals in the Results text were not recomputed. The Methods state that the confidence intervals were estimated using 1000 bootstrapped samples with replacement. A bootstrap interval is not a Wald interval, so a Wald p-value cannot be recovered from it deterministically. The HR values were therefore excluded from the checks.

The two Table 1 columns with mismatched percentages have one plausible alternative explanation, namely that the percentages were computed on a different denominator. The paper does not state this, so the alternative is not confirmed, and the mismatch is listed rather than counted. The linked correction notice may address these or other points, but it was not read.

## Limitations & Scope of Verdict

The verdict covers the three sealed chi-square comparisons on Table 2. It does not cover the Cox proportional-hazards models, the accelerated failure time models, the amyloid onset age estimates, the cross-validation results, or any supplementary table. The source repository linked from the precheck (github.com/Betthauser-Neuro-Lab/SILA-AD-Biomarker) was not executed, so no paper-to-code comparison was made. The correction notice PMC9924901 was not retrieved. The verdict is REPRODUCED_CLEAN for the three sealed checks only, and the Table 1 percentage mismatches are reported above as discrepancies that were not counted.
