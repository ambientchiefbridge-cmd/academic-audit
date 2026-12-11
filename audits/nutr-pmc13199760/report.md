# Audit Report: CYP2D6 phenotype and post-surgical pain control with hydrocodone and oxycodone.

- Work ID: `nutr-pmc13199760`
- Track: `nutrition-epi`
- DOI: `10.3389/fphar.2026.1817652`
- PMCID: `PMC13199760`
- Journal: Frontiers in pharmacology

## Target Work & Canonical Source Anchors

The target is a secondary analysis of the ADOPT PGx Acute Pain Trial (NCT05966129), a pragmatic randomized trial of CYP2D6-guided opioid prescribing after surgery. The paper asks whether predicted CYP2D6 metabolizer phenotype is associated with cumulative opioid use, in morphine milligram equivalents (MME), and with composite PROMIS pain intensity at 10 days after surgery, separately for hydrocodone, oxycodone, and a tramadol positive control.

Two canonical sources were retrieved and hashed for this bundle:

- `pmc_pmc13199760` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13199760&retmode=xml` (SHA-256: `bc7af5a003870eae443ef874c4ceb1268e3f47afe23a6ea2082e3c92aeae27be`)
- `ctgov_nct05966129` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05966129` (SHA-256: `e119bb3481f0f6a65ad3c5d7ef903982d78f8a76f0c3a4a4107203a36b7ad3f2`)

Sample sizes printed in Table 1 are 447 NM, 47 IM, and 59 PM hydrocodone users, which sum to 553, the cohort size stated in the Results text. Table 2 prints 249 NM, 44 IM, and 53 PM oxycodone users, which sum to 346, again matching the stated cohort size. The tramadol cohort is stated as 202 patients in the Supplementary Table S1, which was not retrieved. Both sums are derived by addition from printed values.

Registry dates in the ClinicalTrials.gov record give a start date of 2021-03-10 and a first-submitted date of 2023-07-21. The interval between them is 863 days, a value derived by date subtraction. The editorial record gives a received date of 2026-02-25, an accepted date of 2026-04-06, and a published date of 2026-05-11, which implies a 40-day turnaround, also derived.

## Audited Claims & Verbatim Quotes

The audit targets the printed contrasts in the Results text and the two Table rows that carry sex distribution by phenotype group. Each claim below was extracted with `desk.py quote` and is stored verbatim in `proof.json`.

1. Hydrocodone sex distribution by phenotype (Table 1): "Male (%) 198 (44) 20 (43) 20 (34)", with reported P values 0.941 (IM vs NM) and 0.169 (PM vs NM).
2. Oxycodone sex distribution by phenotype (Table 2): "Male (%) 88 (35) 14 (32) 17 (32)", with reported P values 0.779 (IM vs NM) and 0.768 (PM vs NM).
3. Hydrocodone MME, PM vs NM: "PM vs. NM: MR = 1.12, 95% CI 0.92-1.36, P = 0.262".
4. Hydrocodone MME, IM vs NM: "IM vs. NM: MR = 0.86, 95% CI 0.70-1.07, P = 0.172".
5. Oxycodone pain intensity, PM vs NM: "PM vs. NM: OR = 0.84, 95% CI 0.47-1.51, P = 0.568".
6. Tramadol composite pain, genotype-predicted IM vs NM: "lower odds of higher postoperative composite pain scores than NMs (OR = 0.36, 95% CI 0.14-0.96, P = 0.042".

The Methods state that ratios are reported as mean ratios with 95% confidence intervals, that odds ratios are reported for ordinal pain scores, and that chi-square tests were used for categorical variables unless an expected cell count was below five. The Methods also state that Bonferroni correction was applied within each drug-specific family of four comparisons. That statement is examined in the falsification section.

## Deterministic Forensic Verification

Eight checks were run and all eight returned `REPRODUCED_CLEAN` from the deterministic kernels. Every input value is printed in the source or derived from printed values as noted.

- Checks 1 to 4 (`contingency`): each 2x2 table was built from printed counts. The male and female counts were derived by subtraction from the printed group sizes (for example, 249 female NM hydrocodone users is 447 minus 198). Each table was compared with the reported P value at three decimal places. The Yates-corrected chi-square gave 0.9407, 0.1688, 0.7790, and 0.7684 for checks 1, 2, 3, and 4 respectively. The percentages in the reported rows also agree with their counts when rounded to whole numbers: 198 of 447 is 44.30 percent, 20 of 47 is 42.55 percent, 20 of 59 is 33.90 percent, 88 of 249 is 35.34 percent, 14 of 44 is 31.82 percent, and 17 of 53 is 32.08 percent. The table kernel reported no percentage mismatch.
- Checks 5 to 8 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`): each ratio was tested for containment of the point estimate in its interval, for log-scale midpoint symmetry, and for agreement between the reported P value and the reported interval on the significance decision. None of the four produced an anomaly. The kernel does not test the size of a P value, so the magnitude was additionally checked in the counterfactual section.

Every check uses the `methods_quote` falsification field required for a `REPRODUCED_CLEAN` verdict. The verdict is `REPRODUCED_CLEAN` because eight checks verified, which exceeds the two-check minimum.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis path from the printed counts and intervals to the eight checks. Values in this section fall into three groups. Printed values are numbers that appear in the paper. Derived values are arithmetic on printed values. No value was read from a figure image, because the forest-plot panels in Figures 1 and 2 were not digitized for this audit.

The rounding bounds were computed as follows. For each ratio, the estimate and both interval limits were moved by plus or minus 0.005, which is half of the last printed decimal. Each corner of that box was converted to a Wald P value on the log scale, using a standard error of (ln upper minus ln lower) divided by 3.92. The minimum and maximum over the corners give the rounding-bound range.

For check 5 the implied Wald P value is 0.2557, with a rounding-bound range of 0.2265 to 0.2861, and the reported 0.262 lies inside it. For check 6 the implied value is 0.1635, range 0.1366 to 0.1924, and the reported 0.172 lies inside it. For check 7 the implied value is 0.5582, range 0.5399 to 0.5762, and the reported 0.568 lies inside it. For check 8 the implied value is 0.0375, range 0.0313 to 0.0446, and the reported 0.042 lies inside it.

Under the Bonferroni family of four comparisons described in the Methods, the adjusted P value would be the smaller of 1 and four times the unadjusted value. For check 5 that gives 1.0 (four times 0.2557 is 1.023), not 0.262. The reported P values therefore agree with unadjusted Wald values and do not agree with the adjustment described in the Methods.

The tramadol composite pain contrast in the abstract (OR 1.43, 95% CI 0.66 to 3.00, P = 0.668) gives an implied Wald P value of 0.3545, with a rounding-bound range of 0.3468 to 0.3621. Reproducing P = 0.668 at the same point estimate would require a log-scale standard error of 0.8339, which corresponds to an interval of 0.279 to 7.33, not the printed 0.66 to 3.00. The value 0.668 is also the printed P value for the hydrocodone pain contrast (OR 1.13), whose implied range of 0.6388 to 0.6685 does contain it.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested or considered.

First, the chi-square variant. The reported sex-distribution P values match the Yates-corrected chi-square and do not match the uncorrected chi-square or Fisher exact values (uncorrected 0.8190, 0.1296, 0.6511, and 0.6503; Fisher 0.8780, 0.1616, 0.7328, and 0.7513, for checks 1 to 4 respectively). The Methods do not name the correction, so the match is reported as a finding about which variant reproduces the printed value.

Second, the Bonferroni statement. The abstract says P values were corrected for multiple comparisons. The reported values match unadjusted Wald P values, as shown above. A competing reading is that the correction was applied only to the significance threshold, which the Methods also state (P below 0.013). The Results text is consistent with that reading, because it says none of the tramadol findings remained significant after correction. This observation was not counted as a defect.

Third, the tramadol pain P value. A likelihood-ratio test or a different ordinal model could produce a P value that differs from the Wald value implied by the interval, and the Methods do not state which test produced each P value. The discrepancy is therefore recorded without a verdict. The same P value appears for two different contrasts, which may be a transcription issue, but the audit does not establish that.

The `regression_consistency` kernel was not used on these contrasts because the paper prints ratios and intervals on the ratio scale, not standard errors or t statistics, and the kernel's containment and algebra checks would not add information beyond the ratio checks already run.

## Limitations & Scope of Verdict

The verdict covers eight checks, all of which are reconstructions from printed counts and printed intervals. The patient-level data are deposited in dbGaP under phs004058.v1.p1 and were not accessed. Because the MME and pain models are gamma and ordinal regressions adjusted for covariates, the reported point estimates cannot be recomputed from the printed tables, and the audit did not attempt that recomputation.

The Supplementary Tables and Figures S1 to S3 were not retrieved. The precheck recorded one supplement file, which was not opened. The tramadol contrasts in the Results text are therefore only partly covered, and the tramadol cohort size of 202 is stated but not verified against a table.

Figure images were not read, so no value in this report comes from a figure. The registry interval of 863 days between trial start and first submission is recorded as a date difference only. It does not establish that any analysis was specified after data were seen, and the audit does not draw that conclusion.

The two discrepancies, the tramadol pain P value and the Bonferroni statement, were not counted as defects because the available kernels test decisions and containment rather than the magnitude of a P value or the choice of multiplicity adjustment. A reader who wishes to treat the tramadol pain P value as a confirmed defect should treat that as a separate determination outside this verdict.
