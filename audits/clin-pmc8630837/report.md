# Audit Report: Cognitive behavioral therapy for irritable bowel syndrome induces bidirectional alterations in the brain-gut-microbiome axis associated with gastrointestinal symptom improvement.

- Work ID: `clin-pmc8630837`
- Track: `clinical-trials`
- DOI: `10.1186/s40168-021-01188-6`
- PMCID: `PMC8630837`
- Journal: Microbiome

## Target Work & Canonical Source Anchors

The audited paper reports a secondary analysis of 84 adults with Rome III irritable bowel syndrome who received cognitive behavioral therapy (CBT) in the Irritable Bowel Syndrome Outcome Study (ClinicalTrials.gov NCT00738920). Of these 84 neuroimaging participants, 58 (69 percent) were classified as responders and 26 (31 percent) as non-responders, using a 50-point or greater decrease on the IBS Symptom Severity Scale. Fecal samples were collected from 34 CBT recipients. The paper reports resting-state functional connectivity, diffusion tensor imaging, and gut microbiome analyses, with three printed tables of statistics.

Two canonical sources were retrieved and their hashes recorded in `source_snapshot.json`. The PMC JATS XML (`pmc_pmc8630837`) has SHA-256 `945be99fce187b329fae333aee6ada18b33b5f8bb941921ac2d9139788b61487`. The ClinicalTrials.gov record (`ctgov_nct00738920`) has SHA-256 `93caa5c9c313e38664175641c3a55001071890be030631e39358f3f27e36b387`. The registry lists CGI-I (patient version) as the primary outcome and IBS-SSS change as a secondary outcome. The paper's responder threshold is defined on IBS-SSS. The paper has five figures and two supplementary files; none were opened, and no figure image was read for any value in this report.

## Audited Claims & Verbatim Quotes

Two printed rows that pair a test statistic, degrees of freedom and a p-value were counted as checks. Each quote in proof.json was extracted with the desk.py quote tool and is verbatim from the JATS source.

- chk-table1-responder-row1-paired-t-p (printed, Table 1): right anterior transverse temporal gyrus to right anterior insula connectivity in responders, t = -4.07, df 117, p = .0001.
- chk-table2-adc-brainstem-partial-r-p (printed, Table 2): ADC in the brainstem with POMS positive score, partial r = .41, df 42, p = .006.

Two Table 3 rows were examined and are described below but not counted: Bacteroides with brainstem to left lateral temporal gyrus connectivity, r = -.63, df 27, p = .011, q = .022; and Unclassified S24-7 with brainstem to right planum temporale connectivity, r = -.55, df 27, p = .041, q = .041.

## Deterministic Forensic Verification

The nhst kernel recomputes a two-sided p-value from each printed statistic and df and compares it with the printed p at the printed precision. For t = -4.07 on df 117 the recomputed p is 0.000086, which rounds to the printed .0001 at four decimals. For the partial correlation r = .41 on df 42, the t transform t = r * sqrt(df / (1 - r^2)) gives a two-sided p of 0.0057, which rounds to the printed .006. The kernel returns REPRODUCED_CLEAN for both. Other Table 2 rows checked by the auditor also reproduce (r = .38, df 41: 0.0120 against printed .012; r = .36, df 49: 0.0095 against printed .009) but were not counted as separate checks. Values in this section are derived by the kernel or by scipy.stats from printed values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from a printed statistic to a recomputed p and a per-check verdict. Both counted checks reproduce within the rounding bounds of the printed statistics, and neither depends on a tails assumption beyond the two-sided form that also reproduces the other Table 2 rows.

For the uncounted Table 3 rows, the two-sided p at the printed df 27 is 0.00025 for r = -.63 and 0.0020 for r = -.55. The printed p-values would instead correspond to roughly df 13 and df 12 at the printed r. The significance decision at 0.05 is the same either way.

## Falsification Checks & Alternative Explanations

The Table 3 rows were not counted as a finding. Table 3 is described as associations in responders, and the text reports stool samples from 34 patients, of whom 22 were responders. A partial correlation controlling for age and sex among at most 22 responders allows at most 18 df, so the printed df of 27 cannot be the df of the analysis as described, while the printed p-values are consistent with df near 12 to 13, which a subset of responders with both imaging and stool data would give. A misprinted df column is therefore a plausible benign explanation, and the printed p and q values may be correct. The paper's supplementary tables, which might state the Table 3 sample, were not opened. Tails are not stated; the two-sided form reproduces Table 2.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on two counted checks from Tables 1 and 2. It does not cover the Table 3 rows, whose printed df and p-values are mutually inconsistent as described above; the source of that inconsistency cannot be resolved from the main text. The q-values were not recomputed because the multiple-testing family is not stated. The audit does not address the random forest classifier, DESeq2 or Adonis analyses, diffusion maps, metabolomics, figures, or supplementary files, and it makes no claim about the effect of CBT or the clinical significance of the results. Values in this report are printed in the source, derived by the kernel from printed values, or derived by the auditor with scipy.stats from printed values.
