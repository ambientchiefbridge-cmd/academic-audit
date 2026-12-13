# Audit Report: Blinatumomab vs historical standard therapy of adult relapsed/refractory acute lymphoblastic leukemia.

- Work ID: `clin-pmc5056974`
- Track: `clinical-trials`
- DOI: `10.1038/bcj.2016.84`
- PMCID: `PMC5056974`
- Journal: Blood cancer journal

## Target Work & Canonical Source Anchors


- `pmc_pmc5056974` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5056974&retmode=xml` (SHA-256: `a6315b19bfc66db00ed2601277a298001889a1e26ef0936a41b180bccd02785e`)
- `ctgov_nct02003612` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02003612` (SHA-256: `043250e58a705afdbb79f5c5c734d218b575cfbfd272e4878c041691094907d3`)

The study compares the blinatumomab trial MT103-211 (NCT02003612) with a historical comparator data set of adults with relapsed or refractory acute lymphoblastic leukemia. The trial contributes 189 patients. The historical data set contributes 694 patients with complete-remission (CR/CRh) data and 1,112 patients with overall-survival data. The authors stratify both groups by prior allogeneic stem cell transplant, line of salvage, and age (under 35 or 35 and over). They then weight the historical stratum rates to the trial stratum distribution, and separately fit a propensity-score model with a treatment indicator.

Table 2 of the source gives stratum counts, CR/CRh counts, and exact 95% confidence intervals for both groups, along with a weighted combined summary. Table 3 gives overall-survival medians and landmark proportions. Table 4 gives predicted rates and a propensity-score odds ratio and hazard ratio. Only the count and ratio content of Tables 2 and 4, and the odds and hazard ratios in the abstract, were used for deterministic checks. The Table 3 survival values and the bootstrap interval for the weighted historical rate were not recomputed.

## Audited Claims & Verbatim Quotes

The audited claims are the stratum-level and pooled CR counts (trial 81 of 189; historical 186 of 694 unweighted, with a weighted historical summary of 24%), the propensity-score odds ratio of 2.68 (95% CI 1.67 to 4.31), and the hazard ratio of 0.536 (95% CI 0.394 to 0.730). The table cells and the ratio sentences were extracted with `desk.py quote`, and the source locators are stored in `proof.json`. Table 2 is the source for the counts, and the abstract is the source for the ratios. The methods sentence that describes the stratum-level exact intervals is the methods quote for checks 1 and 2. The methods sentences for the odds ratio and hazard ratio are the methods quotes for checks 3 and 4.

## Deterministic Forensic Verification

Four checks were run and all four reproduced without a discrepancy. Checks 1 and 2 use the `contingency` kernel. Check 1 sums the six trial stratum CR counts (15, 7, 17, 14, 5, 23) to the printed total of 81, and tests the printed integer percentages (38, 70, 43, 58, 26, 41) and the pooled 81 of 189 (printed 43) against their counts. Check 2 sums the six historical stratum CR counts (14, 52, 27, 11, 57, 25) to the printed 186, and tests the printed integer percentages (29, 44, 18, 27, 30, 17) against their counts and printed denominators (48, 119, 150, 41, 187, 149). Every printed percentage matched its count at integer precision.

Checks 3 and 4 use the `table_ratio_and_subgroup` log-ratio mode. For the odds ratio, the geometric midpoint of 1.67 and 4.31 is 2.683 (computed), and the range allowed by rounding each printed bound is 2.677 to 2.688, which overlaps the printed range for 2.68. For the hazard ratio, the geometric midpoint of 0.394 and 0.730 is 0.5363 (computed), and the rounding range is 0.5358 to 0.5368, which overlaps the printed range for 0.536. Both ratio checks used a 95% interval, so the confidence level was entered as the fraction 0.95.

Values derived but not counted as checks: the exact Clopper-Pearson interval for each of the twelve stratum rows was computed by bisection. Each printed interval matches its exact bounds after rounding to whole percentages. The trial pooled rate of 81 of 189 is 42.9% (computed), with an exact interval of 35.7% to 50.2%, consistent with the printed 43 (36, 50). The weighted historical rate uses trial stratum shares of 21.2, 5.3, 21.2, 12.7, 10.1, and 29.6 percent (computed from the stratum Ns of 40, 10, 40, 24, 19, and 56 over 189). Applying these shares to the historical stratum rates gives 23.7% (computed), which is consistent with the printed 24. Applying the same weights to the printed integer stratum rates with a plus or minus 0.5 point bound gives a range of 23.3% to 24.3%.

The bootstrap interval printed for the weighted historical rate (20 to 27%) and the combined trial interval (35 to 50%) cannot be reproduced without the bootstrap settings. The propensity-model predicted rates and the standardized inverse-probability weighting estimates in Table 4 cannot be reproduced from the printed information.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The weighted historical rate is lower than the unweighted historical rate of 186 of 694, which is 26.8% (computed). The difference arises from the weighting. Trial stratum shares put 29.6% of the weight on patients aged 35 and over in second or later salvage, and the historical rate in that stratum is 16.8% (25 of 149, computed). The historical rate in the under-35 first-salvage stratum (43.7%, computed) is weighted at only 5.3%. Under the trial weights the historical combined rate is 23.7%. Under the historical stratum shares it is 26.8%. This is the counterfactual difference between the two estimands, and it is 3.1 points.

The sensitivity of the weighted value to the printed integer stratum rates is a range of 23.3% to 24.3%, so the printed 24% is not sensitive to rounding. The sensitivity of the trial rate to a single count is large in relative terms: if the pooled trial CR count were 80 instead of 81, the rate would be 42.3%, which rounds to 42 rather than the printed 43. If the under-35 first-salvage historical count were 51 instead of 52, its rate would be 42.9%, which rounds to 43 rather than the printed 44. The checks above therefore have no tolerance for single-count changes at the printed precision.

For the ratios, a change of the upper odds-ratio limit from 4.31 to 4.40 would move the log-scale midpoint to 2.71. A change of the lower hazard-ratio limit from 0.394 to 0.400 would move the midpoint to 0.540. Both changes would make the printed point estimates inconsistent with their intervals.

## Falsification Checks & Alternative Explanations

The four checks test arithmetic consistency among printed values. They do not test whether the historical comparator is comparable to the trial population, which is the central question of the study. Four alternative explanations were considered for the gap between the printed comparison and the arithmetic.

First, the stratum weights used to adjust the historical rate depend on the trial's stratum distribution, and the trial population is small (189 patients), so the stratum shares are themselves uncertain. The paper's bootstrap interval is its own estimate of this uncertainty, and its settings were not available for recomputation.

Second, the text states that CR criteria differed between sites: it notes that European sites usually used standard criteria while US sites generally used the criteria published for acute myeloid leukemia. This is a definitional difference that the stratum-level arithmetic cannot detect, and it bears on both the trial and the historical comparison.

Third, the historical data span 1990 to 2013, and the text reports a higher CR rate for patients treated from 2000 onward (26%). The stratum analysis pools both periods, so the period composition of the historical cohort is an additional source of difference from the trial.

Fourth, the footnote to Table 1 states that salvage-category counts do not total because of missing salvage data, and the table is marked as needing verification. This disclosure is in the source. The Table 1 rows were not used for any check because the printed layout does not allow reliable column assignment.

None of these alternatives changes the arithmetic result. They bear on the interpretation of the weighted comparison.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic of the printed counts in Table 2 and the ratio sentences in the abstract. It is a REPRODUCED_CLEAN verdict for those four checks only. It does not assess the propensity-score model, the standardized inverse-probability weighting, the bootstrap intervals, or the overall-survival analyses in Table 3. The registry record for NCT02003612 was not compared with the published counts, and the supplementary figure and supplementary tables were not read. Printed percentages are integers and printed ratios carry two or three decimals, so all rounding statements use those precisions. Values marked as computed were calculated in this audit from the printed counts; no value was read from a figure image.
