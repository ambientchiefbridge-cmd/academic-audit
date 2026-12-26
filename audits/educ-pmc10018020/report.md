# Audit Report: The influence of parental awareness of the "Chinese double reduction" policy on junior high school students' extracurricular physical exercise

- Work ID: `educ-pmc10018020`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1516253`
- PMCID: `PMC10018020`
- Journal: as listed in the work metadata

## Target Work & Canonical Source Anchors

- `pmc_pmc10018020` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10018020&retmode=xml` (SHA-256: `b02188d5dea1b6aacaf1eb6028581ec91bd8160bb3314af99df02a3032f1a588`)

The article is a cross-sectional questionnaire study of junior high school students in China, collected from March to April 2022. The Methods state that 100 questionnaires were given to each grade of 9 junior middle schools, giving 2,700 distributed, 2,679 returned and 2,420 valid. The valid sample is 1,190 male and 1,230 female students, split into grades 7, 8 and 9 as 826, 913 and 681. The paper reports five descriptive and correlation tables, a main-effects table (Table 3), a bootstrap mediation table (Table 4) and a moderated-mediation table (Table 5). No supplementary files were present in the cached source, and no registration or retraction notice was found.

## Audited Claims & Verbatim Quotes

Quotes were taken from the cached JATS XML with the audit quote tool. The audited claims are: the Table 1 frequency, intensity and duration blocks (each summing to 2,420 with printed percentages); the recovery rate of 89.6%; the correlation star levels in Table 2; the beta, SE and p triples in the Table 3 main-effects columns; the Table 4 and Table 5 intervals; and the abstract and results-text estimates and intervals for the mediation paths. Each quoted passage is attached to the check in `proof.json` that tests it, and the examination inventory in that file lists every claim, with its status and the reason for any status other than pass.

## Deterministic Forensic Verification

The audit ran 10 sealed checks: 4 contingency checks (three Table 1 blocks and the recovery rate), 4 regression p-value checks (Table 3), 1 interval containment check (results text) and 1 comparison of the abstract with Table 3. The four contingency checks reproduce and are the substantive checks supporting the REPRODUCED_CLEAN minimum. The six failing checks are sealed as discrepancies.

For each Table 3 row, the kernel recomputes the two-sided p from the printed beta and SE across their rounding bounds, using a normal reference (the residual df are about 2,414 for the PARS model and 2,416 for the anxiety model, so the normal and t references agree to the printed precision). The text calls the criticality path significant and the attitude path nonsignificant.

The table does not say whether beta is standardized or how SE is scaled. A mix of a standardized beta with a raw-scale SE does not explain the rows. With the Table 2 standard deviations and n = 2,420, a raw-scale SE for the PARS model would be about 0.1 to 0.2, not 0.01 to 0.03. A standardized SE would be about 0.02 in every row; with that value the printed p values for criticality (0.04) and attitude (0.14) would follow, so the printed SEs may be the values that differ.

The abstract says "Criticality cognition and disruption cognition had a significant positive impact" with "(β = 0.24, p < 0.01; β = 0.04, p < 0.05)". Table 3 and the results text give 0.24 for disruption and 0.04 for criticality. The two coefficients are in the opposite order. The Table 3 novelty-to-PARS row (beta -0.04, SE 0.02, p 0.06) reproduces within its rounding range and is not a finding.

Several values were computed by hand rather than by the kernel: the Table 4 total, direct and indirect sums, and the SE-to-interval-width comparison for the bootstrap rows. These are listed in the inventory as hand-computed. Table 1 percentages were rechecked against 2,420 at two decimals; none rounds differently from the printed whole number.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values, derived values and figure values are kept apart here. All counts, percentages, betas, SEs and intervals are printed in the paper. Every p value in this report is derived from printed numbers, not printed by the paper, except where marked as printed.

For the criticality-to-PARS path, the printed beta 0.04 and SE 0.03 give t of 1.33 and a two-sided p of 0.18 at the point estimates. Across the rounding bounds the p lies between 0.07 and 0.32. The printed p of 0.04 is below that whole range. Correction methods only raise p, so none of them reproduces 0.04 here.

For the attitude-to-PARS path, the printed beta 0.03 and SE 0.01 give a two-sided p of 0.0027 at the point estimates, and 0.095 at the most conservative rounding bound. The printed p of 0.14 is above the whole range. A Bonferroni correction over the five PARS predictors would lift the printed novelty row from about 0.05 to about 0.23, while that row prints 0.06, so no single standard correction reproduces the table.

For the novelty-to-anxiety path, beta 0.01 and SE 0.05 give a two-sided p of 0.84 at the point estimates and between 0.74 and 0.93 across rounding. The printed 0.36 is below the range. The anxiety-to-PARS path, beta -0.07 and SE 0.01, gives a p near 3e-12, while the printed p is 0.01. The significance decision in both of these rows is unchanged.

For Table 2, the stage-disruption correlation (r = -0.065) gives a two-tailed p of 0.00138 at n = 2,420, which meets the two-star level as well as the printed one-star level (p < 0.05). The printed star is therefore true as defined and is not a mismatch.

The results-text total effect for criticality cognition is given as beta 0.10 with interval [0.03, 0.06]. Table 4 prints the same total effect as 0.10 with interval [0.02, 0.17], which contains the estimate. The text interval cannot contain its own estimate.

## Falsification Checks & Alternative Explanations

The correlation stars are read as two-tailed, since the paper names no tail convention. The regression p values are read as unadjusted, since the paper prints no correction. No benign alternative was found that reproduces the four Table 3 p values that fail. The rounding bounds of the printed beta and SE are the only tolerance applied; the kernel's half-unit rule was used, and it is at the printed precision of each number.

Not sealed, with reasons:

- Table 1 grade distribution: the paper prints X2 = 3.74 and p = 0.15. Under equal expected counts across grades the printed counts give X2 = 34.06 on 2 df (p below 0.0001, derived). The expected distribution and the test are not stated, so the statistic depends on an unstated choice and is not sealed.
- Table 2, stage with PARS (r = 0.040, no star): the two-tailed p at n = 2,420 is 0.049, and the rounding range runs from 0.046 to 0.052. The printed absence of a star cannot be decided from the printed value, so it is listed as inconclusive.
- Table 3 R2 = 0.16 and F = 147.80: the F test's degrees of freedom are not printed, and the predictor count for each block is not stated. The statistic was not tested.
- Table 5 bootstrap intervals are asymmetric by construction, so the SE-to-width comparison was not used as a test.
- The interaction beta 0.007 (SE 0.001, p < 0.01) appears in the results text without a table row. Its ratio (t = 7) is consistent with the printed p, but no model was checked.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML of the article as retrieved, with its tables, figure captions and text. No supplementary file was present, so no supplementary tables or model output were examined. The paper does not state the correlation n per pair or the residual df per regression, so the derived p values assume the printed valid n of 2,420 for every pair and a normal reference for the regressions. 

The verdict is FINDING_CONFIRMED on the Table 3 p values, the results-text interval and the order of two coefficients in the abstract. The verdict is limited to what the printed numbers can and cannot reproduce. It does not assess the validity of the scales, the sampling design, the causal reading of the mediation models, or the policy claims in the Discussion. The headline impact is marked unclear for one row, the criticality path, because the abstract reports that effect as significant and the printed beta and SE do not support it, while the printed p does. The other findings are marked as not affecting the headline: they leave the stated significance unchanged, or concern a covariate, an interval or the order of two values.
