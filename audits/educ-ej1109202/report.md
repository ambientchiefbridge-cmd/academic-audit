# Executive Summary

This forensic audit examined the open-access ERIC PDF of El Azzab, Ibrahim, and Ahmed (2016), "The Effect of the Psychomotor Program on Sugar Level in the Blood among the Elderly" (Journal of Education and Practice, Vol. 7, No. 20, pp. 56-67, ERIC EJ1109202). Deterministic verification across the paper's six tables, Methods, Discussion, and Reference list confirmed multiple reproducible defects that affect the study's primary empirical claims. First, in Table 2 (p. 61), the continuous Mean and SD pair reported for Time of walking 2 Kilometers (78.58 +/- 3.390 before and 77.47 +/- 3.600 after 3 months) is character-for-character identical to the preceding Pulse row (Poisson duplicate-tuple upper bound p = 1.87e-7 across 13 distinct cells) and is mathematically impossible given the categorical walk-time counts immediately above it. Second, all chi-square tests in Tables 2 and 3 pool pre- and post-intervention measurements from the single N = 150 convenience cohort into independent-samples 2 x k contingency tables of 296 to 300 observations, alongside unacknowledged missing counts in Weight (149 after) and Time of walking 2 Kilometers (146 before) and an unmatched Pearson p-value for Pulse (.166 printed vs 0.1306 asymptotic). Third, narrative summaries misstate Table 1 occupation rates (44% vs 39.3%), report positive post-program correlations between life satisfaction and blood glucose (r = +0.229 to +0.259) without noting their direction opposes therapeutic reduction, and cite unrelated childhood personality research (Hampson et al., 2010) for glycemic control.

![Mechanism diagram showing Table 2 cloned summary tuples, paired-as-independent chi-square inflation, and post-intervention sign reversal](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

- Title: The Effect of the Psychomotor Program on Sugar Level in the Blood among the Elderly
- Authors: Saida El Azzab (Faculty of Nursing, Beni-Suef University; corresponding author), Mohamed Ibrahim (Faculty of Physical Education, Beni-Suef University), Thoraya Ahmed (Faculty of Medicine, Beni-Suef University)
- Publication: Journal of Education and Practice, Vol. 7, No. 20, 2016, pp. 56-67 (ISSN 2222-1735 / 2222-288X)
- Canonical source pinned: ERIC full-text OA PDF (`pdf_educ-ej1109202`, 238,949 bytes, 12 pages), URL `https://files.eric.ed.gov/fulltext/EJ1109202.pdf`, SHA-256 `4a78f89de5f41cbae6bb5c9a7f43d187bd64ac96cd325049220b6d9398de22f6`
- Study design and cohort: Single-group quasi-experimental pre/post and 3-month follow-up intervention conducted across four sites in Beni Suef Governorate, Egypt, with a convenience sample of N = 150 diabetic adults aged 45 to > 63 years (50 insulin-dependent, 100 non-insulin-dependent). No external dataset, code repository, or supplementary file is attached to the ERIC record.

## Audited Claims & Verbatim Quotes

Abstract and Subjects (pp. 56-57) state the primary sample and headline conclusion:

> "Subjects: A sample of convenience of 150 patients of the di abetic elderly recruited from four places... The results: The findings of this study indicated that, application of the progr am leads to reduced levels of fasting and cumulativ e blood sugar. Conclusion: Based on the findings of the present study, it can be concluded that, It shows that there were many statistically significant associations between , reduction of blood glucose level; reduce the dura tion of walking 2 km and life satisfaction."

Table 1 and Results prose (pp. 60-61) state baseline occupation:

> Table 1 (p. 60): "Occupation Not working 59 39.3"
> Results prose (p. 61): "44% were not working, 50.7% wer e married, 66.7% were not enough monthly income, 44 % have had diabetes more than sixth years"

Table 2 (p. 61) reports Weight, Height, Pulse, and Time of walking 2 Kilometers before and after 3 months (asterisk significance markers in the source denote p < 0.05):

> Weight: Before 32, 56, 53, 9 (sum = 150); After 3 months 34, 81, 27, 7 (sum = 149); X2 = 13.319, p = .004; Mean +/- SD 87.87 +/- 15.615 Before vs 83.79 +/- 12.863 After.
> Pulse: <= 80 Before 99 (47.1%), After 111 (52.9%); >= 81 Before 51 (56.7%), After 39 (43.3%); X2 = 2.286, p = .166; Mean +/- SD 78.58 +/- 3.390 Before vs 77.47 +/- 3.600 After.
> Time of walking 2 Kilometers: <= 25 min Before 85 (38.8%), After 134 (61.2%); > 25.1 Before 61 (79.2%), After 16 (20.8%); X2 = 37.215, p = .000; Mean +/- SD 78.58 +/- 3.390 Before vs 77.47 +/- 3.600 After.

Table 3 (pp. 61-62) reports categorical and continuous glycemic outcomes:

> Fasting blood sugar: Before 66, 31, 7, 46 (sum = 150); After 83, 28, 14, 25 (sum = 150); X2 = 10.637, p = .014; Mean +/- SD 145.66 +/- 98.337 Before vs 117.19 +/- 58.470 After.
> Cumulative blood sugar: Before 56, 46, 17, 31 (sum = 150); After 70, 54, 16, 10 (sum = 150); X2 = 12.982, p = .005; Mean +/- SD 6.37 +/- 1.307 Before vs 5.96 +/- .945 After.

Table 5 (p. 62) reports correlations at 3 months:

> Fasting Blood Glucose correlations After 3 months: Duration of walking 2 km r = -.166 (p = .042); Psychological pressure questionnaire r = -.042 (p = .612); Life satisfaction scale r = +.259 (p = .001).

## Deterministic Forensic Verification

1. Cloned Mean and SD rows in Table 2 (`t2_cloned_pulse_walking_means`): Evaluating all 13 non-baseline continuous cells in Tables 2 and 3 (two-decimal means, three-decimal SDs) shows exact duplication of both Pulse tuples (78.58 +/- 3.390 Before and 77.47 +/- 3.600 After) in the Time of walking 2 Kilometers row, yielding a Poisson duplicate-collision upper bound of p = 1.867e-7 (< 0.0001). PDF coordinate inspection confirms Pulse Mean +/- SD (y = 495.8) and Walk 2 km Mean +/- SD (y = 447.8) occupy separate rows.

2. Paired-as-independent chi-square pseudoreplication and cell anomalies across Tables 2 and 3:
- Walking 2 km (`t2_walk_contingency_pseudoreplication`): Table [[85, 134], [61, 16]] has grand total 296 (inflation ratio 1.9733 over N = 150) and exact uncorrected Pearson chi2 = 37.2149 (reported 37.215, p = .000).
- Pulse (`t2_pulse_contingency_p_and_pseudoreplication`): Table [[99, 111], [51, 39]] pools 300 paired counts (2.00x N = 150) and gives uncorrected Pearson chi2 = 2.2857 (reported 2.286) with p = 0.1306, diverging from the printed .166 (which matches Yates continuity correction 0.1658 or two-sided Fisher exact 0.1656).
- Weight (`t2_weight_contingency_pseudoreplication`): Table [[32, 34], [56, 81], [53, 27], [9, 7]] sums to 150 Before and 149 After (1 missing participant), with grand total 299 and uncorrected Pearson chi2 = 13.3195 (reported 13.319, p = .004).
- Fasting Blood Sugar (`t3_fbg_contingency_pseudoreplication`) and HbA1c (`t3_hba1c_contingency_pseudoreplication`): Both 2 x 4 tables pool 300 paired counts across 150 patients (uncorrected chi2 = 10.6367, p = 0.0139 for FBG; chi2 = 12.9820, p = 0.0047 for HbA1c). All printed percentages in Tables 2 and 3 divide each cell by its pooled row sum (Before + After) rather than cohort N = 150.

3. Sample conservation and demographic text consistency (`t2_walk_baseline_flow_shortfall`, `t1_occupation_prose_mismatch`): Baseline walking counts 85 + 61 = 146 miss 4 participants from N = 150, while page 61 prose reports 44% not working against Table 1's 59/150 (39.3%).

4. Reproducible control checks: Table 4 baseline Psychological Pressure (71.66 +/- 8.18, N = 150, integer scale 30-90; `t4_ppq_baseline_grimmer`) and Life Satisfaction (37.26 +/- 8.60, N = 150, integer scale 0-116; `t4_lss_baseline_grimmer`) pass GRIM and GRIMMER granularity checks cleanly, as do all remaining Table 4 cells. External arithmetic checks also confirm that all 22 Pearson correlation p-values in Tables 5 and 6 match their printed r values under N = 150 (df = 148).

## Counterfactual Mechanism & Sensitivity Analysis

Exact two-group variance decomposition proves the copied 2-km walking Mean and SD values cannot arise from any real dataset satisfying the published categorical counts. For N = n1 + n2 observations partitioned around boundary U1 = 25.09 min, sample variance obeys (N - 1) * SD^2 >= (N * n1 / n2) * (Mean - U1)^2 when Mean > U1. At Before (n1 = 85 <= 25 min, n2 = 61 > 25.1, Mean = 78.58), any valid distribution requires SD >= 63.36 min (18.7x the printed 3.390). At After 3 months (n1 = 134 <= 25 min, n2 = 16 > 25.1, Mean = 77.47), any non-negative distribution capped at 500 min has maximum mean 75.75 min (< 77.47), and even unbounded walk times force SD >= 152.09 min (42.2x the printed 3.600). Continuous 2-km walking summary estimates are therefore unrecoverable without original participant records.

Recomputing paired pre/post tests from published marginals requires individual-level pairing. Because Table 5 reports positive post-intervention correlations between Life Satisfaction and all three glucose metrics (FBG r = +0.259, p = .001; RBG r = +0.233, p = .004; HbA1c r = +0.229, p = .005) and negative correlations between 2-km walk duration and glucose (FBG r = -.166, p = .042; RBG r = -.221, p = .007), higher satisfaction and shorter walking times at 3 months coincided with higher glucose levels in the cross-section, running opposite to the narrative in the Abstract and Conclusion.

## Falsification Checks & Alternative Explanations

1. PDF extraction ordering vs true table duplication: Coordinate extraction on page 6 verified Pulse (y = 495.8) and Walk 2 km (y = 447.8) reside in separate table rows rather than being merged by text extraction.
2. Coincidental numeric equality: Tested whether 2-km walking could genuinely average ~78 min with ~3.5 min SD; disproved mathematically by the 134/150 <= 25 min bin concentration. Height was withheld from the clone check because adult height does not change over 3 months.
3. Missing baseline cases in Table 5: Tested Table 5 baseline Walk correlations under df = 144 (N = 146) vs df = 148 (N = 150). Both FBG-Walk (r = -.075, p = .362) and RBG-Walk (r = -.040, p = .626) exclude N = 146 across the +/-0.0005 rounding interval of r ([0.3651, 0.3715] and [0.6274, 0.6360]) and match N = 150 ([0.3585, 0.3649] and [0.6227, 0.6313]), indicating 4 cases were lost only in categorical binning (note the unclosed cutoff gap (25, 25.1]) rather than in continuous correlation.
4. Additional methodological and external checks: Table 4 F-values (56.929 and 603.122) fall within 2-decimal rounding intervals of one-way independent-groups ANOVA at df = (2, 447) ([56.724, 57.180] and [602.612, 605.494]). Section 5.4.III (p. 58) specifies 29 Life Satisfaction items scored 0 to 4 (arithmetic range 0 to 116) while claiming a possible range of 29 to 116. Page 64 cites an ungrounded "52.3%" exercise therapy implementation rate absent from Methods and Results (not an integer out of N = 150). Page 63 cites Hampson, Tildesley, & Andrews (2010, J Res Pers 44:103-114; PubMed PMID 20401178) on childhood hostility and adolescent substance use to support stress effects on diabetes glycemic control.

## Limitations & Scope of Verdict

This audit establishes structural and arithmetic contradictions solely from the pinned open-access PDF and public bibliographic metadata (PubMed PMIDs 20401178, 21244813, 26384311). Because ERIC EJ1109202 provides no individual-level dataset, neither exact paired McNemar/Wilcoxon test statistics nor true continuous 2-km walking means and SDs can be reconstructed without the original spreadsheet records.

## License and provenance

Audit model: antigravity-hourly. This audit report and proof bundle (`proof.json`, `source_snapshot.json`, `diagrams/mechanism.svg`, `manifest.json`) are dedicated to the public domain under CC0-1.0, and the repository deterministic verification kernels are licensed under Apache-2.0.
