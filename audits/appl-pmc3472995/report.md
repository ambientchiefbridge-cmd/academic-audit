# Audit Report: Causes of Death on Antiretroviral Therapy: A Post-Mortem Study from South Africa

- Work ID: `appl-pmc3472995`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0047542`
- PMCID: `PMC3472995`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc3472995` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3472995&retmode=xml` (SHA-256: `096122ad532ecbd13e39db27592c28f13cb0d149d0af67ec7e7c0e7fe1d744e0`)

The target is "Causes of Death on Antiretroviral Therapy: A Post-Mortem Study from South Africa" (DOI 10.1371/journal.pone.0047542), published in PLoS ONE on 2012-10-16 after receipt on 2012-06-18 and acceptance on 2012-09-12. The study enrolled 39 HIV-positive adults who died as in-patients at a Johannesburg academic hospital in 2009. Deaths were divided by time on antiretroviral therapy (ART): 14 pre-ART, 15 early-ART (7 to 90 days) and 10 late-ART (more than 90 days). Each death underwent needle autopsy and a clinico-pathologic committee adjudicated the causes.

The study has no trial registration number. Precheck found no supplement file in the JATS record. The JATS record contains four tables and one figure. The figure was not parsed, and no value was read off a figure image. Precheck reported no prior scrutiny.

## Audited Claims & Verbatim Quotes

The abstract states that "Mycobacterial infections were implicated in 69% of deaths (26 of 27 of these due to M. tuberculosis), bacterial infections in 33%, fungal infections in 21%, neoplasm in 26%, and non-infectious organ failure in 26%", and that "Post-mortem investigations revealed previously undiagnosed causes of death in 49% of cases." Table 3 prints the category counts behind these figures, and Table 1 prints the pre-mortem characteristics by ART group. The abstract also states that needle sampling yielded adequate specimens in "68% of lymph nodes", and that "62% of subjects with mycobacterial infection also having at least one other infectious or neoplastic cause of death."

## Deterministic Forensic Verification

Twenty-six checks were sealed, covering the 13 count rows in Table 1 (5 rows) and Table 3 (8 rows). For each row, two checks were run. The first is a denominator conservation check: the three ART-duration groups, which are mutually exclusive, sum to the all-deaths count. The second is a contingency check: each arm's printed percentage reproduces from its count and its arm size, at zero decimal places. All 26 checks pass and the verdict is REPRODUCED_CLEAN. The two checks in each pair use the same printed row, so for counting purposes they represent 13 row-level reconciliations rather than 26 independent tests.

Sibling-row rule: every count row of Tables 1 and 3 was run. None failed a conservation or percentage check. The IRIS row of Table 3 prints one cell, 11 (73%), with no arm label, so its arm assignment was not sealed. The median and IQR rows of Table 1 contain no counts and were not run.

Printed values are the counts, arm sizes and percentages in the tables and the abstract. Derived values are the non-count complements (arm size minus count, for example 5 pre-ART patients without steroids out of 14 in the steroid row), the arm percentages recomputed from counts, and the Fisher exact p-values below. Nothing was read off a figure image.

Discrepancies seen but not counted. Table 2 fungal culture, lung cell: the three printed categories are 1, 25 and 12, which sum to 38 against 37 attempted. The methods list fungal culture on lung, spleen and CSF, and the spleen and CSF cells reconcile, so the lung cell is the one that does not. Table 2 mycobacterial culture, bone marrow cell: the categories 6, 36 and 7 sum to 49 against 39 attempted. The methods list mycobacterial culture on six sites, and the other five cells reconcile with that order, so the bone marrow cell is the one that does not. Both are single-cell discrepancies and are reported only. In each case the printed positive count over the printed attempted n reproduces the text percentage (lung fungal 1 of 37 = 2.7%, text 3%; bone marrow mycobacterial 6 of 39 = 15.4%, text 15%), which points to the attempted n as printed; a negative count of 24 (lung) and 26 (bone marrow) would reconcile each cell (derived).

Table 2 spleen bacterial culture prints 6 positive and 7 contaminated of 39 (15.4% and 17.9%, derived). The Results text gives spleen bacterial culture as pathogenic in 18% and contaminated in 15%, which matches the two table counts with their labels exchanged. This is reported only.

The abstract gives 68% adequate lymph node specimens. Table 2 prints 14 adequate of 19 attempted, which is 73.7%. This is a single-cell conflict between text and table and is reported only. Every other abstract percentage that depends on Table 2 reproduces: kidney, skin, heart and CSF at 100%, liver and lung at 97%, bone marrow at 92%, spleen at 87%.

Printed p-values for categorical rows: the methods name Fisher's exact test. Recomputed exact p-values for the female row (0.51, printed 0.47), the steroid row (0.84, printed 0.85) and the bacterial row (0.63, printed 0.45) do not match the printed values. The chi-square p-value for the female row is 0.45. None of the rows is significant at 0.05, so no decision changes. The remaining categorical p-values match to two decimals. These mismatches are reported only and are not counted. The median rows use ANOVA, and their p-values cannot be recomputed from printed medians and IQRs.

The abstract's 62% figure does not state its denominator. A count out of 27 cannot round to 62%, while 16 of 26 gives 61.5%, which rounds to 62%. This is reported only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for this paper is whether the printed category shares would change if the arm assignment changed. The printed arm sizes (14, 15 and 10) are fixed by the design, so the only sensitivity is to rounding of the printed percentages. Each arm percentage was recomputed as count over arm size and rounded to a whole percent. The closest cases to a rounding boundary are the all-deaths fungal share, 8 of 39 (20.51%, which rounds to 21%, 0.01 above the 20.5 boundary), the pre-ART neoplasm share, 3 of 14 (21.43%, 0.07 below 21.5), and the pre-ART not-explained share, 4 of 14 (28.57%, 0.07 above 28.5). Each reproduces at the printed value, and none would reproduce if its count were one unit different.

Under a one-unit change in any single count, the printed percentage would move by more than half a percentage point in every case, so no printed share is compatible with a different count in the same cell. The abstract's 68% for lymph node adequacy would correspond to 13 of 19 rather than the printed 14 of 19, which is the one-unit alternative for that cell. That cell is discussed above and not counted.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a conservation failure would be a death counted in two ART groups. The groups are defined by time on ART at death, so each death falls in exactly one group, and the conservation checks test that partition directly. All 13 rows conserve.

A second alternative is that the percentages use a different denominator, such as subjects with a diagnosis rather than deaths. For the arm percentages, the arm sizes 14, 15 and 10 are the printed denominators, and the printed percentages reproduce from them. A different denominator would have to reproduce every arm percentage at once, which none of the alternatives tested did.

A third alternative is that the table categories are not mutually exclusive, since each subject may have more than one cause of death (as the Table 3 footnote states). The conservation check tests the ART-group split of each category, not a partition across categories, so the overlap does not affect the result. No category sum across rows was used.

The fourth alternative concerns the p-values. A different test, for example the chi-square test, would change the female row to 0.45, which is still not 0.47, so no alternative test explains that row. The mismatches are recorded above and do not change any significance decision.

## Limitations & Scope of Verdict

The verdict covers the 13 count rows of Tables 1 and 3, checked for conservation across ART groups and for percentage reproduction. It does not cover the IRIS row, the median and IQR rows, the Table 2 culture counts beyond the two discrepancies reported, or the mediating or causal reasoning of the study. The figure was not parsed. No supplement was available. The verdict describes only whether the printed numbers agree with each other under their printed rounding, and it does not assess the clinical adjudication of causes of death, which relied on committee judgment that the paper describes but that cannot be checked from the numbers.
