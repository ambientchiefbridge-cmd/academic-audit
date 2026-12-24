# Audit Report: Dyadic Coping in Patients Undergoing Radiotherapy for Head and Neck Cancer and Their Spouses.

- Work ID: `psyc-pmc6196240`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.01780`
- PMCID: `PMC6196240`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc6196240` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6196240&retmode=xml` (SHA-256: `df71cd128f53cf695503e67099f8332798415d883ad2d1e67de7360ba030af18`)

The paper is a secondary analysis of a pilot randomized trial of a couple-based intervention (SHARE) compared with usual medical care (UMC) for patients receiving radiotherapy for head and neck cancer and their spouses. The Methods section states that 30 dyads remained after four dropped out before the baseline survey, and that "Of the remaining 30 dyads, 15 were randomized to SHARE and 15 to UMC." The article has three tables in the cached JATS XML. Table 1 reports whole-sample baseline means, standard deviations and paired t-tests for patients (N = 30) and spouses (N = 30). Table 2 reports baseline and one-month follow-up means and standard deviations by arm. Table 3 reports ANCOVA results at baseline and follow-up. The three figures were not read, and no value in this report was taken from a figure image. The source is the PMC JATS record listed above; the publication timeline in the editorial metadata shows receipt on 2018-06-05, acceptance on 2018-09-03 and publication on 2018-10-15.

## Audited Claims & Verbatim Quotes

The audited claim is internal arithmetic of the baseline descriptive tables. Table 1 is described as the baseline descriptive result for the whole sample, and Table 2 gives the same baseline measures split by arm. Because the arms are stated to be 15 and 15, the whole-sample mean should equal the average of the two arm means, and the whole-sample standard deviation should follow from the two arm standard deviations and the two arm means under the pooled formula. Verbatim table cells used by the checks are: for patients' emotion-focused dyadic coping, Table 2 reads "EFDC 4.27 (0.73) 4.38 (0.64) 3.49 (1.33) 3.64 (1.14) 4.44 (0.66) 4.49 (0.79) 3.76 (1.26) 3.58 (1.22)", and Table 1 reads "3.93 (1.12) 4.10 (1.05) -1.27" for the same row. The randomization sentence quoted above is the design anchor for every conservation check.

## Deterministic Forensic Verification

I ran 12 subgroup weighted-mean conservation checks with the kernel mode `subgroup_weighted_mean_conservation` (check type `table_ratio_and_subgroup`). Each check uses the two arms at baseline (n = 15 each, total_n = 30), the whole-sample Table 1 mean and standard deviation as the total, two-decimal rounding for both, and the sample-SD convention. The six measures are PFSC, EFSC, PFDC, EFDC, NegDC and SatDC, each for patients and spouses. I ran the same check on every sibling row because the rule for conservation checks requires it, so the result below is the full set.

Eleven of the twelve checks reproduce. The kernel reports the implied pooled mean and an implied SD range for each. For the rows that reproduce, the implied means are 3.93 and 3.35 (PFSC), 3.265 and 2.715 (EFSC), 3.62 and 3.665 (PFDC), 4.10 (EFDC spouses), 1.565 and 1.565 (NegDC), and 4.27 and 3.93 (SatDC), against printed totals of 3.93, 3.35, 3.27, 2.72, 3.62, 3.67, 4.10, 1.57, 1.57, 4.27 and 3.93. The implied SD ranges contain every printed whole-sample SD.

One check fails. For patients' emotion-focused dyadic coping (EFDC), the two arm means 4.27 (SHARE) and 3.49 (UMC), each with n = 15, imply a pooled mean of 3.88. The whole-sample Table 1 value is 3.93. The gap is 0.05, against a kernel tolerance of 0.01 (two half-units at two decimals). The kernel therefore returns the anomaly `weighted_mean_conservation_violation`. The pooled SD check for the same row passes, with an implied range of 1.1201 to 1.1325 that contains the printed 1.12. This is sealed as `FINDING_CONFIRMED` (check `chk-efdc-patients-baseline-conservation`), with `headline_finding_impact` set to `does_not_affect_headline` and severity tier `tier2_table_arithmetic`.

Sibling rows that sit at the edge of tolerance are listed here because they pass but with the mean exactly one half-unit (0.005) away from the printed value: EFSC patients (3.265 against 3.27), EFSC spouses (2.715 against 2.72), PFDC spouses (3.665 against 3.67), and NegDC patients and spouses (1.565 against 1.57). These are inside the kernel tolerance and are not findings. The Table 1 SD for EFDC patients (1.12) passes with an implied range of 1.1201 to 1.1325, so the overlap with the printed interval 1.115 to 1.125 is narrow, from 1.1201 to 1.125.

Summary of the counts: I ran 12 conservation checks, sealed 12 (one as `FINDING_CONFIRMED` and eleven as `REPRODUCED_CLEAN`), and every failing row in the sibling set is listed in this section. The one failing row is the EFDC patient row.

Rows not sealed: the Table 1 paired t-values (column t) are not recomputed, because the paired SD of differences requires the simple patient-spouse correlation for each measure. Table 1 prints only the bold diagonal values, which the caption describes as partial correlations, so a deterministic recomputation is not available. Table 3 F and p-values are not recomputed, because the denominator degrees of freedom of the ANCOVA are not stated in the paper. Table 2 follow-up columns and Table 3 least-squares means are not checked against Table 1, because Table 1 is baseline only and least-squares means are covariate-adjusted, which the conservation rule excludes. The precheck also produced a terminal-digit dispersion lead (chi-square 67.92 on 104 decimal tokens drawn from the summary text, verdict code SYNTHETIC_DATA_DISPERSION_ANOMALY). No kernel check ties those tokens to one printed relation, and the terminal-digit distribution of rounded descriptive values depends on instrument scoring that the paper does not state, so I did not seal it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the two-arm weighted mean. With equal arms of 15, the whole-sample mean is the simple average of 4.27 and 3.49, which is 3.88. The printed value of 3.93 would require the UMC mean to be between 3.575 and 3.605 with the SHARE mean as printed, which is a derived range that propagates the rounding of both printed values. A one-digit change of the UMC mean from 3.49 to 3.59 would reproduce 3.93 exactly, so the printed mismatch could arise from that single digit or from the whole-sample cell. The paper does not allow the reader to tell which cell is in error.

The sensitivity runs are as follows. Dividing the variance by N rather than N minus 1 leaves the mean at 3.88 and moves the SD range to 1.1353 to 1.1477, which excludes the printed 1.12, so that alternative does not clear the check. Unequal arms of 17 SHARE and 13 UMC give a mean of 3.932, which matches 3.93, but the implied SD range becomes 1.0803 to 1.0927, which excludes 1.12. The reverse assignment of 13 SHARE and 17 UMC fails both the mean and the SD. A one-digit change to 3.59 gives an SD range of 1.1033 to 1.1155, which reaches the printed interval 1.115 to 1.125 only at its lower edge. None of the alternatives restores both printed statistics at the stated design.

The paired-test consequence is derived under a stated assumption. The printed EFDC patient-spouse difference is 3.93 minus 4.10, which is -0.17, and the printed t of -1.27 with n = 30 implies a standard deviation of differences of about 0.733. Using 3.88 instead of 3.93 gives a difference of -0.22 and a t of about -1.64 under the same standard deviation. Both values are non-significant at two-tailed 0.05 with 29 degrees of freedom. The effect on the paper's inferences is therefore limited to this descriptive cell.

## Falsification Checks & Alternative Explanations

The rerun for the sealed finding considered the benign alternatives the paper does not rule out. The Methods state the 15 and 15 arm sizes explicitly, and all 30 dyads completed the baseline survey, so no missingness is disclosed or implied in the baseline table. The sample SD convention was tested both ways. An unequal arm assignment was tested in both orders and was not a benign explanation, because it reproduces the mean only at the expense of the SD. A digit-level explanation (3.49 to 3.59) reproduces the mean exactly and the SD only at the edge. The kernel verdict stands as sealed.

The eleven clean rows are not counted as substantive corroboration of the whole table. They show that the arm means and standard deviations are consistent with the whole-sample descriptives for those measures under the stated design, which is what the check tests. They do not test the paired t-values, the correlations or the ANCOVA results.

The citation-integrity pass could not run. The precheck recorded an HTTP 429 response from the citation source, and `references_checked` is 0. No reference was verified by that route, and no citation claim is made in this report. The precheck recorded no Crossref updates, no prior-scrutiny leads and no retracted references for this article, and it found no linked preprint or newer published version. The `prior_scrutiny` object is therefore left empty.

## Limitations & Scope of Verdict

The verdict is limited to the internal arithmetic of the three printed tables and the Methods arm sizes. It does not evaluate the study design, the intervention, the measurement instruments or the conclusions drawn from the multilevel models in the text, which are not reproduced here. The finding concerns one baseline mean in Table 1 for one measure. Its magnitude is 0.05 on a mean of about 4 for a sub-scale whose items range from 1 to 5 (per the Table 2 footnote), and the kernel tolerance is 0.01. The paper states the Table 1 means without a footnote explaining a different denominator, and none of the alternative denominators tested reproduces both printed statistics.

The verdict does not establish which cell is wrong. The mismatch could arise in Table 1, in Table 2, or in the arm-size statement of the Methods. A single-digit change in the UMC mean (3.49 to 3.59) is one candidate that reproduces the printed mean, and the paper does not contain the individual-level data that would settle which cell is in error. No raw data, supplement or analysis code was available, and the supplement count in the precheck is zero.

The paired t-values, the correlation matrix and the ANCOVA p-values are outside the scope of the deterministic checks in this bundle, for the reasons given above. Only one check type was sealed as a finding. Eleven checks were sealed as clean. The overall verdict FINDING_CONFIRMED is limited to the sealed conservation check.
