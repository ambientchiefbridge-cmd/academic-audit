# Audit Report: Consolidation Therapy Based on Mutation Clearance in Acute Myeloid Leukemia.

- Work ID: `clin-pmc13600664`
- Track: `clinical-trials`
- DOI: `10.1056/evidoa2500352`
- PMCID: `PMC13600664`
- Journal: NEJM evidence

## Target Work & Canonical Source Anchors

- `pmc_pmc13600664` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13600664&retmode=xml` (SHA-256: `41d60ded3050c47ca4fdbd16058362876f3e207639cfa534fc0a3dcbf24f3404`)
- `ctgov_nct02756962` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02756962` (SHA-256: `3ef67e4cd4dd39f93d46e7777445b74f49352778dc6b085f97c1617e5c97bd1c`)

The study is a phase II, multicenter, single-group trial in adults 18 to 60 years with de novo intermediate-risk or favorable-risk acute myeloid leukemia in first complete remission. Patients were assigned to high-dose cytarabine consolidation (Clearance Cohort) when all leukemia-associated mutations cleared below a variant allele frequency of 2.5 percent, and to a transplant-oriented pathway (Persistence Cohort) otherwise. The text reports 100 evaluable patients: 33 intermediate-risk and 18 favorable-risk in the Clearance Cohort, and 34 intermediate-risk and 15 favorable-risk in the Persistence Cohort. The primary comparison is relapse-free survival of the intermediate-risk Clearance Cohort against published historical cohorts, reported with a P value of 0.015 against a prespecified threshold of 0.01. The Figure 1 screening counts and the survival curves were not recomputable from the text and tables in the cached source. The ClinicalTrials.gov record was cached but was not compared field by field in this audit.

## Audited Claims & Verbatim Quotes

The audited printed values are the Table 1 counts and percentages for all cohorts, and the Results sentence that gives the median number of leukemia-associated mutations per patient. Table 1 prints 26 count rows across sex, race, NPM1 and FLT3-ITD status, cytogenetics, ELN 2022 risk, and recurrently mutated genes, each with a column denominator of 33, 34, 18, 15 and 100. The Results text states: "WES performed on the presentation samples identified a median of 30 LAMs across all patients". The same population is given in Table 1 as "Total leukemia-associated mutations (LAMs) by WES (median, range) 28 (6–78) 33 (3–93) 30 (13–88) 34 (12–62) 33 (3–93)". The Methods state the median only as "median ~30 LAMs/patient".

Three Table 1 cells are quoted in their own checks. The Favorable-Risk Persistence Cohort race row reads "Non-Hispanic Caucasian 29 (88) 30 (88) 18 (100) 13 (86) 90 (90)". The All Treated cytogenetics row reads "Other intermediate abnormalities § 10 (30) 12 (35) 0 (0) 0 (0) 22 (100)". The gene row reads "RUNX1 2 (3) 0 (0) 0 (0) 0 (0) 2 (2)". The Methods sentence used as the falsification anchor for the reproduced checks is "We registered 107 patients for the study, of whom 100 were evaluable (67 intermediate- and 33 favorable-risk)."

## Deterministic Forensic Verification

Table 1 was tested as a set of count blocks. Each percentage was recomputed as count divided by the column denominator and rounded half-up to zero decimals, and each block's counts were summed to the column denominator where the block is a partition. Every block's column sums reproduce the denominators 33, 34, 18, 15 and 100 exactly. Across all blocks, 26 rows and 130 cells were run through the contingency check. Of the 130 cells, 127 reproduce exactly and 3 do not. The 23 rows that reproduce are sealed in six checks (sex 2 rows, race 4 rows, NPM1 and FLT3-ITD 4 rows, cytogenetics normal karyotype 1 row, ELN 2022 risk 3 rows, genes 9 rows); each of the 3 failing rows is sealed as its own check. The gene block is not a partition, so it carries no column totals. Block sums for sex, NPM1 and FLT3-ITD, cytogenetics and ELN 2022 risk each total 33, 34, 18, 15 and 100 exactly.

The failing cells are as follows. The Favorable-Risk Persistence race cell is 13 of 15, which is 86.67 percent, printed as 86; it rounds to 87. The All Treated cytogenetics cell is 22 of 100, which is 22.00 percent, printed as 100; the printed Normal karyotype count of 78 and this count of 22 sum to the All Treated column total of 100. The Intermediate-Risk Clearance gene cell is 2 of 33, which is 6.06 percent, printed as 3; 2 of 33 also matches the All Treated total of 2 for this gene. A separate claim check compares the Results median of 30 mutations per patient with the Table 1 median of 33 for the same 100 patients; both cite the same range of 3 to 93, and the gap of 3 exceeds the combined half-unit tolerance of 1 at zero decimals.

The text sentences that report percentages were also checked by hand. Relapse of 15 of 33 is 45.45 percent, printed 45. Transplant of 10 of 15 is 66.7 percent, printed 67. Of the 34 intermediate-risk Persistence Cohort patients, 22 (64.7 percent, printed 65) received alloHCT in CR1, and 8 of 12 (66.7 percent) received at least two HiDAC cycles. Flow cytometry was run on 97 of 100 patients, and 51 plus 46 sums to 97. These values reproduce and are not sealed as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the race cell, the printed value 86 is not reached by any whole-number denominator with a count of 13: 13 divided by d rounds to 86 only for d between 15.03 and 15.20, and no whole number lies in that range. The computed value 86.67 therefore cannot be reconciled with the printed 86 by any rounding rule applied to the printed inputs. Half-up and half-even rounding both give 87.

For the cytogenetics cell, the printed count 22 and denominator 100 are exact integers, so no rounding bound applies. The computed value is 22.00 and the printed value is 100, a difference of 78 percentage points. The printed Normal karyotype count of 78 plus this count of 22 gives 100 (derived), so the count column is internally consistent and the percentage cell is the one that differs.

For the gene cell, a count of 2 over a denominator of 33 gives 6.06 percent. A whole-number denominator that would print 3 from a count of 2 lies between 58 and 80, and none of these is the cohort size printed in the column header. A count of 1 would print 3 (1 divided by 33 is 3.03 percent), but the All Treated column prints 2 for this gene, and its other cells sum to 2. The count and the percentage therefore cannot both be correct for this column.

For the median, the text value 30 and the table value 33 are both integers. Each could differ from the true median by at most 0.5, so two correct roundings can differ by at most 1. The printed gap is 3 (derived). Neither number is adjusted or weighted, so no covariate method explains the gap.

## Falsification Checks & Alternative Explanations

The three failing cells were each rerun under the alternatives that the paper does not rule out. For the race cell, alternative denominators were tested: no whole number gives 86 from a count of 13, so the only alternative is a different count, which the row total of 90 and the other cells do not support. The printed column percentages 7, 86 and 7 add to 100, while 7, 87 and 7 add to 101, so the cell may have been adjusted to make the column total 100; no footnote states this. Cutting off decimals would also give 86, but the same row prints 29 of 33 (87.88) as 88. For the cytogenetics cell, the paper's footnotes mark the karyotype categories with symbols for fewer than 20 metaphases or inadequate samples, but they do not describe a missing-data denominator for the All Treated column; the footnote-explained exclusions concern only a few patients and cannot make a 22 of 100 count read as 100 percent. For the gene cell, a count of 1 and a denominator of 33 both reproduce 3 percent, so the count alone cannot be determined from the printed table; this is stated in the check.

The text-table median was tested against the alternative that the two values come from different counting rules. The Figure 2 legend describes its top panel as LAMs identified by whole-exome sequencing, with nonsynonymous mutations included, which is the same description as the Table 1 row, so the definitions do not explain the gap. The text cites supplementary Tables S1 and S3 for this sentence; those tables were not retrieved, so it is not known whether they define the median differently. This uncertainty is stated in the check and the check is sealed on the printed values.

Sections of the paper that were not treated as kernel checks: the log-rank and restricted mean survival time P value of 0.015, the 2-year RFS and OS estimates with confidence intervals, and the median RFS and OS values. Each depends on patient-level data or on supplementary tables that were not retrieved. The Results text contains the phrase "2 died from nonrelapse causes (XX, YY)", which prints placeholder letters where names or causes would appear. This is a printed-text issue and does not bear on any count.

## Limitations & Scope of Verdict

This verdict covers the cached full text of PMC13600664 and Table 1. It does not cover the supplementary tables S1 to S7, the survival figures, Figure 1 screening counts, or patient-level data, none of which were retrieved. The Figure 1 caption lists 3, 2 and 5 patients as physician-discretion screen failures. They belong to the 364 screened patients and have no printed total, so no sum check applies.

The survival comparison, which is the paper's primary result, was not recomputed. The P value of 0.015 depends on a restricted mean survival time calculation and on historical patient-level data that are not in the cached source. No claim about the survival result is made in this verdict.

The three failing cells and the median mismatch are sealed as kernel-verified printed-value defects with the severity tiers and headline impact stated in each check. None of them is used in the survival comparison. The bundle seals 10 checks in total: six passing Table 1 block checks, three failing cell checks, and one text-against-table claim check. The verdict is FINDING_CONFIRMED because the kernel checks sealed here fail on printed values.
