# Audit Report: Mapping ICD-10 and ICD-10-CM Codes to Phecodes: Workflow Development and Initial Evaluation

- Work ID: `psyc-pmc6911227`
- Track: `psych-behavior`
- DOI: `10.2196/14325`
- Journal: JMIR Medical Informatics (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6911227` (`jats_xml`): cached full-text JATS record for PMC6911227, with the DOI 10.2196/14325 and the title of the work in the cached priority profile. The JATS record was used for all quotations; the PDF was not used.

The paper describes beta maps that translate ICD-10 and ICD-10-CM diagnosis codes into phecodes, which are groupings of codes used in phenome-wide association studies (PheWAS). It reports coverage counts for two health systems (Vanderbilt University Medical Center, VUMC, for ICD-10-CM, and UK Biobank, UKBB, for ICD-10), a reproducibility analysis of four chronic phenotypes and one acute negative-control phenotype in a cohort of 357,728 patients, and a PheWAS of one genetic variant (rs10455872) run with both the ICD-9-CM and the ICD-10-CM maps. The numerical content is two data tables, a set of odds ratios with 95% confidence intervals in the results, and several counts in the methods and results text.

## Audited Claims & Verbatim Quotes

Table 1 prints, for each of two sites, unique codes and instances with mapped counts and percentages. The quoted rows include "Unique codes mapped, n (%) 82,303 (87.37) 9,060 (75.33)" and "Unique codes mapped, n (%) 34,793 (94.40) 5,823 (93.24)", and "Instances mapped to phecodes, n (%) 17,658,470 (89.72) 4,279,544 (83.68)".

Table 2 prints, for five phenotypes, the number of ICD-9-CM cases and the number of those who were also ICD-10-CM cases with a percentage, for example "49,468 (75.85)" for hypertension and "273 (8.01)" for intestinal infection.

The PheWAS odds ratios are quoted from the results as "coronary atherosclerosis (ICD-9-CM: P <.001; odds ratio [OR] 1.60 [95% CI 1.43-1.80] vs ICD-10-CM: P <.001, OR 1.60 [95% CI 1.43-1.80])" and "chronic ischemic heart disease (ICD-9-CM: P <.001; OR 1.56, [95% CI 1.35-1.79] vs ICD-10-CM: P <.001, OR 1.47 [95% CI 1.22-1.77])".

Text counts audited by hand: "82,303 (87.37%)" of ICD-10-CM codes, "7881 (8.37%)" with more than one phecode, "289 (2.40%)" of ICD-10 codes with more than one phecode, "1570/1866" phecodes (84.14%), "197,109/357,728" females (55.10%), and the unmapped-code counts "2065", "1395" and "670".

## Deterministic Forensic Verification

Rows run and sealed. Table 1: six printed percentages, all in one `contingency` check (chk-1). Table 2: five printed percentages, all in one `contingency` check (chk-2). PheWAS odds ratios: three distinct intervals run with `log_ratio_ci_midpoint` (chk-3 to chk-5). The ICD-10-CM coronary ratio prints the same value and interval as the ICD-9-CM coronary ratio in the same sentence, so it was checked by hand and not run as a separate check. Rows run: 15 (six in Table 1, five in Table 2, four odds-ratio rows). Rows passing: 15. Rows sealed: 14 in five checks (chk-1 to chk-5); the one duplicate row is recorded in the inventory. Every percentage was also recomputed from its own counts: Table 1 reproduces at two decimals (for example 82,303/94,201 = 87.37), Table 2 at the printed precision (49,468/65,216 = 75.85; 36,187/51,187 = 70.7). The quoted odds ratios have geometric midpoints of 1.6044, 1.5545, 1.4695 (and 1.6044 for the duplicate ICD-10-CM coronary value), which agree with the printed values 1.60, 1.56, 1.47 and 1.60 within the half-unit rounding of the ratio at two decimals. The Wald p values implied by the printed intervals are 1.2e-15, 6.5e-10 and 4.9e-5 (and 1.2e-15 for the duplicate value), all below the printed P < .001.

Not sealed, with reasons. First, the two method counts in the text, 515 codes mapped directly and 82,287 mapped indirectly, sum to 82,802. The printed union of ICD-10-CM codes mapped is 82,303, a difference of 499. The text does not state whether the direct and indirect sets are disjoint, so the sum cannot be tested as a partition; the implied overlap of at least 499 codes is not reported. Second, the sentence "287 (59.2%) of the unmapped ICD-10-CM codes represented external causes" has no printed denominator. Against 670 codes remaining after exclusion it is 42.8%; against 2,065 unmapped codes it is 13.9%. Only a base of 485 reproduces 59.2%, and 485 is not printed. Under the rule for results that depend on an unstated denominator, the sentence is listed here with both values rather than sealed. Third, the count-only sum 2,065 = 1,395 + 670 is internally consistent and was not sealed, because count-only sums are not substantive on their own.

Statements checked and not tested. The genotype percentages 86.7, 12.8 and 0.5 sum to 100.0, but no genotype counts are printed for the 13,900 participants, so they cannot be recomputed. The review of 30 patients lists reasons for non-identification (8, 10 and 2 patients) introduced by "included"; the list is not stated to be complete, so the 20 listed patients are not expected to make up the 30 reviewed. The 357,728-patient cohort is the same figure in the selection and analysis sentences. The claim that the reproducibility percentages fall in 70 to 75% is consistent with 70.7 to 76.3 for the four chronic phenotypes, and the acute phenotype at 8.01% matches the "<10%" statement.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism tested is whether the printed percentages and odds ratios follow from the printed counts and intervals. For Table 1 and Table 2, each printed percentage is the printed count divided by the printed denominator, rounded to the printed decimals. Each printed percentage is sensitive to its denominator, and the printed denominators reproduce every printed percentage at its printed precision. For the odds ratios, the geometric midpoint of the printed interval reproduces the printed ratio at two decimals, so the ratio is the symmetric-interval estimate the interval implies. For the unstated-denominator sentence, the only counterfactual base that reproduces 59.2% is 485; the two printed bases (670 and 2,065) do not, and the audit does not assume either.

## Falsification Checks & Alternative Explanations

The alternative explanation for the Table 1 and Table 2 percentages is a different denominator, for example the number of codes with at least one phenotype in a block. The table labels print the denominator directly, and each printed percentage reproduces from that printed denominator, so no alternative is needed. The odds-ratio checks used the methods statement that the PheWAS used binary logistic regression adjusted for age, sex and race; the printed p values are consistent with the printed intervals under a Wald test on the log scale. For the 59.2% sentence, the benign alternative (a denominator of 485) was not printed and therefore cannot be confirmed from the paper, which is why the sentence is unsealed. For the 499-code gap, the benign alternative is that the direct and indirect sets overlap; the overlap is consistent with the numbers but is not stated, so it is reported rather than treated as resolved.

Consistency checks that reproduced: the text's "ICD-10-CM codes mapped" figure of 82,303 equals the table's figure; the text's 34,793 and 5,823 equal the table's used-code mapped counts; the text's 17,658,470 and 4,279,544 equal the table's instance counts.

## Limitations & Scope of Verdict

This audit used the cached full-text record. The supplementary appendix (30 patient-record reviews) was not retrieved, and the PheWAS figure images were not read, so no value was taken from a figure. The audit checks arithmetic and internal consistency of printed numbers. It does not check the clinical validity of the phecode mappings, the choice of GEMS or UMLS mapping resources, or the UK Biobank and VUMC cohort definitions. The verdict REPRODUCED_CLEAN refers to the six sealed checks. The two unsealed statements are not counted as confirmed or refuted; they are listed for the reader to resolve against the full publication.
