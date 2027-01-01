# Audit Report: Enduring effects of brief interpersonal therapy on depression from pregnancy through 1-year postpartum: A randomized clinical trial.

- Work ID: `psyc-pmc12817964`
- Track: `psych-behavior`
- DOI: `10.1016/j.xjmad.2025.100165`
- PMCID: `PMC12817964`
- Journal: Journal of mood and anxiety disorders

## Target Work & Canonical Source Anchors

- `pmc_pmc12817964` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12817964&retmode=xml` (SHA-256: `4f3e2ab936a550b9949907eb09df7c7ed03bdd35ed503f3fa5fc3cd79b1cf3dc`)
- `ctgov_nct03011801` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03011801` (SHA-256: `598f8c54eea86173de110c9394844992a4c6ac88d9ee0ca57b6dbf6e56d10ec2`)

The article reports a one-year follow-up of a randomized comparison in which brief interpersonal psychotherapy (IPT) was delivered during pregnancy and compared with enhanced usual care (EUC). The analytic sample is 230 participants: 114 in IPT and 116 in EUC (printed). Depression symptoms were measured with the SCL-20 and the EPDS, and major depressive disorder (MDD) was assessed with a structured interview at 1-year postpartum. The cached JATS XML contains one data table (Table 1) and three figures. No supplement is listed in the cached record, so supplementary material was not downloaded. The ClinicalTrials.gov record is cached; the registered outcomes were not compared with the paper in this bundle. Figures were not read for values, so every number below comes from printed text or Table 1, or is derived from them.

## Audited Claims & Verbatim Quotes

The audited claims are the sample sizes and ages in the abstract, the symptom and MDD statistics in the abstract and results, the 32 percentages in Table 1, the race and ethnicity blocks, the retention comparison, the postnatal participation t-test, and the overall percentages and means that the results text gives for the full sample. Every quote was extracted from the cached XML with the desk quote command and is stored in `proof.json`. The abstract sentence "MDD rate by end of 1-year postpartum remained significantly lower in IPT (4.33 %)" and the results sentence "MDD rates at 1-year postpartum continued to be significantly lower for IPT (4.39 %)" are the two anchored locations for the first sealed check. The sentence "[t(226.65) = .90, p = .36]" is the anchor for the second sealed check.

## Deterministic Forensic Verification

Two checks are sealed, and both fail. Each sealed check has a recorded verdict in `proof.json`.

1. `chk-abstract-vs-results-ipt-mdd-1yr` (`claim_consistency`, matched): the abstract prints 4.33 % and the results text prints 4.39 % for the same quantity, the IPT MDD rate at 1-year postpartum. Table 1 prints 4.39 in the same row, and 5 of 114 is 4.39 % (derived). No whole count out of 114 gives 4.33 % (derived). The gap of 0.06 points is larger than the combined rounding tolerance of 0.01.
2. `chk-nhst-postpartum-participation-t` (`nhst`): the printed t(226.65) = .90 gives a two-tailed p of 0.3691 (derived), which prints as .37, not the printed .36. Across the rounding range of t, the p runs from 0.3664 to 0.3717 (derived), so no value of t that rounds to .90 gives p below .365. The test is not significant either way.

Nine further nhst rows were run and are listed here, with the values derived by the same script. Passing within rounding: t(227) = 3.05, P = .0025 (p 0.00256, rounding range 0.00252 to 0.00260); t(227) = 2.77, P = .0061 (p 0.00607); chi2(1) = 5.29, P = .021 (p 0.02145); Wald = .28, P = .59 (p 0.5967, range 0.5934 to 0.6000); Wald = .31, P = .57 (p 0.5777, range 0.5746 to 0.5808); F = .01, P = .92 (p 0.9204, range 0.9026 to 0.9437); chi2(1) = .078, P = .78 (derived counts 104/114 and 107/116 give p 0.7802); chi2(1) = 1.51, P = .22 (p 0.2191). Not sealed: F(1225) = .71, P = .39 (the p is 0.4003, and its rounding range of 0.3987 to 0.4020 excludes .39). The printed degrees of freedom are one token, "1225", which cannot be split into two bindings, so the check is listed as unsealed. Across any second degree of freedom from 100 to infinity the p stays between 0.3994 and 0.4015 (derived), so the gap does not depend on that value.

Rows run for Table 1: 32 percentages, each tested at its printed group size (114 for IPT and 116 for EUC) by the GRIM arithmetic test (derived). 24 reproduce and 8 do not. The eight are IPT parity 53.0 % (nearest counts 60/114 = 52.6 % and 61/114 = 53.5 %), IPT INR below 200 % of the poverty line 38.1 % (43/114 = 37.7 %, 44/114 = 38.6 %), IPT Medicaid 49.6 % (56/114 = 49.1 %, 57/114 = 50.0 %), IPT partner 6-months 72.7 % (82/114 = 71.9 %, 83/114 = 72.8 %), IPT MDD at recruitment 36.5 % (41/114 = 36.0 %, 42/114 = 36.8 %), EUC Medicaid 52.1 % (60/116 = 51.7 %, 61/116 = 52.6 %), EUC partner 6-months 70.3 % (81/116 = 69.8 %, 82/116 = 70.7 %), and EUC MDD at recruitment 37.0 % (43/116 = 37.1 %, 42/116 = 36.2 %). These eight are listed unsealed, because the check needs the constant 100 to convert each percentage to a proportion, and no passage of the cached sources prints 100. The race and ethnicity blocks were also tested: only n = 114 (IPT) and n = 116 (EUC) reproduce every printed cell, and the implied counts sum exactly to those sizes (derived). Nothing in the paper prints a smaller base for these rows.

Text-against-table comparisons run: 7, counting the sealed abstract comparison above. Six others pass, as stated here. The abstract standard errors of .93 (IPT) and .92 (EUC) for the SCL-20 means differ from the results standard errors of .94 and .93 by 0.01 each, which equals the sum of the two half-units and passes. The abstract and results EPDS values (7.33 and 8.82, SE .33 and .32) match each other. The abstract age means (29.6 and 29.9) and standard deviations match Table 1 at the printed precision. The abstract and results sample sizes (114, 116, 230) match. The results text gives 41 % of participants below 200 % of the poverty line; the printed IPT and EUC values (38.1 % and 44.0 %) imply about 41.1 % on the full sample (derived), which matches at that precision. One input, the IPT value 38.1 %, is one of the unlisted rows, so this match is a text-level consistency only. The results text gives 4.39 % for IPT MDD, which matches Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed abstract check, the only count out of 114 that gives the printed results and table value is 5, which gives 4.386 % (derived). Replacing the abstract value with 4.39 would remove the mismatch. The abstract value of 4.33 % would need 4.94 participants out of 114 (derived), which is not a whole number.

For the sealed t-test check, the printed p of .36 would need a t statistic of about 0.908 (derived) at df = 226.65. The printed t of .90 rounds from a range of 0.895 to 0.905, and at that range the two-tailed p is 0.3664 to 0.3717 (derived). If the paper had printed t = .91, the p would round to .36 or .37 depending on the exact value, so the discrepancy is small and the conclusion is unchanged.

The eight unsealed Table 1 rows would reproduce at some smaller base in every case, and the smaller bases differ from row to row (for example IPT Medicaid has only 113 as a base below 114). No single smaller base explains all eight, so the pattern does not point to one missing-data denominator. The sensitivity of the verdict to these rows is not established, because the check cannot be bound here.

## Falsification Checks & Alternative Explanations

For the abstract discrepancy, the alternatives are a different denominator, a different time point and a different adjustment. No whole-number denominator near 114 gives 4.33 % (derived). The abstract names the same population and time as the results. The value 4.39 % is also printed in Table 1 and is reproduced by 5 of 114 (derived), so the result and the table agree with each other.

For the t-test discrepancy, the alternatives are one-tailed testing, a different degree of freedom and a different test. The one-tailed p is 0.1845 (derived), which does not match. For any degree of freedom from 100 to infinity, the two-tailed p lies between 0.3681 and 0.3703 (derived), which does not round to .36. The methods describe t-tests for group comparisons without covariates, so no adjustment was applied in this sentence.

For the F statistic with printed df "1225", the unsealed row, the alternative degrees of freedom were tested. The p stays between 0.3994 and 0.4015 (derived) for any second degree of freedom from 100 to infinity, so the gap is not explained by that choice, but the check stays unsealed because its degrees of freedom cannot be bound separately.

Several text values were compared with Table 1 and could not be tested as matched quantities. The text gives 31.5 % of participants of Latine ethnicity, 61.2 % White, and a mean age of 29.78 years. The table-implied full-sample values are 31.7 %, 60.9 % and 29.74 years (derived). The paper discloses missing-data handling and prints no n for these overall values, and each value lies between the two group values, so a subset of the sample could produce it. The comparison is therefore inconclusive and was not sealed.

The introduction gives the EUC rate of MDD at the end of gestation as 26.1 %, while Table 1 and the discussion give 25.0 % and 25 %. The introduction quotes the earlier report of the trial, which randomised 234 people, and Table 1 covers the 230 followed here, so the populations are not matched and the difference is unsealed.

The odds ratio for 1-year MDD is printed as 3.20 with CI 1.11 to 9.20 in the results text, and as 3.23 with CI 1.13 to 9.23 in the Figure 3 note. The results text says the estimate is adjusted for parity, and the figure note says it is a between-groups analysis, so the two are not the same quantity. Unadjusted counts 5/114 and 15/116 (derived) give OR 3.24 with CI 1.14 to 9.23 (derived); the unadjusted counts are derived, not printed, so this comparison is not sealed.

The text gives psychotropic medication use of 27.8 % in IPT at one year. That value does not reproduce at n = 114 (derived). It does reproduce at smaller bases, but the paper reports attrition (104 of 114 retained), and 104 does not reproduce it. The value is listed unsealed because its constant cannot be bound.

The results state that the IPT group showed a 5.33 point (SE 1.74) and a 1.55 point (SE .56) greater reduction on the SCL-20 and EPDS. The printed estimates differ by 5.10 and 1.49 points (derived). The paper describes these as trajectory differences, not as the same quantity, so they were not matched.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML and the cached ClinicalTrials.gov record. No supplementary file was retrieved, so supplementary material is unavailable. The registered outcomes were not compared with the published outcomes in this bundle. Effect sizes (Cohen's d) were not recomputed because the group standard deviations needed for them are not printed in full. The symptom-score and MDD models use Kenward-Roger and logistic methods whose degrees of freedom and covariance structure are not printed, so only the printed statistics were checked against their printed p values. Figures were not read for values.

The verdict is FINDING_CONFIRMED on two sealed checks, both with headline impact recorded as does_not_affect_headline. The abstract figure for the IPT one-year MDD rate differs from the results and table, and the postnatal participation p-value differs in its last digit. Neither changes the direction or significance of any reported result. Eight Table 1 percentages and one text percentage are listed unsealed because the check needs a constant that the cached passages do not print. These are reported, not resolved, and they do not affect the sealed verdict.

Counts for this report, taken from the final bundle: sealed checks 2 (both FINDING); nhst rows run 10, passing within rounding 8, unsealed 1 (F with merged df), sealed 1 (t with drift); Table 1 percentage rows run 32, passing 24, unsealed 8; claim comparisons run 7 as described above, with 1 sealed mismatch.
