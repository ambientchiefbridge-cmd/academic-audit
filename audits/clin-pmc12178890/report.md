# Audit Report: Effects of a continuous remote care intervention including nutritional ketosis on kidney function and inflammation in adults with type 2 diabetes: a post-hoc latent class trajectory analysis.

- Work ID: `clin-pmc12178890`
- Track: `clinical-trials`
- DOI: `10.3389/fnut.2025.1609737`
- PMCID: `PMC12178890`
- Journal: Frontiers in nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc12178890` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12178890&retmode=xml` (SHA-256: `6775152ab4c1181b6d6d669c3b45a01928f05c556b4cfeab6553814b6aee0038`)
- `ctgov_nct02519309` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02519309` (SHA-256: `eec3a697977953c2dd78d35f995ea3ef789a6274acd65371e382de64e0cbb78e`)

The target is a post-hoc analysis of an open-label, non-randomized comparison between a continuous care intervention (CCI) that targeted nutritional ketosis and usual care (UC) in adults with type 2 diabetes, published in 2025. Table 1 reports baseline characteristics for the whole CCI cohort (Baseline N 248), four latent ketosis trajectory classes (N 17, 99, 105 and 27) and the UC group (N 87). Every number in this report was read from the cached full-text JATS XML, and the printed values were recomputed from that text. The ClinicalTrials.gov record was cached for registry context. The supplementary statistical appendix, Supplementary Tables A1 to A4 and the GRoLTS checklist were not retrieved, so the latent class model and the linear mixed-effects estimates are not tested in this audit.

## Audited Claims & Verbatim Quotes

The following printed statements were compared with the tables:

- Methods: "The analysis included 262 T2D participants in the CCI group and 87 in the usual care (UC) group."
- Outcomes: "There were 262 and 87 participants in the CCI and UC arms, respectively."
- Latent class methods: "...were included in the LCTM (n = 248)."
- Table 1, row "Baseline N": 248, 87, 17, 99, 105, 27 (CCI, UC, SNK, MNK, LNK, UNK).
- Results: "The between group difference was 1.59 (−3.23, 0.05) mL/min/1.73m2/year and of borderline statistical significance (p = 0.06)."
- Table 3, "Sub cohort CCI with baseline eGFR <90": SNK (N = 8), MNK (N = 47), LNK (N = 47), UNK (N = 11).

Six Table 1 rows used in the sealed checks are quoted in full in their check records (Table 1, id `tab1`).

## Deterministic Forensic Verification

Each continuous Table 1 row (15 rows: age, diabetes duration, BMI, baseline weight, one-year weight, two-year weight, HbA1c, eGFR, creatinine, hsCRP, WBC, NLR, BUN, fasting insulin, systolic blood pressure) was run through the subgroup weighted-mean kernel. The four ketosis-class means and their Ns were combined and compared with the printed whole-cohort mean. The kernel tolerance for two-decimal means is two half-units, 0.01. Two slope differences in the Results text were also compared with their printed intervals. The pooled-SD identity was also run on each row. Six rows exceed the tolerance and are sealed as FINDING_CONFIRMED (tier 2, table arithmetic, headline impact not affected):

- Baseline BMI: printed 40.52, recomputed 40.5333 (gap 0.0133).
- Baseline weight: printed 258.34, recomputed 258.4363 (gap 0.0963).
- Baseline fasting insulin: printed 28.65, recomputed 28.6212 (gap 0.0288).
- Baseline systolic blood pressure: printed 132.24, recomputed 132.2630 (gap 0.0230).
- One-year weight (One year N 218): printed 222.78, recomputed 223.1620 (gap 0.3820).
- Two-year weight (Two years N 194): printed 225.19, recomputed 225.5650 (gap 0.3750).

The nine other continuous rows reproduce within tolerance. Age has a gap of 0.0060, which sits close to the threshold. Diabetes duration, HbA1c, eGFR, creatinine, hsCRP, WBC, NLR and BUN have gaps of 0.0050 or less. No pooled-SD anomaly was flagged for any row.

Two between-group eGFR slope differences in the Results text lie outside their own printed intervals and are sealed as FINDING_CONFIRMED (headline impact not affected):

- Whole cohort: printed 1.59 with (−3.23, 0.05). The interval midpoint is −1.59, and the estimate is 1.54 above the upper limit.
- Baseline eGFR below 90: printed 1.98 with (−4.74, 0.79). The interval midpoint is −1.975, and the estimate is 1.19 above the upper limit.

Count rows were checked by hand, not sealed: sex (2 rows), race (2 rows) and baseline eGFR stage (4 rows) each sum to the printed column N and reproduce every printed percentage at the printed decimals. The three N rows sum correctly (248, 218 and 194). Table 3 slope differences were checked against their standard errors over degrees of freedom from 10 to infinity. All eight printed p values fall inside the resulting ranges, so none is sealed. Table 2 reports β and p only, with no standard error or t value, so its regression rows test interval containment only and are not substantive. Table 4 values are model-estimated marginal means, not raw means, so the weighted-mean identity does not apply.

Rows run in this audit: 15 continuous means, 8 count rows, 3 N rows, 8 Table 3 p-value rows and 2 slope differences with intervals, 36 in total. Rows sealed: 8, namely 6 weighted-mean findings and 2 interval findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the printed overall mean is the weighted average of the class means only if the Ns and means are internally consistent. Under two-decimal rounding each printed mean carries at most 0.005 of error, so the recomputed value may differ from the printed one by at most 0.01. Printed values were taken from Table 1. Derived values are the N-weighted mean and the gap, computed from the printed class Ns and means. No value was read from a figure image.

For the two slope differences, reversing the signs of each interval gives (−0.05, 3.23) and (−0.79, 4.74). These contain 1.59 and 1.98, and the first agrees with the printed p of 0.06. The likely reading is that the estimates were written as CCI minus UC and the intervals as UC minus CCI. The size of each difference is not in question.

The paper's text gives 262 CCI participants, while Table 1 prints 248 for the whole cohort, the number who entered the latent class analysis. If the printed overall means had been calculated over 262 people, the 14 people outside the printed 248 would have had to average 40.29 (BMI), 256.63 lbs (baseline weight), 29.16 mIU/L (fasting insulin) and 131.83 mmHg (systolic blood pressure). These values are plausible, so the denominator cannot be ruled out from the printed numbers alone. The paper does not state that the overall means were computed over 262, and Table 1 prints 248 as the denominator for these columns, so the 262 reading does not clear the check. The reading is reported as a benign alternative, not as a genuine non-finding.

For the one-year and two-year rows, the printed class Ns sum exactly to the printed N values (218 and 194). Weighting the same class means by the baseline class Ns (total 248) gives 223.7494 and 226.2204, which also do not reproduce the printed means. Matching the printed one-year mean would require the subgroup sum to be 48,566.04 rather than the 48,649.30 implied by the printed means (a shortfall of 83.26 lb-persons). Matching the two-year mean would require 43,686.86 rather than 43,759.64 (a shortfall of 72.78).

## Falsification Checks & Alternative Explanations

For the two slope differences, the alternatives are rounding (excluded, since the gaps are 1.54 and 1.19) and a reversed direction of subtraction. The second explains the numbers, but the paper does not state it, and an estimate and its interval must use the same direction. Both rows therefore stay sealed as printed.

For the weighted means, one further alternative cannot be excluded. Table 1 prints one N per column and does not say whether every participant had every measurement. If a few values were missing for a variable, its true class sizes would differ from the printed ones, and that could close gaps of this size. The paper discloses no such gaps for these rows, so the checks use the printed N.

Other alternatives considered for each weighted-mean row: rounding (the largest allowable gap is 0.01, and all six gaps exceed it); a 262-person denominator (discussed above, not cleared); baseline-N weighting for the one-year and two-year rows (not cleared); and a pooled-SD explanation. The pooled-SD feasibility ranges for BMI (8.5481 to 8.5587 against printed 8.53), baseline weight (56.3478 to 56.3585 against 56.28) and two-year weight (47.8277 to 47.8385 against 47.51) lie outside the printed SD but within the kernel's 2 percent padding, so they are noted and not counted as separate findings.

Items reported but not sealed, with reasons:

- Count of the CCI arm: the abstract and Outcomes text give 262 CCI participants, while Table 1, Table 3 and the latent class sentence give 248. The Methods explain this: the latent class analysis kept participants who stayed up to 12 weeks and logged ketones in at least two of the eight periods. This is not a finding.
- Table 3 subcohort (baseline eGFR <90): the SNK row prints N = 8. Table 1 eGFR stage counts for SNK give stage 2 = 4, stage 3a–b = 2 and stage 4 = 0, which sums to 6 under the usual stage cut-offs (stage 1 is eGFR ≥90). The other three classes match exactly (47, 47 and 11), and the subcohort total of 113 compares with 111 derived from the stage table. The paper does not print the stage definitions or the subcohort rule for this table, so this mismatch is not deterministic and is listed as unsealed.
- Table 1 p values: the paper gives ANOVA and chi-square p values without naming the comparisons, so they are not tested.
- Table 3 model estimates: the CCI overall slope (0.91) and the subcohort slope (3.04) are model-based. The class-weighted average of the Table 3 slopes is 0.78, but the identity does not apply to model estimates and is not sealed.
- Discrepancies within tolerance, not findings: the UC slope is −0.68 in the abstract and Results and −0.69 in Table 3 (gap 0.01, equal to the tolerance). The subcohort between-group difference is 1.98 in Results and 1.97 in the Discussion (gap 0.01).
- Text percentages in Results 3.6 (for example SNK hsCRP −57.5%, MNK −32.0%, LNK −40.7%, UNK −28.0%; WBC −20.6%, −10.7%, −2.9%, −3.7%) were recomputed from Table 4 values printed to one decimal and fall within the rounding bounds implied by those values.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and provisional. Six sealed findings concern descriptive means in Table 1. Their magnitudes are small (0.013 to 0.38 units on the scale of each mean) and none of them is part of the eGFR slope estimate. The other two concern the signs of the intervals printed with the eGFR slope differences. They do not change the size of the differences or the printed p value, so the headline impact is recorded as not affected. The audit does not test the latent class model, the linear mixed-effects slopes, the adjusted regression in Table 2, or the model-estimated values in Table 4. The supplementary material was not retrieved. Individual-level eGFR values are not printed, so eGFR was not recalculated from creatinine. The results depend on the printed two-decimal values; no value was assumed beyond the printed population sizes.
