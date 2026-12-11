# Audit Report: Efficacy and Safety of Dupilumab in Children With Peanut Allergy: A Multicenter, Open-Label, Phase II Study.

- Work ID: `clin-pmc11724241`
- Track: `clinical-trials`
- DOI: `10.1111/all.16404`
- PMCID: `PMC11724241`
- Journal: Allergy

## Target Work & Canonical Source Anchors

- `pmc_pmc11724241` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11724241&retmode=xml` (SHA-256: `f9b0f3c3d5f7ce061897f0ad934043441e8329f625ed1f87e4d71da1d9009b83`)
- `ctgov_nct03793608` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03793608` (SHA-256: `bfc378674af975e85402e5d2941d758749245256b628f4b269b76458d74fd12c`)

This bundle audits a 2025 Allergy article reporting a phase II, 24-week, multicenter, single-arm, open-label study of dupilumab in children and adolescents with peanut allergy (NCT03793608). Twenty-four participants received dupilumab. The verification used the PMC JATS full text. The ClinicalTrials.gov record is cached with the bundle, but no registry comparison check was run. Supplementary Figure S1 and Tables S1 to S4 are not in the cached source and were not read.

## Audited Claims & Verbatim Quotes

The Table 4 caption reads: "TABLE 4 Proportion of participants experiencing at least 1 allergic reaction symptom during DBPCFC (safety analysis set). Allergic reaction symptoms, n (%) Dupilumab ( N = 24) At screening Grade 1: mild 14 (58.3)" The participant characteristics are summarized as: "participants were enrolled under the open‐label design and received dupilumab treatment (Figure S1 ). Of the 24 participants who received dupilumab, 75.0% were male and 79.2% were white, with a mean (standard deviation [SD]) age of 11.7 (3.3) years (Table 1 ), while the majority" The treatment-emergent adverse event summary is introduced with: "dupilumab was well tolerated and results were consistent with the known dupilumab safety profile. A total of 15 participants (62.5%) reported 66 treatment‐emergent adverse events (TEAEs) (Table 3 ). The most commonly reported TEAEs were injection"

The Table 2 median-and-quartile cell for the week 36 change in cumulative dose shows the printed pair "1.19, −5.57". The Discussion states "around a 50% reduction in total IgE and ps-IgE after 36 weeks". The Methods describe the sample-size basis as "peanut protein would be 8% in the placebo group and 29% in the dupilumab group at week 24. This provided an approximation of 24 participants, allowing for a dropout rate of around 15%. The primary, secondary, and explanatory efficacy" The primary CI method is described as "passed the DBPCFC with ≥ 444 mg (cumulative) peanut protein at week 24 was calculated using a 2‐sided Clopper-Pearson's confidence interval. For secondary endpoints, descriptive statistics were used for continuous and categorical"

## Deterministic Forensic Verification

The printed values are counts and percentages in Tables 1, 3, and 4, the 2 of 24 primary-endpoint count in Table 2, and summary statistics in the text. Four contingency checks were executed with the repository verifier, and all returned REPRODUCED_CLEAN.

- chk-1 (contingency, Table 4 at screening): grade counts 14, 9, and 1 sum to 24. Computed percentages 58.33, 37.50, and 4.17 print as 58.3, 37.5, and 4.2.
- chk-2 (contingency, Table 4 at week 24): grade counts 16, 8, and 0 sum to 24. Computed percentages 66.67 and 33.33 print as 66.7 and 33.3.
- chk-3 (contingency, Table 1 race): counts 19, 1, 3, and 1 sum to 24. Computed percentages 79.17, 4.17, 12.50, and 4.17 print as 79.2, 4.2, 12.5, and 4.2.
- chk-4 (contingency, Table 3 maximum intensity): counts 12, 3, and 0 sum to 15, the printed number of participants with any TEAE. Percentages of 24 are 50.0, 12.5, and 0.0.

Derived values checked by hand, not as proof checks because no kernel check type covers binomial intervals: the Clopper-Pearson 95 percent interval for 2 of 24 is 1.0256 to 26.9973 percent, which prints as 1.03 and 27.00 in Table 2. The printed week 24 mean ratio of 2.0 is consistent with exp(0.69), which is 1.994. The printed week 24 skin-prick median change of −0.19 mm at 2.7 percent implies a baseline near 7.0 mm, and the week 36 change of −0.63 mm at 9.0 percent implies about 7.0 mm as well.

Discrepancies not counted, listed for review:

(a) Table 2, week 36 change in log cumulative dose: with n=2, mean 3.38, and SD 3.10, the two implied values are 1.188 and 5.572. The printed quartile pair "(1.19, −5.57)" has its second value below the first and below the median, which is not a valid ordering. The magnitude 5.57 matches the implied value, so the sign appears inverted. The printed median 3.38 equals the mean, as expected for n=2.

(b) The Discussion states a reduction of around 50 percent in total IgE and ps-IgE after 36 weeks. The Results give week 36 medians of −59.6 percent (total IgE) and −58.4 percent (ps-IgE). The around-50 percent values correspond to the week 24 medians of −54.0 and −49.3 percent.

(c) The sample-size statement, an approximation of 24 participants from response rates of 8 and 29 percent with 15 percent dropout, does not state the test, alpha, or power. Under standard assumptions, a one-sided single-arm test at alpha 0.05 with 80 percent power gives 16 before dropout (18.3 after inflation). A two-sided test at alpha 0.05 gives 19 (22.3 after). A two-arm comparison gives 53 per arm. None reproduces 24 exactly, so the method is recorded as ambiguous.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With N=24, each printed percentage fixes its count. A grade-2 count of 8 prints as 33.3 and 10 prints as 41.7, so the printed 37.5 in Table 4 at screening identifies 9. A different denominator would move the printed values: a denominator of 23 would print the screening grade-1 cell as 60.9 instead of 58.3.

For the quartile cell in discrepancy (a), the counterfactual of +5.57 in place of −5.57 gives the ordering 1.19 at Q1, 3.38 at the median, and 5.57 at Q3, with the printed mean and SD unchanged. That is the only sign reading that yields a valid ordering given the printed mean and SD.

For discrepancy (b), a value near 50 percent would correspond to the week 24 medians. The week 36 medians are about 5 to 10 percentage points larger in magnitude.

## Falsification Checks & Alternative Explanations

The denominator was tested. The safety analysis set has 24 participants, and every Table 4 and Table 1 percentage reproduces with 24 as the denominator, so the 23-participant alternative is excluded for those tables.

Table 3 intensity categories are maximum intensity per participant. Their sum equals the 15 participants with any TEAE, which is a consistency check on that row and is not evidence about the adverse events themselves.

For discrepancy (a), a typographical sign error is the most direct explanation. A valid ordering with a negative Q3 is excluded by the median and by the printed mean and SD.

For discrepancy (b), an alternative is that the Discussion rounds or refers to a different time point. The text does not state which, so the around-50 percent figure is recorded as not matching the week 36 medians printed in the Results.

For discrepancy (c), alternatives include an exact binomial calculation, an interim analysis, or an allowance for factors not described. None is stated, so the method cannot be reproduced.

## Limitations & Scope of Verdict

The verdict covers four contingency checks on Tables 1, 3, and 4 and the hand-verified primary-endpoint interval. It does not verify efficacy, causal claims, or the design change from a randomized double-blind protocol to a single-arm study, which the paper itself describes as an amendment with no comparator. The primary-endpoint result of 2 of 24 passing is printed and reproduces arithmetically, but this does not establish efficacy. The skin-prick and biomarker summaries cannot be reproduced without participant-level data. The quartile sign problem, the Discussion percentage, and the sample-size method are listed for review and are not counted in the verdict.
