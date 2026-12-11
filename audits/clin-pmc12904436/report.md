# Audit Report: Financing STI testing among men in China: A mixed-methods study of pay-it-forward monetary donations.

- Work ID: `clin-pmc12904436`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0342595`
- PMCID: `PMC12904436`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12904436` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12904436&retmode=xml` (SHA-256: `3e3899f57d19fb999a0bf46a4c94dfba729d3b3e96caa8169d3198e221e14c2e`)
- `ctgov_nct05723263` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05723263` (SHA-256: `0ea8d12ff097f7b033d7f27d9f028c928765fd8cbaaeb18ec8b806f0aaeaba80`)

The target is a secondary analysis of the pay-it-forward arm of the PIONEER randomized trial (NCT05723263). The paper reports 800 men in the pay-it-forward arm, of whom 718 completed both surveys, and 139 men who made a monetary donation (printed as 139/718, 19%). Table 1 splits the 718 into 579 non-donors and 139 donors. Table 4 splits the donors by donation size: 94 at or below 25 RMB and 45 above 25 RMB. All values in this report are either printed in the paper, derived by the arithmetic shown, or stated as read from the table text. No values were read from a figure image. The JATS full text was taken from the cached canonical source; table cells were transcribed from the table-wrap elements.

## Audited Claims & Verbatim Quotes

The audit tested the statistical columns of Table 1 and Table 4. Each quoted cell string below was extracted with `desk.py quote` and matches the cached JATS source.

1. Table 1, donation-obligation rows: the printed agree row is "Agree 647(82.63) 505(78.1) 142(92.2)". This is checked as chk_t1_obligation_margin.
2. Table 4, income groups (crude columns): the printed rows are "4968 ~ 8280 35 (37.2%) 8 (17.8%) 0.687 4.024 (0.19-2.52, p = .566)" and "33 (35.1%) 31 (68.9%) 4.11 3.89 (1.65-10.22, p = .002)". These are checked as chk_t4_income_mid_crude and chk_t4_income_high_crude.
3. Table 1 and Table 4 clinic type, sexual identity, marital status, age, and crude clinic OR: these are checked as clean controls (chk_t1_clinic_yates, chk_t1_msm_yates, chk_t1_marital_yates, chk_t1_age30_yates, chk_t4_clinic_crude).

The Methods sentence used as the falsification anchor reads: "Correlates of monetary donations were identified using logistic regression." The Methods do not name a chi-square variant, so each Table 1 test was matched against both the uncorrected and the Yates-corrected chi-square.

## Deterministic Forensic Verification

All eight checks were run with the `contingency` kernel. Counts are integers from the printed tables.

| Check | Printed value | Recomputed value (derived) | Verdict |
|---|---|---|---|
| chk_t1_obligation_margin | Donor subtotal implied by 142 at 92.2%; donor count 139 | Donor column sums to 154; 142/154 = 92.21% | CONTINGENCY_MARGIN_IMPOSSIBILITY |
| chk_t4_income_mid_crude | OR 0.687, p = .566 | OR 0.9905, p 0.987 (Wald), 1.00 (Yates, Fisher) | CONTINGENCY_MARGIN_IMPOSSIBILITY |
| chk_t4_income_high_crude | OR 4.11, p = .002 | OR 4.07, p 0.0048 to 0.0095 across variants | CONTINGENCY_MARGIN_IMPOSSIBILITY |
| chk_t1_clinic_yates | chi-square 5.43, p 0.02 | 5.433, p 0.0198 (Yates) | REPRODUCED_CLEAN |
| chk_t1_msm_yates | chi-square 3.12, p 0.077 | 3.124, p 0.0771 (Yates) | REPRODUCED_CLEAN |
| chk_t1_marital_yates | chi-square 1.52, p 0.217 | 1.521, p 0.2175 (Yates) | REPRODUCED_CLEAN |
| chk_t1_age30_yates | chi-square 3.54, p 0.06 | 3.536, p 0.0601 (Yates) | REPRODUCED_CLEAN |
| chk_t4_clinic_crude | OR 6.17 (2.84 to 13.44), p < .001 | OR 6.174 (2.836 to 13.441), chi-square p below 0.001 | REPRODUCED_CLEAN |

The three findings are provisional. Each rests on printed numbers that the arithmetic cannot reproduce, but the paper's text does not describe the denominators or the crude analysis that would reconcile them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two blocks that failed. In the Table 1 obligation block, the donor and non-donor subtotals (154 and 629, derived) are larger than the printed group sizes (139 and 579, printed). The printed percentages then match different denominators: 92.2% for 142 donors is reproduced only by 154 (derived), and 78.1% for 505 non-donors only by 647 (derived). The printed Table 1 percentages in the other factor rows are also computed over 783 respondents, which is why the text's 82.6% figure (647/783 = 82.63%, derived) differs from 647/718 = 90.11% (derived).

In Table 4, the crude odds ratios are not reproduced by the printed counts. Counts are integers, so the derived values carry no rounding slack. Printed rounding bands were computed for comparison: OR 0.687 covers [0.6865, 0.6875), OR 4.11 covers [4.105, 4.115), p = .566 covers [0.5655, 0.5665), and p = .002 covers [0.0015, 0.0025). No derived variant falls inside any of these bands. As a sensitivity check, holding all other cells fixed, an OR of 0.687 would require the reference-group count above 25 RMB to be between 8.644 and 8.657 (derived), and an OR of 4.11 would require it to be between 5.935 and 5.950 (derived). Neither interval contains an integer, so no single-cell correction reproduces the printed values.

The clean controls show the opposite pattern. The four Table 1 p-values match the Yates-corrected chi-square, and the uncorrected variant does not match any of them. The Table 4 clinic comparison reproduces the printed crude OR and its p below 0.001.

## Falsification Checks & Alternative Explanations

For the donation-obligation finding, the principal alternative is that these rows come from a different instrument or sample of 783 respondents. The paper does not say so. The printed header N of 718 and the donor count of 139 are used throughout the rest of Table 1 and the Results, so the rows as printed are not consistent with the header. The dash cell in the donor disagree column was read as zero. The donor subtotal exceeds 139 even without that cell (12 + 142 = 154, derived).

For the two Table 4 income findings, the principal alternative is that the crude columns were computed on a different analytic set or reference category. The paper names no such set. The group sizes in Table 4 sum to the Table 1 donor count (94 + 45 = 139), so no missing-data exclusion is visible in the printed counts. The adjusted columns were not recomputed, because the model covariates and the individual-level data are not available in full.

For the clean controls, the alternative is that the printed p-values come from a different test. This was checked: the uncorrected chi-square does not reproduce any of the four Table 1 p-values, and the Yates variant does. For the clinic comparison, the Fisher exact p (0.0179, derived) also rounds to the printed 0.02, so the printed value does not separate the Yates and Fisher variants.

Two further discrepancies were seen in the text and are not counted in the verdict. These are listed in the limitations.

## Limitations & Scope of Verdict

The audit covers the Table 1 2x2 comparisons, the Table 1 donation-obligation margins, and the crude columns of Table 4, recomputed from the printed integer counts. It does not cover the adjusted odds ratios, the logistic regression in Table 3, the qualitative interview material, or the supplementary data file (S4), which was not in the cached canonical source. The data availability statement says individual-level data are restricted by the approving ethics committees.

Discrepancies seen but not counted:
- The Results text gives a mean age of 35 years. Table 1 prints 36 plus or minus 13 overall.
- The age row prints t = 0.17 with P = 0.768. A two-sided p of 0.768 is not produced by t = 0.17 at any plausible degrees of freedom; across the rounding band of t (0.165 to 0.175) and df = 716, the derived two-sided p is 0.861 to 0.869. This was not counted because a transcription error in the printed t or P cannot be excluded, and the group means and SDs are rounded to whole years.
- In Table 2, 130 RMB = 18.40 USD and 26 RMB = 3.68 USD each imply 7.07 RMB per USD (derived), while 3,924.48 RMB = 539.471 USD implies 7.27 (derived).
- The interview section gives 79.73 USD from 27 interviewees with a mean of 3.80 USD. The mean implies 21 donors (79.73/3.80 = 20.98, derived), not 27.
- The HIV row of the prior-testing block prints chi-square 3.13 with P = 0.6798. This matches a chi-square with 5 degrees of freedom (derived p 0.680). The degrees of freedom are not stated.

The verdict is FINDING_CONFIRMED and is provisional. It concerns printed numbers that cannot be reproduced from the printed counts; it does not establish the reason for the difference. The clean controls are reported as verified recomputations of the stated statistics only.
