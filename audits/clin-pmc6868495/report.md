# Audit Report: A comprehensive analysis of the effects of rivaroxaban on stroke or transient ischaemic attack in patients with heart failure, coronary artery disease, and sinus rhythm: the COMMANDER HF trial.

- Work ID: `clin-pmc6868495`
- Track: `clinical-trials`
- DOI: `10.1093/eurheartj/ehz427`
- PMCID: `PMC6868495`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc6868495` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6868495&retmode=xml` (SHA-256: `e4c724990aa0d3da3cdcadf90cfe15b2769950127005b29f949ce28294f84067`)
- `ctgov_nct01877915` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01877915` (SHA-256: `dfec750ff1f0764f59740e3dd599bee211a11d2b44d16663330cfb9fe135b62e`)

The article reports a post hoc analysis of a heart-failure trial of rivaroxaban in patients with coronary artery disease and sinus rhythm. It compares patients who had a stroke or transient ischaemic attack (TIA) during follow-up with patients who did not, and it reports risk predictors, outcome hazard ratios, and a subgroup analysis by CHA2DS2-VASc score. The printed group sizes are 150 patients with stroke or TIA and 4872 without, 5022 in total. The numerical content checked here is Table 1 (baseline characteristics), Table 2 (risk predictors), Table 3 (outcomes), and Table 4 (CHA2DS2-VASc subgroups). The values were read from the cached full-text XML. The figures and the supplementary material were not downloaded. The trial registry record was cached, and no value from it was sealed.

## Audited Claims & Verbatim Quotes

The audited statements are the Table 1 rows for dual antiplatelet therapy, region, age, and NYHA class; the Table 2 prior-stroke row; the Table 3 primary endpoint and stroke-type rows; and the Table 4 hazard ratios. Each claim is tied to a verbatim locator in the cached XML. Two representative locators are the Table 1 dual antiplatelet therapy row, which prints "1696 (34.8) 883 (36.1) 813 (33.5)" for the no stroke/TIA block, and the Table 3 stroke-type rows, which print "Ischaemic stroke 41/2507" and "Haemorrhagic stroke 6/2507" for the rivaroxaban arm, with "All-cause stroke 51/2507" as the all-cause row. The Methods state that strokes were categorized as ischaemic, haemorrhagic, subarachnoid, or uncertain, and the table footnote defines the Table 1 percentages as "the number of subjects in each category and treatment group as denominator".

## Deterministic Forensic Verification

Seven checks were sealed. Four carry a finding verdict and three carry REPRODUCED_CLEAN. The four failing checks concern three rows of Table 1. Each row run through the kernel is listed here with its outcome. One further kernel result, a Table 2 p-value, is reported below but was not sealed.

The first finding concerns the Table 1 dual antiplatelet therapy row in the no stroke/TIA block. The rivaroxaban and placebo counts, 1696 and 883, cannot be a partition of the printed total of 813; their sum is 2579 (`chk-dapt-flow`, claim consistency, flow mode, tier 2). The percentage cells of the same row also fail. Against the stated arm denominators of 2446, 2426, and 4872, the counts give 69.3%, 36.4%, and 16.7%, while the printed values are 34.8, 36.1, and 33.5 (`chk-dapt-pct`, contingency, tier 2). Each printed percentage equals a count over a different printed denominator: 1696 over 4872, 883 over 2446, and 813 over 2426. The footnote does not describe that pattern. The three counts reconcile in another order: 883 + 813 = 1696. If 883 is the rivaroxaban count, 813 the placebo count and 1696 the total, both the sum and all three percentages reproduce. The row therefore appears to have its cells in the wrong columns, with the total printed first.

One Table 3 comparison was run by hand and not sealed. The four rivaroxaban stroke-type counts 41, 6, 1, and 4 sum to 52, while the printed all-cause stroke count is 51. The table does not state that the rows are mutually exclusive. Each row has its own hazard ratio for a first event of that type, and the Results report recurrent events during follow-up, two of them in the rivaroxaban arm. A patient with events of two types would appear in two rows and once in the all-cause row, so a sum one above the total is possible. The placebo rows, 63, 8, 3, and 2, sum to the printed 76.

The second finding concerns the age row for the no stroke/TIA block. The two arm means, 66.0 (SD 10.1) for 2446 patients and 66.2 (SD 10.3) for 2426 patients, weight to 66.10, while the printed total is 66.4 (`chk-age-nostroke`, subgroup weighted-mean conservation, tier 2). The gap of 0.3 years is larger than the rounding window at one decimal, and the arm bounds reach at most 66.15. The stroke/TIA block reproduces: 66.5 and 68.3 weight to 67.57 against the printed 67.5, within tolerance (`chk-age-stroke`, pass).

The third finding concerns the Table 1 region distribution, p = 0.149 (`chk-region-p`, contingency, p-value mismatch with no change in decision, tier 2). The five-region by two-group table reproduces its printed margins: 150 and 4872 columns, with regional counts that sum exactly to each total. The unadjusted Pearson chi-square p is about 0.20, the likelihood-ratio p about 0.22, and the Monte Carlo exact p about 0.20. None of these matches 0.149. The paper does not name the test, but the NYHA p-value printed in the same table reproduces with the Pearson test on the same two columns, which supports that test for the region row.

A further kernel result concerns a minor Wald-statistic p-value in Table 2, the prior-stroke row. A statistic of 10.09 with one degree of freedom gives p of about 0.00149, which rounds to 0.001 at three decimals; the printed value is 0.002. The paper does not print the degrees of freedom of this Wald test, so the kernel's required input cannot be anchored to a source, and the result is reported here without being sealed. The printed hazard ratio of 2.35 with its interval of 1.39 to 3.98 is unaffected.

Three checks reproduce cleanly: the stroke-block age check; the NYHA class p-value of 0.974, which reproduces from the printed class counts (`chk-nyha-p`, Pearson chi-square); and the primary hazard ratio 0.68 (0.49 to 0.94) with p = 0.02 (`chk-primary-hr`). The Table 4 hazard ratios 0.79 (0.49 to 1.26) and 0.59 (0.37 to 0.93) were checked by hand and sit within rounding, but they are not sealed, because their hyphenated interval bounds cannot be anchored under the binding rules. The Table 4 above-4 rows print no p-value in the extracted text, so no p-value was recomputed for them.

Near-threshold rows are listed for transparency. The Results text gives 0.78 (0.49 to 1.25) for CHA2DS2-VASc at most 4 and 0.92 as the upper bound above 4, while Table 4 prints 0.79 (0.49 to 1.26) and 0.93. Each difference is 0.01 in one bound, two half-units at two decimals, and was recorded as explained rather than sealed. The stroke-block age difference of 0.07 years sits inside its tolerance of 0.1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed value is either printed in the paper or derived from printed values by a stated rule. The derived values are percentages computed as count over denominator, weighted means computed from arm sizes and arm means, and p-values recomputed from printed statistics and degrees of freedom. The sensitivity bounds come from the printed precision. For the dual antiplatelet row, the largest percentage shift produced by any half-unit change in the printed counts is far smaller than the gap between 69.3 and 34.8, so no rounding rule explains the difference. For the age row, a half-unit change in each printed mean and in the total mean closes at most 0.2 years of a 0.3-year gap, which is not enough. For the prior-stroke p-value, the statistic bounds of 10.085 to 10.095 give p between 0.001487 and 0.001495, which excludes the printed 0.002 under any rounding of the statistic.

A value that would have reproduced each finding is stated where one exists. For the dual antiplatelet row, percentages of 34.8, 36.1, and 33.5 are reproduced by the counts 1696, 883, and 813 over the denominators 4872, 2446, and 2426, respectively, which is the column displacement described above. For the age row, no weighting of 66.0 and 66.2 can give 66.4, since a mean of two groups lies between the two group means. For the region p-value, no tested test produced 0.149.

## Falsification Checks & Alternative Explanations

Each finding was tested against benign explanations before it was sealed. For the dual antiplatelet row, the alternative that the printed total covers a different subset was checked. The footnote gives the arm-level denominators, no exclusion or missing-data count is printed for the row, and no subset of an arm-by-arm total can be smaller than one of its arms. The reading that the cells are printed in the wrong columns does reconcile every number, and it describes the discrepancy without removing it, since the row as printed is wrong. The alternative that the percentages were computed on the printed total of 4872 for every cell fails for the placebo and total cells.

For the stroke-type rows, the alternative that one patient can be counted under two stroke types was checked. It produces a subtype sum above the all-cause count, which is what the rivaroxaban column shows, and the paper reports recurrent events. The comparison was therefore not sealed.

For the age row, the alternative of missing age values was checked. No missing-age count is printed for either arm, and the arm sizes sum to the printed total, so missingness in the printed denominators does not account for the gap. For the region p-value, the alternatives of a different test, a different tailedness, and a model adjustment were checked. The paper states two-sided p-values with a threshold of 0.05 and no multiplicity adjustment for the subgroup analyses, and no adjusted Table 1 model is described. None of the unadjusted tests tried reproduces 0.149. The test used for Table 1 is not named in the paper.

For the prior-stroke p-value, the alternatives of a different degrees-of-freedom count and of a Wald test on the log scale were considered. The printed statistic and interval are consistent with a one-degree-of-freedom Wald test, and the rounding bounds exclude the printed p-value under every reading of the statistic.

## Limitations & Scope of Verdict

The verdict covers the numerical content of the cached full-text XML for Tables 1 to 4 and the text statements that quote those tables. The figures, the supplementary tables, and the individual-level data were not available, so no value from them was checked. The NYHA block sums to 4871 against a printed total of 4872, and the modified Rankin scale counts sum to 131 of 133 with denominators that are not printed; both were reported and not sealed. The Table 4 above-4 p-values are absent from the extracted text. The C-statistic claims are stated in the text without a printed test, so they could not be recomputed. Table 2 and Table 3 remaining p-values and the number needed to treat values were checked by hand and are not sealed as kernel checks.

The verdict of FINDING_CONFIRMED describes the dual antiplatelet row, the no-stroke age total and the region p-value, which do not reproduce from the printed inputs. It does not describe the trial's conclusions. The primary hazard ratio, the primary counts, and the Table 4 hazard ratios reproduce from the printed numbers, so the discrepancies are assessed as not affecting the headline efficacy result. The verdict does not establish why the printed values differ from their inputs, and no such explanation is asserted.
