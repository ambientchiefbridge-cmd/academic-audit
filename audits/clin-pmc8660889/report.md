# Audit Report: Safety and effectiveness of ulotaront (SEP-363856) in schizophrenia: results of a 6-month, open-label extension study

- Work ID: `clin-pmc8660889`
- Track: `clinical-trials`
- DOI: `10.1038/s41537-021-00190-z`
- PMCID: `PMC8660889`
- Journal: NPJ schizophrenia

## Target Work & Canonical Source Anchors

- `pmc_pmc8660889` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8660889&retmode=xml` (SHA-256: `e0ed062c11d7b3be008dac3f9a39f632f37ec58678b61986343576280e4f3502`)
- `ctgov_nct02969382` (`clinicaltrials_json`) and `ctgov_nct02970929` (`clinicaltrials_json`): the ClinicalTrials.gov records for the double-blind and open-label studies. No registry check was sealed for this paper.

The target paper reports a 26-week open-label extension of a 4-week placebo-controlled trial of ulotaront, a TAAR1 and 5-HT1A agonist, in adults with schizophrenia. Of 193 patients who completed the 4-week study, 157 entered the extension, and 156 are in the safety population after one patient discontinued before dosing. Patients are analysed by their double-blind assignment: 79 originally received placebo and 77 received ulotaront. The primary efficacy result is the change in PANSS total score from open-label baseline to week 26, reported as -22.6 (95% CI -25.6 to -19.6) for the combined sample. The source is a single JATS XML file. Only the printed tables and text of that file were audited.

## Audited Claims & Verbatim Quotes

- Headline efficacy, Table 2 PANSS total row, observed-case change from open-label baseline: "104 -22.6 (15.5) -25.6, -19.6 (1.46)" for the combined sample, with "53 -27.9 (16.4)" for the placebo-first group and "51 -17.1 (12.3)" for the ulotaront-first group. This is check C04.
- Table 1 race block, both double-blind columns: "White 73 (92.4) 63 (81.8) Black 5 (6.3) 10 (13.0) Other 1 (1.3) 4 (5.2)", with column totals "N = 79" and "N = 77". These are checks C01 and C02.
- Table 2 double-blind subgroup sizes: "DB-PBO to ulotaront 79 100.4 (7.7)" and "DB-ulotaront to ulotaront 77 102.6 (8.2)" against the combined "156". This is check C03.

The methods statement that the paper's design is a 26-week open-label extension study, quoted from the abstract, is carried in each check as the methods quote.

## Deterministic Forensic Verification

Four checks were sealed. Three are `claim_consistency` flow checks on disjoint, exhaustive printed counts (race within each column, and double-blind subgroup sizes). The fourth is a `table_ratio_and_subgroup` subgroup weighted-mean conservation check on the PANSS total observed-case change. All four reproduce, so the verdict is REPRODUCED_CLEAN.

Sibling-variable check for C04. The weighted-mean conservation check was run on every Table 2 measure with a printed combined row, which gives 24 rows in total. Each row was checked with its subgroup n, mean and SD at one decimal place. All 24 return REPRODUCED_CLEAN. Pooled SD ranges from the ANOVA identity contain the printed combined SD in every row. The largest raw gap between the n-weighted subgroup mean and the printed combined mean is 0.09, for the PANSS total open-label baseline row (weighted 83.19, printed 83.1). That gap is inside the 0.1 point band that a one-decimal rounding of both subgroup means allows, so it is recorded here and is not a failure. No sibling split failed.

Row count, as the audit requires. Rows run in the kernel: four. Rows recomputed by hand but not sealed as checks: the Table 1 race and sex percentages (each reproduces to one decimal from the printed column N), and the Table 3 incidence percentages recomputed from N = 156 (every printed row reproduces to one decimal, including the 88 patients with at least one adverse event, 56.4 percent). The orthostatic hypotension percentage in the Safety text is handled in the observations below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the paper is that the combined observed-case change is a weighted average of the two double-blind groups. The diagram shows that relation and the four sealed checks. No counterfactual value was computed and no rounding bound was asserted as a finding. Each number used in this report is either printed in the source (for example 79, 77, 53, 51, -27.9, -17.1, and -22.6) or derived by one of three operations: a sum of printed counts, an n-weighted mean of printed subgroup means, or a percentage from printed counts. The weighted mean for C04 is 22.604 points in magnitude, which rounds to the printed -22.6. No value was read from a figure image. The three figures in the source were not used.

Two printed values fall on the edge of their rounding bounds. The combined open-label baseline mean of 83.1 sits 0.09 point below the n-weighted value of 83.19. The printed orthostatic hypotension rate of 5.2 percent sits 0.065 point above the value of 5.13 percent that 8 of 156 gives. Neither is a sealed finding.

## Falsification Checks & Alternative Explanations

For C04, the first benign alternative is that the combined mean is taken over a different base, such as all 157 entrants rather than the 156 in the safety population. The printed combined n is 104 for the change row, and the subgroup n values sum to 104, so the base is internally consistent. The second alternative is a different averaging scheme. An unweighted average of the two subgroup means is -22.5, which does not reproduce the printed -22.6 at one decimal, while the n-weighted average of 22.604 does. Neither alternative changes the sealed result.

For the flow checks, the race categories sum exactly to the column totals with no exclusion. The sum of 79 and 77 equals 156, so the double-blind split is complete for the safety population.

Observations recorded outside the sealed checks:

- Modal daily doses are printed as 1.9, 42.9 and 54.5 percent, which sum to 99.3 percent. No counts or denominator are printed for this row, so no kernel check applies. Recomputing from N = 156 gives 3, 67 and 85 patients, which sum to 155. The missing patient is not explained in the text. This is recorded as inconclusive.
- The orthostatic hypotension rate of 5.2 percent is 0.065 point above the 5.13 percent that 8 of 156 gives. A denominator of 153 to 155 would print 5.2. The vital-sign denominator is not stated, so the printed value cannot be tied to a count.
- The paper's authors are affiliated with the sponsoring company (Sunovion Pharmaceuticals Inc.). The precheck flagged this as a funding-related group. No funding or conflict-of-interest check was sealed.

## Limitations & Scope of Verdict

This audit covers the printed counts, means and SDs in Tables 1 to 4 and the abstract and results text of the JATS XML source. It does not re-analyse individual-level records, which are not in the source. It does not check the ClinicalTrials.gov registry records against the paper's stated primary outcomes, and no registry_diff check was sealed. The supplementary file listed by the source was not in the cached file, so no supplement check was run. The verdict is limited to internal arithmetic consistency of the printed values. It makes no statement about the clinical efficacy or safety of ulotaront, and it does not evaluate the open-label design, which cannot support a causal comparison with placebo.
