# Audit Report: I-CONECT intervention effects on weekly time spent outside the home and social contacts among socially isolated older adults

- Work ID: `clin-pmc11683118`
- Track: `clin`
- PMCID: `PMC11683118`
- Journal: Frontiers in Aging and Public Health (open access, CC BY)

## Target Work & Canonical Source Anchors

- `pmc_pmc11683118` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11683118&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The study is a randomized trial of an online conversation intervention (I-CONECT) in 154 socially isolated older adults with normal cognition (NC, n = 74) or mild cognitive impairment (MCI, n = 80). The Results text states that 154 participants were analysed out of 186 randomized, with 5,495 weekly observations. Outcomes were weekly time out of home and weekly contact with family and friends, analysed with linear and logistic mixed-effect models (Tables 2 to 4). Table 1 gives baseline characteristics by group. The audit tested the printed counts, percentages, group means and model statistics in the main text and tables. No supplementary file was found at precheck, and none was examined.

## Audited Claims & Verbatim Quotes

- Sample: "There were 68 (44.2%) participants in the intervention group, 111 (72.1%) female, 27 (17.5%) self-identified as African American and 80 (52.1%) had a diagnosis of MCI."
- Table 1 sex-female counts and percentages: control NC 33 (82.50%), control MCI 30 (65.22%), intervention NC 26 (76.24%), intervention MCI 22 (64.71%), with group sizes N = 40, 46, 34 and 34 in the column headers.
- Table 1 African American counts and percentages: 7 (17.50%), 10 (21.74%), 4 (11.76%), 6 (17.65%).
- Results: "mean age of 81.0 (SD = 4.5) years at baseline", with the four Table 1 age rows.
- Results: COVID-19 "was related to a decrease of 1.77 points/week" (B = -1.770, SE = 0.076) and, for family contact in the NC group, OR = 2.035, SE = 0.664, p = 0.025.
- Tables 2 to 4: coefficient, standard error or odds ratio, p-value and significance stars for the full sample and the NC and MCI subgroups.

## Deterministic Forensic Verification

The audit sealed 7 checks: 3 reproduce and 4 record a discrepancy.

Sealed checks:

- `chk-sex-female-block` (contingency). Three of the four printed percentages reproduce on their group sizes (82.50, 65.22 and 64.71 percent). The intervention NC cell prints 76.24 percent, but 26 of 34 is 76.47 percent (derived). No whole-number count over 34 gives 76.24 (derived: 25/34 = 73.53 and 26/34 = 76.47). The discrepancy is sealed.
- `chk-text-mci-share` (contingency). The text gives 80 with MCI as 52.1 percent of 154. The exact value is 80/154 = 51.95 percent (derived), which rounds to 51.9. No whole count out of 154 rounds to 52.1 (derived: 81/154 = 52.60). The count of 80 agrees with Table 1 and Table 2 (46 + 34 = 80, derived). The discrepancy is sealed.
- `chk-covid-b-text-table` (claim_consistency). The Results text gives the full-sample COVID-19 coefficient for time out of home as B = -1.770 ("a decrease of 1.77 points/week"). Table 2 prints -1.786 for the same row, with the same standard error of 0.076. The gap of 0.016 is not rounding. The discrepancy is sealed.
- `chk-covid-se-text-table` (claim_consistency). For family contact in the NC group, the Results text gives OR = 2.035, SE = 0.664, p = 0.025. Table 3 prints 2.035, 0.644 and 0.025. The table's standard error fits the printed p-value (derived p = 0.025), and the text's does not (derived p = 0.029). The discrepancy is sealed.
- `chk-race-african-american-block` (contingency). The four African American counts reproduce on their group sizes (17.50, 21.74, 11.76 and 17.65 percent, derived). They sum to 27, which matches the text. Reproduced.
- `chk-text-intervention-share` (contingency). 68/154 = 44.16 percent (derived), which rounds to the printed 44.2. The control N of 86 completes the partition. Reproduced.
- `chk-age-weighted-mean-conservation` (table_ratio_and_subgroup, raw mean). The n-weighted mean of the four printed age means is 81.012 (derived), which rounds to the printed 81.0. The pooled sample SD from the printed group means and SDs is 4.509 (derived), which rounds to the printed 4.5. Reproduced.

Rows run by hand and not sealed:

- Tables 2 to 4 p-values. All 81 printed p-values (27 linear-model rows and 54 odds-ratio rows, counting the full, NC and MCI blocks of Tables 2, 3 and 4) lie inside the rounding bounds of their printed coefficient and standard error or odds ratio and standard error, for every degree of freedom from 1 to the normal limit (derived; the odds-ratio standard errors were converted with the delta method, which is an approximation). Each significance star matches its p-value. The MCI interaction in Table 2 (B = 0.000, p = 0.960) is consistent because B = 0 lies within rounding. The mixed-model degrees of freedom are not stated, so no standalone check was sealed.
- Table 1 contact rows. Each printed percentage reproduces on a denominator smaller than its group size: 34/37, 39/45, 33/33 and 31/33 for family, and 31/37, 41/45 and 28/33 for friends (derived). These denominators are not printed, so the rows are not sealed.
- Table 1 continuous rows (education, time out of home and the other means and SDs). No overall value is printed in the text, so no conservation check runs.
- Bonferroni footnote (adjusted p = 0.016). The number of tests in the family is not stated, so the adjusted threshold cannot be recomputed.

Near-threshold rows reproduced: 52.1 in the MCI share is the discrepancy above; 44.2 (derived 44.16) and 17.65 (derived 17.647) are inside the half-unit tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two printed group sets. Table 1 group sizes (40, 46, 34 and 34) sum to the printed 154, and the Table 2 subgroup sizes (74 and 80) also sum to 154. For the sex-female cell, the printed percentage 76.24 would be reproduced by a count of 26 only over a denominator of about 34.1, which is not a group size (derived). For the MCI share, the printed 52.1 percent would require a denominator of about 153.5 (derived), which is not the total. In both cases the printed count and the printed percentage cannot both be correct as printed. For the two COVID-19 values, the text and table numbers differ in one or two digits, and the significance of each row is the same under either value. The sensitivity of the percentages is one cell (76.24 against 76.47, a difference of 0.23 percentage points) and one text figure (52.1 against 51.9, a difference of 0.2 percentage points).

## Falsification Checks & Alternative Explanations

- Alternative for the sex-female cell: the percentage uses a different group size. A 34-person group is the only size printed for that cell, and no integer size reproduces 76.24.
- Alternative for the MCI share: the text uses a different sample. The 154 analysed participants are printed as the total, and 52.1 percent is not reproduced by any whole count of that total.
- Alternative for the COVID-19 coefficient: the text describes another model. The text names the full sample, and the subgroup coefficients in Table 2 (-2.071 and -1.499) do not match it.
- Alternative for the COVID-19 standard error: the text describes another row. The odds ratio and p-value are identical in both places.
- Alternative for the contact rows: missing responses. The implied denominators are compatible with missing weekly answers, but the paper does not state them, so the rows are reported as untested.
- Alternative for the age check: missing values or a covariate-adjusted mean. The printed age rows carry no missing-data footnote, and the means are raw, so the conservation check applies. The result is consistent.

## Limitations & Scope of Verdict

The verdict covers the sealed checks only: four discrepancies (one table cell, one text percentage and two covariate values quoted in the text) and three reproductions. It does not establish that the trial's model results are correct; the p-values were checked for internal consistency only, and the mixed-model degrees of freedom and the Bonferroni family size are unstated. The supplementary material was not examined. The discrepancies are single printed values, and none is an intervention effect, so they are recorded as not affecting the headline results.
