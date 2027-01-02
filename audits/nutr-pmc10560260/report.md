# Audit Report: Metabolic phenotyping of BMI to characterize cardiometabolic risk: evidence from large population-based cohorts.

- Work ID: `nutr-pmc10560260`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-023-41963-7`
- PMCID: `PMC10560260`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc10560260` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10560260&retmode=xml` (SHA-256: `1c8367d22b360fcf1242f6db5ba23ca632819a1852e079740370845c8570dc54`)

The paper analyses lipidomic data from two Australian cohorts. The discovery cohort is AusDiab (n = 10,339, fasting plasma) and the validation cohort is the Busselton Health Study (BHS, n = 4492, fasting serum). The audited outcomes are prevalent cardiovascular disease (CVD) by logistic regression, and 10-year incident cardiovascular events (CVE) and ischemic heart disease (IHD) by Cox regression in AusDiab (Table 2). Table 1 gives baseline characteristics for both cohorts. Only the JATS full text was used. The supplementary data files and the figures were not retrieved, so the estimates cited to them are listed but not tested against a printed table.

## Audited Claims & Verbatim Quotes

Table 1 percentages were checked at the printed denominators. Table 2 odds and hazard ratios were checked by comparing each printed p value with the p value implied by its printed 95% confidence limits. The Results passages that cite Table 2 were compared with the table values. The three quotes below carry the sealed checks.

Prevalent CVD, Q5 versus Q1 (text): "Individuals in the top mBMIΔ quintile, Q5 were twice as likely to have prevalent CVD relative to those in the lowest quintile, Q1 (OR 95% CI = 2.1, 1.5-3.1, p = 6.43 × 10 -5 ) (Table 2 )."

Prevalent CVD, Q5 versus Q1 (Table 2): "Q5 2.1 (1.5, 3.1) 6.40 × 10 -5 1.3 (0.9, 1.7) 1.30 × 10 -1 1.3 (0.9, 1.8) 2.00 × 10 -1"

Incident IHD, continuous mBMIΔ (text): "IHD event (HR 95% CI = 1.13, 1.01–1.27, p = 3.6 × 10 -2 ) (Table 2 )."

Incident IHD, continuous mBMIΔ (Table 2): "1.13 (1.01, 1.2) 3.6 × 10 -2"

Table 1, AusDiab column (current smoking): "Current smoking, n (%) b 1623 (15.9) 608 (13.5)", with the header "AusDiab ( n = 10,339)".

## Deterministic Forensic Verification

Three checks were sealed, all as FINDING_CONFIRMED. Each uses the printed values only.

1. `chk-ihd-hr-upper-ci-text-vs-table2` (claim_consistency, matched). The text gives the upper 95% limit of the IHD hazard ratio as 1.27. Table 2 prints 1.2. The gap of 0.07 is larger than the combined half-unit tolerance of 0.055. The printed p of 3.6 × 10-2 is reproduced by the limit 1.27 (derived Wald p 0.0365) and not by 1.2 (derived range 7.0 × 10-5 to 0.034).
2. `chk-prevcvd-q5-p-text-vs-table2` (claim_consistency, matched). The text gives p = 6.43 × 10-5 and Table 2 gives 6.40 × 10-5 for the same odds ratio, covariates and population. The gap of 3 × 10-7 is larger than the combined tolerance of 1 × 10-7 at seven decimals.
3. `chk-table1-ausdiab-smoking-percentage` (contingency, percentage test). 1623 / 10339 = 15.70% (derived), not the printed 15.9%.

Kernel counts for this bundle, as reported by verify: the checks list shows three substantive checks, all sealed. Table 1 percentages were run on 13 printed values: 12 reproduce at the printed n and 1 (the AusDiab smoking percentage) is sealed. Table 2 was run on 15 odds or hazard ratios with their p values: 14 lie inside the range implied by their own limits, and the continuous IHD row is sealed through check 1. Twelve text-against-table comparisons were made in the three Results passages that cite Table 2: 10 agree and 2 are sealed (checks 1 and 2). Unsealed items are listed under the Falsification section.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For check 1, the printed limits differ by 0.07 (derived). The p-value test is the only route by which a limit can be tested against the p. Under a log-scale Wald test, the point estimate 1.13 and lower limit 1.01 give p = 0.0365 with the upper limit 1.27 (derived). Over the half-unit rounding bounds of 1.13, 1.01 and 1.27, the p range is 0.024 to 0.052 (derived), which contains the printed 3.6 × 10-2. With the upper limit 1.2 the p range is 7.0 × 10-5 to 0.034 (derived), which does not contain it. The value that reproduces the printed p is therefore 1.27, the value in the text. The comparison of the two printed limits does not depend on the p-value test.

For check 2, the two p values differ by 3 × 10-7 (derived). Both lie inside the range implied by the printed odds ratio and limits (9.3 × 10-6 to 2.9 × 10-4, derived). The CI cannot decide which value is printed correctly, so the sealed finding is the disagreement between the two printed values.

For check 3, the printed count of 1623 gives 15.70% at n = 10,339. The printed 15.9% is reproduced by a count of 1643 (15.89%, derived), so a one-digit difference in the count is one explanation. A smaller denominator that would reproduce 15.9% with the count 1623 must lie between 10,176 and 10,239 (derived). The ethnicity, BP-treatment, lipid-lowering and diabetes rows of the same AusDiab column each exclude that window (derived), so the column as a whole does not use a smaller denominator. About 100 to 163 missing smoking answers in this row alone would also give 15.9%. The paper prints no missing count for smoking, and its Methods say participants with missing data (n = 277) were removed before the n of 10,339 was reached.

All three discrepancies are at the third or fourth significant figure or in one digit of a limit. None of them changes a significance decision reported in the paper.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested for each sealed check. For check 1, rounding cannot produce 1.2 from 1.27, since 1.27 rounds to 1.3. A different interval method would not move the limit by 0.07 at this sample size. For check 2, both values are inside the CI-implied range, so the CI alone does not select a value; the discrepancy is between two printed values and does not depend on the test. Every p value in Table 2 that is printed with two decimals ends in zero (for example 3.40, 7.30 and 1.10), so the table probably rounds to two significant figures and pads with a zero. That would turn 6.43 into 6.40. The paper does not state this convention, and the printed precision is two decimals, so the check is sealed at the lowest tier. For check 3, the smaller-denominator and one-digit explanations are reported above.

Unsealed items, with the reason each is not sealed:

- BHS lipid species with a coefficient of variation under 20%, "570 (95.6%)". On the 575 species used in the analysis this would be 99.1%. The Methods state that 596 species were quantified in BHS, and 570/596 = 95.6%, so the value is explained by the paper.
- Fruit intake, fully adjusted model (text): beta -0.25 with 95% CI -0.44 to -0.06 and p = 3.90 × 10-3. The Wald p implied by the CI is 0.0099 (range 0.0069 to 0.0138, derived), which does not contain the printed value. No standard error or t statistic is printed, so the kernel cannot bind the p value. The row is unsealed. The paper names R and Stata without stating which one produced this model, so the test form is not fixed.
- Prevalent CVD controls (Table 2 header): 577 cases and 9690 controls sum to 10,267, which is 72 below the AusDiab n of 10,339. The table prints no total for this analysis, and neither the table nor the text states the exclusions. The gap is unsealed.
- Odds ratios cited to Figure 6c, Figure 7 and Supplementary Tables 5 and 6 (T2DM and pre-diabetes) are not printed in this bundle's table sources. Their p values lie inside the CI-implied ranges (derived). The 2.5-fold incident T2DM estimate has no printed interval and cannot be tested.
- The Cox-model p values for IHD and CVE in Table 2 were tested with the log-scale Wald form. The paper names no test. Under the likelihood-ratio or score form, the p values could differ. The IHD row is sealed through check 1 only on the printed-limit comparison, not on the test form.

## Limitations & Scope of Verdict

The verdict covers the printed values in the JATS full text of this paper. It does not cover the supplementary tables, the figures, the source data files or the underlying lipidomic data, none of which were retrieved. Each p value test assumes the Wald form implied by a symmetric 95% interval on the log scale, because the paper does not name the test used for each row. The AusDiab denominators were inferred from the printed percentages and the printed n, and the inference is restricted to the windows stated above. The three sealed findings are deterministic comparisons of printed values and do not establish which value is correct, or why the values differ. No claim is made about the validity of the biomarker method, the causal interpretation or the clinical conclusions.
