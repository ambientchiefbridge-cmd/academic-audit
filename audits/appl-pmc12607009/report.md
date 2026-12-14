# Audit Report: Continued versus discontinued oral anticoagulant treatment for unprovoked venous thromboembolism: target trial emulation.

- Work ID: `appl-pmc12607009`
- Track: `applied-econ`
- DOI: `10.1136/bmj-2025-084380`
- PMCID: `PMC12607009`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The audited article is a target trial emulation comparing adults who continued oral anticoagulant (OAC) treatment with adults who discontinued it, after at least 90 days of initial treatment for a first venous thromboembolism. The study uses two US routine-care databases (Optum CDM and Medicare) and pools them. The primary outcomes are recurrent VTE and major bleeding; net clinical benefit and all-cause mortality are secondary outcomes.

The only canonical source anchor is the JATS XML record `pmc_pmc12607009` (kind `jats_xml`), retrieved from the NCBI efetch endpoint with SHA-256 `0df297ee7cfa1102b952d3538e399bd5e88e49676b04141b685b0fc778758502`. The XML contains two tables and five figures. No figure image was read, so no value in this report was taken from a figure. The supplement referenced in the article (table S3 and others) was not part of the retrieved source and was not audited.

The audited values are the printed sample sizes and percentages in Table 1 (before and after one-to-one propensity score matching, 35,378 continued and 35,377 discontinued before matching, and 30,554 per arm after matching), and the printed event counts, incidence rates per 1000 person years, and adjusted hazard ratios with 95% confidence intervals in Table 2.

## Audited Claims & Verbatim Quotes

The abstract states that continuing treatment was associated with a lower hazard of recurrent VTE, quoted as: "adjusted hazard ratio 0.19, 95% confidence interval (CI) 0.13 to 0.29". The same abstract sentence gives an adjusted rate difference of -25.50 per 1000 person years for that outcome. These numbers match the Table 2 row for any OAC and were used as the source for the hazard ratio check below.

The Table 1 title, quoted from the XML, is: "Selected characteristics of patients who continued versus discontinued anticoagulation after at least 90 days of initial treatment". The Table 2 title is: "Clinical outcomes in patients continuing versus discontinuing anticoagulation after at least 90 days of initial treatment, after propensity score matching". Both titles and all cell values were extracted with `desk.py quote` and anchored to `.//table-wrap[@id='tbl1']` and `.//table-wrap[@id='tbl2']`.

The methods text used as the falsification field for the table checks is: "Propensity score one-to-one matching was performed between patients who continued and those who discontinued treatment". The methods text used for the hazard ratio checks is: "Cox proportional hazards models estimated hazard ratios and generalized linear models estimated rate differences per 1000 person years."

## Deterministic Forensic Verification

Twelve checks were recorded as REPRODUCED_CLEAN. Six are `contingency` checks on the Table 1 partitions: race, region, and index VTE event, each before and after matching. Each check sums the printed arm counts, takes the printed arm sizes (35,378 and 35,377 before matching, 30,554 and 30,554 after) as denominators, and compares each printed percentage with its count divided by the arm size. Each partition sums exactly to the printed arm size in every arm and stage combination. All 36 printed percentages reproduce at one decimal. The largest absolute gap between a derived percentage and its printed value is 0.0495 points, which is inside the half-unit rounding bound of 0.05. The printed values are the counts, arm sizes, and percentages. The derived values are the recomputed percentages.

The other six checks are `table_ratio_and_subgroup` checks in the `log_ratio_ci_midpoint` mode on Table 2 hazard ratios: recurrent VTE for any OAC, recurrent VTE for apixaban, recurrent VTE for warfarin, major bleeding for any OAC, net clinical benefit for any OAC, and all-cause mortality for any OAC. For each, the geometric midpoint of the printed interval limits is compared with the printed ratio. Derived midpoints are: 0.1942 (any OAC VTE, printed 0.19); 0.1449 (apixaban VTE, printed 0.15); 0.2466 (warfarin VTE, printed 0.24); 1.7523 (any OAC bleeding, printed 1.75); 0.3888 (any OAC net benefit, printed 0.39); and 0.7383 (any OAC mortality, printed 0.74). Each printed ratio lies inside the range obtained by moving each printed limit across its own rounding interval of plus or minus 0.005. For example, the apixaban VTE midpoint range is 0.1396 to 0.1502, and the warfarin VTE midpoint range is 0.2414 to 0.2517. None of the 16 printed hazard ratios in Table 2 fails this test under rounding bounds, but only six were recorded as checks.

Several other printed values were read and not tested as checks. Two text percentages reproduce: 21,155 of 30,554 continued patients censored is 69.2 percent (derived 69.24), and 16,173 of 30,554 discontinued patients censored is 52.9 percent (derived 52.93). These are consistency observations, not counted checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed partitions and the two-decimal hazard ratio checks relate to the audited quantities. The sensitivity threshold is set by the kernel tolerance. A percentage row would be flagged only if its derived and printed values differed by more than two half-units, which is more than 0.10 percentage points at one decimal. The largest observed gap is 0.0495, so no percentage row would be flagged. A hazard ratio row would be flagged only if its derived midpoint and printed ratio differed by more than 0.01 at two decimals. The largest observed gap is 0.0066 (warfarin VTE, derived 0.2466 against printed 0.24), so no hazard ratio row would be flagged.

For the event-count discrepancy described below, the sensitivity analysis is different. The discontinued-arm subgroup rows sum to more event counts than the printed any-OAC row. Using the printed rates, the derived person-year totals show the same direction of difference. Rounding of the printed rate cannot account for this, because a rate printed at 46.17 with a 0.005 rounding bound implies a derived total between 59,946 and 59,959 person years for the mortality any-OAC row. The subgroup person-year sum is 62,170, which lies about 2,200 person years above that range. No single rounding adjustment closes the gap.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the Table 1 results is that a category row was omitted from a partition. This is ruled out for race, region, and index VTE event, because each set of category counts sums exactly to the printed arm size in every arm and stage. The second alternative is that the printed percentages use a different denominator. This is ruled out because each printed percentage reproduces from the printed arm size at one decimal.

The third alternative for the hazard ratio checks is an asymmetric confidence interval, which would break the log-scale midpoint relationship. The checks show no asymmetry beyond rounding, which is consistent with Wald-type intervals on the log scale. A fourth alternative is that the subgroup rows use a different denominator from the any-OAC row. The paper does not state this, so it cannot be ruled out from the printed text.

The discontinued-arm event counts are not counted as a finding. In Table 2, the bleeding subgroups (84, 100, and 179 events) sum to 363, while the any-OAC row prints 337. The mortality subgroups (688, 745, and 1,607 events) sum to 3,040, while the any-OAC row prints 2,768. The discrepancy cannot be assigned to one printed cell from the printed values alone, because a transcription error in any one of the four cells in each row could account for it. A second benign explanation is not ruled out by the text: each OAC-specific row prints equal arm sizes (9,528, 6,733 and 11,152 pairs), which is consistent with drug-specific propensity score matching drawn from the unmatched pool of 35,377 discontinuers rather than subsets of the 30,554 overall pairs. Under separate matching, different discontinuers can enter the drug-specific and overall comparisons, so the subgroup event counts need not sum to at most the any-OAC count. The paper does not state which matching scheme the subgroup rows used, so the gap is not a deterministic defect. The rules exclude single-cell transcription errors from findings, and the subgroup event rule is not one of the 41 kernel check types, so the discrepancy is reported here and left out of the checks. The paper also states that dabigatran (under 1 percent) and edoxaban (under 0.03 percent) users were too few for subgroup analysis. The three named OAC rows sum to 27,413 of the 30,554 matched patients, which leaves 3,141 patients (10.28 percent) without a printed subgroup row. That share does not match the stated under-1-percent share of initiators, so the composition of the any-OAC row is not reconciled from the printed text.

The precheck tool flagged six GRIM and GRIMMER leads in Table 1. These leads read the sample size as 35, which comes from the space-separated thousands in the printed "35 377". The correct sample size is 35,377, so these leads are a parsing artifact and were not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the printed Table 1 partitions and the six printed Table 2 hazard ratio midpoints listed above. It does not assert that the published analyses are correct. The Cox models, propensity score models, rate-difference models, and random-effects pooling were not re-run, because the patient-level data are not available. The heterogeneity P values in Table 2 were not recomputed. The E-value and the sensitivity analyses in the text were not tested. The figures, the supplement, and the subgroup figure values were not read or used. The event-count discrepancy in the discontinued arm is disclosed above and is not counted, so the verdict should be read as reproduction of the checked tables only and not as a clean result for every printed number in Table 2. Verdict language is limited to observable counts, printed percentages, and deterministic arithmetic on printed values.
