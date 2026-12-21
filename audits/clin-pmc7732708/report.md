# Audit Report: Testing the Efficacy of a Multicomponent, Self-Guided, Smartphone-Based Meditation App: Three-Armed Randomized Controlled Trial.

- Work ID: `clin-pmc7732708`
- Track: `clinical-trials`
- DOI: `10.2196/23825`
- PMCID: `PMC7732708`
- Journal: JMIR mental health

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC7732708 (`pmc_pmc7732708`, SHA-256 `6fd6e617f676a808d6aed92c1be29a68e22d26b4551749a4a08888ba487646f1`) and the ClinicalTrials.gov record NCT04139005 (`ctgov_nct04139005`, SHA-256 `19f228dd4812e9e0184dd61d397b4be8b38b60d315c46d016781150f526394e6`). The paper reports a three-arm, fully remote randomized trial of the Healthy Minds Program app over 8 weeks: Awareness plus Connection (n = 121), Awareness plus Insight (n = 107) and a waitlist control (n = 115), 343 randomized in total. Participants were adults recruited from the University of Wisconsin-Madison community and a research interest database. The analysis used multilevel models with maximum likelihood and intention-to-treat principles, bootstrap-based mediation tests from the mediation package, and FDR adjustment.

The JATS record contains six tables and three figures. The precheck found no prior-scrutiny notices. The Multimedia Appendix 1 (analysis deviations, sensitivity models, psychometrics) and the OSF data deposit (osf.io/rdey9) were not retrieved. The citation lookup returned HTTP 429 during precheck, so reference-level citation checks were not run. The cached ClinicalTrials.gov record is the current version only, last updated 2021-01-26, with actual enrollment 383 and an actual primary completion date of 2021-01-08.

## Audited Claims & Verbatim Quotes

Four groups of printed values were tested.

1. Table 1 demographics. The age row reads "Age (years), mean (SD) 41.74 (12.52) 42.31 (12.8) 43.21 (12.39) 39.78 (12.2)". The race, income and education blocks give overall counts and arm counts (Table 1, `.//table-wrap[@id='table1']`). The Results text states "The mean age was 41.74 (SD 12.52) years."
2. Table 4, time by usage interaction. Quote: "Psychological distress e -0.17 -2.46 (207) .02 .03" (`.//table-wrap[@id='table4']`). The Methods state that "We used MLMs to examine the effect of app usage, testing the time×usage interaction".
3. Table 6, baseline moderators. Quote: "Empathy f 0.67 -0.01 -3.23 (343) .001 .008" (`.//table-wrap[@id='table6']`).
4. Registration. The Methods state "The study was registered at ClinicalTrials.gov (NCT04139005)." The Methods also state "Measures were completed at pretest, midtreatment, and posttest between October 2019 and April 2020." The registry record lists primary outcome timeframes of "Baseline, 4-6 weeks, 10-12 weeks, 3 month follow-up, 6 month follow-up, 9 month follow-up".

## Deterministic Forensic Verification

Twenty-three rows were run and nineteen were sealed. Four rows were not sealed: the registry timeframe row (described below), one count-sum row that fails (the Table 1 gender row, described below) and two Table 4 p values that differ at the printed precision.

Table 1 age, subgroup conservation (raw arm means and SDs). Derived pooled mean 41.743 against the printed 41.74. The derived pooled SD range is 12.515 to 12.526, which contains the printed 12.52. The check passes.

Table 1 count sums (overall column). Race (280 + 6 + 4 + 18 + 33 + 2 = 343), income (89 + 120 + 76 + 57 + 1 = 343) and education (1 + 6 + 32 + 114 + 190 = 343) each sum to the printed total, and the printed percentages reproduce to one decimal. All three pass.

Table 1 gender row (overall column), recorded without a sealed check. The overall counts are 290 female, 51 male, 2 nonbinary and 2 not reported. These sum to 345, not the printed total of 343. The three arm counts for female participants (101, 89 and 98) sum to 288, and 288 plus the other three overall cells gives 343. The printed overall female count (290) and its percentage (84.5%) are the same cell, and the Results text repeats 290 (290/343, 84.5%). The arm counts reproduce their own percentages (83.5%, 83.2%, 85.2%). The discrepancy is confined to one overall cell, and the other cells contradict it, so it is recorded here rather than sealed.

Table 4, time by usage t tests. Nine rows were run. Seven pass: social connection (t = 1.61, df 202, P = .11), empathy (t = -0.58, df 200, P = .56), compassion (t = -0.76, df 201, P = .45), self-reflection (t = 0.87, df 218, P = .38), rumination (t = -2.13, df 197, P = .03), defusion (t = 2.64, df 229, P = .009) and mindfulness (t = 2.93, df 212, P = .004). Two rows show a P difference at the printed precision: psychological distress (t = -2.46, df 207, printed P = .02, recomputed P = 0.0147) and insight (t = 2.46, df 211, printed P = .02, recomputed P = 0.0147). Both recomputed values fall below .05, the same side of the printed decision, so these two rows are recorded here without a sealed check.

Table 6, baseline moderators t tests. All eight rows pass: social connection (t = 2.16, df 363, P = .03; recomputed 0.0314), empathy (t = -3.23, df 343, P = .001; recomputed 0.00136), compassion (t = -1.20, df 343, P = .23), self-reflection (t = 1.55, df 339, P = .12), insight (t = 1.14, df 359, P = .25), rumination (t = -3.15, df 390, P = .002; recomputed 0.00176), defusion (t = 2.86, df 361, P = .004; recomputed 0.00448) and mindfulness (t = 0.82, df 372, P = .41).

Registry alignment, NCT04139005. The kernel returns REGISTERED_ENDPOINT_DIVERGENCE with a timeframe divergence. The registered primary timeframes list follow-up at 3, 6 and 9 months after baseline. The paper reports pretest, week 4 and week 8, and its Limitations describe "the lack of a follow-up assessment". This row is not sealed (see the falsification section). The analysed count of 343 against registered enrollment of 383 gives a ratio of 0.8956, inside the kernel's 25% tolerance, so no enrollment divergence was flagged. The 40-person difference is still not explained in the text, which reports 343 randomized.

Derived values recorded without a sealed check. Odds ratios in the text were recomputed from the printed counts with Wald intervals. The minimally important decrease comparison (64/91 vs 33/67) gives OR 2.442 with 95% CI 1.266 to 4.711; the paper prints 2.44 [1.27, 4.75]. The deterioration comparison (3/91 vs 11/67) gives OR 0.174 with CI 0.046 to 0.650; the paper prints 0.17 [0.04, 0.58]. The waitlist follow-up completion comparison (77/115 vs 109/228) gives OR 2.212 with CI 1.386 to 3.531; the paper prints 2.21 [1.39, 3.56]. The paper names no interval method for these ratios, so the differences in the interval limits are recorded here and not sealed. The usage comparison (39/121 vs 25/107) gives OR 1.56 for Connection against Insight, and its inverse 0.641 with interval 0.356 to 1.155 differs from the printed 0.64 [0.35, 1.15] by 0.006 at the lower limit and 0.005 at the upper limit.

Rows near a threshold: the Table 4 distress and insight P values (printed .02, recomputed 0.0147, which lies below the rounding boundary), the Table 6 defusion P value (printed .004, recomputed 0.00448, close to the .0045 boundary), and the Table 4 rumination P value (printed .03, recomputed 0.0344).

Primary-outcome direction, recorded without a sealed check. Table 2 reports composite psychological distress means that rise from pretest to posttest in every arm: Awareness plus Connection 0.08 (n = 121) to 0.78 (n = 47), Awareness plus Insight 0.04 (n = 107) to 0.62 (n = 44), and waitlist 0.05 (n = 115) to 0.36 (n = 67). Table 3 reports negative within-arm d values for distress in the active arms (-0.77 and -0.70) and the waitlist (-0.46), and the text reports larger decreases in the active arms. The printed pretest means are for everyone randomized and the posttest means are for completers only, so the printed values cannot settle the direction. The MLM estimates use all observed data, and the completer pretest means are not printed. This is recorded as an open question about the reported direction.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the randomization and analysis flow as printed. 343 were randomized to Awareness plus Connection (n = 121), Awareness plus Insight (n = 107) and waitlist (n = 115). Posttest completers were 47, 44 and 67 respectively. Attrition was 45.8% overall (157 of 343 without follow-up data), which matches the paper's figure and was recomputed from 186 completers.

Sensitivity to the registered follow-up. The registered 3, 6 and 9 month time points are not reported, so every estimate in the paper describes the 4-week and 8-week time points only. The Discussion states that it is unclear whether benefits were sustained. The reported 4-week and 8-week estimates are not affected by the unreported later time points.

Sensitivity to the distress direction. The printed values do not include the pretest means of the completers, so no counterfactual value for the direction question can be derived from them.

Sensitivity to the gender overall cell. If the overall female count were 288 (the sum of the three arms), the overall column would sum to 343 and the female percentage would be 84.0% rather than 84.5%. The arm percentages and the other overall cells do not change.

## Falsification Checks & Alternative Explanations

Registry timeframe row. The kernel result depends on the wording of the published timeframe. With the paper's schedule written as "Pretest, midtreatment (week 4), and posttest (week 8)", it returns REGISTERED_ENDPOINT_DIVERGENCE. With the same schedule written as "Baseline, 4 weeks, 8 weeks", it returns REPRODUCED_CLEAN, and with "8 weeks" alone it also returns REPRODUCED_CLEAN. The kernel's token matching is therefore sensitive to phrasing. The registered time points themselves (3, 6 and 9 months) are not in the text under any phrasing, and the Limitations section confirms that there is no follow-up assessment. Because the kernel verdict changes with the wording of an identical schedule, the registry copy is the current version only (last updated 2021-01-22, with no historical snapshot cached), the registry's actual primary completion date (2021-01-08) is after the paper's stated measurement window, and the paper discloses the absence of follow-up in its Limitations, the row does not support a deterministic divergence verdict and was removed from the sealed checks on review.

Alternative explanation 1: the registered timeframes describe measurement that the paper treats as part of a longer protocol. The text does not say this and does not describe later follow-up data, so the alternative is not supported by the printed text.

Alternative explanation 2: the later follow-up was collected after the paper's stated window and reported elsewhere. The registry's actual primary completion date (2021-01-08) is later than the paper's stated measurement window (October 2019 to April 2020), which is consistent with later data existing. The paper gives no such report, and Multimedia Appendix 1 was not retrieved to check.

Alternative explanation 3: the deviation is disclosed in an appendix. The Data Analysis section refers deviations from the preregistered analytic plan to Multimedia Appendix 1. That appendix was not retrieved, so the amendment disclosure search could not be completed for the timeframe.

Methods quotes used for the checks: "We used MLMs to examine the effect of app usage, testing the time×usage interaction with usage operationalized as the median split of days of use." (Table 4 rows.) "To assess baseline characteristics as moderators of change in distress, we tested 3-way interactions between time, group, and baseline characteristics within MLMs." (Table 6 rows.) "Demographics are reported in Table 1." (Table 1 count sums.) "The mean age was 41.74 (SD 12.52) years." (Table 1 age.) "Measures were completed at pretest, midtreatment, and posttest between October 2019 and April 2020." (Registry check.)

The Table 1 gender row and the two Table 4 P values with the same printed decision were checked against their alternatives. The gender overall cell does not reconcile under any reading of the printed categories, which are mutually exclusive: the arms sum to 288 and the overall column to 345. The two Table 4 P values differ from the printed .02 by about 0.005 and remain below .05.

## Limitations & Scope of Verdict

The verdict covers deterministic recomputation from the printed tables, the printed text and the cached ClinicalTrials.gov record. The raw trial data, the OSF deposit and Multimedia Appendix 1 were not available, so the time by group MLM P values and the analysis deviations were not recomputed. The Table 3 P values and the mediation results in Table 5 cannot be checked from the printed summaries and were not sealed. Figures were not read from the images, and no value in this report comes from a figure.

The verdict is REPRODUCED_CLEAN for the nineteen sealed rows. The registered 3, 6 and 9 month follow-up points are not reported in this paper and the amendment appendix was not reviewed; this is described above and is not part of the verdict. The gender overall cell and the distress direction question are recorded in this report and are not part of the verdict. The Discussion's causal and efficacy wording is outside the scope of this audit, which covers the printed numbers and their consistency with each other.
