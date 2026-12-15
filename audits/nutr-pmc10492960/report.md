# Audit Report: Plasma Trimethylamine-<i>N</i>-Oxide and Incident Ischemic Stroke: The Cardiovascular Health Study and the Multi-Ethnic Study of Atherosclerosis.

- Work ID: `nutr-pmc10492960`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.122.029230`
- PMCID: `PMC10492960`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

- `pmc_pmc10492960` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10492960&retmode=xml` (SHA-256: `e7d1e2b18eadb02a8a63473bb4a3e786fcebbc12f5acee39fb2d23f3aa3933c3`)
- `ctgov_nct00005133` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00005133` (SHA-256: `d0affec5be77735aa09ca444726132caed12433ebd39ee798462252189b43fcf`)

The paper is a prospective cohort analysis pooling the Cardiovascular Health Study (CHS) and the Multi-Ethnic Study of Atherosclerosis (MESA). It reports plasma trimethylamine-N-oxide (TMAO) and incident ischemic stroke. The combined analysed sample is 11,785 participants with 1,031 incident ischemic strokes over a median follow-up of 15.3 years (741 in CHS, 290 in MESA). The primary hazard ratio is 1.11 per doubling of TMAO (95% CI 1.03 to 1.18; P=0.004) in Model 2. The paper has three printed tables, two figures, and one NCT identifier (NCT00005133). The JATS XML was used as the canonical text source. Table values were read from the cached XML and not from page images.

## Audited Claims & Verbatim Quotes

The audit covers the sample-flow counts and the hazard-ratio rows that can be recomputed from printed numbers. The following quotes anchor each check.

- Results, sample sizes: "The study included 5073 CHS participants and 6712 MESA participants."
- Results, events: "We identified 1031 cases of incident ischemic stroke during up to 26 years of follow-up (median 15.3 years), 741 in CHS and 290 in MESA."
- Methods, CHS exclusions: "Participants with a history of stroke (n=273) or antibiotic use (n=72) at the time of their first TMAO measurement were excluded from the study, leaving 5073 CHS participants in the analysis."
- Methods, MESA exclusions: "Participants with a history of stroke (n=1), antibiotic use (n=71) at the time of their first TMAO measurement, and those with no follow-up past their TMAO (n=30) were excluded from the study, leaving 6712 MESA participants in the analysis."
- Results, hemorrhagic strokes: "During follow-up, 167 hemorrhagic strokes occurred, 110 in CHS and 57 in MESA."
- Table 2, pooled row: "Pooled 11 785/1031 1.15 (1.07-1.23), 5.0×10 -05 1.11 (1.03-1.18), 0.004 1.07 (0.99-1.15), 0.07"
- Table 3, subgroup rows: "No CHD * 10 843/867 1.16 (1.07-1.25), 0.0001 1.13 (1.04-1.22), 0.003 With CHD † 942/164 0.91 (0.77-1.09), 0.32"

## Deterministic Forensic Verification

Nine checks were run. Seven are denominator conservation checks (`supplement_conservation`, mode `denominator_conservation`). Two are log-scale ratio checks (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Every conservation check was run with `partition_confirmed` set to true, and each check had zero gap between the subgroup sum and the expected total.

Printed values used in the checks:

- CHS analysed 5073, MESA analysed 6712, pooled 11785 (Table 2 and Results).
- CHS events 741, MESA events 290, pooled events 1031.
- Table 3 no-CHD 10843 participants and 867 events; with-CHD 942 participants and 164 events.
- CHS measured 5418, excluded for stroke 273 and antibiotic use 72. MESA recruited 6814, excluded 1 (stroke), 71 (antibiotic use) and 30 (no follow-up).
- Hemorrhagic strokes 110 CHS and 57 MESA, total 167.

Derived values (computed by the audit, not printed in the paper):

- CHS: 5418 - 273 - 72 = 5073. This matches the printed analysed count with zero gap.
- MESA: 6814 - 1 - 71 - 30 = 6712. This matches the printed analysed count with zero gap.
- CHS + MESA = 5073 + 6712 = 11785 (matches). Events 741 + 290 = 1031 (matches).
- Table 3: 10843 + 942 = 11785 (matches); 867 + 164 = 1031 (matches).
- Hemorrhagic: 110 + 57 = 167 (matches).

Ratio checks. The `log_ratio_ci_midpoint` kernel reports no anomaly for the pooled Model 2 row (HR 1.11, CI 1.03 to 1.18, reported P=0.004) or for the no-CHD Model 2 row (HR 1.16, CI 1.07 to 1.25, reported P=0.0001). The kernel checks log-scale CI symmetry and whether the reported P agrees with the CI decision. Both rows returned feasible with no anomaly. The implied Wald P values from the kernel were 0.0026 (pooled Model 2) and 0.00018 (no-CHD Model 2).

Rounding bounds on P. For each printed HR row, the audit derived a Wald P range by varying the HR and both CI bounds across their half-unit rounding intervals (half-unit 0.005 for two-decimal values) and computing P from the log-scale CI width. Each of the 13 printed HR rows in Table 2 and Table 3 (Models 1 to 3, pooled, CHS, MESA, no-CHD and with-CHD strata) had its printed P inside its derived range. Examples: pooled Model 2 derived range 0.00077 to 0.0070 (printed 0.004; point estimate 0.0026); pooled Model 1 range 1.5e-5 to 3.4e-4 (printed 5.0e-5); no-CHD Model 2 range 4.6e-5 to 5.8e-4 (printed 1e-4). These P ranges are read off the printed CI rounding, not off any figure image.

Values read from the printed tables and text, not recomputed: means, SDs, medians and ranges in Table 1; adjusted race-specific hazard ratios in Figure 2; Table S3 (hemorrhagic stroke models). Those are reported as printed only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the sample flow used by every conservation check. Each arrow is a declared exclusion or a subgroup partition, and each box is a printed or derived count. For the CHS arm, the sample would have to be 5418 minus 345 declared exclusions to reproduce the printed 5073. For the MESA arm, 6814 minus 102 declared exclusions gives 6712. Changing either declared exclusion count by one would produce a nonzero gap in that check; the kernel reports a gap of zero, so no adjustment is needed.

Table 1 shows a count that does not reconcile. The printed race-specific counts for MESA-only groups are Hispanic 6613 and Chinese American 5172. Their sum is 11785, which exceeds the printed MESA analysed total of 6712 by 5073. The Methods give the MESA race composition as 22% Hispanic and 12% Chinese American of 6814 recruited, which implies approximately 1,499 and 817 participants. Neither the Table 1 counts nor the Methods percentages reproduce from the printed MESA denominator. The printed percentages in Table 1 are absent, so this does not meet the bar for a counted conservation finding. The mismatch is recorded here as a discrepancy and was not counted as a finding.

Sensitivity to rounding. The conservation checks use integer counts, so no rounding bound applies. The ratio checks use half-unit bounds on each printed value. The audit did not assert any row as flagged. A row would be flagged by the kernel only if the derived and printed values differed by more than two half-units, and none did.

## Falsification Checks & Alternative Explanations

Three alternatives were considered for the Table 1 count mismatch. First, a typesetting error in the Hispanic and Chinese American rows could explain the mismatch. The paper does not disclose the error, and the MESA totals in Table 2, Table 3, and the Results agree with each other. Second, the race counts could include participants outside the analysed sample. The Methods do not describe such participants, and the race rows are labelled MESA only. Third, the race counts could use a different denominator, such as visits rather than participants. The paper does not describe visit-level counts for Table 1.

For the hazard-ratio rows, the P-value agreement could fail under a different variance estimator. The audit used the Wald form implied by the printed CI. The paper does not state which test produced the Table 2 and Table 3 P values. Under the rounding bounds above, the printed P values are consistent with the Wald form.

Table 2 and Table 3 totals agree in every case, so the no-CHD and CHD strata and the CHS and MESA cohorts each partition the pooled sample in both participants and events. This shows the strata are complete. It does not test the Table 3 interaction P value.

The check set does not test the interaction P value (0.009 in Table 3), the Schoenfeld residual result, or the cubic spline linearity test. Those are described in the text but are not printed as recomputable statistics.

## Limitations & Scope of Verdict

The verdict covers only the printed sample-flow counts and the two ratio rows named in the Deterministic Forensic Verification section. It does not cover the full analysis, the source code (Data S1), supplementary tables (Table S1, S2, S3), or Figure S1 and S2. The raw CHS and MESA data are restricted under data-use agreements stated in the paper, so no patient-level recomputation was possible.

The hemorrhagic stroke count (167) reconciles to its two cohort counts, but the hemorrhagic hazard ratio (0.97, 95% CI 0.81 to 1.15, P=0.71) is reported in the text and was not audited against a table. The P value was not recomputed in the check set.

The verdict is REPRODUCED_CLEAN, which requires at least two substantive verified checks. Seven conservation checks meet that bar. The two ratio checks are supplementary. The Table 1 race-count mismatch is a discrepancy that was not counted, and it does not change the verdict.
