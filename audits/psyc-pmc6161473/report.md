# Audit Report: The impact of Helicobacter pylori infection, eradication therapy and probiotic supplementation on gut microenvironment homeostasis: An open-label, randomized clinical trial.

- Work ID: `psyc-pmc6161473`
- Track: `psych-behavior`
- DOI: `10.1016/j.ebiom.2018.08.028`
- PMCID: `PMC6161473`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

The target is an open-label randomized clinical trial published in EBioMedicine in 2018. It compares three groups of 35 participants: Group A, Helicobacter pylori-infected patients treated with bismuth-containing quadruple therapy; Group B, the same therapy plus Clostridium butyricum supplementation; and Group C, H. pylori-negative participants. The repository track label is psych-behavior, but the outcomes are gut-microbiome abundances from sequencing and clinical eradication rates, so the numeric content is biological rather than psychometric. The article dates in the JATS record are null, so no timeline check was possible.

The canonical source is the PMC JATS XML record for PMC6161473, fetched from the NCBI efetch endpoint and identified by the SHA-256 hash in the anchor above. The record contains four tables and four figure blobs, plus one supplement file that was not retrieved. The precheck found no retraction flags, no trial registration numbers in the extracted text, and no linked code or data repositories. The reference-integrity lookup returned HTTP 429, so reference checks are absent from this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the printed p-values in Table 1 (baseline characteristics for sex, marital status, smoking and alcohol) and Table 2 (intention-to-treat and per-protocol eradication rates). The Methods state that continuous data were analyzed by one-way ANOVA and that categorical data were compared by chi-square or Fisher's exact test. Four comparisons were selected because the printed counts are complete: the sex and marital-status rows of Table 1 (printed p 0.885 and 0.384), and the intention-to-treat and per-protocol rows of Table 2 (printed p 1.000 each).

Verbatim quotes are stored in proof.json with their xpath, generated with the desk quote command. The Methods sentence used as the falsification quote is the statement that categorical data were compared by chi-square or Fisher's exact test.

## Deterministic Forensic Verification

Each comparison was passed to the contingency kernel with the printed group sizes as margins. Recomputed values use scipy.stats on the integer counts.

- Sex by group (2 x 3): recomputed chi-square 0.2448, df 2, p = 0.8848. Printed p 0.885. Verdict REPRODUCED_CLEAN.
- Marital status by group (3 x 3): recomputed chi-square 4.1687, df 4, p = 0.3837. Printed p 0.384. Verdict REPRODUCED_CLEAN.
- Intention-to-treat success (2 x 2, 31/35 against 30/35): two-sided Fisher exact p = 1.000, Yates-corrected p = 1.000, uncorrected Pearson p = 0.721. Printed p 1.000 matches the Fisher and Yates values. Verdict REPRODUCED_CLEAN.
- Per-protocol success (2 x 2, 31/32 against 30/31): two-sided Fisher exact p = 1.000. Printed p 1.000. Verdict REPRODUCED_CLEAN.

The four substantive checks all reproduced, which meets the minimum of two. The printed percentages were checked as well. All 21 count-and-percentage cells in Table 1 reproduce from the counts over n = 35, and all four fraction-with-percentage cells in Table 2 reproduce from the printed numerators and denominators (35, 32 and 31). No value was read from a figure image. Printed values are quoted from the tables, and derived values are those recomputed from integer counts.

Two further results were derived but not counted as checks. The Table 1 age and BMI p-values (printed 0.598 and 0.690) are one-way ANOVA results. Recomputed from the printed means, SDs and n = 35 per group, the point estimates are p = 0.5981 for age (F = 0.5167) and p = 0.6968 for BMI (F = 0.3625). Over the rounding box of the printed two-decimal means and SDs, the age p ranges from 0.5956 to 0.6005 and the BMI p ranges from 0.6873 to 0.7062. The printed values fall inside those ranges. These statistics are derived rather than printed, so they are not counted. The smoking and alcohol rows (printed p 0.745) reproduce at 0.7446 only after deriving the non-smoker and non-drinker counts (31, 29, 29 and 29, 29, 31) as the complement of the printed counts, so they are also not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a comparison of integer success counts across groups. For the efficacy rows the choice of test matters. The uncorrected Pearson p for the intention-to-treat comparison is 0.721, while the printed value of 1.000 corresponds to the Fisher exact or Yates-corrected test. The printed value is therefore consistent with a test named in the Methods, and no discrepancy is claimed.

The per-protocol and intention-to-treat denominators reconcile. Group A has 31 successes out of 32 per-protocol participants and 31 out of 35 by intention-to-treat, so three participants who dropped out are counted as non-successes, consistent with the Methods statement that dropouts were treated as failures. Group B has 30 of 31 per-protocol and 30 of 35 intention-to-treat, so four dropouts are counted as failures. Both reconciliations are derived from printed values.

Derived sensitivity threshold: at three decimals the half unit is 0.0005, so a row flags only when the derived and printed p-values differ by more than 2 x half-unit (0.001). Every p-value in the four checks is within that threshold.

## Falsification Checks & Alternative Explanations

The precheck reported zero cloned-tuple leads, zero terminal-digit leads, zero GRIM or GRIMMER leads, and zero significant-test candidates for the p-curve. Those are the principal falsification layers for this paper, and none was raised.

Discrepancies seen but not counted:

1. Table 4 (C. butyricum relative abundance): the Day 14 row in the extracted table has four numeric entries where the five-column header implies five. The cell alignment cannot be confirmed from the XML, so the row was not checked.
2. Table 3 (relative abundance differences by taxon): the table prints differences and asterisks but no test statistic, degrees of freedom or sample size per cell. Those p-values cannot be recomputed from printed data, so the table is outside the checks.
3. Table 2 confidence intervals (for example 73.3% to 96.8% for 31/35): these were not recomputed, because a confidence-interval containment check is not a substantive check on its own.

Alternative explanations: a small trial (35 per group) gives low power and wide intervals, which the printed p-values reflect. A chi-square approximation with expected counts below five would give different p-values, so the Fisher exact test is the appropriate comparison for the efficacy rows, and the printed values agree with it. The Table 1 smoking and alcohol rows show printed counts for smokers and drinkers only; the complements are derived, so those rows are consistent with the printed p-values but are not counted.

## Limitations & Scope of Verdict

The verdict covers whether four printed categorical p-values (two Table 1 baseline comparisons and two Table 2 efficacy comparisons) reproduce from the printed integer counts within rounding. It does not cover the continuous baseline comparisons beyond the derived ANOVA consistency note, the relative-abundance tables (Tables 3 and 4), the confidence intervals, the supplement (not retrieved), the randomization procedure, the blinding, or the microbiome sequencing pipeline. The reference-integrity lookup returned HTTP 429. No figure values were read. The verdict is REPRODUCED_CLEAN because four substantive checks reproduced, which exceeds the minimum of two.
