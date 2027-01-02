# Mechanism audit: presatovir in hematopoietic cell transplant recipients (clin-pmc7108198)

## Target Work & Canonical Source Anchors

The audited article is "A Phase 2b, Randomized, Double-blind, Placebo-Controlled Multicenter Study Evaluating Antiviral Effects, Pharmacokinetics, Safety, and Tolerability of Presatovir in Hematopoietic Cell Transplant Recipients with Respiratory Syncytial Virus Infection of the Lower Respiratory Tract" (Clinical Infectious Diseases, 2020; DOI 10.1093/cid/ciz1167; PubMed Central PMC7108198). The trial is registered as NCT02254421. The source used for every check is the full-text JATS record cached for PMC7108198. The supplement was not retrieved. Figure images were not read numerically. Every number below is either printed in the article or derived from printed numbers by the stated arithmetic.

The trial randomized 60 patients with RSV lower respiratory tract infection after hematopoietic cell transplantation: 31 to presatovir and 29 to placebo. The efficacy population was 29 presatovir and 28 placebo. The primary endpoint, time-weighted average change in nasal RSV RNA to day 9, did not differ between arms (treatment difference -0.02 log10 copies/mL; P = .94).

## Audited Claims & Verbatim Quotes

The abstract reports that incident respiratory failure was 10.3 versus 10.7% (P = .98) and that all-cause mortality was 0 versus 7.1% (P = .19). The Results text gives the same two outcomes with P = 1.0 and P = .24, and cites Table 2. Table 2 prints, for respiratory failure, "3 (10.3) 3 (10.7) P value c 1.00", and for mortality, "0 2 (7.1) P value c .24". Footnote c of Table 2 states that the P value was calculated using the Fisher exact test.

Table 1 gives the underlying hematological disease counts by arm. The Acute leukemia, Multiple myeloma, Lymphoma, Myelodysplastic syndrome, Chronic lymphocytic leukemia and Other rows print presatovir and placebo counts of 13 and 11, 5 and 6, 5 and 5, 3 and 3, 0 and 2, and 4 and 3. The placebo group size is printed as 29. Footnote g states that Other comprises "1 patient each with plasma cell leukemia and sickle cell disease in the placebo group", which is two placebo patients.

The Methods state that "Where number of events was small, Fisher exact test was used." The Statistical Analysis section also states tests "at the 2-sided 0.05-level".

## Deterministic Forensic Verification

Six checks were run and sealed: two supplement_conservation checks, two claim_consistency checks and two contingency checks. Three reproduce and three fail.

The placebo Other count (chk-table1-other-row-footnote) fails. Table 1 prints 3 (10.3%), and footnote g, which says what Other comprises, lists 1 patient with plasma cell leukemia and 1 with sickle cell disease, or 2. The presatovir Other count (chk-table1-other-row-presatovir) reproduces: 4 printed and 4 listed. The same one-patient gap appears in the column sum: the six placebo counts (11 + 6 + 5 + 3 + 2 + 3) sum to 30 against a group size of 29, and the Total column sums to 60 against 59. That sum is unsealed, because the paper does not state that the disease categories are mutually exclusive.

The abstract mortality P (chk-abstract-mortality-p-table2) was compared with the Table 2 P for the same outcome, arms and population. The abstract prints .19 and Table 2 prints .24; the Results text also prints .24. The gap of 0.05 exceeds the combined rounding allowance of 0.01, so the check fails.

The abstract respiratory failure P (chk-abstract-respfail-p-table2) was compared the same way. The abstract prints .98, Table 2 prints 1.00 and the Results text prints 1.0. The gap of 0.02 exceeds the allowance of 0.01, so the check fails.

The two Table 2 rows printed with Fisher P values reproduce on the same test: mortality P = .24 (chk-table2-mortality-p-fisher, recomputed 0.237) and respiratory failure P = 1.00 (chk-table2-respfail-p-fisher, recomputed 1.000). Both reproduce within the printed half unit.

Further rows were checked by hand against printed counts and group sizes. All 27 adverse event rows of Table 3 reproduce at one decimal in both arms, against group sizes of 30 and 29. The sex, ethnic origin, oxygen, smoking, hospitalization, HCT type, GVHD, donor, stem cell, RSV type and confirmation blocks of Table 1 reproduce against their printed arm sizes and 59. The abstract counts (60 randomized, 31 and 29, 29 and 28, 80% and 79% adverse events, 6 of 29 resistance substitutions) reproduce. The precheck lead that 7 presatovir patients at 23.3% does not fit 29 is resolved: 7 of 30 is 23.3%, and 30 is the safety denominator. The planned sample size of 25 per group is consistent with 85% power to detect a 1.5 log10 difference when the standard deviation is 1.75 (hand calculation: about 24.5 per group).

## Counterfactual Mechanism & Sensitivity Analysis

The disease-table discrepancy can be resolved in two ways. If the placebo Other count is 2, as footnote g states, the placebo column sums to 29 and matches the printed group size, but the Other row would be 2 of 29 (6.9%) rather than 3 of 29 (10.3%), and the Total Other count would be 6 (10.2%) rather than 7 (11.9%). If the printed 3 is correct, the footnote omits one patient. The printed percentages and totals both use 3, so the row and the footnote cannot both be right.

The abstract p values depend on which test the abstract used. The Methods name Cochran-Mantel-Haenszel tests for these endpoints and Fisher exact tests where events were small. Table 2 footnote c names Fisher for these rows, and the Results text prints the same values. If the abstract values came from the stratified test, they could differ from the Fisher values, but the stratum counts needed to recompute that test are not printed. Without stratification, a Pearson chi-square gives 0.14 and 0.96, so neither abstract value comes from that test. The sealed checks therefore state only that the abstract and Table 2 print different P values for the same comparison, not that the abstract values are miscalculated.

The headline result is not changed by any sealed failure. The primary comparison (P = .94) and the oxygen-free days comparison (P = .84) are not recomputable from the printed summary data, and the sealed failures concern a baseline count and two abstract P values. Each abstract P value, whether .19 or .98 or the recomputed values, is above .05, so the reported conclusion that presatovir did not significantly improve mortality or respiratory failure is unchanged.

## Falsification Checks & Alternative Explanations

The alternative explanation for the abstract mortality value is a different test, such as the stratified Cochran-Mantel-Haenszel test named in the Methods. The paper does not label the abstract value with a test, and the stratified test cannot be computed from printed data. For this reason the sealed checks compare the abstract with Table 2 and the Results text, and do not recompute the abstract values with a test the abstract does not name.

The alternative explanation for the placebo Other count is a third patient whose diagnosis the footnote omits. The footnote says Other "comprises" the listed conditions and mentions no further patient, so the two printed statements still differ. A patient listed in two disease categories would explain the column sum of 30, but not the gap between the Other row and its own footnote.

Two printed ranges are unsealed because no kernel check can test them. Table 1 gives time from transplant to day 1 as median (min, max): 451 (10, 3125) and 517 (9, 2501) for the arms, but 485 (169, 863) for the total. A pooled range cannot be narrower than the ranges of its arms; the total may show quartiles instead. Table 2 gives oxygen-free days "through day 28" with maxima of 33 and 30, which exceed 28 days, and the paper does not explain the window.

The ribavirin footnote in Table 1 gives 11 presatovir and 10 placebo patients receiving ribavirin on the day of the first dose, while the randomization row gives 12 and 11. The route counts sum to the footnote values, so the two sets refer to different time points and are not treated as a discrepancy.

Table 3 prints one respiratory failure adverse event in the presatovir arm and two in the placebo arm, while Table 2 prints three in each arm for the endpoint. Adverse event tables and endpoint tables use different definitions, so this difference is not sealed.

## Limitations & Scope of Verdict

The verdict is limited to the published article. Individual participant-level data, the supplement, and figure images were not available for this audit, so Figure 1 totals were compared with the Results text only. The adjusted means and confidence intervals for the primary endpoint, the ANCOVA P value, the negative binomial P value for oxygen-free days, and the stratified mortality and respiratory failure tests cannot be recomputed from printed values. These are listed as untested in the examination inventory.

The sealed failures are arithmetic and reporting discrepancies in a single baseline count and two abstract P values. They do not change the trial's reported conclusion. The verdict does not assess trial conduct, the validity of the randomization, or the clinical meaning of the endpoints.

![Mechanism diagram](diagrams/mechanism.svg)
