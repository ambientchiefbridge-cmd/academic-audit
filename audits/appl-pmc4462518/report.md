# Audit Report: Precision medicine to improve use of bleeding avoidance strategies and reduce bleeding in patients undergoing percutaneous coronary intervention: prospective cohort study before and after implementation of personalized bleeding risks.



- Work ID: `appl-pmc4462518`
- Track: `applied-econ`
- DOI: `10.1136/bmj.h1302`
- PMCID: `PMC4462518`

## Target Work & Canonical Source Anchors

The target is the BMJ research article with DOI 10.1136/bmj.h1302 (PMCID PMC4462518), a prospective cohort study of percutaneous coronary intervention patients before and after personalized bleeding-risk estimates were introduced at study hospitals, with control hospitals for comparison. Two canonical sources were used: the JATS full-text XML (source `pmc_pmc4462518`, SHA-256 94a745ef29419f98fd49754a448314ff5bdcb65603cfb39ba3bf7a03448dbe71) and the ClinicalTrials.gov record NCT01383382 (SHA-256 969a01caa2dec37bdef1fe7c1bdd06e51f4a63ffc9bc3a8818116fa7ba2f2924). All printed values were taken from the cached JATS XML, which carries the four tables in full.

Table 1 is the only table in this article that prints counts with percentages and P values. Its columns are standard consent (n=7408) and personalized consent (n=3529). Table 2 prints percentages, odds ratios and P values without denominators. Tables 3 and 4 print ranges and medians only. The article's methods text states that all hypothesis tests were two-tailed at the 0.05 level and does not name the test used for the Table 1 P values. The scaffold assigns the track label applied-econ, while the subject matter is clinical; the label was left as scaffolded.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 P values and the Table 1 category totals. Verbatim quotes come from the JATS table-wrap `tbl1`. The non-white ethnicity, no insurance and admission source rows read: "Non-white ethnicity 886 (12.0) 409 (11.6) 0.575 No insurance 189 (2.6) 64 (1.8) 0.016 Admission source: <0.001". The bleeding-risk rows read: "Low (0 to <0.01) 2237 (31.3) 1047 (30.7) Moderate (0.01 to <0.03) 3523 (49.3) 1708 (50.0) High (≥0.03) 1383 (19.4) 660 (19.3)", with the group sizes printed as "Bleeding risk: (n=7143) (n=3415)". The methods sentence used as the falsification anchor is "All hypothesis tests were two tailed and evaluated at a significance level of 0.05."

## Deterministic Forensic Verification

Rows run: 14 kernel checks were run and sealed. Six are contingency checks that recompute a printed P value from a two-group table of counts (non-white ethnicity, no insurance, previous myocardial infarction, chronic lung disease, cerebrovascular disease, and stress or imaging studies, printed below 0.001). Eight are claim-consistency flow checks that confirm four category blocks (bleeding risk, anginal classification, PCI status and PCI indication) add up to the printed group sizes in each column, and that the printed percentages reproduce on that denominator.

The contingency tests use the uncorrected chi-square on the printed counts. The non-events in each row were derived as the printed group size minus the printed count. The derived uncorrected P values are 0.5752 (non-white, printed 0.575), 0.0164 (no insurance, printed 0.016), 0.0123 (previous myocardial infarction, printed 0.012), 0.0173 (chronic lung disease, printed 0.017), and 0.5392 (cerebrovascular disease, printed 0.539). The Yates-corrected variants give 0.5970, 0.0197, 0.0131, 0.0188 and 0.5593, which do not round to the printed values. The printed P values are therefore tied to the uncorrected test.

Rows that reproduce but were not sealed as separate checks: previous coronary artery bypass graft (derived 0.0644, printed 0.064) and dialysis (derived 0.9739, printed 0.974). Rows that were not recomputed: cardiogenic shock and cardiac arrest (cell counts of 6 to 23, where the uncorrected chi-square is not an appropriate default), and the age, body mass index and hemoglobin rows, which print means and standard deviations and a P value from an unnamed test.

Discrepancies seen but not counted, per the audit brief, are listed in the Falsification section. None of the printed P values in these rows changes the significance decision at 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the comparison of the two consent groups in Table 1, from printed counts to recomputed P values and category sums. Every number in this section is derived by code from the printed counts or was printed in the table, as labelled. No value was read off a figure image. Figures were not read, and the article's figures do not enter any sealed check.

For the non-white ethnicity row, the printed P of 0.575 is treated as a value to three decimals, so the rounding interval is 0.5745 to 0.5755. The derived value of 0.5752 lies inside that interval. For the no-insurance row, the printed P of 0.016 has an interval of 0.0155 to 0.0165, and the derived value of 0.0164 lies inside it, close to the upper bound. For the previous myocardial infarction row, the printed 0.012 has an interval of 0.0115 to 0.0125, and the derived 0.0123 lies inside.

The printed percentages were also checked against the printed counts. For the bleeding-risk study column, 2237 of 7143 is 31.3 percent, 3523 of 7143 is 49.3 percent, and 1383 of 7143 is 19.4 percent. For the control column, 1047 of 3415 is 30.7 percent, 1708 of 3415 is 50.0 percent, and 660 of 3415 is 19.3 percent. All six percentages reproduce at one decimal. The rounding interval for each derived percentage is plus or minus 0.05 points, and each derived value lies inside its interval.

The Yates-corrected sensitivity analysis shows the printed values depend on the test. A reader who assumes a continuity correction would find that the printed values do not reproduce. That is a statement about the specification, not a finding against the article.

## Falsification Checks & Alternative Explanations

Alternative explanations for each sealed check were considered. The printed P values could come from a different test (Yates, Fisher exact, or a logistic model), a different denominator, or a stratified analysis. The uncorrected chi-square reproduces all six printed values, and the Yates and Fisher variants do not, so a different test is not the simplest explanation for these six rows. The sealed count sums reconcile exactly with the printed group sizes, so no missing-data explanation is needed for them.

The following discrepancies were seen and are recorded here, not counted. Each is a printed P value that differs from the derived uncorrected chi-square and does not change the significance decision at 0.05: diabetes (printed 0.728, derived 0.7463); family history of premature coronary artery disease (printed 0.178, derived 0.1968); dyslipidemia (printed 0.091, derived 0.0778); hypertension (printed 0.492, derived 0.4936); previous PCI (printed 0.286, derived 0.2974); heart failure in the previous two weeks (printed 0.278, derived 0.2607); and cardiomyopathy (printed 0.027, derived 0.0263). The largest gap is 0.018 points, for diabetes.

Count sums that fall short of the printed group sizes, with no missing-data row printed, were also recorded and not counted. Admission source sums to 7394 of 7408 in the standard-consent column and 3526 of 3529 in the personalized-consent column. Coronary artery disease presentation sums to 7405 of 7408 in the standard-consent column. Each shortfall is 3 to 14 patients and could reflect unreported missing values. The percentages in those rows reproduce on the printed denominators.

In Table 2, the control-hospital odds ratio for bivalirudin in moderate/high-risk patients is printed as 1.29 (1.31 to 1.27). The bounds are printed in reverse order and the point estimate lies between them. This is recorded and not counted. Separately, the overall post-PCI bleeding odds ratio of 0.56 (0.40 to 0.78) was checked against the crude rates of 1.7 percent and 1.0 percent. The crude ratio is 0.584, and its range over the rounding bounds of the printed percentages is 0.538 to 0.632. The printed 0.56 lies inside that range, so no discrepancy is recorded, and the article's adjusted model is not in the printed tables and was not recomputed.

## Limitations & Scope of Verdict

The verdict covers the Table 1 counts and P values and the Table 1 category sums. It does not cover the Table 2 odds ratios, the Table 3 and Table 4 ranges and medians, the adjusted multinomial model described in the text, or the figures. No patient-level data were available, so no model was refitted. The unnamed test behind the Table 1 P values was inferred from the printed values, not read from the methods. The verdict is REPRODUCED_CLEAN for the checks listed in proof.json, and it makes no claim about the adjusted outcome models.
