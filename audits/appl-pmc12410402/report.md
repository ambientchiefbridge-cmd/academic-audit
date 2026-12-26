# Audit Report: Relationship between Medicaid coverage design and receipt of medication for alcohol use disorder (MAUD): Probability of receipt increases based on comprehensiveness of plan.

- Work ID: `appl-pmc12410402`
- Track: `applied-econ`
- DOI: `10.1016/j.dadr.2025.100374`
- PMCID: `PMC12410402`
- Journal: Drug and alcohol dependence reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12410402` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12410402&retmode=xml` (SHA-256: `84941ebc26b11c372409b2e163e46368e8f33f8ca7e7bc1db92f765452df4021`)

The target is a two-stage least squares (instrumental variable) study of newly enrolled Kentucky Medicaid beneficiaries aged 18 to 64, using 2016 to 2019 claims. The paper reports a one-year sample of 202,230 beneficiaries and a two-year sample of 119,486, the second being a subset of the first by construction. The analysed source is the JATS XML full text. The paper prints three tables and one figure. The figure was not read at pixel level, so the plan-level percentages it displays are not checked. The supplementary material and Appendix Tables 1 to 12 were not retrieved, so statements that depend on them are not tested here.

Crossref lists a published erratum dated 2025-12-01. The corrigendum (10.1016/j.dadr.2025.100382) adds a funding statement and changes no number. The notice is recorded in the `prior_scrutiny` field of `proof.json`.

## Audited Claims & Verbatim Quotes

The audit covers the Table 1 counts and percentages, the Table 2 plan means and standard deviations, the Table 3 estimates, and the percent-of-mean conversions and back-of-envelope figures in the text. The Table 1 race and age rows are quoted as printed in the source:

> Race/Ethnicity White 61.8 124,978 64.3 76,829 Hispanic 3.5 7078 2.6 3107 Black 11.0 22,245 10.9 13,024 Missing Race/Ethnicity 22.0 44,491 20.5 24,495 Age Groups 18-33 47.3 95,655 47.8 57,114 34-49 31.0 62,691 31.6 37,758

The Methods state the two sample sizes: "The one-year sample consisted of all newly enrolled individuals in 2017, 2018, and 2019 who had at least three months of continuous coverage and did not have breaks in coverage for more than one month (n = 202,230)." The Results state that the two-year coefficient "increased the probability of diagnosis and treatment with MAUD by about 0.03 (p < .05) percentage points, which is equivalent to a 6.7 % increase relative to the mean of 0.5 %." The Results also state that "increasing MCO plan comprehensiveness of the least comprehensive plan to match the most comprehensive plan would increase the probability of receiving MAUD by as much as 47 %."

## Deterministic Forensic Verification

Three checks were sealed and all three reproduce. Each is listed here with its printed inputs and its computed result.

1. Table 1 age rows, one-year sample (chk-3): 95,655 + 62,691 + 43,884 = 202,230, which matches N exactly. Reproduced.
2. Table 1 age rows, two-year sample (chk-4): 57,114 + 37,758 + 24,614 = 119,486, which matches N exactly. Reproduced.
3. Table 1 percentages (chk-5): all 9 printed rows in both samples, 18 cells in total, were checked as contingency cells with the printed N as denominator. Every cell reproduces at the printed one-decimal precision. The 18 cells are: female, White, Hispanic, Black, missing race/ethnicity, the three age groups, and MAUD receipt. Reproduced.

The sex block was not tested for conservation, because only the female count is printed for each sample and no sibling count exists against which to conserve N. The age block closes exactly. The race block was added up by hand: White, Hispanic, Black and missing race/ethnicity sum to 198,792 of 202,230 in the one-year sample and 117,455 of 119,486 in the two-year sample. The printed shares add to 98.3% in both samples. The table prints no row for any other race group and does not state that its rows cover every beneficiary, so the sum is not a printed total that can fail.

Table 2 was checked by hand, not sealed. Each of the 15 printed plan-year totals equals its printed MAUD count plus its printed services count. The per-plan means (Aetna 4.67, Anthem 5.33, Humana 7.33, Passport 9.67, Wellcare 6.33) and the overall mean of 6.67 match the printed one-decimal values. The printed standard deviations match the population standard deviation, with divisor n: Aetna 1.25 (printed 1.2), Anthem 0.47 (printed 0.5), Humana 0.47 (printed 0.5), Passport 0.47 (printed 0.5), Wellcare 0.94 (printed 0.9), and overall 1.92 (printed 1.9). The sample standard deviation would print as 1.5, 0.6, 0.6, 0.6, 1.2 and 2.0. The paper does not state which convention it uses. The three-year means are not a single defined sample, so no kernel check was sealed for them.

Table 3 was checked by hand, not sealed. In the two-year sample the printed mean outcome is 597 of 119,486, or 0.4996%. The printed coefficient of 0.033 percentage points, divided by that mean, gives 6.60%. The printed value of 6.7% is consistent with a coefficient between 0.03323 and 0.03373 percentage points, and that range overlaps the printed interval of 0.0325 to 0.0335. The difference is inside the rounding of the printed values, so it is not sealed. In the one-year sample, 0.010 divided by the mean of 404 of 202,230 (0.1998%) gives 5.01%, against a printed 5.0%, which is consistent.

The text figure of 47% was reconstructed, not sealed. Five plan-comprehensiveness units, at 0.033 percentage points each, give 0.165 points. Divided by the two-year Aetna rate of 0.35%, which the Results state, this gives 47.1%. Rounding of the printed values gives a range of 45.8% to 48.6%. Divided by the 0.5% sample mean instead, the same gain gives 33.0%. The paper does not state the base for the 47% figure, so the reconstruction is shown here and the claim is not sealed.

The back-of-envelope figure of 785 additional beneficiaries, from a 2019 population of 981,051, implies a gain of 0.080 percentage points (785 divided by 981,051). The paper does not state its inputs, and no combination of the printed coefficients and rates tested here reproduces 0.080 points. The figure is not sealed.

The abstract pairs the one-year sample size of 202,230 with the statement that "only 0.5 % of Medicaid beneficiaries were diagnosed with AUD and received MAUD across all plans." In Table 1, the 0.5% figure (597 of 119,486) belongs to the two-year sample. In the 202,230 sample the printed rate is 0.2% (404). This is a description of which sample the rate comes from. No kernel applies, and it is not sealed.

Statistical significance was not tested. Standard errors and first-stage F statistics are not printed in the main text, and the appendix was not retrieved. The Figure 1 plan percentages were not read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The race rows print four categories: White, Hispanic, Black and missing race/ethnicity. In the one-year sample they sum to 198,792, and in the two-year sample to 117,455. The printed sample N, which the age block closes exactly, is 202,230 and 119,486. The printed race percentages reproduce only against those N values. For example, White is 124,978 of 202,230, which is 61.8%. Against the block's own sum of 198,792 it would be 62.9%, which is not printed. The denominator is therefore N, and the printed shares show openly that 1.7% of each sample is outside the four rows.

The unlisted remainder is 3,438 beneficiaries in the one-year sample and 2,031 in the two-year sample, 1.70% of N in both (derived). A race group without its own row, such as Asian or American Indian beneficiaries, would account for it. The gap is the same whether the missing row is treated as a subgroup or as a declared exclusion. With the missing row declared as excluded, the listed rows sum to 154,301 against 157,739 (N minus missing), a difference of 3,438. In the two-year sample the same rerun gives 2,031.

The race rows are descriptive counts. The Table 3 estimates were not recomputed, and the paper prints no regression sample size, so the gap cannot be traced into the estimation sample. A value that would reproduce the printed rows is not printed anywhere in the paper.

## Falsification Checks & Alternative Explanations

The race rows were examined under the alternatives below. They are the reason no finding is reported on them.

- Missing race treated as an exclusion from the denominator. This was rerun with the missing row declared as excluded. The gap is unchanged at 3,438 and 2,031.
- Block-own denominator. Rejected. The printed race percentages do not reproduce against the block sum of 198,792 (White would be 62.9%).
- Unprinted race categories. The paper prints White, Hispanic, Black and a missing category, and no other race category. Its covariate list names the same four levels. A group left out of the table is the simplest reading of a constant 1.7% remainder, and the paper does not say how such beneficiaries were coded in the regressions.
- Skipped answers in the age block. None are needed. The age block closes exactly in both samples.
- The sex block has one printed row per sample and no sibling count, so it cannot be tested for conservation.

The Limitations section of the text states that "a substantial number of beneficiaries had missing values for race/ethnicity." The printed missing-race count of 44,491 (one-year) and 24,495 (two-year) is therefore a disclosed unknown category, and the 1.7% remainder is separate from it. The supplement was not retrieved. The methods statement that a dichotomous indicator was created for missing race/ethnicity and included in the models is quoted in the bundle. It states how the missing category is handled in the regressions. It does not state a count of other race categories.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages in Table 1, the Table 2 summary values recomputed by hand, and the Table 3 arithmetic checked against the printed rates. It is limited to what the JATS full text prints. The supplementary material, Appendix Tables 1 to 12, the Figure 1 values and the underlying TAF data were not retrieved. No regression was re-estimated and no source data were analysed.

The REPRODUCED_CLEAN verdict rests on the three sealed Table 1 checks. It says nothing about whether the effect estimates are correct, because the main text prints no standard errors and no regression sample size. The 1.7% of beneficiaries outside the printed race rows is reported above as an open question about coding, not as an arithmetic error.

Statements in the text that depend on the appendix, including the covariate balance, the first-stage F statistics, and the sensitivity analyses, are not tested here. The 47% and 785 figures are not sealed, for the reasons given in the verification section.
