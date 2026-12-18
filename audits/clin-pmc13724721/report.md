# Audit Report: A CCL21 gene-modified dendritic cell vaccine combined with pembrolizumab in advanced non-small cell lung cancer: a phase I trial

- Work ID: `clin-pmc13724721`
- Track: `clinical-oncology`
- PMCID: PMC13724721
- Registry: ClinicalTrials.gov NCT03546361
- Stratum: stratified random

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML `pmc_pmc13724721` (`jats_xml`), retrieved from the NCBI E-utilities efetch endpoint for PMC13724721, with SHA-256 `2523f93f6f44b44cd4f3f3029f150ae7ed70f3c28a3ad153a46c92aed102c46d`. The registry record `ctgov_nct03546361` is the ClinicalTrials.gov JSON with SHA-256 `959c1e927d85495ab9f9efd84c51b3fade0b75f9a3bfa5328ead9b5fd4318743`.

The study is a phase I trial of intratumoral injection of a CCL21-expressing dendritic cell vaccine with intravenous pembrolizumab in advanced non-small cell lung cancer. The Results section reports 23 patients treated between July 2019 and January 2024: 11 in dose escalation and 12 in expansion. Nineteen patients are efficacy evaluable. The primary objectives were the maximum administered dose and the objective response rate. No confirmed objective responses were observed, and the disease control rate was 36.8 percent.

The registry record lists 24 as the actual enrollment, the primary outcomes as maximum tolerated or administered dose in escalation and objective response rate in expansion, and an active, not-recruiting status.

## Audited Claims & Verbatim Quotes

The audit covered the Table 1 baseline characteristics, the dose-cohort and injection-route counts in the text, the disease-control rate, the objective response rate and its exact interval, the adverse-event percentages, and the registry comparison of enrollment and primary outcomes.

Verbatim quotes used as locators, as extracted from the JATS text:

- Table 1 header: "All patients ( N = 23)"
- Table 1 ethnicity block: "Non-Hispanic of Latino 20 (86) Hispanic or Latino 3 (14)"
- Results, disease control: "Disease control rate (DCR) was 36.8%"
- Results, efficacy: "Among 19 efficacy evaluable patients, there were no confirmed objective responses"
- Figure 1 legend: "stable disease, n = 7" and "progressive disease, n = 12"

## Deterministic Forensic Verification

Rows run: 14. Sealed checks: 10, and all reproduce: eight count sums, the disease-control rate and the registry comparison. The two ethnicity rows (count sum and percentages) are documented below and kept out of the sealed checks.

Table 1 count sums at N = 23 reproduce for sex (10 + 13), race (15 + 5 + 3), ECOG (13 + 10), histology (4 + 19), PD-L1 (10 + 6 + 5 + 2) and prior lines (12 + 5 + 6). Each printed percentage in those blocks also reproduces at integer precision. The ethnicity counts (20 + 3) also sum to 23, but that block's percentages do not reproduce, as recorded below.

Ethnicity percentages (documented, not sealed): the counts 20 and 3 at N = 23 give 86.96 and 13.04 percent. The printed values are 86 and 14, so each cell differs from its derived value by 0.96 point. That gap is inside the two-half-unit band at integer precision (1.0 point), which is the flag threshold of the audit policy applied to this bundle. The same count of 20 is printed as 87 percent in the prior immune checkpoint inhibitor row of the same table, which matches 86.96, so the difference is confined to this one row. The row is documented here with its numbers and is not part of the sealed checks.

Text counts: the 11 and 12 cohort split and the 18 CT-guided and 5 bronchoscopic injection split each sum to the stated totals (the first is written in words as "Eleven").

Disease control rate: 7 stable-disease patients of 19 evaluable patients gives 36.8 percent, which reproduces.

Registry comparison: the registry lists 24 actual enrollment against 23 analysed. The ratio is 0.958, inside the kernel tolerance of 25 percent, and the primary-outcome wording overlaps the published outcomes. The check reproduces. The one-patient gap is not explained by the text. The Figure 1C CONSORT flow chart may account for it, but its image was not read.

Rows near a threshold or not sealed:

- Grade 3 or higher adverse events: the paper prints 5 patients (26 percent). Five of 23 gives 21.7 percent. The printed 26 percent matches five of the 19 patients with any adverse event. That denominator is not stated, so the row is recorded with the assumption and not sealed.
- Objective response interval: zero of 19 gives an exact 95 percent interval of 0.0 to 17.6 percent, which matches the printed interval. This was recomputed outside the kernel because no kernel mode covers an exact binomial interval.
- Adverse-event percentages for dyspnea (35 percent), fatigue (30 percent) and cough (17 percent) are computed on N = 23 and reproduce at integer precision. Their counts are not printed, so the rows were not sealed.
- The MATH, TCR and tumor-infiltration subgroup counts in the figure legends reproduce on their own totals (for example PD 10 plus SD 5 equals 15 and Prog 6 plus Stab 9 equals 15). They were computed outside the bundle and not sealed.
- Supplementary Tables 1 and 2 are cited but are not in the snapshot.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy is confined to one descriptive row of Table 1. The headline result, zero objective responses among 19 efficacy-evaluable patients, does not depend on ethnicity counts, and the sealed checks do not change the primary outcome analysis.

For the ethnicity row, the derived values are 86.96 percent for 20 and 13.04 percent for 3 at N = 23. Each printed cell differs from its derived value by 0.96 point. Under the two-half-unit band at integer precision (1.0 point), that gap sits just inside the band, so the band alone would not flag the row. A strict rounding comparison would flag both cells, because 86.96 rounds to 87 and 13.04 rounds to 13, which differ from the printed 86 and 14. This bundle follows the band reading, and both readings are stated here so that a reader can apply either. No integer count out of 23 reproduces 86 percent or 14 percent at integer precision. The printed percentages fit N = 22 with counts 19 and 3 (19 of 22 gives 86.4 percent; 3 of 22 gives 13.6 percent), but the printed count of 20 at N = 22 gives 90.9 percent.

The percentages reproduce only under a reading with 19 and 3 out of 22. That reading changes a printed count and introduces an undisclosed missing category, so it is not a benign alternative. The prior ICI row prints the same count of 20 as 87 percent, which matches 86.96, so the count of 20 is consistent elsewhere in the table.

For the adverse-event row, the printed 26 percent would be reproduced by 5 of 19. That alternative is listed and not sealed.

Sensitivity to the registry gap: an analysed N of 24 would give a ratio of 1.0 against the registered 24, and the registry check would still reproduce.

## Falsification Checks & Alternative Explanations

Ethnicity row, benign denominators. Under N = 22, the counts 20 and 3 give 90.9 and 13.6 percent. The printed 86 and 14 do not match. Under N = 24, the counts give 83.3 and 12.5 percent. Neither reproduces the printed values, so these denominators do not explain the ethnicity row.

Ethnicity row, missing-category alternative. Table 1 prints an Unknown category for PD-L1 but none for ethnicity. If one patient had unknown ethnicity, the reported percentages would be on 22 with a count of 20 or 19. Neither reproduces the printed counts with the printed percentages.

Ethnicity row, transcription alternative. No integer count out of 23 gives 86 percent or 14 percent at integer precision. A single-cell correction therefore cannot reconcile the row at N = 23. Changing 20 to 19 gives 82.6 percent, and changing 3 to 4 gives 17.4 percent.

Adverse-event denominator. The paper uses N = 23 for the 19 patients with any adverse event (83 percent) and for the treatment-related events, but the grade 3 or higher line uses a denominator of 19. This is a plausible population denominator, so the row passes under that assumption, and the assumption is stated here.

Registry enrollment. The registry actual enrollment of 24 is one more than the 23 analysed. The paper's own text gives 23 patients treated. A screen-failed or unassigned enrollee would explain the difference, and the CONSORT flow in Figure 1C may show it. This is noted and not treated as a finding because the ratio is inside tolerance.

Objective-response claim. Zero responses in 19 patients gives the printed interval, and 19 is the denominator the paper states for the efficacy-evaluable set.

The discussion text attributes lack of efficacy to limited tumor specificity and microenvironment factors. The sealed checks say nothing about those mechanistic claims.

## Limitations & Scope of Verdict

This verdict covers the printed counts, percentages and the registry comparison in the JATS text and the ClinicalTrials.gov JSON. It does not evaluate the immunology analyses, the mixed-effects models, the Wilcoxon and t-tests, the TCR and single-cell results, or the survival estimates, because the figure images were not read and the models do not print their degrees of freedom. The median progression-free and overall survival intervals were not recomputed.

The Supplementary Tables and Figure 1C flow chart were not available as machine-readable source. The one-patient enrollment gap therefore stays unresolved.

Percentages were derived from printed counts at N = 23, and rounding windows follow the kernel's half-unit rule. The objective-response interval was derived outside the kernel. The verdict rests on the ten sealed checks. It does not state that every Table 1 cell is exact: the ethnicity percentages 86 and 14 differ from the 87 and 13 that the printed counts give at N = 23, as documented above. That row does not enter the efficacy analysis.
