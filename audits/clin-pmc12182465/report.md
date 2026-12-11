# Audit Report: Effect of Preoperative Tamsulosin on Postoperative Urinary Retention Prevention After Sling Placement: A Randomized Controlled Trial.

- Work ID: `clin-pmc12182465`
- Track: `clinical-trials`
- DOI: `10.1007/s00192-025-06120-2`
- PMCID: `PMC12182465`
- Journal: International urogynecology journal

## Target Work & Canonical Source Anchors

- `pmc_pmc12182465` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12182465&retmode=xml` (SHA-256: `d071ee6a9bb3bc3f5ea2cff1cc87339bff32705df99f0ff5760f206ca65fc8c4`)
- `ctgov_nct05753670` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05753670` (SHA-256: `9c13a339ea4cb94e646de8c8b6ec508498a3eb67eb3ff665444b414dd4764c83`)

The target is a prospective, randomized, double-blinded, placebo-controlled trial of a single preoperative 0.4 mg tamsulosin tablet versus placebo in women undergoing retropubic mid-urethral sling placement, with or without concomitant prolapse surgery. The article reports 161 analysed patients (81 placebo, 80 tamsulosin) and a primary outcome of postoperative urinary retention (POUR). The trial is registered as NCT05753670. The article was received 2025-01-21, accepted 2025-03-05, and published 2025-04-12.

Two canonical sources were used: the cached PMC JATS full text and the cached ClinicalTrials.gov v2 record, including its posted results section. Figure 1 (the enrollment diagram) was not used, and no value in this report was read from a figure image. Each number is labelled as printed (taken directly from the article or the registry record), derived (computed in this audit from printed values), or reported but not counted (a discrepancy described for the reviewer, not treated as a defect in the verdict).

## Audited Claims & Verbatim Quotes

The audit tested the following claims. Each quotation was extracted with the verification tool and is a verbatim fragment of the cached source.

1. Primary outcome, abstract and Results: the incidence of POUR is reported as "(17.7% vs 19.8%, p = 0.7420)". Table 4 gives the row "Yes 30 (18.75) 16 (19.75) 14 (17.72)".
2. Baseline anxiety and depression, Results and Table 1: "21.8% vs 8.8%, p = 0.022" in the text, and the Table 1 row "Depression/anxiety 24 (15.19) 7 (8.75) 17 (21.79) 0.0224".
3. Baseline age, Table 1: "56.53 ± 13.33" for the total cohort of 161.
4. Statistical methods: "Chi-squared test or Fisher's exact test for categorical variables", without a stated rule for choosing between the two.
5. Subgroup, Results: "Sixty patients in the placebo group versus 54 in the tamsulosin group met this criterion", with the text "(7.5% vs 16.7%, p = 0.142)".
6. Enrollment, Results: "We enrolled 182 subjects".
7. Concomitant surgery, Results: "Eighty-eight patients (57.8%) underwent MUS placement without concomitant prolapse surgery."
8. Registered primary outcome on ClinicalTrials.gov: "Number of Participants With Postoperative Urinary Retention", with three registered secondary outcomes covering urinary tract infection, unplanned admission or encounter, and hypotension or syncope.

## Deterministic Forensic Verification

Four checks were run and each was recorded with its verified source locator.

- chk-1 (contingency, Table 4 POUR row). The table row for the placebo arm is 16 cases and 65 non-cases, and for the tamsulosin arm is 14 cases and 65 non-cases. The row totals of 81 and 79 are derived from the printed percentages (16/81 = 19.75%, 14/79 = 17.72%). The article header states N = 80 for tamsulosin, so the denominator is a derived value. The uncorrected Pearson chi-square gives chi2 = 0.1084 and p = 0.74203, which matches the printed 0.7420 at four decimals. The Yates-corrected p (0.8993) and the two-sided Fisher exact p (0.8402) do not match the printed value, and the methods do not say which test produced it. Verdict: REPRODUCED_CLEAN.
- chk-2 (contingency, Table 1 depression/anxiety row). The printed percentages imply denominators of 80 (placebo, 7/80 = 8.75%) and 78 (tamsulosin, 17/78 = 21.79%). These are derived values and differ from the printed group sizes of 81 and 80. Using the 80 and 78 denominators, the uncorrected chi-square gives p = 0.02237, which matches the printed 0.0224. Using the printed group sizes instead gives p = 0.0247. Verdict: REPRODUCED_CLEAN, for the denominators stated above only.
- chk-3 (GRIM, Table 1 age mean). The printed mean of 56.53 with n = 161 is arithmetically possible. The integer sums 9101 (mean 56.528) and 9102 (mean 56.534) both round to 56.53, so the mean is consistent with whole-number ages. This check assumes that age was recorded in whole years, which the article does not state. Verdict: REPRODUCED_CLEAN, as a weak check.
- chk-4 (registry comparison, NCT05753670). The paper's primary and secondary outcome names match the registered outcome measures. The posted registry results give the POUR counts as 14 of 80 (tamsulosin) and 16 of 81 (placebo). The posted UTI counts are 1 and 1, the unplanned encounter counts are 6 and 4, and the hypotension or syncope counts are 2 and 0. The Table 4 rows give the same event counts (encounters are derived by summing rows: 1+2+1+2+0 = 6 for tamsulosin and 1+0+2+0+1 = 4 for placebo). The only difference is the POUR denominator for tamsulosin, which the registry records as 80 and the article's Table 4 row sums to 79. Verdict: REPRODUCED_CLEAN, with that denominator difference reported below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the same tamsulosin POUR count of 14 gives different percentages and p-values under the denominators in the article and the registry. In the sensitivity analysis below, each value is computed in this audit.

Rounding bounds. For the printed 17.72%, the only integer denominator for 14 events is 79 (derived; 14/79 = 17.72%, while 14/80 = 17.50%). The printed 19.75% for 16 placebo events is produced only by a denominator of 81. For the depression row, 8.75% is produced only by 7/80, and 21.79% only by 17/78. For the subgroup, 7.5% (one decimal) is produced only by 4/53 (derived; 4/53 = 7.55%, while 4/54 = 7.41%). The printed 16.7% in the placebo subgroup is produced by 10/60.

Subgroup p-value. Using the uncorrected chi-square test, the subgroup counts 10/60 and 4/53 give p = 0.14200, which matches the printed 0.142. The same test with 4/54 gives p = 0.1326, and Fisher's exact test with 4/54 gives p = 0.1608. The printed subgroup size of 54 therefore does not reproduce the printed percentage and p-value together under these tests. The subgroup counts are not printed in any table, so 4/53 is an inference from the printed percentage and p-value.

POUR under the registry denominator. If the tamsulosin denominator is 80, as in the registry and the article header, the percentage becomes 17.5% and the uncorrected chi-square p becomes 0.7136. The decision (no significant difference) is unchanged across all variants computed here, since every POUR p-value is above 0.7.

Sample size. The article states that 160 patients (80 per group) were needed to detect a fall from 25% to about 8.8% at 80% power. A two-proportion normal-approximation calculation with two-sided alpha of 0.05 gives 82.8 per group (83 rounded up) before attrition, and 92.0 per group after a 10% attrition allowance. The printed target of 80 per group does not match this calculation under the stated assumptions. This is a derived value, and it was not counted as a defect.

## Falsification Checks & Alternative Explanations

Test choice. The methods name both the chi-squared test and Fisher's exact test without a rule for choosing between them. The printed POUR p-value matches only the uncorrected chi-square, so the reproduction depends on that choice. The verdict is based on the reproduction using that test, and the Fisher result (0.8402) is reported for completeness.

Denominator for tamsulosin. The POUR row in Table 4 sums to 79 tamsulosin patients, the header says 80, and the registry posted denominator is 80. The article does not state a POUR-specific missing-data count. This is reported and not counted.

Subgroup counts. The text gives 54 tamsulosin patients in the no-concomitant-procedure subgroup, but the printed 7.5% and p = 0.142 are consistent with 53. The text also gives "Eighty-eight patients (57.8%)" for patients without concomitant prolapse surgery. Table 3 gives 93 patients (57.76%) for the same row and 114 for the no-concomitant-procedure row, which is the total of the two subgroup sizes in the text (60 and 54). The 88 figure matches neither table row. Reported and not counted.

Typesetting in tables. In Table 2, the placebo prolapse-grade cells read "18 (924.32)", "10 (913.51)" and "5 (96.76)". Removing a leading stray digit gives 24.32%, 13.51% and 6.76%, which equal 18/74, 10/74 and 5/74 (derived), and the placebo column for that variable sums to 74. In Table 3 the cell "51 (62.9)6" reads as 62.96% (51/81, derived). These are read as typesetting artifacts and were not counted.

Registry enrollment. The registry records an actual enrollment of 179, and its posted participant flow gives 90 and 89 started, and 81 and 80 completed. The article reports "We enrolled 182 subjects", and its exclusion counts (2, 3, 7, 7 and 2, total 21) give 182 minus 21 equal to 161, which is internally consistent. The difference between 182 and 179 is not explained in the article. Reported and not counted.

Text against table. The text states that 57% of subjects were postmenopausal, while Table 1 gives 94 postmenopausal patients, which is 58.75% of 160 (derived) or 58.39% of 161 (derived). The text also gives the anxiety and depression rates as 21.8% and 8.8%, which agree with the Table 1 percentages but not with the printed group sizes (see chk-2). These are reported and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four checks: two 2x2 p-values from the printed tables, one GRIM test on a printed mean, and one comparison of the registry record with the paper. It does not establish that the trial's conclusions are correct, and it does not establish that the trial was adequately powered. Only the checks listed above were verified.

Not verified: the subgroup p-value could not be reproduced from printed counts because the subgroup counts are not printed. The Table 2 and Table 3 p-values, the secondary-outcome p-values, and the continuous-variable tests were not recomputed. The Table 2 urinary-urgency p-value of 0.0269 could be approached from the printed means and SDs, but that was not run. Figure 1 was not used. No individual-level records were available, and the registry values come from the cached ClinicalTrials.gov JSON retrieved in the snapshot.

The discrepancies listed under falsification are reported for the reviewer. They are not counted as defects in this verdict, because each is either a typesetting artifact or an inconsistency between printed values whose cause the article does not state.
