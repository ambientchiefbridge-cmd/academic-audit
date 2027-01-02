# Audit Report: Evinacumab in severe hypertriglyceridemia with or without lipoprotein lipase pathway mutations: a phase 2 randomized trial.

- Work ID: `clin-pmc10033404`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02222-w`
- PMCID: `PMC10033404`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a 2023 phase 2 randomized, placebo-controlled trial of the anti-ANGPTL3 antibody evinacumab in people with severe hypertriglyceridemia and a history of hospitalization for acute pancreatitis. The canonical source is the JATS XML record `pmc_pmc10033404`. The trial is registered as NCT03452228, whose cached record (`ctgov_nct03452228`) shows an enrollment of 52 actual participants and a first posting date of 2018-03-02. The paper reports 74 screened, 51 treated in the double-blind period and 47 entering the single-blind period.

The paper's prespecified primary endpoint is the least squares mean percent reduction in triglycerides after 12 weeks of evinacumab in cohort 3. The paper states that this endpoint was not met and reports post hoc median results as exploratory.

## Audited Claims & Verbatim Quotes

The audit covers the printed tables and the sentences that state numbers. The main-text tables are Table 1 (demographics, by cohort and arm), Table 2 (changes in lipid parameters at week 12), and Table 3 (treatment-emergent adverse events). Extended Data Tables 1 to 6 are referenced in the text but their bodies are not in the cached full text.

The disposition claim is printed as "A total of 74 patients were screened, of whom 21 were screen failures." The safety claims are printed as "Serious TEAEs were reported in four (11.4%) patients in the evinacumab group" and "three (18.8%) patients in the placebo group". The registry primary outcome is "Percent Change From Baseline in Fasting Triglycerides (TG) Level Following 12 Weeks of Repeated IV Doses of Evinacumab in Actual Cohort 3 Participants", which matches the paper's prespecified endpoint.

The Table 1 cells audited are "2 (33.1)" in the cohort 2 placebo column, whose header reads "Placebo i.v. Q4W (n = 6)", and "3 (33.3)" in the biguanides row of the same column. The Table 2 cell audited is "25.0 (40.0:63.2)", the median and quartiles of the LDL-C change in cohort 1 with evinacumab.

## Deterministic Forensic Verification

Four checks were sealed: three findings and one that reproduced cleanly. Two findings are count and percentage mismatches in the cohort 2 placebo column of Table 1, and one is a median outside its quartiles in Table 2. The clean check is the registry comparison of the primary endpoint.

The coronary heart disease cell reads 2 (33.1). Computed: 2 / 6 = 33.333%, which rounds to 33.3% at one decimal. The printed 33.1% is not the rounding of any whole count over six participants. The biguanides cell reads 3 (33.3). Computed: 3 / 6 = 50.0%, so the printed percentage fits a count of 2, not 3. Both cells sit in the same column, and the same column prints 2 (33.3) for insulin (fast acting).

The registry comparison reproduced cleanly. The primary endpoint in the paper and in the registry is the percent change in triglycerides in cohort 3 at 12 weeks. The paper's 51 treated participants are compared with the registry's 52 actual enrolled, a difference of 1.9%, well inside the kernel's 25% tolerance.

A script was run over every count-percentage cell in Table 1 (133 cells) and Table 3 (24 cells) against the printed column denominators. Table 1 gave 131 cells within the kernel's 0.05-point rounding bound and 2 failures, which are the two sealed checks. Table 3 gave 24 of 24 within bound. Passing cells were not sealed as separate checks.
In Table 2, the LDL-C change for cohort 1 with evinacumab is printed as a median of 25.0 with quartiles of 40.0 and 63.2. A median cannot be below the first quartile. The kernel tested whether the value lies inside its printed range, and it does not. Every other median in Table 2 lies inside its quartiles.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the coronary heart disease cell, changing the single digit 1 to 3 gives 33.3%, which matches 2 of 6. For the biguanides cell, changing the single digit 3 to 2 gives 33.3%, which matches 2 of 6. Either change closes its row, and no other whole-number denominator up to six gives the printed value. Neither change alters a test statistic, since no test is computed on these cells.

The primary endpoint is reported as a least squares mean percent change of -27.1% with a 95% CI of -71.2 to 84.6. The Methods state that the analysis used log-transformed triglycerides. On that scale the CI midpoint should be the geometric mean of the bounds. Computed: ratio bounds are 1 - 0.712 = 0.288 and 1 + 0.846 = 1.846, whose geometric mean is 0.7291, which gives -27.1% after conversion. The estimate is therefore consistent with a log-scale interval. This recomputation was performed by hand and was not sealed.

For the LDL-C cell, a first quartile of -40.0 in place of 40.0 would contain the median. The text repeats the median as +25.0%, so the quartile is the more likely slip.

Table 2 shows a mean percent difference for apolipoprotein C3 in cohort 3 of -83.9 with a 95% CI of -137.0 to 30.7 and a P value of 0.0046. The interval includes zero, which does not fit a P value of 0.0046, and its midpoint is -53.2. With an upper limit of -30.7 the midpoint is -83.9 and a t test with 12 to 14 degrees of freedom gives P of 0.0044 to 0.0049. A lost minus sign would therefore explain both. It is not sealed because no standard error or degrees of freedom are printed and no kernel check tests a difference against the midpoint of its interval.

## Falsification Checks & Alternative Explanations

For each sealed finding, the column denominator was checked against the other cells of the same column. Sex (male) in cohort 2 placebo reads 2 (33.3), consistent with n = 6. The same column reads 2 (33.3) for insulin (fast acting) and for at least three lipid-lowering therapies. The benign explanation of a differing denominator is therefore ruled out for both cells. No missing-data footnote is printed with Table 1, so the column header is the only denominator statement available.

The Table 2 exploratory P values were tested against the 95% intervals printed beside them, for all 12 comparisons that print an interval. Each interval was converted to a t statistic for a range of degrees of freedom. With 10 to 16 degrees of freedom the P values come close to the printed ones in 11 of the 12. The cohort 3 apolipoprotein C3 row is the only one that does not fit. The Methods do not name the test behind these nominal P values, so no row is sealed.

For the LDL-C cell, the table note was read. It says how LDL-C was measured and defines Q1 and Q3 as the first and third quartiles, so no other reading of the two figures is given. The defect is in the printed cell whichever of the three values is wrong.

The text's post hoc median for cohort 3 (-68.8%, absolute change -905 mg/dl) differs from the Table 2 week 12 median (-81.7%, absolute change -1,141 mg/dl). The text describes the post hoc value as combining the double-blind and single-blind periods, so the two values describe different data.

Adverse event percentages were recomputed from the printed group sizes (16 placebo, 35 evinacumab). Serious TEAEs are 11.4% (4/35) and 18.8% (3/16). TEAEs are 71.4% (25/35) and 68.8% (11/16). Discontinuations are 5.7% (2/35). All agree with the text and Table 3.

## Limitations & Scope of Verdict

This audit used the JATS full text of the paper and the cached ClinicalTrials.gov record for NCT03452228. The supplementary tables, Extended Data table bodies and figure images were not available in the cached text. Figures were not read numerically. Archived registry snapshots were not retrieved, so the registry comparison covers the current record only. The verdict is limited to printed tables, printed text and the registry's primary endpoint.

Two of the three sealed findings are baseline descriptive percentages and one is an exploratory LDL-C cell. None enters the prespecified endpoint, which was not met according to the paper. The apolipoprotein C3 interval is listed as unsealed because no kernel check tests it. The verdict does not assess the validity of the randomization, the dosing, the adjudication of pancreatitis events or the interpretation of the post hoc analyses.
