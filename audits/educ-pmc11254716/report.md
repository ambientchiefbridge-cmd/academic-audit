# Audit Report: Association between indoor environmental risk factors and pneumonia among preschool children in Urumqi：A case-control study

- Work ID: `educ-pmc11254716`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2024.e33438`
- PMCID: `PMC11254716`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

- `pmc_pmc11254716` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11254716&retmode=xml` (SHA-256: `1bc97d39760634914f64ee786ab896abc43518060ac7abf8373fe69161b499b5`)

The paper is a case-control study of 1,522 preschool children diagnosed with pneumonia in Urumqi (December 2018 to December 2019) and 1,522 matched controls, with questionnaire data on housing, flooring, smoking and indoor dampness. The audited tables are Table 1 (birth and early-life factors by group), Table 2 (univariate indoor-environment factors by group, with chi-square P values) and Table 3 (multivariable model with odds ratios). The canonical text is the main-text JATS record. No supplementary files were present in the cached record, and the paper states that the datasets are available on request, which were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the printed control and pneumonia counts and percentages in Tables 1 and 2, the printed chi-square P values in both tables, the group sizes stated in the Methods and Results (1,522 cases and 1,522 controls), and the odds ratios, intervals and P values in Table 3 and the Abstract. The Methods state that "the chi-square test was applied for univariate analysis", which fixes the test used for the univariate P values. The printed chi-square statistics were compared with the uncorrected Pearson statistic computed from the printed counts; 27 of the 29 agree to two decimals, which identifies the uncorrected form as the one used. The other two differ by 0.01 in the second decimal and are listed below as unsealed.

The denominators used for the percentages are the group sizes given in the text: 1,522 pneumonia cases and 1,522 controls. The Table 2 size-of-house rows are the exception, where the printed percentages reproduce on the sums of the two printed counts in each row (1,427 controls and 1,496 pneumonia children), not on 1,522.

Two printed values fail the recalculation. In Table 2, the control-group "No" cell for purchase of new furniture during the mother's pregnancy prints 8738 (quoted as the printed cell), while the printed count 1,337 of 1,522 gives 87.8%. The flowering-plants row prints P = 0.22, while the printed counts give a Pearson chi-square P of 0.2148, which rounds to 0.21 at two decimals.

## Deterministic Forensic Verification

Sealed 32 contingency checks in total:

- chk-1 (FINDING, percentage): control "No" cell for purchase of new furniture during pregnancy, printed 8738 against 87.8 recomputed from 1,337 of 1,522; the pneumonia "No" sibling cell (1,322 of 1,522, printed 86.9) is in the same check and reproduces.
- chk-2 (FINDING, P value): flowering plants in home, printed P = 0.22 against 0.2148 recomputed from the 2 x 2 counts (chi-square, uncorrected).
- chk-3: all Table 1 category percentages (13 rows, both groups, 26 cells), each reproducing at one decimal.
- chk-4: all Table 2 category percentages (58 rows, both groups), excluding the failing row, reproducing at one decimal; the size-of-house denominators are bound as the sum of the two printed counts in each row.
- chk-5 to chk-32: one chi-square P value check per printed block, 28 blocks in total (6 in Table 1 and 22 in Table 2 apart from the flowering-plants block). Each was run with the uncorrected chi-square test and each printed P value reproduces at two decimals or as P < 0.01.

Rows run: 13 Table 1 category rows and 58 Table 2 category rows, giving 142 percentage cells and 29 P values. Sealed: 32 checks, of which 2 are findings and 30 reproduce. Substantive checks counted for REPRODUCED_CLEAN: the percentage checks and the P-value checks, not the count-only sums.

Leads script: three leads were reported for the text numbers 19.4%, 34.0% and 46.6% against a denominator of 1,522, with an en-dash age range read as a number. Each reproduces on 1,522 (296/1,522 = 19.4%, 517/1,522 = 34.0%, 709/1,522 = 46.6%), so these leads are false positives and are not sealed.

Table 3 was rechecked by hand. Each Wald statistic, P value and interval was recomputed from the printed beta and standard error, with the odds ratio taken as the exponential of beta. The printed Wald statistics, odds ratios and intervals fall within the rounding bounds implied by the two-decimal beta and standard error. Two P values do not follow from the Wald statistic printed beside them, and they are listed below. The intervals were not sealed, because the kernel needs a beta-scale interval and the table prints exponentiated values.

Discrepancies seen but not sealed, with the reason for each:

- Table 2 chi-square statistics. Fresh air filters prints 12.98, and the counts give 12.975 (12.9749), which rounds to 12.97. Dampness when the child was aged 0-1 years prints 1.90, and the counts give 1.8945, which rounds to 1.89. The contingency kernel has no input for a printed chi-square statistic. The P values printed for both rows reproduce.
- Table 3 P values. Seaweed mud prints Wald 1.15 with P = 0.29, but 1.15 on one degree of freedom gives 0.284. The "Others" wall-surface row prints Wald 0.59 with P = 0.45, but 0.59 gives 0.442. The table does not print the degrees of freedom, so the kernel input cannot be bound.
- Results: "nine variables emerged as significantly associated". Table 3 prints ten rows with P below 0.05, including premature labour (beta -0.40, P = 0.02, OR 0.67), which the text never names. Composite flooring, listed in the Results, has printed P = 0.05. The count and the list do not match the printed table; the mismatch is stated, not sealed, because the sentence is a count claim and no single kernel mode tests it.
- Results: 1,342 (88.2%) Han children and 180 (11.8%) other children are said to be "across both groups". The two counts sum to 1,522, the size of one group, and the percentages reproduce on 1,522, so the wording does not match the printed numbers.
- One passage names "laminate flooring" (OR 1.31, CI 1.01-1.72); a second passage and Table 3 name the same numbers as composite flooring. The numbers match; the label does not.
- Results: "gestational period" is named as a significant univariate difference, but Table 1 has no gestational-period row; the nearest row is premature labour.
- Table 2 size of house: the Participant paragraph states that inclusion required complete information, but 95 control and 26 pneumonia children are missing from the printed rows (1,427 and 1,496 sum totals). The printed percentages reproduce on those sums. The missing counts are not stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed count of 1,337 and the printed pneumonia-group count of 1,322 both sit in the same row, and the two Yes rows (185 and 200) sum with them to the group totals of 1,522 in each column. The printed value 8738 has no decimal point and cannot be a percentage in this table. Read as 87.8, it matches 1,337 of 1,522 (87.84%). The reading is an inference from the counts; the source does not print 87.8.

For chk-2, the printed chi-square of 1.54 is consistent with the counts (computed 1.5385). Taking the rounding interval of the printed chi-square, 1.535 to 1.545, gives a P between 0.2139 and 0.2154. P reaches 0.215, the lower bound for printing 0.22, only at a chi-square of about 1.5374 or below, and the counts give 1.5385, which lies above that threshold. The printed P of 0.22 therefore does not follow from the printed counts; the counts give 0.21.

## Falsification Checks & Alternative Explanations

For chk-2 the alternative tests were run, as required. Pearson chi-square (uncorrected, the test named in the Methods) gives P = 0.2148; the likelihood-ratio (G) test gives P = 0.2148; the Yates-corrected chi-square gives P = 0.2305; and Fisher's exact test gives P = 0.2305. Only the Pearson test was named in the Methods, and it is the test whose printed chi-square matches the counts. None of the alternatives rounds to 0.22 at two decimals, so no benign alternative clears the check.

For chk-1 the alternative denominators were considered. The block sum (185 + 1,337 = 1,522) equals the group total, and gives 87.8%. The printed string 8738 has no decimal point, so no denominator reproduces it at the printed one-decimal precision; there is no benign alternative.

For the size-of-house rows the alternative denominator of 1,522 was run and does not reproduce the printed percentages (351 of 1,522 is 23.1%, not 24.6%). The block-sum denominator reproduces every printed value and is the one used in chk-4. The missing 95 and 26 children are not accounted for in the printed text, which is why that row is listed as unsealed text rather than as a finding.

The Table 3 model is described as "conditional logistic regression" in the Methods and "multivariate logistic regression" in the caption. The matched design is consistent with conditional estimation, and the Table 3 values were not tested against a model specification, so the label difference is recorded and not treated as a numeric finding.

## Limitations & Scope of Verdict

The audit used the cached main-text JATS and the cached PubMed record. No supplementary files, data files or figure images were present, and the raw data are not public. Every test here is run from the printed counts and the statistics printed in the tables; no individual-level data were available.

The Table 3 regression values were not sealed (see above). The chi-square statistics were not bound as kernel inputs, so they are reported as a hand check at two decimals, with two misses of 0.01.

Two findings are reported, both in Table 2 and neither in the headline associations of the Abstract. The verdict covers the printed tables and the stated sample sizes; it does not test the model specification, the choice of covariates, or the causal reading of the associations.
