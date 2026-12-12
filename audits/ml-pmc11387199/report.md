# Audit Report: Comprehensive molecular profiling of multiple myeloma identifies refined copy number and expression subtypes.

- Work ID: `ml-pmc11387199`
- Track: `ml-compbio`
- DOI: `10.1038/s41588-024-01853-0`
- PMCID: `PMC11387199`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

The target is a 2024 Nature Genetics article that reports molecular profiling of baseline samples from the Multiple Myeloma Research Foundation CoMMpass study (NCT01454297). The audited full text is the JATS XML record `pmc_pmc11387199`. The source snapshot records the following anchors, which pin the retrieved text to a fixed hash:

- `pmc_pmc11387199` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11387199&retmode=xml` (SHA-256: `f58d72228baf1dea2afe15dd74337d65b60e95a0db13f28e717c3b154a36aa3e`)
- `ctgov_nct01454297` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01454297` (SHA-256: `a5ece375c38f6a82a0ae3ad5ad6ac02552f878c8e015dddf52e4cc325f8d9153`)
- `ctgov_nct02203643` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02203643` (SHA-256: `53ad407a6cee3fe49602fc7669278c7b031e4e9565c895b15413d74c833db76b`)
- `ctgov_nct03732703` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03732703` (SHA-256: `54050c4f75b6617aee1305c606af90ad2922da6f39639c9b6a04a9f5ab014a22`)

The printed baseline cohort in Table 1 is n = 1,143. The subgroup denominators printed in Table 1 are 971 (immunoglobulin type and light chain), 871 (ploidy and common copy number alterations), 851 (immunoglobulin translocations and MYC structural events), 844 (ECOG status), and 832 (cytogenetic risk). The Results text gives 871 patients for copy number consensus clustering and 714 baseline samples for RNA-seq consensus clustering. The three ClinicalTrials.gov records in the snapshot (NCT01454297, NCT02203643, NCT03732703) were not used in any check.

## Audited Claims & Verbatim Quotes

This audit checked the percentage columns of Table 1 and three groups of subtype fractions printed in the Results text. The verified source locators are stored in `proof.json`. The short verbatim fragments that the checks depend on are:

- Table 1: "<55 year 239 (20.9)", "Male 690 (60.4)", "I 401 (35.1)", "Heavy chain IgG 568 (58.5)", "del(13q14) 453 (52.0)", and "ECOG performance c" (the ECOG row block that follows it).
- Results text: "62 of 67 (92.5%)", "38 of 41 (92.7%)", "24 of 25 (96%)", and "20 (2.8%) patients".
- Additional fragments: "Ploidy status, immunoglobulin translocation and copy number event data were extracted from WGS data" (Table 1 footnote a) and "Consensus clustering was performed on RNA-seq results from 714 baseline samples".

Every number in this report is either printed in the paper (counts, denominators, and printed percentages), derived by the arithmetic in this audit (exact percentages, rounding intervals, sums, margins), or absent. No value was read off a figure image.

## Deterministic Forensic Verification

Eight `contingency` checks were run through `tools/desk.py` with the parameters stored in `proof.json`. Each check supplies integer counts and the printed percentage with its printed number of decimals. The kernel recomputes count divided by denominator, rounds it to the printed precision, and tests whether the printed value matches. In this bundle there are 29 printed percentages in total, and all 29 of them match under round-half-up rounding. The checks are chk-1 (age, n = 1,143, 4 values), chk-2 (sex, n = 1,143, 2 values), chk-3 (ISS stage, n = 1,143, 4 values), chk-4 (immunoglobulin type, n = 971, 6 values), chk-5 (common copy number alterations, n = 871, 4 values), chk-6 (ECOG, n = 844, 5 values), chk-7 (MS, MAF, and CD1 subtype fractions from the Results text, 3 values), and chk-8 (20 of 714, 1 value).

The printed categories in each mutually exclusive block also sum to the printed block total. The common copy number alterations are not mutually exclusive, so their printed counts (212, 307, 453, 109; sum 1081) are checked row by row and not as a partition of n = 871. Derived sums: Age (n = 1,143) sums to 1143; Sex (n = 1,143) sums to 1143; Race (n = 1,143) sums to 1143; ISS (n = 1,143) sums to 1143; Immunoglobulin type (n = 971) sums to 971; Light chain (n = 971) sums to 971; Ploidy (n = 871) sums to 871; ECOG (n = 844) sums to 844; Cytogenetic risk (n = 832) sums to 832. Each of these sums is derived by addition of printed counts and is consistent with the printed n in the table header.

The exact and rounding values for every printed percentage are listed below. The exact values and rounding intervals are derived by this audit. The printed count and denominator are taken from the paper.

| Check | Count / denominator | Printed % | Exact % (derived) | Rounding interval (derived) | Integer counts consistent with printed % |
|---|---|---|---|---|---|
| chk-1 | 239 / 1143 | 20.9 | 20.9099 | [20.850, 20.950) | 239 |
| chk-1 | 400 / 1143 | 35.0 | 34.9956 | [34.950, 35.050) | 400 |
| chk-1 | 358 / 1143 | 31.3 | 31.3211 | [31.250, 31.350) | 358 |
| chk-1 | 146 / 1143 | 12.8 | 12.7734 | [12.750, 12.850) | 146 |
| chk-2 | 690 / 1143 | 60.4 | 60.3675 | [60.350, 60.450) | 690 |
| chk-2 | 453 / 1143 | 39.6 | 39.6325 | [39.550, 39.650) | 453 |
| chk-3 | 401 / 1143 | 35.1 | 35.0831 | [35.050, 35.150) | 401 |
| chk-3 | 401 / 1143 | 35.1 | 35.0831 | [35.050, 35.150) | 401 |
| chk-3 | 311 / 1143 | 27.2 | 27.2091 | [27.150, 27.250) | 311 |
| chk-3 | 30 / 1143 | 2.6 | 2.6247 | [2.550, 2.650) | 30 |
| chk-4 | 568 / 971 | 58.5 | 58.4964 | [58.450, 58.550) | 568 |
| chk-4 | 169 / 971 | 17.4 | 17.4047 | [17.350, 17.450) | 169 |
| chk-4 | 2 / 971 | 0.2 | 0.2060 | [0.150, 0.250) | 2 |
| chk-4 | 11 / 971 | 1.1 | 1.1329 | [1.050, 1.150) | 11 |
| chk-4 | 123 / 971 | 12.7 | 12.6674 | [12.650, 12.750) | 123 |
| chk-4 | 98 / 971 | 10.1 | 10.0927 | [10.050, 10.150) | 98 |
| chk-5 | 212 / 871 | 24.3 | 24.3398 | [24.250, 24.350) | 212 |
| chk-5 | 307 / 871 | 35.2 | 35.2468 | [35.150, 35.250) | 307 |
| chk-5 | 453 / 871 | 52.0 | 52.0092 | [51.950, 52.050) | 453 |
| chk-5 | 109 / 871 | 12.5 | 12.5144 | [12.450, 12.550) | 109 |
| chk-6 | 295 / 844 | 35.0 | 34.9526 | [34.950, 35.050) | 295 |
| chk-6 | 406 / 844 | 48.1 | 48.1043 | [48.050, 48.150) | 406 |
| chk-6 | 99 / 844 | 11.7 | 11.7299 | [11.650, 11.750) | 99 |
| chk-6 | 38 / 844 | 4.5 | 4.5024 | [4.450, 4.550) | 38 |
| chk-6 | 6 / 844 | 0.7 | 0.7109 | [0.650, 0.750) | 6 |
| chk-7 | 62 / 67 | 92.5 | 92.5373 | [92.450, 92.550) | 62 |
| chk-7 | 38 / 41 | 92.7 | 92.6829 | [92.650, 92.750) | 38 |
| chk-7 | 24 / 25 | 96 | 96.0000 | [95.500, 96.500) | 24 |
| chk-8 | 20 / 714 | 2.8 | 2.8011 | [2.750, 2.850) | 20 |

Every printed percentage reproduces, and every printed count is the only integer count that is consistent with its printed percentage and printed denominator. The narrowest margin is for the ECOG performance status 0 row (chk-6): the exact value 34.9526 sits 0.0026 percentage points above the lower rounding bound 34.95. The next narrowest margin is 0.0032 percentage points, for the row chk-5 with count 307 of 871.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested in this bundle is rounding. For each printed percentage, the audit asks which integer counts, given the printed denominator, would produce the printed value after rounding. The rounding interval is the half-unit window around the printed value. For example, the printed 60.4 for male sex with denominator 1,143 has the interval [60.35, 60.45), and the only integer count in that interval is 690. Across all 29 items, the rounding interval contains exactly one integer count in every case, so no alternative count is compatible with the printed percentage at the printed denominator.

Two sensitivity tests were run on the denominators. First, the printed percentages in the ISS block use the full 1,143 denominator, which includes the 30 patients with unknown stage. Using the alternative denominator of 1,113 (1,143 minus 30) gives 36.03 percent for ISS I, against a printed 35.1, and 27.94 percent for ISS III, against a printed 27.2. The printed values therefore do not correspond to the denominator without the unknown category. Second, the printed heavy-chain IgG percentage uses the full 971 denominator, which includes 98 unknown cases. Using 873 (971 minus 98) gives 65.06 percent, against a printed 58.5. In both cases the printed percentages correspond to the full printed denominator.

The counterfactual summary for each check is recorded in `proof.json` and uses the same derived values as the table above. No printed percentage would have required a different count to reproduce, so no alternative count is proposed.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested.

The first is that the printed percentages were computed on a different denominator, such as the non-missing subset. The denominator sensitivity above shows that the printed values match the full printed denominator and do not match the reduced denominators.

The second is that the percentages were truncated rather than rounded. Under truncation to the printed number of decimals, 19 of the 29 printed values would match, rather than 29 under rounding. The rounding convention is therefore the one that reproduces the printed values for this table. This test is a derived comparison, not a claim about how the authors computed the values.

The third is that the counts within a block were transcribed with a mismatch to the printed total. The block sums listed above equal the printed totals in every block where a total is printed, which makes this explanation unlikely for the blocks tested.

The check on the Results text (chk-7 and chk-8) uses the printed denominators 67, 41, 25 and 714, which are stated in the same sentences as the counts. The audit did not reconstruct the underlying patient-level assignment, so it cannot distinguish a correct denominator from a denominator that is also printed consistently elsewhere. The Table 1 footnote quoted in the checks states that ploidy, translocation, and copy number data came from WGS, and the Results sentence quoted in chk-8 gives the RNA-seq clustering denominator of 714; no contrary statement was found in those passages.

## Limitations & Scope of Verdict

The verdict covers arithmetic conservation and rounding of printed values only: the Table 1 percentage columns, the printed block sums, and three subtype fraction groups in the Results text. It does not test the consensus clustering procedure, the copy number or RNA subtype assignments, the survival analyses, the sequencing pipelines, the three ClinicalTrials.gov registry records, Supplementary Table 1, the supplementary figures, or the Extended Data figures. No figure image was read for any value.

Two Results statements were not counted as checks. The statement that 26.5 percent of serial patients in a non-PR subtype at diagnosis transitioned to PR does not print its denominator, although the count 13 is printed. The statement that the MS subtype comprised 10.6 percent of patients does not print its denominator in the same sentence. Both were left unverified rather than inferred.

No internal arithmetic discrepancy was found among the printed values that were checked. The track metadata in `proof.json` lists the paper under `ml-compbio` with subfield Computer Science, and that metadata was not used in any check. The verdict is limited to the checked arithmetic and does not assess the scientific validity of the subtypes.
