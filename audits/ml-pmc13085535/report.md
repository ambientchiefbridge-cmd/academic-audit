# Audit Report: A multi-metric evaluation of readability in psychiatric discharge summaries.

- Work ID: `ml-pmc13085535`
- Track: `ml-compbio`
- DOI: `10.1186/s13040-026-00528-2`
- PMCID: `PMC13085535`
- Journal: BioData mining

## Target Work & Canonical Source Anchors

The target is a 2026 research article in BioData Mining by three authors. It compares patient-facing "Discharge Instructions" with provider-facing "Brief Hospital Course" sections of psychiatric discharge notes drawn from MIMIC-IV (version 3.1) and MIMIC-IV-Note (version 2.2). The paper reports a full cohort of 1,745 Discharge Instructions notes (1,432 unique patients) and a paired subset of 880 notes (767 unique patients). It prints two tables. Table 1 gives counts and percentages for gender and primary diagnosis in both cohorts. Table 2 gives mean (SD) values for 12 readability metrics in both sections.

The canonical source is the PMC JATS XML record, retrieved from the NCBI E-utilities endpoint and hashed as follows.

- `pmc_pmc13085535` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13085535&retmode=xml` (SHA-256: `9f0ba0e99320e41b1d84ab3ce7d7655eb49945665870b60cd7735e019698cbec`)

The supplementary material, the three figures and the ANOVA and t-test statistics that the paper places in its supplement were not part of the cached source. Figures were not read.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort sizes and the Table 1 counts and percentages, together with the text that restates them. The Methods state the final sizes in these words: "We analyzed 1,745 notes associated with four major psychiatric diagnoses" and "a paired subset of 880 notes containing both sections." Table 1 prints the full-set gender row as "Female 933 (53.5%)" and "Male 812 (46.5%)", and the paired-subset row as "495 (56.2%)" and "385 (43.8%)". The Results text restates the diagnosis figures: "Major Depression was the most prevalent condition, accounting for 48.8% of Discharge Instructions and 46.4% of Brief Hospital Course notes."

Table 2 prints the Discharge Instruction and Brief Hospital Course values for number of words as "113.78 (34.94)" and "319.08 (288.25)". The Results text describes the difference as "a nearly threefold increase in mean word count." Table 2 is the only place those means appear.

Every quote above was extracted with `desk.py quote`, and each source locator is recorded in `proof.json`.

## Deterministic Forensic Verification

Four checks were run, all of the `supplement_conservation` type in `denominator_conservation` mode. Each reconciles a Table 1 breakdown against its printed total, with no declared missing or excluded notes. All four returned REPRODUCED_CLEAN.

| Check | Printed counts | Sum | Printed total | Printed percentages reproduced |
|---|---|---|---|---|
| chk-1, full set, gender | 933, 812 | 1,745 | 1,745 | 53.5, 46.5 |
| chk-2, full set, diagnosis | 851, 565, 224, 105 | 1,745 | 1,745 | 48.8, 32.4, 12.8, 6.0 |
| chk-3, subset, gender | 495, 385 | 880 | 880 | 56.2, 43.8 |
| chk-4, subset, diagnosis | 408, 275, 132, 65 | 880 | 880 | 46.4, 31.2, 15.0, 7.4 |

The totals of 1,745 and 880 are printed in the Methods and in the Total Notes row of Table 1. The sums are derived. Each printed percentage reproduces within half a unit in the last printed place. For example, 933 / 1,745 = 53.47%, which rounds to the printed 53.5, and 812 / 1,745 = 46.53%, which rounds to the printed 46.5. The subset values 495 / 880 = 56.25% and 275 / 880 = 31.25% are exact halves. The printed 56.2 and 31.2 are consistent with round-half-even rounding and sit 0.05 point from half-up rounding.

Table 2 could not be recomputed. It prints means and standard deviations with no per-group sample size, and the per-note data are credentialed MIMIC-IV data that were not available. The tests named in the text (one-way ANOVA, Bonferroni-corrected t-tests, Wilcoxon signed-rank tests) report no statistics in the main text.

Discrepancies seen but not counted:

- The subset percentages 56.2 and 31.2 sit on exact-half boundaries (see above). The difference from half-up rounding is 0.05 point, below the 0.2 point threshold.
- The Methods state a corpus of 1,823 discharge notes before extraction and 1,745 after. The 78-note difference (derived) is attributed to header extraction, and no breakdown of those 78 notes is printed.
- The Results describe the total UMLS term count and the unique UMLS CUI count as "perfect collinearity." The Table 2 means are 5.11 and 4.90 for Discharge Instructions (ratio 1.04, derived) and 32.93 and 21.00 for Brief Hospital Course (ratio 1.57, derived). A single proportional relation cannot account for both rows. An affine relation is not excluded by the means, and the correlation matrices in the figures were not read.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four denominator checks: the full-set and paired-subset count sums against their printed totals. The sensitivity analysis below uses integer counts only, and every value is derived from the printed totals and the printed one-decimal percentages.

Two integer counts fall inside the rounding window of each printed percentage. For the full-set gender row at n = 1,745, the window for 53.5% admits 933 and 934, and the window for 46.5% admits 811 and 812. The two conserving pairs are (933, 812) and (934, 811). The printed pair is one of these two, and the printed percentages alone do not select between them.

For the full-set diagnosis row, six integer tuples fall within the printed windows and sum to 1,745. The printed tuple (851, 565, 224, 105) is one of the six. The windows are 851 or 852, 565 or 566, 223 or 224, and 104 or 105. For both paired-subset rows, the windows admit exactly one integer per category, and the printed counts are the only conserving tuple.

The verdict therefore depends on arithmetic consistency of the printed numbers. It does not establish which of the conserving tuples the authors computed. Table 2 has no sample sizes, so it has no counterfactual denominator to vary.

Derived ratio: the word-count means in Table 2 give 319.08 / 113.78 = 2.80, which supports the phrase "nearly threefold" in the text.

## Falsification Checks & Alternative Explanations

The methods quote used for all four checks is: "This process resulted in a final dataset of 1,745 notes containing “Discharge Instructions” and a subset of 880 notes containing a “Brief Hospital Course.”" The Methods also state that "All notes containing a Brief Hospital Course section also contained a Discharge Instructions section." That statement supports treating the 880-note subset as nested within the 1,745-note set, which the audit did not test beyond the printed totals.

The checks assume that each note carries exactly one gender value and one primary diagnosis, and that the four diagnoses partition the notes. The Methods define the diagnosis groups by primary ICD-10 code, which supports a partition. If a note could carry two diagnoses, the sum test would have to be rerun on a different denominator. The paper does not describe such a case.

No alternative explanation was needed to account for any printed mismatch, because no arithmetic mismatch was found in Table 1. The header-based extraction the paper describes may have removed notes, which would change the cohort but not the internal sums of the printed table.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on four denominator reconciliations of Table 1. Those four checks are the substantive checks available from the printed material, and they meet the two-check minimum. They show that the printed counts and percentages are arithmetically consistent with the printed totals. They do not verify the readability metrics, the ANOVA or t-test results, the Wilcoxon results, or the claims about diagnosis-level differences, because the printed material does not contain the per-note data or the supplementary statistics.

Table 2 values were not recomputed. The three figures were not read, so no value was taken from a figure image. The supplement was not part of the cached source, so the ANOVA and t-test statistics it contains were not checked.

Everything in this report is either printed in the paper (the counts, percentages and totals, and the quoted text), derived from those printed values by the arithmetic described above, or unverified. No value was read from a figure.
