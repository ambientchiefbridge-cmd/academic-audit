# Audit Report: Bronchial thermoplasty in severe asthma: PAS2 study compared with the AIR2 trial (3-year follow-up)

- Work ID: `clin-pmc5593347`
- Track: `clinical-trials`
- PMCID: `PMC5593347`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5593347 (`pmc_pmc5593347`, `jats_xml`). The article reports an interim analysis of the first 190 subjects of the open-label, nonrandomised PAS2 study (ClinicalTrials.gov NCT01350336), compared with 190 subjects of the randomised AIR2 trial. The article's Methods name a t-test for continuous variables and Fisher's exact test for binary variables, and the repeated-measures logistic model for changes across time. Three tables were recomputed from the JATS table markup: Table 1 (eligibility criteria, not numeric), Table 2 (baseline demographics, n = 190 per group) and Table 3 (medication use by year, with year-specific denominators). Figures 1 and 2 and the supplementary tables S1 to S10 were not retrieved, so no value was read from a figure image.

An author correction dated 2017-10-12 (PMC8410235) states that the 95% confidence intervals for one dataset in Figure 2 were displayed incorrectly and that the figure was replaced. It does not mention Tables 2 or 3. The registry record for NCT01350336 was read from the cache. Its enrolment of 284 and its primary outcome (severe exacerbations in years 2 to 5 against year 1) agree with the article's description of the study; the article reports follow-up only to year 3, and it says so in its limitations.

## Audited Claims & Verbatim Quotes

The audited claims are the binary percentages and p-values in Table 2, the percentages in Table 3, the continuous p-values in Table 2, and the numbers restated in the Results text, including the relative-decrease figures in the Results paragraphs on exacerbations, emergency visits and hospitalisations. The six sealed p-value checks quote the Table 2 rows for Female, Methylxanthines, Other asthma medications, Emergency department visits, Hospitalisations and ERS/ATS severe asthma, together with the Subjects row (190 and 190) and the Methods sentence naming the tests. A seventh sealed check quotes the AIR2 baseline LABA dose in Table 2 and in Table 3. The quotes were taken with the repository's quote tool from the cached JATS XML.

## Deterministic Forensic Verification

Table 2 has 11 binary rows with printed percentages. All 22 group percentages reproduce from the printed counts over 190. Each of the 11 printed p-values was recomputed two ways: two-sided Fisher exact, which is the test the Methods name, and uncorrected Pearson chi-square. The chi-square values reproduce all 11 printed p-values to the printed decimals. The Fisher values reproduce only the five rows printed as below 0.0001 (OCS, Leukotriene modifier, Omalizumab, Any maintenance medication and Severe exacerbations). The other six do not reproduce under Fisher: Female 0.4646 (printed 0.4032), Methylxanthines 0.5743 (printed 0.3972), Other asthma medications 0.0687 (printed 0.0541), Emergency department visits 0.8196 (printed 0.7322), Hospitalisations 0.0004 (printed 0.0003) and ERS/ATS severe asthma 0.0002 (printed 0.0001). These six are sealed as `chk-fisher-pvalue-*` checks with the named test. Every significance decision is unchanged.

Table 3 has 24 printed percentages (PAS2 and AIR2, at baseline and years 1 to 3). All 24 reproduce from the printed counts and denominators, which are 190 at baseline and 162 to 181 at later years.

Table 2 has 16 continuous rows with printed p-values. These were recomputed from the printed means, SDs and n using both the Student and Welch forms, because the Methods do not say which. The printed p-values match the Student form for some rows and the Welch form for others, so the variant is not determined by the paper. Across the rounding bounds of the printed means and SDs, 15 of the 16 printed p-values fall inside the computed range, and the four rows printed below 0.0001 are consistent with the computed values. The exception is LABA dose, printed 0.0031 with means 106.87 ± 39.36 (189) and 116.8 ± 34.39 (189). Its range over rounding is 0.0093 to 0.0095 under either form, and that gap is not a kernel check, so it is listed as unsealed.

The AIR2 baseline LABA dose is printed twice with different values: 116.8 ± 34.39 (n = 189) in Table 2 and 122.2 ± 50.6 (n = 190, range 24 to 500) in Table 3. One extra subject cannot close the gap, because 190 × 122.2 minus 189 × 116.8 is about 1143 and the largest printed dose is 500. It is sealed as `chk-laba-air2-baseline-table2-vs-table3`. The other AIR2 baseline doses agree between the tables. The Table 3 values do not reproduce the printed LABA p-value either (they give 0.0011).

The Results text restates several Table 2 values. The figures 74.2% against 51.6% for severe exacerbations, 15.3% against 4.2% for hospitalisations, 27.4% against 28.9% for emergency visits, 94.7% against 82.1% for the severe-asthma definition, and 18.9%, 44.2%, 15.8% and 1.1% for the PAS2 and AIR2 medication rows all match the table. The text's ICS means (2070 and 1841 µg) match the Table 3 year-3 means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The six sealed p-values follow the uncorrected chi-square test, not the Fisher test named in the Methods. The difference is largest for Female (0.4646 against 0.4032) and for Emergency department visits (0.8196 against 0.7322). For the two rows near the significance threshold, Other asthma medications (0.0687 under Fisher, 0.0541 printed) and Hospitalisations (0.0004 under Fisher, 0.0003 printed), the choice of test changes the magnitude but not the decision at 0.05, since the Fisher value for Other asthma medications is still above 0.05 and the Fisher value for Hospitalisations is still below it.

The Results text gives three relative decreases that the article's own printed values do not reproduce. The Results paragraph on exacerbations gives a 44.6% relative decrease from 74.2% to 39.9%; those two proportions give 46.2%. The paragraph on emergency visits gives 55% from 27.4% to 10.7%; those give 60.9%. The paragraph on hospitalisations gives 40% from 15.3% to 7.1%; those give 53.6%. The Abstract repeats them as 45%, 55% and 40%. A completers-only baseline explains all three. The article says 168 PAS2 subjects completed 3 years. Year-3 counts of 67, 18 and 12 among 168 give the printed 39.9%, 10.7% and 7.1%, and baseline counts of 121, 40 and 20 in the same 168 give decreases of 44.6%, 55.0% and 40.0%. Those counts are inferred here and are not printed in the article. The text sets the decreases beside the baseline percentages for all 190 subjects without saying so. No kernel mode tests a relative change, so these are unsealed.

For the LABA dose p-value, an alternative explanation would need a different subject count. Using the printed n values of 189 for each group is the only count the table prints. The gap is far outside the rounding bounds of the printed means and SDs, so it is not attributed to rounding.

## Falsification Checks & Alternative Explanations

The test-choice explanation was tested for each sealed row. The printed values match uncorrected Pearson chi-square and do not match the named Fisher test, so the only benign alternative is that the article used a different test than the one its Methods state. The Methods sentence is the one quoted in each check, and it names Fisher's exact test, so the alternative is not accepted. The Yates-corrected form was also computed and was not used as the printed basis.

The continuous-row discrepancies were tested against the Student and Welch forms and against rounding of the printed summary statistics. Fifteen of sixteen printed values lie inside the rounding range of one of the two forms. For the LABA dose row, neither form nor the rounding range reproduces 0.0031.

The subgroup n values for the dose rows were compared with the users printed in the same table. The OCS dose n values of 35 (PAS2) and 8 (AIR2) do not exceed the OCS users of 36 and 8, and the omalizumab dose n values of 30 and 2 equal the omalizumab users. The Carlisle baseline screen flagged Table 2. That method assumes randomised allocation of subjects at baseline. PAS2 is a single-arm nonrandomised study and is compared with one randomised arm, so the flag is not treated as evidence of a problem.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML text and tables only. Supplementary tables S1 to S10, which hold the event counts behind several Results statements, and Figures 1 and 2 were not retrieved. Statements that cite those sources, including the 39.9% year-3 exacerbation proportion, the 10.7% emergency-visit proportion, the periprocedural adverse event percentages and the 76.5% responder figure, could not be checked.

Rows run: Table 2 binary, 11 rows (22 group percentages, all reproduce; 11 p-values, 5 reproduce under Fisher and 6 are sealed). Table 2 continuous, 16 p-values (15 consistent within rounding or a variant, 1 unsealed). Table 3, 24 percentages (all reproduce). Results text, 3 relative decreases (unsealed). The sealed findings are six Fisher p-values in Table 2 and the AIR2 baseline LABA dose that differs between Tables 2 and 3. The unsealed items are the three relative decreases in the Results text, which a completers-only baseline explains, and the LABA dose p-value, which no kernel check can test from means and SDs. Because the sealed findings concern baseline comparisons and do not touch the article's main outcomes, the verdict is FINDING_CONFIRMED with headline impact recorded as not affecting the headline. The audit describes the printed numbers and their recomputation and does not infer the reason any value was printed.
