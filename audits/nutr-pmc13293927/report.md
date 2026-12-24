# Audit Report: Healthful plant-based diet, gut enterotype, and cognition in a rural Chinese elderly cohort: A longitudinal multi-omics study.

- Work ID: `nutr-pmc13293927`
- Track: `nutrition-epi`
- DOI: `10.1016/j.xcrm.2026.102797`
- PMCID: `PMC13293927`
- Journal: Cell Reports Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13293927` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293927&retmode=xml` (SHA-256: `e1a8688e0ad595eca9323c3e6f934e085b81c52a000aafe99b7fc6aa75b335e0`)

The target is a cohort analysis of 784 community-dwelling adults aged 70 to 98 in rural China. The paper relates a modified healthful plant-based diet index (mHPDI) to fecal metagenomic structure, enterotype, plasma metabolites and repeated cognitive scores. The publication metadata in the JATS record gives receipt on 2025-10-29, acceptance on 2026-04-13 and publication on 2026-05-12. The precheck found two printed tables, five figures, four supplement files and 64 reference DOIs. The NCT list is empty. No retraction, expression of concern or newer version was flagged. The citation-integrity lookup returned HTTP 429 and did not complete, so no reference-level check is reported here.

Only Table 1 prints counts and percentages that can be recomputed. The second table-wrap in the XML is an unlabelled key-resources list with no statistics. The analysis below is therefore scoped to Table 1 and to one correlation statistic stated in the Results text.

## Audited Claims & Verbatim Quotes

The audited claims are the printed Table 1 counts, percentages and p-values for the eight categorical variables (women, educational level, smoking status, alcohol consumption, regular exercise, diabetes, hypertension and antibiotic use), and the printed correlation between MetS and mHPDI adherence, reported as r = 0.22 with p < 0.001 in a dataset of n = 418. The Methods section names the tests used for the tertile comparisons: chi-square for categorical variables and the Wilcoxon rank-sum test for continuous variables. The verbatim source locators are stored in `proof.json` for every check. The Table 1 footnote defines the cognitive score, mHPDI, SD and BMI and contains no missing-data or exclusion note.

## Deterministic Forensic Verification

Nine kernel checks were run and all nine were sealed. Six reproduce (`REPRODUCED_CLEAN`). Three produce a margin or percentage discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).

| Check | Row | Printed | Recomputed | Verdict |
|---|---|---|---|---|
| chk-1 | Women, 3x2 chi-square | p = 0.79 | p = 0.79364 | reproduces |
| chk-2 | Educational level, 3x3 chi-square | p = 0.18 | p = 0.17619 | reproduces |
| chk-3 | Diabetes, 3x2 chi-square | p = 0.98 | p = 0.97970 | reproduces |
| chk-4 | Hypertension, 3x2 chi-square | p = 0.80 | p = 0.79722 | reproduces |
| chk-5 | Antibiotic use, 3x2 chi-square | p = 0.74 | p = 0.74333 | reproduces |
| chk-6 | MetS vs mHPDI, r test, df = 416 | p < 0.001 | p about 5e-6 | reproduces |
| chk-7 | Smoking status | tertile totals 303, 311; overall 75.3%, 8.1%; p = 0.46 | sums 301, 310; overall 75.00%, 8.04% on 784; p = 0.45474 | margin and percentage discrepancy |
| chk-8 | Alcohol consumption | tertile totals 303, 311; overall 63.5%, 8.9%, 27.6%; p = 0.53 | sums 300, 309; overall 63.14%, 8.80%, 27.42% on 784; p = 0.52616 | margin and percentage discrepancy |
| chk-9 | Regular exercise | tertile percentages 84.2, 88.2, 83.1; overall 85.6% | percentages reproduce on 298, 306, 166 and 770 | percentage discrepancy |

Rows run: nine (eight Table 1 categorical variables and one correlation statistic). Rows sealed: nine. The check on each variable is run with the printed category counts and the printed tertile totals. For women, diabetes, hypertension and antibiotic use, the count not printed as a separate row is derived by subtracting the printed count from the tertile total. Those derived counts are the only inputs not printed in the table. In `proof.json` each derived cell is bound as the printed tertile total minus the printed count, so the binding uses printed tokens only. The residual degrees of freedom for the correlation test are bound as 418 minus 2, where the constant 2 is the formula constant and is not a printed cell.

Sibling reconciliation. Because the count-sum check is a conservation test, it was run on every categorical variable in Table 1. Women, educational level, diabetes, hypertension and antibiotic use sum to the printed tertile totals and to the printed overall totals (784 in each case). Smoking, alcohol and regular exercise fail. Each failure is listed in the table above and in the Counterfactual section below.

Rows near a threshold. Five of the chi-square p-values that pass sit close to the rounding boundary for two decimals (half-unit 0.005): women (gap 0.0036), educational level (gap 0.0038), hypertension (gap 0.0028), antibiotic use (gap 0.0033) and alcohol (gap 0.0038, where the printed p reproduces on the 779 total). Diabetes is far inside the tolerance (gap 0.0003). The smoking p-value misses the tolerance by 0.0003 (recomputed 0.45474 against 0.46 gives a difference of 0.00526, against a tolerance of 0.005).

Computed by hand and not sealed. The CI midpoints in the Results text (for example, 0.34 with CI 0.16 to 0.52, and 0.21 with CI 0.07 to 0.36) fall within the endpoint rounding tolerance. These are CI-containment statements only and are not substantive checks under the runbook.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed, derived and figure-read values are kept apart here. No value was read from a figure image. Printed values are the Table 1 counts, percentages, tertile totals, overall N = 784 and the stated p-values. Derived values are the complement counts, the chi-square statistics and p-values recomputed from the printed counts, and the implied denominators.

Smoking. The printed tertile totals are 303 and 311, but the category counts sum to 301 and 310. The printed Never/Ever/Current tertile percentages reproduce on 301 and 310 (for example 227/301 = 75.4%). The printed overall percentages reproduce on 781 (588/781 = 75.29%, 63/781 = 8.07%, 130/781 = 16.65%), not on 784 (588/784 = 75.00%, 63/784 = 8.04%). The implied number of unaccounted participants is 3 (T1 2, T2 1). The recomputed p-value is 0.45474 on the 781-person table, which rounds to 0.45 at two decimals; the printed value is 0.46.

Alcohol. The printed tertile totals are 303 and 311, but the category counts sum to 300 and 309. The tertile percentages reproduce on 300 and 309 (194/300 = 64.7%, 26/309 = 8.4%). The overall percentages reproduce on 779 (495/779 = 63.54%, 69/779 = 8.86%, 215/779 = 27.60%). The implied number of unaccounted participants is 5 (T1 3, T2 2). The recomputed p-value on the 779-person table is 0.52616, which matches the printed 0.53.

Regular exercise. Only the count of regular exercisers is printed. The percentages reproduce on implied tertile denominators of 298, 306 and 166 (251/298 = 84.2%, 270/306 = 88.2%, 138/166 = 83.1%) and on an overall denominator of 770 (659/770 = 85.6%). On the printed denominators 303, 311, 170 and 784 the same counts give 82.8%, 86.8%, 81.2% and 84.1%. The implied unaccounted counts are 5, 5 and 4, totaling 14.

Rerun under benign alternatives. Before sealing the three discrepancy checks, two alternatives were recomputed. First, the unaccounted participants were treated as an extra category. This gives p = 0.55073 for smoking and p = 0.55846 for alcohol, neither of which reproduces the printed p-value. Second, the printed percentages were recomputed on the implied denominators. This explains the percentages but depends on a missing-data rule the paper does not state. The Table 1 footnote contains no missing-data, exclusion or complete-case note. A rerun on the implied denominators therefore does not match a genuine non-finding category, and all three checks stay sealed as `FINDING_CONFIRMED` at the paper level.

Sensitivity to rounding. For a one-decimal percentage the half-unit is 0.05 points, so 588/784 = 75.00% cannot round to 75.3%. The gap is 0.3 points, six times the tolerance. For the alcohol overall row the gap for 63.5% is 0.36 points. For exercise the gap for 85.6% is 1.54 points. These gaps are far outside rounding. The smoking p-value difference of 0.00526 exceeds the 0.005 tolerance for two decimals.

Effect on the headline analysis. The findings concern the descriptive Table 1 only. The Results text describes the models as adjusted for covariates including smoking and alcohol. If the adjusted models used complete cases, their sample sizes could be smaller than 784. The paper does not state the model N for each analysis, so whether the headline estimates are affected is unclear. The paper-level impact is recorded as `unclear`.

## Falsification Checks & Alternative Explanations

Test identity. The Methods name the chi-square test for categorical variables. Uncorrected Pearson chi-square reproduces six of the seven categorical p-values that could be tested within the half-unit tolerance (women, educational level, alcohol, diabetes, hypertension, antibiotic use), which supports that choice. The smoking p-value is the seventh and does not reproduce. The regular exercise p-value (0.22) could not be tested because its no-exposure counts are not printed. Yates correction and Fisher's exact test do not apply to the 3-row tables.

Complete-case explanation. A complete-case explanation accounts for the alcohol p-value and for all the percentages in the three flagged rows. It does not account for the printed overall N of 784 or the printed tertile totals, and it does not account for the smoking p-value, which differs from the 781-person recomputation at the second decimal.

Missing-as-category explanation. Adding the unaccounted participants as an extra category does not reproduce the printed p-values for smoking or alcohol, as stated above.

Supplements. Four supplement files are listed, including Figure S1, which the Results text cites next to its statement that participants had complete profiles. They were not opened in this run. A supplement that declares the excluded counts would change the basis for the three findings, and this is the main open question for the verdict.

Other printed values. Apart from Table 1, the XML contains no printed table with counts. Continuous rows of Table 1 (age, energy intake, BMI and cognitive score) report p-values for three tertile groups, while the Methods name only the Wilcoxon rank-sum test, which is a two-group test. The test used for these rows is therefore not stated, and those p-values were not tested.

Model-based statistics. The cognitive β coefficients, the enterotype interaction p = 0.04, the mediation proportion of 11.0% with p = 0.02, and the PERMANOVA results depend on mixed-effects, mediation or permutation procedures whose degrees of freedom, standard errors or random seeds are not printed. No kernel mode can test these deterministically, so they are not substantive checks in this bundle.

## Limitations & Scope of Verdict

This verdict covers the printed Table 1 counts, the printed tertile percentages and p-values for eight categorical variables, and one correlation statistic in the Results text. It makes no statement about the mixed-effects cognition models, the enterotype interaction, the mediation analysis, the metabolomic or metagenomic analyses, or the figures. The supplements were not examined. The citation-integrity lookup returned HTTP 429 and was not completed. Three findings describe arithmetic inside the printed table. They do not establish how the missing participants were handled, and the paper's supplements may describe that handling.
