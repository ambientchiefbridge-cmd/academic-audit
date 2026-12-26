# Audit Report: A phase 2a clinical trial of molnupiravir in patients with COVID-19 shows accelerated SARS-CoV-2 RNA clearance and elimination of infectious virus

- Work ID: `clin-pmc10763622`
- Track: `clinical-trials`
- DOI: `10.1126/scitranslmed.abl7430`
- PMCID: `PMC10763622`
- Journal: Science Translational Medicine (2022)

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, placebo-controlled phase 2a trial of molnupiravir given twice daily for five days to nonhospitalized adults with mild-to-moderate COVID-19. The canonical source is the PMC JATS XML record for PMC10763622. The paper prints three tables and two figures. Table 1 gives baseline characteristics, Table 2 gives infectious-virus isolation, viral RNA negativity and viral load, and Table 3 gives adverse events. The arms are 200 mg (N = 23), 400 mg (N = 62), 800 mg (N = 55) and placebo (N = 62), 202 participants in total. The Figure 1 caption gives the same total of 202 ("202 nonhospitalized adults").

Figure images were not read, and no value in this report comes from a figure. Supplementary tables, including Table S5 cited in the text, were not retrieved. The registry record NCT04405570 was read; its primary outcome wording (time to first non-detectable SARS-CoV-2 in nasopharyngeal swabs) differs from the paper's stated primary endpoint (median time to viral clearance). That difference is an observation, not a kernel failure, and it is not sealed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, denominators and percentages in Tables 1, 2 and 3, the Fisher exact P values in the Table 2 footnote rows, and the responder counts used in the primary and abstract statements. Each count-and-percentage table was entered as a contingency check whose source locator is the verified table text. The Fisher checks use the Table 2 row labelled "Fisher’s exact P value" with the two-sided statement from the Methods: "two-sided tests were performed using an α of 0.05 for treatment comparisons."

The abstract and Results state that infectious virus on day 3 was detected in 1.9% of the 800 mg group and 16.7% of placebo recipients (P = 0.016). The Table 2 cells "1/53 (1.9)" and "9/54 (16.7)" give those values. The statement that 92.5% of the 800 mg group and 80.3% of placebo cleared viral RNA matches the cells "49/53 (92.5)" and "49/61 (80.3)". Both are covered by checks.

## Deterministic Forensic Verification

Eleven contingency checks were run and all eleven were sealed as REPRODUCED_CLEAN. Five checks recompute printed percentages from printed counts and denominators: the Table 1 race partition, the Table 1 binary baseline rows, the Table 2 infectious-virus rows, the Table 2 responder row, and the Table 3 adverse-event rows. Six Fisher checks recompute the two-sided exact P value for each molnupiravir arm against placebo at days 3 and 5. Some of these checks cover the same cells, and that overlap is intentional; they test a percentage and a P value from the same counts.

Printed values, derived values and recomputed values are kept apart. The printed values are the counts, the denominators and the P values. The derived values are the 2 by 2 non-event counts (N minus events), which were built from printed numbers with a difference operation. The recomputed values are the percentages, rounded half-up to one decimal, and the two-sided Fisher exact P values from scipy.

All 82 printed percentages in the five table checks reproduced exactly at one decimal. The six Fisher P values were recomputed as follows: day 3 200 mg versus placebo 1.00000 (printed greater than 0.99), day 3 400 mg 0.56912 (printed 0.57), day 3 800 mg 0.01607 (printed 0.016), day 5 200 mg 0.66584 (printed 0.67), day 5 400 mg 0.03352 (printed 0.034), and day 5 800 mg 0.02699 (printed 0.027). Each printed P value rounds to its recomputed value at the printed precision; the printed greater-than-0.99 is consistent with 1.00.

Precheck found three tables, and the leads script returned no count or percentage leads. Precheck also raised one GRIM lead on the baseline viral load mean and SD. That lead is not a finding: viral load is reported in log10 units with decimals, so the integer-data assumption of GRIM does not apply, and the lead also used an n of 62 where the 800 mg column header prints 55. Precheck recorded three NCT identifiers; only NCT04405570 was read. Its cached record lists as primary outcomes the time to first non-detectable SARS-CoV-2 in nasopharyngeal swabs (Kaplan-Meier with log-rank test) and the number of participants with grade 3 or higher or discontinuing adverse events. Its enrollment count is 204 (actual), against 202 analyzed in the paper, a ratio of 0.99 that lies inside the 25% tolerance of the registry check, so no registry check was sealed. The other two NCT records were not read.

The Table 2 least squares mean differences were recomputed by hand from the printed least squares means. For all twelve day-by-arm differences, the printed difference equals the difference of printed means within the rounding of three decimals. The CI midpoints equal the printed differences within rounding. The printed rows give least squares means with standard errors but not the standard error of each difference or the model degrees of freedom, so the printed P values were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the chain from printed counts to kernel recomputation to verdict. Three Fisher checks sit close to a rounding boundary. The day 5 400 mg P value of 0.03352 is 0.00002 above 0.0335, the lower edge of the interval that prints as 0.034, so that P value reproduces only because the exact value lies inside the interval. The day 5 200 mg value of 0.66584 is 0.00084 above the lower edge of the interval that prints as 0.67. The day 3 800 mg value of 0.01607 is well inside its interval.

The Fisher checks use the day-specific denominators printed in Table 2, not the Table 1 arm sizes. For example, the day 5 placebo comparison uses 54 placebo participants, which is the printed Table 2 denominator.

## Falsification Checks & Alternative Explanations

The Fisher P values were tested two-sided, as the Methods state. The Table 2 footnote names "Fisher’s exact" and the kernel was restricted to that test with `test_method` set to the two-sided exact variant, so no Pearson or Yates value was substituted. Pearson and Yates p values were not used to rescue any row.

The dose-response P values of 0.010 (day 3) and 0.003 (day 5) are printed in Table 2 and in the Results text, and the text attributes them to an exact Cochran-Armitage trend test. No kernel check implements that test, so these values are unsealed. The Table 2 log-rank P value (0.013) requires individual time-to-event data, which are not printed, so it is unsealed. The median clearance times (14 days versus 15 days) cannot be recomputed from the printed summaries and are recorded as untested.

The sentence "99.2% (131 of 132)" in the main text uses a denominator of 132 that does not appear in any table; the three molnupiravir arms total 140 in Table 1. This is recorded as untested.

The text gives 240 participants who gave consent and 202 who were in the study. The Figure 1 flow diagram would reconcile the two, but it is a figure that was not read, so the difference is recorded as inconclusive. The Figure 1 caption itself gives 202 participants.

The safety sentence "no increase in treatment-related ... adverse events" matches the combined molnupiravir arms (18 of 140, 12.9%) against placebo (8 of 62, 12.9%). The 400 mg arm alone has 13 of 62 (21.0%). Both statements are correct as scoped, and the inventory records the scope.

## Limitations & Scope of Verdict

The verdict covers the printed counts, denominators and percentages in Tables 1 to 3 and the six Fisher exact P values in Table 2. It does not cover the log-rank statistics, the dose-response trend tests, the least squares model, the supplementary tables or the Figure 1 flow. It also does not evaluate the randomization, blinding, endpoint definitions or the sample size, all of which are described in the Methods but cannot be recomputed from the printed values.

The verdict REPRODUCED_CLEAN means that each substantive check that could be run from printed values reproduced at the printed precision. It does not state that the trial's conclusions are correct.
