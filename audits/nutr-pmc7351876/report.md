# Audit Report: Plasma fatty acids and the risk of vascular disease and mortality outcomes in individuals with type 2 diabetes: results from the ADVANCE study.

- Work ID: `nutr-pmc7351876`
- Track: `nutrition-epi`
- DOI: `10.1007/s00125-020-05162-z`
- PMCID: `PMC7351876`
- Journal: Diabetologia

## Target Work & Canonical Source Anchors

- `pmc_pmc7351876` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7351876&retmode=xml` (SHA-256: `5a543765c80b233b0435ce082aedc08c84e0cb0128d56b68aa5d4638503d28c0`)
- `ctgov_nct00145925` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00145925` (SHA-256: `2d6b607ffcd4e66374dde8424915654d7a297ed7ceb72e1d7117e2ccf98d25d5`)

The target is a Diabetologia biomarker paper published on 2020-05-08. It reports a case-cohort analysis of baseline plasma fatty acids measured by proton NMR, nested in the ADVANCE trial (ClinicalTrials.gov NCT00145925). The article reports 3576 analysed participants with type 2 diabetes, 654 macrovascular events, 341 microvascular events and 631 deaths over a median of 5 years of follow-up. The Methods describe a base of 4197 individuals (a 3500-member random subcohort plus 697 additional cases). The Results state that 3576 of them had data for at least one fatty acid (3021 subcohort members and 555 additional cases). Each of these sums reproduces arithmetically: 2860 + 640 + 697 = 4197, 2507 + 514 = 3021, and 3021 + 555 = 3576. The supplementary material (ESM) is cited in the text but was not retrieved, so no ESM table or figure is audited here. The registry record was retrieved and its dates were read, but no registry comparison was run.

## Audited Claims & Verbatim Quotes

The Results state: "For the 3576 individuals there were 654 macrovascular events, 341 microvascular events and 631 deaths during a median of 5 years of follow-up". Table 1 prints, for the N (%) row, "654 (18.3) 2922 (81.7) 341 (9.5) 3235 (90.5) 631 (17.6) 2945 (82.4)". The Methods state: "Categorical data were presented as number (percentage)", which fixes how the printed percentages are read.

The audited claims are internal-consistency claims about the table. First, the Yes and No counts for each outcome column partition the 3576-person analysis set. Second, the region counts (ANZ/SEA, Canada, Continental Europe, Northern Europe) partition each outcome-Yes group, and their printed percentages reproduce. The association claims (hazard ratios, confidence intervals, C statistics and net reclassification) were not tested. Those values come from Cox and bootstrap models that cannot be recomputed from the printed table.

## Deterministic Forensic Verification

Six checks were sealed under the kernel mode `denominator_conservation` (check type `supplement_conservation`). Each claims REPRODUCED_CLEAN.

1. Macrovascular Yes/No partition: printed 654 + 2922 = 3576, equal to the Results analysis-set count. Derived shares: 654/3576 = 18.289 percent (printed 18.3) and 2922/3576 = 81.711 percent (printed 81.7).
2. Microvascular Yes/No partition: printed 341 + 3235 = 3576. Derived shares: 9.536 percent (printed 9.5) and 90.464 percent (printed 90.5).
3. Death Yes/No partition: printed 631 + 2945 = 3576. Derived shares: 17.645 percent (printed 17.6) and 82.355 percent (printed 82.4).
4. Macrovascular Yes region partition: printed 155 + 33 + 262 + 204 = 654. Derived shares 23.70, 5.05, 40.06 and 31.19 percent, against printed 24, 5, 40 and 31.
5. Microvascular Yes region partition: printed 123 + 28 + 90 + 100 = 341. Derived shares 36.07, 8.21, 26.39 and 29.33 percent, against printed 36, 8, 26 and 29.
6. Death Yes region partition: printed 120 + 34 + 264 + 213 = 631. Derived shares 19.02, 5.39, 41.84 and 33.76 percent, against printed 19, 5, 42 and 34.

The No-column region counts were also summed and reproduce their totals (713 + 185 + 1154 + 870 = 2922; 745 + 190 + 1326 + 974 = 3235; 748 + 184 + 1152 + 861 = 2945). Their printed shares reproduce to the nearest whole percent. They are recorded here but not entered as separate checks.

Rounding bounds (derived, not asserted): a printed one-decimal share p admits an exact share in [p - 0.05, p + 0.05). The largest deviation among the one-decimal shares is 0.045 points (death Yes, 17.645 against 17.6), which lies inside the bound. A printed whole-percent share p admits [p - 0.5, p + 0.5). The largest deviation among the region shares is 0.493 points (macrovascular No, 39.493 against 39), which also lies inside the bound. Printed values are the counts and percentages in Table 1. Derived values are all sums and shares computed here. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The audited arithmetic is a partition. A change of one unit in any single count breaks the sum, so the partition checks respond to single-count changes. For sensitivity, the kernel tolerance rule flags a row only when the derived and printed values differ by more than 2 half-units. Derived from that rule, a one-decimal share would flag only at a deviation above 0.10 points, and a whole-percent share only at a deviation above 1.0 point. The largest deviations observed (0.045 and 0.493 points) lie below those thresholds, so no audited row would have flagged.

Table 1 has one column that does not reconcile. In the microvascular No column of the mmol/l rows, the printed PUFA is 2.53, MUFA is 3.43 and SFA is 3.43, which sum to 9.39. The printed total is 8.59. The other five outcome columns reconcile their component sums to within 0.02 mmol/l, which is consistent with rounding. Holding PUFA, MUFA and the total fixed, the SFA cell would need to be 2.63 (derived from 8.59 - 2.53 - 3.43). Holding PUFA, SFA and the total fixed, the MUFA cell would need to be 2.63 by the same arithmetic. The printed percentage column for this group gives SFA at 40.8 percent, and 2.63 divided by 8.59 is 30.6 percent, so the percentage column does not match a value near 2.63 for SFA. The printed values do not identify which cell is affected, so this is recorded as a discrepancy and not counted.

## Falsification Checks & Alternative Explanations

The partition checks were tested against alternative denominators. Dividing the macrovascular Yes count by the 4197 Methods base gives 15.58 percent, not the printed 18.3 percent, so the table's shares use the 3576 analysis set. The region categories match the four regions named in the Methods. The region counts sum exactly to each outcome-Yes total, so no missing category explains the sums. The text's exclusion from 4197 to 3576 is explained by the stated condition of having fatty acid data, and it sits outside the partitions audited here.

Discrepancies recorded but not counted:

- Table 2 base-model C statistics have asymmetric 95 percent intervals. Macrovascular events give 0.6919 (0.6467, 0.7101), with distances of 0.0452 below and 0.0182 above. Death gives 0.7044 (0.6641, 0.7220), with distances of 0.0403 below and 0.0176 above. The Methods describe bootstrap intervals with a normal approximation, which would be symmetric about the point estimate. The bootstrap cannot be rerun from printed values, so this is not counted.
- The microvascular No column described above.
- Table 1 percentage composition for the microvascular Yes column sums to 100.2 (28.2 + 30.4 + 41.6). The exact identity is 100, so the miss is 0.05 points, below the 0.2-point threshold for a counted discrepancy.
- Table 1 labels total cholesterol and HDL-cholesterol in mmol/mol, while the printed values (5.1 and 1.17) are consistent with mmol/l. This is a unit label, not a count.
- The registry record gives a study first-submission date of 2005-09-02 for a trial whose start is recorded as 2001-06. This concerns the parent trial's registration, not the secondary biomarker analysis, so it is not counted.

No duplicated whole rows were found in Table 1, so no cloned-tuple concern arises.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the Table 1 counts and the Results analysis-set counts only. It does not cover the hazard ratios, confidence intervals, C statistics, net reclassification, subgroup interactions or the choice of models. The ESM was not retrieved. The individual-level case-cohort data were not available, so no model could be rerun. REPRODUCED_CLEAN here means that the six audited count partitions reconcile at the printed precision. It is not a judgement on the associations reported. The six checks share the same Table 1 source and are not independent of one another. The microvascular No column and the Table 2 interval asymmetry were not counted, and their status is unresolved from the printed values.
