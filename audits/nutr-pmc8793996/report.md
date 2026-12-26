# Audit Report: Inverse Association of Telomere Length With Liver Disease and Mortality in the US Population.

- Work ID: `nutr-pmc8793996`
- Track: `nutrition-epi`
- DOI: `10.1002/hep4.1803`
- PMCID: `PMC8793996`

## Target Work & Canonical Source Anchors

- `pmc_pmc8793996` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8793996&retmode=xml` (SHA-256 as recorded in the source snapshot)

The target is a cross-sectional analysis of leukocyte telomere length (TL) in adults from the 1999 to 2002 cycles of the National Health and Nutrition Examination Survey, with mortality follow-up to 2015 from the National Death Index. The analysis cohort has 7,072 participants. The paper prints four tables and several figures. The Methods assign each participant to one of four liver disease groups in sequence: viral, alcohol-associated, MetS-related, and uncharacterized, with the remaining participants presumed to have no liver disease. The source snapshot was analysed as JATS XML. The flow figure, the supporting figures and tables (S1 to S5), and the Supporting Methods were not retrieved.

## Audited Claims & Verbatim Quotes

The audit covers the group sizes stated in the Methods, the group sizes printed in Table 1 and the Results, the Results percentages, the death counts in Tables 2 to 4, and the hazard ratios named in the abstract and Results. The Methods contain the sequential group sizes. The sentence that closes the sequence reads: "The remaining participants (n = 4,418) were presumed to not have liver disease." The uncharacterized group is introduced as: "Finally, a fourth group of uncharacterized liver disease (n = 955)". The Table 1 header reads "Liver Disease, Uncharacterized (n = 771)". The Results state: "4,229 (60%) had normal aminotransferase levels, whereas 2,843 (40%) had elevations of these enzymes." The Results also state that the distribution of liver disease "was 68%, 4.4%, and 27%, respectively."

## Deterministic Forensic Verification

Three checks were sealed. Two failed and one reproduced.

1. Methods group sizes sum to the cohort (chk-1, claim_consistency, flow mode). The five sequential Methods group sizes (155, 714, 1,203, 955 and 4,418) are printed as disjoint stages of one cohort. Their sum is 7,445 (derived by addition), against the printed TL analysis cohort of 7,072. The excess is 373, or 5.3% of the cohort (derived). The kernel verdict is CLAIM_CONSISTENCY_MISMATCH. Sealed as a finding.
2. Uncharacterized group, Methods against Table 1 (chk-2, claim_consistency, matched mode). The Methods give 955 people and Table 1 gives 771, both for the same label, cohort, unit and absence of adjustment. The difference is 184. The kernel verdict is CLAIM_CONSISTENCY_MISMATCH. Sealed as a finding.
3. Results percentages (chk-3, contingency). The five printed percentages reproduce at their printed decimals: 1,946, 126 and 771 as shares of 2,843 give 68%, 4.4% and 27%; 4,229 and 2,843 as shares of 7,072 give 60% and 40%. The rows of this table are not a partition, so no total or p-value was entered. Reproduced.

Table 1 group sizes (4,229 + 1,946 + 126 + 771) sum to 7,072 exactly, and the characterized groups in Table 1 (1,946 + 126 = 2,072) match the Methods' viral, alcohol-associated and MetS counts (155 + 714 + 1,203 = 2,072). The Methods discrepancy is therefore confined to the normal group (4,418 in the Methods, 4,229 in Table 1) and to the uncharacterized group (955 against 771). The normal group was not matched as a claim, because the Methods define it by exclusion ("presumed to not have liver disease") and Table 1 defines it by aminotransferase level ("normal aminotransferase levels"). Two labels that are not identical were not treated as the same quantity.

Table 1 proportions and means are survey-weighted, since the Methods state that sample weights and design clustering were incorporated. The weighted-mean conservation rule does not apply to them, so no conservation check was run on Table 1 estimates. Each estimate lies inside its printed 95% CI, and the intervals are symmetric about the estimate within rounding. The multi-ethnic advanced fibrosis interval starts at 0.000, which appears to be truncation at zero; the paper does not state this. Zero entries for MetS and excess alcohol use in the uncharacterized column are consistent with the definition of that group.

The death counts in Tables 2 to 4 close exactly across quartiles, race and ethnicity, sex and cohort: 468 + 386 + 414 + 362 = 1,630; 157 + 116 + 117 + 126 = 516; 218 + 298 = 516; 273 + 233 = 506, with the remaining 10 deaths in multi-ethnic participants implied by the characterized total. These are count-only sums and were not counted as substantive checks.

Hazard ratios were checked by hand. Each lies inside its printed CI. The geometric midpoint of each CI matches the printed ratio within rounding, for example 1.37 [1.02-1.84], 1.24 [1.02-1.50], 0.91 [0.65-1.28] and 1.49 [1.15-1.94]. The log-midpoint lead script returned no leads. The abstract and Results ratios for the characterized liver disease group (1.22), MetS (1.26), non-Hispanic White participants (1.37) and male participants (0.91) match the tables.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the Methods sequence is read as a partition of the 7,072 participants, the five group sizes would need to total 7,072. Their printed total is 7,445. Replacing the two Methods values with the Table 1 values (normal 4,229 and uncharacterized 771) gives 155 + 714 + 1,203 + 771 + 4,229 = 7,072 (derived). This shows that the Table 1 values close the cohort and that the Methods' 955 and 4,418 are the values that do not. The paper does not state which set of values was used in the regression models, so the sensitivity of those models to the difference cannot be determined from the printed text.

The uncharacterized group appears in Table 1 and in the linear models of telomere length on liver disease (Fig. 4). Those models print no sample size, so the effect of a 184 to 373 person difference on them cannot be assessed here. The hazard-ratio tables (Tables 2 to 4) do not include the uncharacterized group, so the mortality estimates in those tables are not affected by its size as printed. The headline impact is therefore marked unclear rather than unaffected.

## Falsification Checks & Alternative Explanations

- Sequence rerun. Replacing the uncharacterized and normal values with the Table 1 values closes the cohort exactly (see above). This indicates that the Table 1 values are internally consistent.
- Cohort-selection arithmetic. The exclusions described in the Methods close exactly: 7,827 - 226 - 76 - 440 - 13 = 7,072 (derived). The partition excess therefore does not arise from the cohort selection steps.
- Mortality subset. The Methods state that mortality data were unavailable for only 3 participants. This explains the 7,069 analysis cohort in Table 2 and the 2,071 characterized total against 2,072, so those differences are not counted.
- Alternative definition. The Methods define the uncharacterized group with abnormal ALT or AST above 25 or 33 IU, and the other groups with thresholds of 19 or 29 IU. A different definition could explain a different count. The paper does not say that Table 1 uses another definition, and the Results sentence agrees with Table 1. Supporting Fig. S1 was not retrieved, so this explanation is not excluded.
- Weighting. The percentages in the Results text reproduce from unweighted counts. The Table 1 values are weighted, and no weighted count is printed, so they are not tested.
- Abstract wording. The women's ratio of 1.51 is the first-quartile contrast in Table 4. The continuous telomere length ratio for women is 1.49. The abstract attaches the quartile contrast to the telomere length association. This is a description issue and is not a kernel discrepancy, so it is not sealed.

## Limitations & Scope of Verdict

The verdict covers the group sizes, Results percentages and mortality counts printed in the JATS full text, and the arithmetic of the hazard ratios against their printed intervals. It does not cover the NHANES microdata, the survey weights, the regression coefficients of Fig. 4, the supporting tables and figures, the flow figure, or the Supporting Methods, none of which were retrieved. No regression was re-estimated. The two sealed failures concern printed group sizes in the Methods and the Table 1 counts, and their effect on the reported estimates cannot be determined from the printed text alone. Checks against figure values were not made.
