# Audit Report: Health Disparities in Cognitive Impairment and Dementia: Role of Social Strain, Depression, and C-Reactive Protein.

- Work ID: `nutr-pmc10683383`
- Track: `nutrition-epi`
- DOI: `10.1177/23337214231215274`
- PMCID: `PMC10683383`
- Journal: Gerontology & geriatric medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10683383` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10683383&retmode=xml` (SHA-256: `122849f0dc4d001dbce699dd625cfc966092651ad51e3a162b8eb48b67006181`)

The paper is a cross-sectional analysis of Health and Retirement Study Wave 13 (2016 to 2017). Table 1 reports 9,262 adults aged 65 or older, split into dementia (N = 586), cognitive impairment without dementia (CIND, N = 1,968) and normal cognition (N = 6,708). Tables 2 and 3 report odds ratios with 95% confidence intervals from logistic models adjusted for race (Table 2) or ethnicity (Table 3), with depression and then CRP added in later models. The source snapshot links no supplement, and the source contains no figure images, so no value was read from an image. Every number in this report is either printed in the source text or derived by the audit as stated.

## Audited Claims & Verbatim Quotes

The audited claims are the printed odds ratios in Tables 2 and 3 and the printed counts, percentages and means in Table 1. Table 1 cells are quoted by their printed text in the bundle, for example `White/Caucasian 7,207 (77.88)` (chk-3) and `Not depressed 8,004 (86.43)` (chk-6). The two failing odds-ratio cells are quoted as `1.02 [0.10, 1.05]` (chk-1, Table 2 CRP row, CIND, Model 3) and `1.98 [.18, 3.32]` (chk-2, Table 3 Hispanic row, dementia, Model 2). The only Table 1 note defines the "Other" race category. The Methods text contains no statement about missing or excluded observations. The Results text gives the cognitive-group shares as 72.42%, 21.25% and 6.33%, which equal 6,708, 1,968 and 586 divided by 9,262 (derived), and so agrees with the printed N.

## Deterministic Forensic Verification

Run counts:

- Odds-ratio rows: 90 rows run through the log-ratio midpoint kernel at 2 decimals (Table 2: 48 rows; Table 3: 42 rows). Two rows failed, chk-1 and chk-2, and both are sealed as findings. The other 88 rows passed and are not sealed as individual checks.
- Table 1 categorical blocks: 5 run (race, ethnicity, education, gender, depression) through the contingency kernel, with printed column totals and every printed percentage. Four failed (chk-3 to chk-6) and are sealed as findings. Gender passed and is sealed as chk-7.
- Table 1 raw means: 3 run (age, social strain, CRP) through subgroup weighted-mean conservation with the printed total N. All three passed and are sealed as chk-8 to chk-10.
- Totals: 10 sealed checks (6 FINDING_CONFIRMED, 4 REPRODUCED_CLEAN). The four clean checks are the substantive ones: gender and the three raw means.

Sibling rule. Every sibling variable in each Table 1 block was run. The count-sum failures are race, ethnicity, education and depression; gender passed. All three means passed. Of the 90 odds-ratio rows, only the two listed in chk-1 and chk-2 failed.

Table 1 count-sum results (derived values in parentheses):

- Race (chk-3): rows sum to 9,254 (derived) against a printed N of 9,262. Column sums are 586, 1,966 and 6,702 (derived) against printed 586, 1,968 and 6,708. The printed percentages reproduce only with the category sums as denominators.
- Ethnicity (chk-4): rows sum to 9,257 (derived). Column sums are 585, 1,966 and 6,706 (derived). The printed 8.64 for Hispanic normal-cognition participants does not reproduce with 6,706 or 6,708 (exact value 8.65 for both, derived). It reproduces only with denominators from 6,710 to 6,716 (derived).
- Education (chk-5): rows sum to 9,239 (derived), 23 below the printed N. Column sums are 586, 1,967 and 6,686 (derived). The normal-cognition column is 22 below its printed total. The printed percentages reproduce with 9,239 and the category column sums.
- Depression (chk-6): rows sum to 9,261 (derived). The cognitive-impairment column sums to 1,967 (derived), against a printed 1,968. The printed 80.37 for not-depressed normal-cognition participants does not reproduce: 5,995/6,708 = 89.37 (derived), which is also the complement of the printed 10.63.

Table 1 mean results:

- Age (chk-8): the subgroup-weighted mean is 75.535 (derived) against a printed 75.53. The gap of 0.005 is inside the 0.010 allowance from half-unit rounding. The pooled SD range is 7.4206 to 7.4325 (derived) and contains the printed 7.43.
- Social strain (chk-9): the weighted mean is 1.628 (derived) against a printed 1.62. The gap of 0.008 is inside the 0.010 allowance, so this row sits near the edge of tolerance. The pooled SD range is 0.4289 to 0.4398 and contains the printed 0.43.
- CRP (chk-10): the weighted mean is 3.571 (derived) against a printed 3.57. The pooled SD range is 4.3943 to 4.4047 and contains the printed 4.39.

Star-level rows that miss or sit near a threshold (not sealed). The kernel has no star test, and the paper names no test and prints no p-values. The Wald p-values below are derived from each printed interval on the log scale. The ranges allow every printed limit and ratio to move by one half-unit.

- Table 2, Models 1 and 2, dementia, education above high school: printed 0.41 [0.23, 0.71] with three stars. Derived p is 0.0019 (range 0.0013 to 0.0029). The three-star convention needs p below 0.001, which no value in the rounding range reaches. Not sealed: the test behind the stars is not stated.
- Table 2, Model 2, dementia, depressed: 1.67 [1.00, 2.80] with one star. Derived p is 0.0509 (0.0481 to 0.0538), which is within rounding.
- Table 2, Model 2, dementia, male: unstarred 1.49 [0.99, 2.21]. Derived p is 0.0516 (0.0476 to 0.0558), which is within rounding.
- Table 2, Model 3, dementia, social strain: 1.57 [1.01, 2.42] with one star. Derived p is 0.0430 (0.0399 to 0.0462).
- Table 3, Model 2, dementia, depressed: 1.69 [1.01, 2.83] with one star. Derived p is 0.0459 (0.0433 to 0.0486).
- Table 3, Model 3, dementia, social strain: 1.56 [1.01, 2.42] with one star. Derived p is 0.0461 (0.0428 to 0.0495).
- Table 3, Model 3, dementia, depressed: 1.76 [1.01, 3.08] with one star. Derived p is 0.0469 (0.0445 to 0.0493).
- Table 3, Model 3, CIND, CRP: 1.03 [1.01, 1.06] with two stars. Derived p is 0.0165 (0.0005 to 0.0951), which is within rounding.

Severity and impact. Chk-1 and chk-2 are tier 2 table arithmetic and are recorded as not affecting the headline, because the corrected limits keep each printed significance decision. Chk-3 to chk-6 are tier 2 table arithmetic and are recorded as unclear for the headline, because the paper prints no regression sample sizes, so it cannot be determined whether the regressions used the Table 1 counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Odds ratios. For chk-1, the printed 1.02 with limits 0.10 and 1.05 gives a derived log-scale midpoint of 0.324. If the lower limit were 1.00, the derived midpoint would be 1.025, which rounds to the printed 1.02. Under that reading the interval would touch 1, and no significance star is printed, so the printed decision is unchanged. For chk-2, the printed 1.98 with limits .18 and 3.32 gives a derived midpoint of 0.773. If the lower limit were 1.18, the derived midpoint would be 1.979, which rounds to 1.98, and the derived Wald p-value would be 0.0096, which matches the printed double star. Both corrected values are offered as readings consistent with the printed point estimates. The printed text is what is sealed.

Table 1 counts. Under the printed N, each of the four blocks fails. When each block uses its own category sums as denominators, the printed percentages reproduce for race, education and gender. Ethnicity keeps the single 8.64 cell described above, and depression keeps the 80.37 cell. The printed cognitive-group totals still disagree with the cells in every failing block, and the implied group totals differ by variable. The cognitive-impairment column implies 1,966 (race and ethnicity), 1,967 (education and depression) and 1,968 (gender). The normal-cognition column implies 6,702 (race), 6,706 (ethnicity), 6,686 (education), 6,708 (depression and gender). No single set of group totals reproduces every block.

Sensitivity. The Table 1 failures change the group sizes by 1 to 23 people. They do not change any printed odds ratio, because the regression sample sizes are not printed. The mean checks reproduce with both the printed group sizes and the race-block column sums (586, 1,966 and 6,702), giving a weighted mean of 75.535 for age (derived), so the means do not depend on which group totals are used.

## Falsification Checks & Alternative Explanations

- Missing data. The Table 1 note defines only the "Other" race category, and the Methods contain no statement about missing or excluded observations. If missing responses had been excluded from the percentages, the race and education percentages would reproduce with the category sums, which they do; the ethnicity 8.64 cell does not reproduce with any category-sum denominator in its block. That explanation does not account for the printed column totals, so the column-total mismatches remain. The subgroup denominators are not explained by any footnote, so this is not a genuine non-finding.
- Asymmetric intervals. Rerunning chk-1 and chk-2 with the asymmetric-method exemption returns no anomaly. The paper names no asymmetric interval method, and a lower limit of 0.10 around a point estimate of 1.02 is not a plausible output of a log-scale method, so the exemption is not treated as explaining the finding.
- The 80.37 cell. Reading 80.37 as a valid percentage requires a denominator near 7,459 for the count 5,995. The printed N for normal cognition is 6,708, so this alternative is not supported by the paper.
- Stars. The Table 2 dementia education cell with three stars does not reproduce at the Wald level within rounding. The paper does not state its test, so this is recorded as a star-level observation and is not sealed.
- Typesetting. The Table 1 age cell in the JATS text reads `75.53([7.43)`, a malformed token. The SD of 7.43 matches the Results sentence, so the audit used it. The malformed token is not treated as a finding.

## Limitations & Scope of Verdict

The audit covers the JATS full text and its printed tables only. The raw HRS data, regression output and supplement were not available, and no regression was rerun. The gender p-value was recomputed from the printed counts with the chi-squared test named in the Methods: 0.3131, matching the printed 0.313. The CRP p-value was not sealed. A one-way comparison of the printed means, SDs and group sizes gives p of about 0.000004 against the printed 0.012, but the Methods name only t-tests for this three-group row, and the paper does not print how many participants had a CRP value, so the comparison is not deterministic. The star-level checks depend on an assumed Wald test, are approximate, and are not sealed. The findings are deterministic statements about printed numbers. They do not assess the reasons behind the printed values, and the verdict is provisional under the brief. The corrected values offered for chk-1 and chk-2 would need confirmation from the authors or the published article.
