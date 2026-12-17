# Audit Report: The impact of a family skills training intervention among Burmese migrant families in Thailand: A randomized controlled trial.

- Work ID: `appl-pmc5369700`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0172611`
- PMCID: `PMC5369700`
- Journal: PLoS ONE (2017)

## Target Work & Canonical Source Anchors

The audited article reports a parallel-group randomized trial of the Happy Families parenting and family skills intervention, delivered to Burmese migrant families near Mae Sot, Thailand, against a waitlist control. The printed sample is 479 families, with 479 index children and 513 caregivers, drawn from 20 communities. Families were randomized 1:1 within community. The canonical source is the PMC JATS XML (source id `pmc_pmc5369700`, SHA-256 `b3749e5a1efeb92b5646ab2e9e1a4419ccbbd6a2c3336b6159c72a34a9185c4f`). The trial registry entry used for context is ClinicalTrials.gov NCT01668992 (source id `ctgov_nct01668992`, SHA-256 `9c970fb00768b77a1951c4e4fb78b6fd82511fb7c102249a05e4f4f5153a069e`).

The printed analysis method is a difference-in-differences linear regression with community-clustered robust standard errors, multiple imputation for the 13.6% of follow-up outcomes that were missing, and outcomes reported as standardized effect sizes. Tables 4 and 5 report each treatment effect as beta (SE), a 95% confidence interval, and a p-value. Figure 1 (the CONSORT diagram) was not used, and no value in this audit was read from a figure image. Every number in this report is either printed in the article (Tables 2 to 5 or the text) or derived by the arithmetic stated below.

## Audited Claims & Verbatim Quotes

The quotes below were extracted with `desk.py quote` and are verbatim from the JATS XML, with table cells flattened by the XML export.

- Table 4 (child report), overall relationship quality: "0.43 *** (0.10) 0.23, 0.62 <0.001"
- Table 4 (child report), family cohesion: "0.36 *** (0.10) 0.16, 0.55 <0.001"
- Table 4 (child report), warmth/affection: "0.26 * (0.10) 0.06, 0.46 0.010"
- Table 4 (child report), negative family interactions: "-0.24 * (0.11) -0.45, -0.03 0.026"
- Table 5 (caregiver report), overall relationship quality: "0.40 *** (0.10) 0.21, 0.58 <0.001"
- Table 5 (caregiver report), negative relationship quality: "-0.37 *** (0.10) -0.56, -0.17 <0.001"
- Table 5 (caregiver report), negative family interactions: "-0.30 ** (0.11) -0.51, -0.09 0.004"
- Methods (Data analysis): "Models used clustered robust standard errors at the community level, and caregiver-reported outcomes were clustered at the family level to account for households"
- Results (paragraph 1): "Most children (71%) lived with both biological parents." This sentence is compared with Table 3 in section 4.

The notes to Tables 4 and 5 say that all outcome variables were standardized to a mean of 0 and a standard deviation of 1. The printed baseline and endline means (for example 1.65 and 0.54 for the child-report overall relationship quality control group) are not on that scale. This is a labeling inconsistency. It is recorded here and was not counted.

## Deterministic Forensic Verification

Rows run: 18 treatment-effect rows, nine in Table 4 and nine in Table 5. For each row I recomputed z = beta / SE, a two-sided normal p-value, and the interval beta plus or minus 1.96 times SE. For each row I also tested whether any (beta, SE) pair within the half-unit rounding interval of the printed values reproduces the printed CI and p-value. Rows sealed: 7.

Sealed checks (regression_consistency, ci_level 0.95, with beta, SE and printed CI). Values are printed unless marked derived.

| Check | Printed beta (SE) | Printed 95% CI | Derived z | Derived p | Printed p |
|---|---|---|---|---|---|
| Table 4 child, overall relationship quality | 0.43 (0.10) | 0.23, 0.62 | 4.30 | 0.00002 | <0.001 |
| Table 4 child, family cohesion | 0.36 (0.10) | 0.16, 0.55 | 3.60 | 0.0003 | <0.001 |
| Table 4 child, warmth/affection | 0.26 (0.10) | 0.06, 0.46 | 2.60 | 0.009 | 0.010 |
| Table 4 child, negative family interactions | -0.24 (0.11) | -0.45, -0.03 | -2.18 | 0.029 | 0.026 |
| Table 5 caregiver, overall relationship quality | 0.40 (0.10) | 0.21, 0.58 | 4.00 | 0.00006 | <0.001 |
| Table 5 caregiver, negative relationship quality | -0.37 (0.10) | -0.56, -0.17 | -3.70 | 0.0002 | <0.001 |
| Table 5 caregiver, negative family interactions | -0.30 (0.11) | -0.51, -0.09 | -2.73 | 0.006 | 0.004 |

For all seven rows, a grid over the rounding intervals of the printed beta and SE finds values whose derived CI bounds and derived p-value both round to the printed CI and p. The derived bounds computed from the rounded beta and SE alone differ from the printed bounds by up to 0.006, which is why the grid check was used. The derived p-values are normal approximations. The article does not print the degrees of freedom for its clustered and multiply imputed estimates, so a t-based p-value would differ.

Rows ran but not sealed (11). Table 4: negative relationship quality, negative discipline (Discipline Interview), positive discipline, discipline (MICS), and family communication. Table 5: parent-child warmth, family communication, negative discipline, positive discipline, discipline (MICS), and family cohesion. Each of these has a printed value that does not reproduce under rounding, or sits at the edge of the rounding interval. Section 3 of the counterfactual analysis and section 4 of the falsification checks list them.

Table 2 and Table 3 count reconciliation. I ran the count sums and printed-percentage checks on every categorical split of Table 2 (sex, ethnicity, religion, marital status, education, employment, legal status) and of Table 3 (sex, school enrollment, living with both parents). Sex, marital status, education, employment, and the Table 3 splits reconcile. Ethnicity (Other) and legal status do not reconcile. Because sibling splits fail, no table-count conservation check was counted, as the audit rules require. The income mean (5022 Thai baht, full sample) is consistent with the arm means (4644 and 5401) only under one unprinted arm-size assignment, so it was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The non-sealed discrepancies were examined to see which printed cell would reproduce the rest of its row. These are derived values, not findings.

1. Table 4, negative relationship quality. The printed SE is 0.21. With that SE the interval would be -0.63 to 0.19, not the printed -0.41 to -0.03. The printed CI and the printed p of 0.025 both reproduce with an SE near 0.097 to 0.10, which indicates that the SE cell is the discrepant one.
2. Table 5, parent-child warmth. The printed SE is 0.14, which gives z = 1.79 and p = 0.074 against the printed 0.017. The printed CI and p reproduce with an SE near 0.105.
3. Table 5, family communication. The printed beta is 0.19, but the printed CI midpoint is 0.17. A beta of 0.17 with SE 0.11 gives p = 0.12, matching the printed value, whereas 0.19 gives p = 0.08.
4. Table 4, negative discipline. The printed p of 0.455 is about 0.37 from beta -0.09 and SE 0.10. Both values are non-significant, so the significance decision is unchanged.
5. Table 5, negative discipline. The printed beta of -0.39 sits 0.01 from the printed CI midpoint of -0.38. A beta of -0.38 with SE 0.09 reproduces the printed CI.

None of these counterfactuals changes a sealed row, because each sealed row's printed beta, SE, CI and p are mutually consistent without any substitution.

## Falsification Checks & Alternative Explanations

- Clustering and imputation. Standard errors are clustered at 20 communities, and follow-up outcomes were multiply imputed. Degrees of freedom and pooling rules are not printed. Unprinted df or Rubin pooling could move p-values by the amounts seen in rows 4 and 5 above. This is recorded as an alternative explanation for the p-value differences. It is not a finding.
- Registration timing. The trial registration (NCT01668992) records a study start of 2011-09 and a first submission on 2012-08-16, 350 days after the start. The article discloses that the registration post-dates the trial start because of an administrative error. This is disclosed and was not counted.
- Table 3 versus text. The Results sentence reads "Most children (71%) lived with both biological parents." Table 3 prints 33 (7%) for the row "Child w/both parents?". The row is internally consistent: 18 + 15 = 33, and the printed percentages 8 and 6 match 18 of 239 and 15 of 240 under rounding. The article alone does not show which statement is wrong. This is a text-table discrepancy. It is recorded and not counted.
- Table 2 percentages. Ethnicity: Other is 25 in the full sample but 13 + 13 = 26 across the arms. The full-sample ethnicity rows sum to 512, not 513. Legal status: the full sample prints 375 (73%), but the arm counts 173 and 182 sum to 355, and no missing-category row is printed. Religion: the Tx-arm percentages for Islam (19 printed as 3%) and Christianity (7 printed as 7%) appear swapped, because 19/256 is 7.4% and 7/256 is 2.7%. Control arm: Karen (50 printed as 20%), Christianity and High school (9 each printed as 3%) do not reproduce under control N = 257. Full sample: Primary school (260 printed as 50%) and Middle school (65 printed as 12%) follow truncation rather than rounding. No single control denominator reproduces every printed percentage. These are single-cell, undisclosed-category, and truncation patterns and were not counted.
- Table 4 and Table 5 notes. The notes say outcomes were standardized, but the printed means and SDs are on the raw item scale. This does not affect the recomputation, because the recomputation uses only the printed betas, SEs and CIs.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the seven sealed rows. Each sealed row was checked for internal consistency among its printed beta, SE, CI and p-value, using normal approximations. It does not verify the trial analysis itself. The article has no data deposit (the data-deposit field is empty), no analysis code, and five supplementary files listed in the JATS (s001 to s005) that were not retrieved or parsed. The sealed checks do not test randomization, attrition, the imputation model, or the choice of covariates. The verdict also does not extend to the 11 rows that ran but were not sealed, or to the table and text discrepancies listed in section 3 and section 4, which are reported for the reader's review and were not counted under the audit rules. No statement in this report concerns intent. All findings are limited to printed numbers and their arithmetic.