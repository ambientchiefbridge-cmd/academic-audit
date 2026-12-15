# Audit Report: Clinical trial links oncolytic immunoactivation to survival in glioblastoma.

- Work ID: `ml-pmc10620094`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-023-06623-2`
- PMCID: `PMC10620094`
- Journal: Nature

## Target Work & Canonical Source Anchors

This bundle audits the printed hazard ratios in the Nature article on the CAN-3110 oncolytic virus phase 1 trial in recurrent high-grade glioma. The cached canonical sources are listed below with their recorded hashes.

- `pmc_pmc10620094` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10620094&retmode=xml` (SHA-256: `bebacd26a406cf3138bb1df5cef5aaac417dc91924390253dabc5c129ddfe880`)
- `ctgov_nct03152318` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03152318` (SHA-256: `c7f395a6d661d2b5b501d8ee7531c5a42ff8fb2dcbc612e39f08ba23cfbfaf48`)

The article reports 41 patients (42 interventions). The enrolment counts by recurrence number printed in the text (18, 9 and 3 for cohorts 1 to 9; 5, 3, 1 and 3 for cohort 10) sum to 42, which matches the 42 interventions in the Figure 1a legend. This sum was derived for this report and was not counted as a check.

## Audited Claims & Verbatim Quotes

The audited claims are the printed hazard ratios (HR), 95% confidence intervals and P values in the Figure 1 legend (overall survival, IDH-mutant subgroups) and in a progression-free survival figure legend (IDH-mutant subgroups). A fifth row comes from a figure legend for the PBMC clonality analysis. Each row is quoted from the JATS full text with `desk.py quote`. The five quotes are the source locators stored in `proof.json`, one per check.

The overall survival row for the IDH-mutant anaplastic oligodendroglioma subgroup reads: "0.07 (95% CI = 0.01-0.49, P = 0.0079". The row for the IDH-mutant anaplastic astrocytoma subgroup reads: "1.09 (95% CI = 0.38-3.16, P = 0.87". The progression-free survival rows read: "0.30 (95% CI, 0.10-0.86, p = 0.026" and "2.63 (95% CI: 0.91-7.65, CoxPH p = 0.075". The clonality row reads: "HR increased = 2.79 (95% CI = 1.08-7.21), P = 0.034".

The article also reports Kaplan-Meier medians with confidence intervals (for example 11.6 months, 95% CI 7.8 to 14.9), and two log-rank P values (0.007 and 0.9) for HSV1 and HSV2 serostatus. These were not audited, because a median and a log-rank P cannot be recomputed from the printed summary alone.

## Deterministic Forensic Verification

Five rows were run through the `table_ratio_and_subgroup` check in `log_ratio_ci_midpoint` mode, with `reported_p` supplied. Five rows were run and five are sealed in this bundle. All five intervals are wide (width above 0.05 on the natural scale), so the midpoint test is not limited to containment.

The printed values are the ratio, the two interval limits and the P value. The following values were derived by the auditor from the printed interval: the standard error on the log scale (half the difference of the log limits divided by 1.96 times 2), the Wald z statistic, and the two-sided P value. The overall survival IDH-mutant anaplastic oligodendroglioma row gives SE 0.993, z of -2.678 and central P of 0.0074 against a printed 0.0079. The anaplastic astrocytoma row gives SE 0.540, z of 0.159 and central P of 0.873 against a printed 0.87. The progression-free survival anaplastic oligodendroglioma row gives SE 0.549, z of -2.193 and central P of 0.0283 against a printed 0.026. The progression-free survival anaplastic astrocytoma row gives SE 0.543, z of 1.780 and central P of 0.0750 against a printed 0.075. The clonality row gives SE 0.485, z of 2.119 and central P of 0.0341 against a printed 0.034.

Rounding envelopes were computed by varying each printed ratio and each interval limit by plus or minus half a unit in its last printed decimal (0.005 for two-decimal values) and recomputing P. The resulting P envelopes are 0.0021 to 0.0271 (overall survival, oligodendroglioma), 0.866 to 0.881 (overall survival, astrocytoma), 0.0225 to 0.0351 (progression-free survival, oligodendroglioma), 0.0736 to 0.0764 (progression-free survival, astrocytoma) and 0.0333 to 0.0350 (clonality). Every printed P lies inside its envelope, so no row was counted as a discrepancy.

Rows near a threshold: the progression-free survival astrocytoma row (P 0.075) is above 0.05 and is reported as not significant. The clonality row (P 0.034) and the progression-free survival oligodendroglioma row (P 0.026) are below 0.05 but sit within a few hundredths of it. None of the five rows misses its envelope.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain used for each row: printed ratio and interval, the derived log-scale standard error, the z statistic, and the comparison of the recomputed P with the printed P inside its rounding envelope. The chain does not address the trial's mechanism. It only shows how the printed numbers were checked.

For a discrepancy to appear, a printed P would have to fall outside its envelope. For the overall survival oligodendroglioma row, the printed P would have to be below 0.0021 or above 0.0271 to flag. For the progression-free survival astrocytoma row, a printed P below 0.0736 or above 0.0764 would flag. The printed values sit well inside these bands. Every value in this section was computed from the printed numbers in the script that built the bundle. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Five falsification checks were run, one per row. The methods quote used for each row is the printed sentence "P values calculated using two-sided Cox proportional-hazard tests are shown on the right for each covariate." The methods text available to the auditor did not describe the survival test beyond the figure legends, so the test family is taken from the legends.

An alternative explanation for a small P difference is a different Cox test (Wald, score or likelihood-ratio). The legends do not name which variant was used for the hazard ratios. This is why small P differences were held inside the envelope and not reported as findings. A second alternative is that the interval limits were computed with a different method, for example a profile-likelihood interval. The log-scale midpoint test is symmetric for Wald intervals and would show a clear asymmetry if the interval method were different and the difference were large. No such asymmetry was found in the five rows.

Discrepancies seen but not counted. The overall survival figure legend gives 32 IDH wild-type rGBM patients for panel b, while the panels for HSV1 and HSV2 serostatus use 31 patients. The text searched did not state the reason for the difference, and it was not counted. The HSV1 split (9 and 22, total 31) and the HSV2 split (24 and 7, total 31) each sum to 31, which is internally consistent. Nine of 41 patients is 21.95 percent, which rounds to the printed 22 percent. These are derived consistency checks and were not counted as substantive checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five arithmetic rows. It is limited to whether the printed ratios, intervals and P values agree with one another within rounding. It does not test the survival analysis, the trial design, the patient-level data or the mechanism described in the article. Patient-level data were not available.

Not audited: the Kaplan-Meier medians and their intervals, the HSV1 and HSV2 log-rank P values (0.007 and 0.9), because a median and a log-rank P cannot be recomputed from printed summaries; the Table 1 and Table 2 adverse-event counts, because no totals or percentages are printed in them; and the Extended Data demographic tables (Extended Data Tables 1 to 4), which the cached XML supplies only as image graphics. None of these images was read, so no value was taken from a figure. The 37 supplementary files listed in the precheck were not opened. The reference list check returned an HTTP 429 error during precheck and no citation check was completed.
