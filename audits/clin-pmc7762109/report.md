# Audit Report: The Specific Carbohydrate Diet and Diet Modification as Induction Therapy for Pediatric Crohn's Disease: A Randomized Diet Controlled Trial.

- Work ID: `clin-pmc7762109`
- Track: `clinical-trials`
- DOI: `10.3390/nu12123749`
- PMCID: `PMC7762109`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc7762109` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7762109&retmode=xml` (SHA-256: `01fd0e7219827fbc575b823b3e6e0c3d37d991cf2963301df13f81d3d388d486`)
- `ctgov_nct02610101` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02610101` (SHA-256: `e20773986d374fec3c66bff3af93cc6dea74a2fef4d8ee7af5958b772e2ed6dd`)

The target is a 2020 single-centre, double-blind, diet-controlled pilot in pediatric Crohn's disease. The abstract and Results state that 18 patients aged 7 to 18 years were enrolled, that 14 were randomized to the specific carbohydrate diet (SCD), a modified SCD (MSCD) or a whole-food diet (WF), and that 10 completed 12 weeks. The primary JATS full text and the cached ClinicalTrials.gov record for NCT02610101 are the canonical anchors. The supplementary material (Supplementary Materials Data 1) was not retrieved, so the species-level and protein-level supplementary tables were not checked. No figure image was used as a source of values: every number in this report is printed in the JATS tables or text, or was computed by the auditor from those printed values.

## Audited Claims & Verbatim Quotes

The audit covered the printed demographic table (Table 1), the metagenomic diversity table (Table 2), the metabolite table (Table 4) and the numbers in the Results text that describe them. The central clinical claims are counts (remission at week 12 among the 10 completers) and were not recomputable beyond their printed counts.

Table 1 prints "Sex Male 8 (57.1%) Female 6 (42.9%)" and "PGA Normal 0 (0.0%) Mild 6 (42.9%) Moderate 8 (57.1%) Severe 0 (0.0%)". The Results text states "Eighteen individuals were enrolled." It also states that "10 Males (55%) were enrolled." The same passage describes diversity: "Inverse Simpson indexes showed an overall trend of increasing diversity with values ranging from 4.67 to 14.09 at enrollment and increasing to a range of 10.93 to 17.76 at the end of the study." Table 2 prints the inverse Simpson index in column "Inv Simpson b" with footnote b defining species-level classified non-human reads with an average abundance of at least 100 reads per sample. Its baseline values are 14.05, 4.64, 13.57, 13.87 and 4.77, and its week-12 values are 12.14, 10.86, 17.68, 11.23 and 15.42.

## Deterministic Forensic Verification

The auditor ran 8 kernel checks. Three were count-sum reconciliations of Table 1 whose printed percentages reproduce exactly on the block sum of 14: the sex rows (chk-1, 8 + 6 = 14, giving 57.1% and 42.9%), the PGA rows (chk-2, 0 + 6 + 8 + 0 = 14, giving 42.9% and 57.1%) and the disease phenotype rows (chk-3, 14 + 0 + 0 + 0 = 14, giving 100.0%). These three pass. Four claim-consistency checks compare the text's diversity range endpoints with the printed Table 2 values (chk-4 to chk-7), and one contingency check compares the text's 55% male share with 10 of 18 (chk-8). All five of these fail and are sealed as FINDING_CONFIRMED with tier 2 or tier 3 severity and no headline impact.

The following rows were examined and not sealed, each with the reason:

- Table 1 medications (4, 4, 3 and 8 with printed percentages 22.2, 22.2, 16.7 and 44.4). All four percentages reproduce on 18, the enrolled count stated in the text (for example 4/18 = 22.2%), and none reproduce on 14, the denominator of the other Table 1 blocks. The block's denominator is not printed, so this is not a deterministic finding and was not sealed.
- Table 1 age (14.4 with SD 3.00) against the text (14.3 with SD 2.9). The population of each statement is not stated, and the gap of 0.1 equals the combined rounding tolerance at one decimal.
- Results 3.6.2 states that 19 metabolites changed significantly at p at or below 0.05. Table 4 prints 19 rows, of which 9 have printed p values at or below 0.05 (0.0048 to 0.0490, and 0.0494 for maltose) and 10 have p values from 0.0585 to 0.0998. No kernel mode tests a count against a printed threshold, so the discrepancy is recorded here and not sealed.
- Table 4 p values for the paired baseline and week-2 comparisons. The test and any multiplicity adjustment are not named, so no p value can be recomputed deterministically.
- Results 3.6.1 states that diversity fell by 13% in MSCD001 (P001). From the printed values, P001 falls from 14.05 to 12.14, a decline of 13.6%, with bounds of 13.5% to 13.7% at the printed precision, which rounds to 14%. The decline for P010 (13.87 to 11.23, 19.0%) matches the text's 19%. No kernel mode tests a percent change, so the 13% figure is listed and not sealed.
- Methods 2.4 states reads of 130 to 170 million per sample. Printed raw reads run from 133,198,464 to 196,850,516 (the last value is printed as "196,850516", with a missing comma), and quality-trimmed reads run from 110,457,378 to 172,507,988. The text does not state which read set it means, and neither set matches the range at both ends.
- Table 5 percentages of non-human proteins assigned an EC number. The EC-assigned counts are not printed, so the percentages cannot be recomputed.
- Table 3 and the volatile-metabolite p values in Results 3.6.2 (1,2-propanediol p = 0.00004, n = 5; glycerol p = 0.06257). The test is not named, so the values cannot be recomputed.

Rows run: 8 kernel checks plus the unsealed rows listed above. Rows sealed: 8. The checks are listed in the proof bundle.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the four diversity range endpoints, the tolerance at two decimal places is 0.01 (two half-units of 0.005). The text's values differ from the nearest printed table values by 0.03 (4.67 against 4.64), 0.04 (14.09 against 14.05), 0.07 (10.93 against 10.86) and 0.08 (17.76 against 17.68). All four gaps exceed the tolerance. The printed table values are the lowest and highest of the five baseline values (4.64 and 14.05) and of the five week-12 values (10.86 and 17.68). The text values would be printed values only if the text had used a different read subset or filter, which the paper does not state.

For the male share, 10 of 18 is 55.56%. Half-up or half-even rounding to zero decimals gives 56%. The printed 55% is reproduced only by truncation. The alternative denominator of 14 (the Table 1 sex-block total) gives 71.4%, which does not match either. The sensitivity of the verdict to the convention is therefore the sole reason this is listed as a rounding-tier finding rather than an arithmetic one.

The mechanism diagram shows the three steps of the audit: the source passages, the kernel comparison and the resulting sealed rows.

## Falsification Checks & Alternative Explanations

For the Table 1 blocks (chk-1 to chk-3), the methods statement "Descriptive statistics were generated, including mean, standard deviation, median, and range for continuous variables and frequency for categorical variables" was checked against each block. A reading in which the blocks use different denominators is excluded for the sex, PGA and phenotype rows, because each reproduces on 14 with no other denominator tested. The medication block reproduces on 18 and this is the basis for leaving it unsealed rather than sealing it.

For the diversity range endpoints (chk-4 to chk-7), the matched context is the same statistic (the inverse Simpson index of the same five patients under the footnote-b definition) at the same time points. The alternative that the text used a different read subset, filter or stage of rounding is not ruled out by the paper, which states only one filter. It is recorded as not cleared. It would not change the printed table values and would not make the text's endpoints printed values.

For the male share (chk-8), the alternatives examined were a different denominator (14 gives 71.4%) and truncation instead of rounding (gives 55%). Under standard rounding the printed 55% is off by 0.56 points. The text names 18 enrolled and does not restate the male count in the table, so the denominator is stated and the count is not inferred from the table.

For the metabolite count of 19 with p at or below 0.05, the alternative that the text refers to a different threshold, or to unadjusted and adjusted p values together, cannot be tested because the paper does not state which p values it counts. The listing is retained for reviewers.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the Results and Methods text of the JATS full text. It does not cover the supplementary datasets, which were not retrieved, the raw sequencing or mass-spectrometry data, or the per-patient clinical records. The ClinicalTrials.gov record was cached but no registry comparison was run for this audit, so no statement is made about registered outcomes. The clinical outcomes are reported as counts and means without test statistics, so the efficacy claims are not testable with the printed numbers.

The five failing rows are small text-to-table discrepancies in a diversity range and a percentage. They do not alter the printed clinical or inflammatory results. The sealed findings are limited to those rows. The unsealed rows are listed above with their reasons and are not counted as clean. The verdict is FINDING_CONFIRMED with headline impact not affecting the paper's headline outcomes, which the audit did not recompute beyond their printed counts.
