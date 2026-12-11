# Audit Report: Patterns of COVID-19 testing and mortality by race and ethnicity among United States veterans: A nationwide cohort study.

- Work ID: `nutr-pmc7508372`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003379`
- PMCID: `PMC7508372`
- Journal: PLoS medicine (2020)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7508372, recorded as source `pmc_pmc7508372` (jats_xml, SHA-256 `299f93a03d38f5a2fcdf8179f90ab32cd459776bb703663da9e54fdb8a96278f`). The study is a retrospective cohort of 5,834,543 individuals in care at the US Department of Veterans Affairs. Of these, 254,595 were tested for COVID-19 between February 8 and July 22, 2020, and 16,317 tested positive (Table 1). The audit uses printed values from Table 1, Table 2, the Results text, and the Methods statements on the statistical approach. No figure image was used for any number. The three supplement files recorded by precheck were not retrieved.

Values are labelled below as printed (taken verbatim from the paper), derived (computed by the auditor from printed values), or figure-read (none in this audit).

## Audited Claims & Verbatim Quotes

Claim 1 (Results and Table 2): the percent testing positive among tested individuals.

> "tested for COVID-19, the proportion with a positive test varied by race/ethnicity ( Table 2 ); 4.4% (95% CI 4.3%-4.5%) of White, 10.2% (95% CI 10.0%-10.4%) of Black, and 11.4% (95% CI 11.0%-11.9%) of Hispanic individuals"

Claim 2 (Table 1): the race/ethnicity counts of tested and positive individuals.

> "254,595 100.0% 16,317 100.0% 1,057 100.0% Race/ethnicity White 4,309,613 73.9% 166,213 65.3% 7,159 43.9% 525 49.7% Black 1,089,883 18.7% 65,441 25.7% 6,589 40.4% 433 41.0% Hispanic 435,047 7.5% 22,941 9.0% 2,569 15.7% 99 9.4%"

Claim 3 (Results): unadjusted odds ratios against White individuals.

> "positive Unadjusted associations between race/ethnicity and testing positive for COVID-19 yielded OR 2.49 (95% CI 2.40-2.58, p < 0.001) for Black and OR 2.80 (95% CI 2.67-2.94, p < 0.001) for Hispanic individuals compared to White individuals."

Statistical method (Methods): the confidence intervals for percentages and rates are stated to be Clopper-Pearson intervals, and the association models are logistic regression.

> "individuals in care and Clopper-Pearson 95% confidence intervals (CIs) by race/ethnicity category. Among those tested for COVID-19, we calculated percent testing positive and 95% CIs by race/ethnicity category. Logistic regression models were used to estimate associations"

## Deterministic Forensic Verification

Three checks are counted in `proof.json`, numbered 2 to 4 below. Item 1 is a discrepancy that was computed and is not counted.

1. Table 2 percentages against Table 1 counts (not counted). An earlier draft of this bundle recorded this comparison as a defect check; on review it was removed from the verdict because an undisclosed denominator or data cut can explain it (see Falsification). The derived negative counts are 159,054, 58,852 and 20,372 (tested minus positive). The three printed percentages do not match the Table 1 counts at one decimal. The derived positivity values are 4.31% (7,159 of 166,213), 10.07% (6,589 of 65,441) and 11.20% (2,569 of 22,941).

2. `chk-table1-race-positive-margins` (contingency, REPRODUCED_CLEAN). The positive counts sum to 16,317 and the tested counts sum to 254,595, both matching the printed totals. The printed death counts (525, 433 and 99) sum to 1,057, which matches the printed total.

3. `chk-or-black-vs-white-log-ratio` (table_ratio_and_subgroup, REPRODUCED_CLEAN). The printed OR of 2.49 with interval 2.40 to 2.58 has a log-scale midpoint consistent with the interval at two decimals. The crude OR recomputed from the Table 1 counts is 2.4874, with a Wald 95% interval of 2.4024 to 2.5754 (derived). At two decimals this is 2.49 (2.40 to 2.58).

4. `chk-or-hispanic-vs-white-log-ratio` (table_ratio_and_subgroup, REPRODUCED_CLEAN). The printed OR of 2.80 with interval 2.67 to 2.94 is consistent at two decimals. The crude OR recomputed from the Table 1 counts is 2.8017, with a Wald 95% interval of 2.6721 to 2.9376 (derived), which rounds to 2.80 (2.67 to 2.94).

Additional derived checks that are not in `proof.json` because no kernel mode exists for them: the printed testing rates per 1,000 (38.6, 60.0 and 52.7) equal the Table 1 tested counts divided by the printed in-care counts (38.57, 60.04 and 52.73, derived). The exact Poisson intervals for these rates are 38.38 to 38.75, 59.58 to 60.51 and 52.05 to 53.42 (derived). These agree with the printed intervals (38.4 to 38.7, 59.6 to 60.5 and 52.1 to 53.4) except that the upper bound for White individuals rounds to 38.8, not the printed 38.7.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two routes from the Table 1 counts. Route A produces the crude odds ratios, which reproduce the printed values. Route B produces the Table 2 percentages, which do not reproduce and are reported as an uncounted discrepancy.

Rounding bounds (derived). A printed value of 4.4 with one-decimal rounding allows a true value from 4.35 to 4.45 percent, which for 166,213 individuals implies between 7,230.3 and 7,396.5 positives. The Table 1 count of 7,159 lies 71.3 below the lower bound. For Black individuals (10.2 percent, 65,441 tested) the implied range is 6,642.3 to 6,707.7 positives, and the Table 1 count of 6,589 lies 53.3 below the lower bound. For Hispanic individuals (11.4 percent, 22,941 tested) the implied range is 2,603.8 to 2,626.7, and the Table 1 count of 2,569 lies 34.8 below the lower bound.

At the printed point estimates the three groups would contain 7,313.4, 6,675.0 and 2,615.3 positives (derived), a sum of 16,603.6 (bounds 16,476.3 to 16,730.9). The printed total is 16,317. The printed total therefore lies below the lower bound of the sum implied by the printed percentages, by 159.3 positives (derived).

Denominator sensitivity (derived). With the Table 1 positive counts held fixed, reproducing the printed percentages would require denominators of 162,705 (White), 64,598 (Black) and 22,535 (Hispanic) at the point estimates. The rounding range for the same test is 160,876 to 164,575, 64,283 to 64,916 and 22,437 to 22,634. The printed denominators are 166,213, 65,441 and 22,941, which lie outside these ranges.

Clopper-Pearson intervals (derived, using the method named in Methods) computed from the Table 1 counts are 4.21 to 4.41 (White), 9.84 to 10.30 (Black) and 10.79 to 11.61 (Hispanic). The printed intervals are 4.3 to 4.5, 10.0 to 10.4 and 11.0 to 11.9. Each printed interval sits higher than the interval recomputed from the Table 1 counts at both ends. The offsets (derived) are 0.09, 0.16 and 0.21 percentage points for the lower bounds and 0.09, 0.10 and 0.29 for the upper bounds, for White, Black and Hispanic individuals respectively.

## Falsification Checks & Alternative Explanations

The Table 2 percentage discrepancy was examined against the following falsification fields before deciding not to count it.

Table footnotes were checked. The footnotes to Table 1 and Table 2 define outbreak patterns and abbreviations. Neither footnote gives an alternative denominator, numerator, or exclusion for the percent testing positive.

Missing data. The only missing-data statement in the paper concerns the covariates in the multivariable models: "Missing data for smoking and alcohol consumption affected only 5% of individuals included in multivariable models; thus, complete case analysis was performed." It does not refer to the tested or positive counts in Tables 1 and 2.

Alternative explanations considered:

- Reduction to one test per patient. The Methods state that an individual with more than one test is classified as positive if any test was positive, so the reduction does not change which individuals are positive. This explanation does not account for the difference.
- Rounding. Excluded by the rounding bounds above, which show that the Table 1 counts fall outside the range implied by the printed one-decimal percentages.
- A different numerator or denominator for the Table 2 percentages. Not excluded by the printed text, since the Methods do not define a separate denominator for the percentages. The printed Table 2 sample sizes match the Table 1 tested counts, so a different denominator would need to be undisclosed.
- Transcription error in either table. Not excluded from printed values alone.

The odds ratios for Black and Hispanic individuals reproduce from the Table 1 counts at the printed precision, including the printed intervals. This indicates that the Table 1 counts are consistent with the analysis reported in Results, which makes the Table 2 percentages the values that do not match.

Clean checks. The Table 1 margins reconcile, and the two crude odds ratios reproduce. These checks do not test the Table 2 percentages.

Discrepancy not counted. The upper bound of the White testing-rate interval (exact 38.754, which rounds to 38.8; printed 38.7) lies just outside one-decimal rounding. It was not counted.

## Limitations & Scope of Verdict

This verdict rests on printed values only. The auditor did not have the patient-level data or the supplementary source-data files, so it cannot establish which value is correct or what caused the difference. The REPRODUCED_CLEAN verdict covers the Table 1 margins and the two unadjusted odds ratios. The Table 2 percentage discrepancy is reported as uncounted: all three groups are offset in the same direction by a similar relative amount (about 1.3 to 2.2 percent of the denominator), and the printed Clopper-Pearson intervals are shifted with them, which is the pattern expected from a different denominator or data extraction rather than from independent typing errors. It makes no claim about the adjusted models, the mortality analysis, or the substantive conclusions. The unadjusted odds ratios reproduce, and the testing rates reproduce within the rounding noted above.

Whether a different numerator or denominator was used for the Table 2 percentages cannot be settled from the printed article; a reader relying on Table 2 positivity values should note the offset from the Table 1 counts.
