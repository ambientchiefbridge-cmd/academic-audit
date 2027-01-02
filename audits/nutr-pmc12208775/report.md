# Audit Report: Near-universal prevalence of central adiposity in heart failure with preserved ejection fraction: the PARAGON-HF trial.

- Work ID: `nutr-pmc12208775`
- Track: `nutrition-epi`
- DOI: `10.1093/eurheartj/ehaf057`
- PMCID: `PMC12208775`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc12208775` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12208775&retmode=xml` (SHA-256: `91e13783ab0a57a118514c4da87bd97af943c0c3819b6789aad1e5443e802c1d`)
- `ctgov_nct01920711` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01920711` (SHA-256: `fefa81f515f330558f339c60ba82e1c90eeeaac2ee8cf04f30c57adeaffa0c09`)

The target is a secondary analysis of the PARAGON-HF trial in heart failure with preserved ejection fraction (4796 randomized patients). It reports body mass index (BMI) and waist-to-height ratio (WHtR) at baseline and their relation to heart failure outcomes. The audit used the JATS full text and the five printed tables. The supplementary tables and figures were not retrieved. The JATS XML links a related published correction (PMC12614960, 24 July 2025). That notice was read: it corrects only the x-axis labels of the waist-to-height plots in the graphical abstract.

## Audited Claims & Verbatim Quotes

The central claims are that 96% of patients had central adiposity (WHtR of 0.5 or more), that 49% were obese by BMI, and that 860 (37%) of the patients with BMI below 30 had WHtR of 0.6 or more. Each of these was compared with Table 1 and the Table 4 and Table 5 group sizes. All reproduce at the stated rounding. The BMI count was compared with the Table 2 group sizes, and the sum of the four groups plus the 14 excluded patients is 4795, one fewer than the 4796 the text gives. That discrepancy is sealed as the supplement_conservation check. The quote used for the check is "BMI and WHtR were measured in 4796 and 4534 patients".

The sealed percentages are printed in Table 2 (stroke, AF or flutter, ischaemic aetiology) and Table 3 (stroke, AF or flutter, ischaemic aetiology). Each sealed check quotes the printed cell, for example "79 (10.7%)" in Table 2, normal-weight column.

## Deterministic Forensic Verification

Tables 2 and 3 contain 175 count and percentage cells. Each was recomputed as count divided by the printed column n, rounded half-up to the printed decimal. 161 cells reproduce. Three NYHA-class cells reproduce only on the NYHA block sum, which is smaller than the column n: Class II in Table 2 column 2 (1331 of 1681, 79.2%), Class III in Table 2 column 3 (282 of 1406, 20.1%), and Class II in Table 3 column 2 (1132 of 1441, 78.6%). These three are not findings. Eleven cells do not reproduce at the printed n, and each is sealed as a separate contingency check: Table 2 stroke (normal weight, obesity class II), ischaemic aetiology (overweight), AF or flutter (overweight, obesity class I, obesity class II); Table 3 stroke (WHtR below 0.5, WHtR 0.6 or more), ischaemic aetiology (WHtR 0.5 to 0.6), AF or flutter (WHtR 0.5 to 0.6, WHtR 0.6 or more).

The 84 events-over-patients cells in Tables 4 and 5 all reproduce at the printed n, with female and male splits summing to the overall counts. The 120 ratio and CI entries in Tables 4 and 5 were tested with a rounding-aware log-midpoint test, in which the ratio and both CI limits may each move by half a unit of their printed precision. All 120 are consistent, and none is sealed. Table 1 column totals and all sex splits were added by hand and reconcile. Table 2 and Table 3 race, region and NYHA blocks sum to the printed column n, except the NYHA blocks noted above. Table 4 and Table 5 incidence rates cannot be recomputed because person-years are not printed.

Summary of rows run, counted by script from the final analysis: 379 rows were run (175 count and percentage cells, 84 events cells, 120 ratio rows). Of these, 365 reproduce at the printed n, 3 reproduce on a block sum, and 11 fail. The sealed list has 12 checks, all failing: 11 percentage checks and 1 count-sum check. No passing check is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed percentage differs from its recomputed value by 0.05 to 0.17 percentage points, larger than the half-unit rounding allowance at one decimal. Each was checked for the whole-number counts that would reproduce it. Two sealed cells have no whole-number count at their printed n that gives the printed percentage: Table 2 stroke in the normal-weight column (79 of 742) and Table 3 stroke in the WHtR-below-0.5 column (25 of 197). For these two, the printed percentage cannot be reached from the printed denominator under any count. The other nine sealed cells each have whole-number counts that would give the printed value: Table 2 ischaemic aetiology 644 or 645 (printed 643), Table 2 AF or flutter 558 or 559 (556), 447 or 448 (445) and 301 (300), Table 2 stroke in the obesity class II column 103 (102), Table 3 ischaemic aetiology 564 (563), Table 3 AF or flutter 500 or 501 (499) and 888 to 890 (885), and Table 3 stroke in the WHtR-0.6-or-more column 315 to 317 (314). The gaps are one to five patients.

For the count-sum, the four BMI groups and the 14 excluded patients total 4795. A single extra patient in any group would close the gap, but the paper does not say which group. The sealed check reports the gap as printed.

None of the sealed cells is used in the headline claim. The headline concerns the share of patients with WHtR of 0.5 or more, and that share reproduces from the Table 1 column totals (197, 1442 and 2895, summing to 4534).

## Falsification Checks & Alternative Explanations

Each sealed percentage was tested against smaller denominators. Every sealed cell would reproduce at a denominator slightly below the printed n: for example 735 to 741 for the Table 2 normal-weight stroke cell, 1673 to 1677 for the overweight AF or flutter cell, and 2879 to 2887 for the AF or flutter cell in the WHtR-0.6-or-more column. No single smaller denominator fits a whole column, because other rows, such as Female and Hypertension, reproduce only at or very near the printed n. Rounding ties do not explain any sealed cell, since none of the exact values lies at a half-unit boundary.

The most likely benign explanation is missing history or aetiology values for a few patients, with the percentage taken over patients with data. All 11 cells fall in three variables (stroke, AF or flutter, ischaemic aetiology), which fits that reading. The paper does not state any missing data for these variables, and the column headers and footnotes give no other denominator, so the printed percentages do not follow from the printed counts and column n. The findings are sealed on that basis at the lowest severity. The NYHA cells differ because the four printed class counts add up to the smaller denominator.

For the count-sum, the footnote's count of 14 excluded patients is already included in the gap calculation, so the footnote does not account for the missing patient. The Table 2 header writes the normal-weight group as above 18.5 and Table 4 writes it as 18.5 or more; both print 742 patients, so a patient at exactly 18.5 does not explain the gap. No sentence in the text or footnotes describes one additional patient with missing or excluded BMI.

The text claim that about 63% of the population had WHtR of 0.6 or more is not sealed. The printed counts give 2895 of 4534, or 63.9%, and the word about makes the claim approximate. The text also gives 37% in one place and nearly 40% in another for patients with BMI below 30 and marked central adiposity; the printed value is 37.3%. The Discussion gives nearly 50% for marked central adiposity in Asia-Pacific; the Results give 47%, which reproduces as 46.9% from Table 3. These approximate phrases are not sealed.

The 13% primary-outcome reduction, the interaction P values and the treatment-effect estimates depend on figures and supplementary tables that were not retrieved, so they were not checked.

## Limitations & Scope of Verdict

The verdict covers only the five printed tables and the text of the cached JATS XML. The supplementary tables S1 to S7 and Figures S1 to S13 were not retrieved, so statements that rely on them were not tested. Incidence rates in Tables 4 and 5 cannot be recomputed because person-years are not printed. Whether missing values explain the 11 percentages cannot be settled from the printed tables. The sealed findings are percentage discrepancies of 0.05 to 0.17 points and a one-patient gap in a count. They do not change the paper's headline estimates, which reproduce from the printed counts.
