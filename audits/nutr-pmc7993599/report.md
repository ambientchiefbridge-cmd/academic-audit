# Audit Report: The association of novel inflammatory marker GlycA and incident atrial fibrillation in the Multi-Ethnic Study of Atherosclerosis (MESA).

- Work ID: `nutr-pmc7993599`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0248644`
- PMCID: `PMC7993599`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a prospective cohort analysis of 6,602 MESA participants without clinical cardiovascular disease at baseline. It tests whether baseline plasma GlycA is associated with incident atrial fibrillation (869 cases over a median follow-up of 12.9 years), using Cox models with four progressively adjusted specifications. The canonical source is the PMC JATS XML for this article. The text, Tables 1 to 3, and their footnotes were read from the cached copy of that file, whose SHA-256 matches the snapshot value. The cached registry record for NCT00005487 was used only for the registration-date lead described below.

- `pmc_pmc7993599` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7993599&retmode=xml` (SHA-256: `5ae9c95986e65651dab37f27b3dc454dcfa6c93603d13d9ec24e9fe573bd06fa`)
- `ctgov_nct00005487` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00005487` (SHA-256: `a509cc4d8efab4de716457aa57040aca0ffc09f8b464bf5d2ce209bf0f4cc419`)

The supplementary tables S1 and S2 are listed as separate files in the source and were not parsed. All numbers below are labelled as printed (read from the article text), derived (computed by this audit from printed values), or figure-read (none were used for any verdict).

## Audited Claims & Verbatim Quotes

The headline claim is that GlycA was not associated with incident AF after full adjustment, with a per-SD hazard ratio of 0.97 (0.88 to 1.06). Table 1 reports baseline characteristics by AF status, Table 2 reports quartile and per-SD hazard ratios for GlycA, and Table 3 reports the same analysis for hsCRP, IL-6 and fibrinogen. The audited statements were the printed Table 1 P values, the printed subgroup means and SDs, the printed Table 2 hazard ratio and CI, and the printed Table 3 case counts.

The printed Table 3 fibrinogen row reads, in the publisher's table text, "Cases 177 230 223 227 868". The quartile counts are printed as 177, 230, 223 and 227, and the value 868 is in the column headed "Per 1 SD". The paper's footnote for that table reads, verbatim, "Sample size = 6,446 after excluding participants with missing data on IL-6 and Fibrinogen." The same footnote supports the printed quartile N values, which sum to 6,446.

## Deterministic Forensic Verification

Six substantive checks were counted and passed. One further computation did not reproduce and is reported without being counted. The passing checks were: Pearson chi-square recomputation of the printed Table 1 P values for education (printed 0.92, recomputed 0.918), diabetes (printed below 0.001, recomputed 0.00040), and race/ethnicity (printed below 0.001, recomputed 4.0e-8); subgroup-weighted mean and pooled SD conservation for age and for systolic blood pressure from the printed AF and non-AF means and SDs; and log-scale CI midpoint symmetry for the printed per-SD hazard ratio of 0.97 (0.88 to 1.06), where the derived midpoint is 0.966. The systolic blood pressure check passes only at the edge of the rounding allowance: the point estimate of the pooled SD is 21.35, which would print as 21, and the printed 22 is reachable only within the upper part of the rounding interval.

The uncounted computation is the Table 3 fibrinogen total. The four printed quartile counts sum to 857 (derived), and the printed total is 868. The difference is 11. The non-case counts derived from the printed quartile N values sum with 857 to the printed N of 6,446, so only the total row is in question. The printed quartile incidence rates (9.3, 12.9, 12.1 and 12.6 per 1,000 person-years) were also tested. Allowing for the rounding of each rate to one decimal, they imply a total of 72,990 to 73,628 person-years (derived). The printed overall rate of 11.7 implies 72,936 to 73,562 person-years for 857 cases, which overlaps that range, and 73,872 to 74,506 person-years for 868 cases, which does not overlap it. The printed quartile rates are therefore consistent with 857 and not with 868.

Two derived values deserve a note. The per-quartile person-years were not printed, so they were back-calculated from cases divided by rate, and their bounds use only the printed rounding. The 2x2 and multi-category tables used for the P-value checks were built from printed counts; where a complementary cell was needed, it was derived by subtraction from the printed AF total (869) or non-AF total (5,733).

Review note: an earlier version of this bundle counted the fibrinogen total as a defect. On review, the CRP and IL-6 rows of the same Table 3 were also summed. Their printed quartile cases (195, 230, 216, 207 and 140, 188, 256, 264) each sum to 848 (derived), matching their printed totals of 848, for the same footnoted sample of 6,446. Their printed rates imply 72,365 to 72,991 (CRP) and 72,189 to 72,872 (IL-6) person-years (derived), while the fibrinogen rates imply 72,990 to 73,628. The fibrinogen row therefore differs from the other two rows in cases and person-years as well as in its total, which points to a different analysis sample or a transcription difference for that row. Both are benign explanations that the printed text cannot exclude, so the fibrinogen total is reported as an uncounted discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown in the diagram is the arithmetic path by which the fibrinogen total could be reproduced. If the four printed quartile counts were correct, the printed total would need to be 857 for the table to be internally consistent. The printed quartile incidence rates are consistent with 857 cases and not with 868 under the rounding bounds described above. A printed total of 868 would hold only if at least one printed quartile count or quartile rate were different from what is printed, or if the overall rate were misprinted; no corrected value is stated anywhere in the article text or footnotes.

Sensitivity to rounding was checked for each derived value. For the HR midpoint, the point geometric midpoint of 0.88 and 1.06 is 0.966. Allowing each printed CI bound to vary by its rounding half-width of 0.005, the geometric midpoint ranges from 0.961 to 0.971, and the printed 0.97 lies inside that range, so the printed estimate is compatible with its CI. For the SBP pooled SD, the feasible range is 20.80 to 21.90, and the printed 22 requires the upper part of that range. For the Table 1 P values, the three chi-square variants (uncorrected, Yates and Fisher) differ slightly; the education P value matches only the uncorrected variant at two decimals, and the paper does not name the test.

No value in this report is read from a figure image. Figure 3, the restricted cubic spline, was not read, and no statement about the U-shape described in the text was tested.

## Falsification Checks & Alternative Explanations

For the fibrinogen total, the footnote check was run. The footnote for Table 3 explains the sample size of 6,446 but does not mention case counts, a different total, or a separate event definition, so it does not explain the 11-case difference. The most plausible benign explanation is a transcription or typesetting error in the total cell, either in the publisher's table or in the JATS conversion. That explanation was not checked against the published PLoS page or a correction notice, because the audit scope is the PMC source in the bundle. A second possibility is that the total counts a different event set, such as events in the 6,446 subset plus an unlisted group; the printed rates do not support that, because they are consistent with 857 cases.

For the Table 1 P values, the alternative explanation is that a different test was used (for example a Wilcoxon or t test for continuous rows, or a stratified test for categorical rows). The categorical rows checked here were reproduced by the Pearson chi-square test within rounding, so that explanation is not needed for those rows.

The precheck also raised a retrospective registration lead for NCT00005487. The registry start date is January 1999, and the first submission date is May 25, 2000, a gap of about 510 days. MESA is an observational cohort that enrolled participants between 2000 and 2002, and the registry entry describes the cohort rather than a pre-specified analysis plan. This lead was recorded and not counted as a finding.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic in the printed PMC text. Person-year counts, individual-level data, and the statistical code were not available, and the MESA data are restricted under a data use agreement, so no data-level reanalysis was possible. Supplementary tables S1 and S2 were not parsed, so the claims about the supplementary sensitivity model were not audited. The citation-integrity lookup returned HTTP 429 (rate limiting) and reference checks were not performed. The fibrinogen discrepancy depends on the PMC table text being an accurate rendering of the published table, which was not checked against the PLoS page.

Several uncounted discrepancies were noted. The abstract describes the study population as aged 45 to 85, while the Methods describe enrolment at ages 45 to 84. The sex interaction P value of 0.05 is described as not significant, which is borderline at the stated two-sided alpha of 0.05. The Table 1 P-value test is not named. None of these affects the counted checks, and none was counted as a finding.

The overall verdict is REPRODUCED_CLEAN on the six counted checks, which establish that the checked Table 1 and Table 2 values reproduce within rounding. The fibrinogen case total and its relation to the 848 cases in the CRP and IL-6 rows are reported as an uncounted discrepancy.
