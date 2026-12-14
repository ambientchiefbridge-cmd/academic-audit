# Audit Report: Liraglutide for weight management: a critical review of the evidence.

- Work ID: `nutr-pmc5358074`
- Track: `nutrition-epi`
- DOI: `10.1002/osp4.84`
- PMCID: `PMC5358074`
- Journal: Obesity science & practice

## Target Work & Canonical Source Anchors

- `pmc_pmc5358074` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5358074&retmode=xml` (SHA-256: `08d4dc51daa7aa807a4142815fa0144935d0c4abfe83efef19b8868b62a1e194`)

The target is a narrative review by Mehta, Marso and Neeland (2017) that summarizes five phase III randomized, placebo-controlled trials of liraglutide 3.0 mg for weight management. The review itself is not a trial. Its only table (Table 1) lists, for each trial, the number of participants per arm, the placebo-corrected weight results, the adverse-event frequencies and an attrition rate. Precheck found one table, three figure images, no trial registration numbers, no supplement files and no linked code repositories. The three figures are Khera network meta-analysis odds ratios and were not read as data. The reference-level checks (Crossref and citation lookups) returned HTTP 429 and were not used.

## Audited Claims & Verbatim Quotes

The audit tested whether the sample counts printed in the review reconcile with each other and with the percentages printed beside them. Two count reconciliations were sealed as checks. The first is the Astrup trial, where the six arm counts in Table 1 and the enrolment sentence in the text were compared:

> Table 1 arms: "Liraglutide 1.2 mg (N = 95) Liraglutide 1.8 mg (N = 90) Liraglutide 2.4 mg (N = 93) Liraglutide 3.0 mg (N = 93) Orlistat (N = 95) Placebo (N = 98)"

> Text: "Of the 564 patients enrolled in the trial, 398 (71%) entered the extension"

The second is the SCALE Maintenance trial (Wadden et al., 2013), where the two arm counts were compared with the randomized total and the run-in denominator:

> Table 1 arms: "Liraglutide 3.0 mg (N = 212) Placebo (N = 210)"

> Text: "Of the 551 participants that entered the run-in, 422 (77%) lost more than 5% of the screening body weight and were randomized to liraglutide 3.0 mg or placebo"

## Deterministic Forensic Verification

Check chk-1 (denominator conservation, Astrup 2009): the six arm counts sum to 564 (95 + 90 + 93 + 93 + 95 + 98), which equals the printed enrolment total of 564. The printed 398 of 564 entering the extension is 70.57 percent, which rounds to the printed 71 percent. The printed values are 564, 398 and 71 percent. The sums and the percentage are derived. Verdict: reproduced.

Check chk-2 (denominator conservation, SCALE Maintenance trial, Wadden et al. 2013, as tabulated): the two arm counts sum to 422 (212 + 210), which equals the printed randomized total of 422. The printed 422 of 551 run-in participants is 76.59 percent, which rounds to the printed 77 percent. The printed values are 212, 210, 422, 551 and 77 percent. Verdict: reproduced.

Derived values that were not sealed as checks. The Wadden arms have printed completion rates of 75 percent (liraglutide) and 69.5 percent (placebo), which give attrition of 25.0 and 30.5 percent. Weighting those by the arm counts gives a pooled attrition of 27.74 percent, which matches the printed 27.7 percent in the Attrition rate column. Because the 75 percent completion figure is printed to whole percent, the rounding interval of the pooled value is 27.46 to 28.01 percent, and the printed 27.7 lies inside it. This is a weighted-mean reconciliation, but it has no kernel mode that accepts percentage means, so it is reported here and not sealed.

Placebo-corrected differences were recomputed from arm values printed in the text and compared with the Table 1 corrected values. Astrup: 7.2 kg minus 2.8 kg gives 4.4 kg, matching the printed minus 4.4 kg. SCALE Diabetes: 6.0 percent minus 2.0 percent gives 4.0 percent, matching the printed minus 4.0 percent, and 6.4 kg minus 2.2 kg gives 4.2 kg, matching the printed minus 4.2 kg. SCALE Obesity: 8.0 percent minus 2.6 percent gives 5.4 percent, matching the printed minus 5.4 percent. All of these are derived differences, and their rounding intervals contain the printed values.

Randomization totals. SCALE Diabetes arms (423, 211 and 212) sum to 846, which matches the text total of 846 randomized from 1361 screened. The SCALE Obesity arms (2487 and 1244) sum to 3731 and have a ratio of 1.999, consistent with the stated 2:1 allocation. These were not sealed because no printed percentage on those denominators was available to reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two sealed checks the kernel requires an exact match between the arm sum and the printed total, and both match exactly, so no counterfactual value is needed to explain them. For the percentages, a row would be flagged only when the derived value and the printed value differ by more than two half-units of the printed precision. For the printed whole-percent values, that is more than 1.0 percentage point. The derived 70.57 against 71 differs by 0.43, and the derived 76.59 against 77 differs by 0.41, so neither would flag. For the pooled attrition at one decimal, the threshold is 0.10 point, and the derived 27.74 against 27.7 differs by 0.04, so it would not flag.

What denominator would have reproduced the printed percentages: 398 out of any denominator from 557 to 564 gives 71 percent, and 564 lies in that range. 422 out of any denominator from 545 to 551 gives 77 percent, and 551 lies in that range. The printed denominators are therefore inside the ranges that reproduce the printed percentages.

## Falsification Checks & Alternative Explanations

The first alternative is that the Astrup arm counts include participants who were not randomized, such as the open-label orlistat comparator. The review's own text states that 564 patients were enrolled and lists orlistat among the arms, so the six arms are treated as one exhaustive partition, and the check ties the arms to the enrolment total as printed.

The second alternative is that the 77 percent in the SCALE Maintenance sentence uses a different denominator than the randomized count. It does: the 551 is the run-in population and the 422 is the randomized subset. The check uses the randomized arm counts for the partition and the run-in count only for the percentage, which is how the sentence is written.

Table 1 rows were inspected for whole-row duplication. No trial row repeats another row's arm counts or result tuple, so no cloned-row finding is raised.

Discrepancies seen but not counted. Each item is reported without a finding:

1. Astrup text lists the arms as "1.2 mg, 1.8 mg, 2.8 mg, and 3.0 mg", while Table 1 gives 2.4 mg for that arm. The table lists 2.4 mg in that position and the text does not describe a second 2.8 mg arm, so this is treated as a label mismatch and not counted.
2. SCALE Maintenance, 10 percent weight loss: the text gives 26.1 percent versus 6.3 percent placebo (p below 0.0001), while Table 1 prints 6.1 percent versus 6.3 percent with the same p. The text value is consistent with the p-value and the table value is not. A single-cell mismatch contradicted by the text, so not counted.
3. SCALE Maintenance placebo-corrected weight: the text gives 6.2 versus 0.2 percent (a difference of 6.0), while Table 1 prints minus 6.1 percent. The printed value sits at the edge of the rounding interval (5.9 to 6.1), so it is not counted.
4. Blackman sleep apnea trial: the text gives 46.3 versus 18.5 percent for the 5 percent threshold and 5.7 versus 1.6 percent for weight, while Table 1 gives 46.4 versus 18.1 percent and minus 4.2 percent. Neither set of percentages is reproducible from the printed arm sizes of 180 and 179 at one decimal (the nearest achievable values with 179 are 17.9 and 18.4 percent). The trial's analysis denominator is not printed, and GRIM-type checks at one decimal with n of at least 10 are not substantive, so this is reported only.
5. SCALE Obesity: the text states a 79 percent reduction in diabetes risk, while 1.8 percent versus 6.2 percent cumulative incidence gives a reduction of 71.0 percent. The 79 percent figure is consistent with the stated hazard ratio of 0.21, which is a different measure, so it is not counted.
6. Astrup Table 1 gives an attrition of 23.8 percent for the extension, while 166 of 564 (29.4 percent) did not enter the extension. The measure behind the table column is not defined, so it is not counted.

## Limitations & Scope of Verdict

The verdict covers only the two sealed denominator checks. The review's trial-level efficacy and safety figures were not checked against the primary trial publications, and no external source was consulted for them. Confidence intervals were used only for midpoint and containment comparisons. P-values were not recomputed because no test statistics or counts for those tests are printed. Figure images, including the network meta-analysis odds ratios, were not read as data. The reference-level and registry checks were unavailable during this run because of rate limits. Nothing in this report asserts an intent, and the discrepancies listed above are arithmetic observations only. The verdict is limited to the scope above and should be read with that limit in mind.
