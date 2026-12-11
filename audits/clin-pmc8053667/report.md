# Audit Report: Identification of psychiatric disorder subtypes from functional connectivity patterns in resting-state electroencephalography.

- Work ID: `clin-pmc8053667`
- Track: `clinical-trials`
- DOI: `10.1038/s41551-020-00614-8`
- PMCID: `PMC8053667`
- Journal: Nature biomedical engineering

## Target Work & Canonical Source Anchors

- `pmc_pmc8053667` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8053667&retmode=xml` (SHA-256: `dc72bfe4ec0dacebdf8aeb8d04624cab8df2a21aa1ca9f02ff41ffd96e467539`)
- `ctgov_nct01407094` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01407094` (SHA-256: `3e2cd8b75576138204e366b5fdaf5fd3cd791d11aa7d163a0c3e9fa250e478aa`)

The paper reports a machine-learning pipeline that clusters resting-state EEG power-envelope connectivity into two subtypes in PTSD and MDD datasets. The cached JATS full text reports four EEG datasets. Dataset 1 is the discovery PTSD sample. Dataset 2 is a PTSD sample of 135 patients (72 in the original submission cohort and 63 added later, stated as 72 + 63). Dataset 3 is an unmedicated MDD sample (N=228) and dataset 4 is a clinic-recruited MDD sample (N=179). The results text also reports a psychotherapy treatment-response analysis in PTSD with F tests for group-by-time interactions on two clinician-rated PTSD scales, CAPS-IV and CAPS 5. The only registered trial identifier in the paper is NCT01407094. Its cached registry record describes a randomized sertraline and bupropion study in major depressive disorder, with a single primary outcome of the 17-item Hamilton Rating Scale for Depression at week 8, a start date of 2011-07-29, and a primary completion date of 2016-04. The paper's treatment-response F tests use CAPS outcomes, so the registry record was not matched to any reported test in this audit.

## Audited Claims & Verbatim Quotes

This audit checked the ten F tests that the results text reports for the group-by-time interaction between subtypes in the psychotherapy analysis. Each statistic was extracted with `desk.py quote` from the cached JATS full text, so every quote below is verbatim from the source. Two representative quotes are reproduced here. The first is a subtype 1 versus subtype 2 group-by-time contrast for CAPS-IV and CAPS 5: "subtype 1 had a better treatment outcome compared to subtype 2 (group x time interaction: F(1,123)=9.04, p=0.0032, Cohen's d =0.80 for CAPS-IV and F(1,123)=4.38, p=0.039, Cohen's d =0.59 for CAPS". The second is the prolonged-exposure contrast: "subtype 1 had significantly better outcome across both treatments, as well as separately for PE (F(1,38)=7.23, p=0.011 for CAPS-IV and F(1,38)=2.90, p=0.097 for CAPS 5)". The remaining eight tests use the same format, with denominator degrees of freedom of 81, 109, and 34 as printed in the text; the text does not state which treatment arm each denominator belongs to. The clustering accuracies, sensitivities, and the fMRI classification accuracy stated in the text were not recomputed, because the cached source contains no confusion matrices or per-subject classifier outputs.

## Deterministic Forensic Verification

Each of the ten F tests was recomputed as an upper-tail F probability with the stated numerator and denominator degrees of freedom (df1 = 1 in all cases). Both the printed F statistic and the printed p value were treated as rounded. The F statistic was assumed to be rounded to two decimals, so the true value lies in an interval of width 0.01 centred on the printed value. The p value was assumed rounded to the number of decimals printed in the text. The rounding interval for the recomputed p value was then compared with the printed p interval. The point estimates in the precheck output were flagged `p_consistent: false` for several tests because they were compared with the printed p value without rounding. Under the rounding bounds computed here, all ten tests overlap.

Printed values are the F statistic, the degrees of freedom, and the p value in the results text. Derived values are the recomputed p values and their bounds, which were computed with scipy 1.18.1 from the F distribution. No values were read from a figure image.

| Test | Printed p | Point p (derived) | Bounds from F rounding (derived) | Rounding interval of printed p (derived) | Overlap |
|---|---|---|---|---|---|
| F(1,123)=9.04 | 0.0032 | 0.003203 | [0.003195, 0.003211] | [0.003150, 0.003250] | yes |
| F(1,123)=4.38 | 0.039 | 0.038418 | [0.038310, 0.038527] | [0.038500, 0.039500] | yes |
| F(1,38)=7.23 | 0.011 | 0.010587 | [0.010562, 0.010612] | [0.010500, 0.011500] | yes |
| F(1,38)=2.90 | 0.097 | 0.096747 | [0.096470, 0.097025] | [0.096500, 0.097500] | yes |
| F(1,81)=4.75 | 0.032 | 0.032203 | [0.032115, 0.032291] | [0.031500, 0.032500] | yes |
| F(1,81)=2.41 | 0.12 | 0.124461 | [0.124077, 0.124847] | [0.115000, 0.125000] | yes |
| F(1,109)=4.76 | 0.031 | 0.031276 | [0.031189, 0.031363] | [0.030500, 0.031500] | yes |
| F(1,109)=4.46 | 0.037 | 0.036982 | [0.036879, 0.037086] | [0.036500, 0.037500] | yes |
| F(1,34)=3.09 | 0.088 | 0.087776 | [0.087530, 0.088022] | [0.087500, 0.088500] | yes |
| F(1,34)=9.31 | 0.0044 | 0.004399 | [0.004390, 0.004409] | [0.004350, 0.004450] | yes |

Each check was also run through `desk.py seal` with the `nhst` kernel. The kernel returned REPRODUCED_CLEAN for all ten, because the largest absolute difference between a recomputed and a printed p value is 0.00446 (F(1,81)=2.41), below the kernel's drift threshold of 0.005. The kernel's point-estimate comparison also marked several tests as not matching at the printed precision, which is why the rounding-bound table above is reported as the basis for the verdict.

The text reports two sets of PE contrasts with different denominator degrees of freedom for the same CAPS-IV and CAPS 5 outcomes: F(1,38) in one sentence and F(1,34) in a later one. The text does not state whether these are different subsamples. This difference was recorded and not counted as a defect. The F(1,81) and F(1,109) tests are reported in separate sentences without a stated subsample label. The arithmetic sums that can be checked from the text also agree: 72 + 63 = 135 patients in dataset 2, and 21.0% + 79.0% = 100.0% for the healthy-control misidentification rates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for each test. The printed F statistic and degrees of freedom are converted to an upper-tail p value. The same computation is repeated at the lower and upper bounds of the F rounding interval, and the resulting interval is compared with the rounding interval of the printed p value. A test is counted as reproduced when the two intervals overlap.

The sensitivity to rounding is largest where the printed p value has the fewest decimals. The F(1,81)=2.41 test has the widest bounds in the table, and its recomputed p value of 0.124461 lies just inside the printed interval of [0.115, 0.125] for p = 0.12. Across the rounding interval of the printed F statistic (2.405 to 2.415), the recomputed p ranges from 0.124077 to 0.124847, a span of about 0.0008 that stays inside the printed interval of [0.115, 0.125]. No counterfactual value was needed to reproduce any reported test, so no alternative F statistic is proposed.

For the fMRI classification result, the text reports an accuracy of 83.9% with sensitivities of 85.7% for subtype 1 and 81.2% for subtype 2. Accuracy is a class-size-weighted average of the two sensitivities, so for any class sizes it must lie between 81.2% and 85.7%. The printed 83.9% satisfies this bound. Because the class sizes are not printed, the balanced average (85.7 + 81.2) / 2 = 83.45% was not used as a check, and the difference from 83.9% is not interpreted.

## Falsification Checks & Alternative Explanations

The REPRODUCED_CLEAN verdict requires each nhst check to pass the kernel's methods-quote requirement, which is satisfied by the verbatim results-text sentence stored with each check. Tailedness was set to two-sided. An F test with one numerator degree of freedom is the square of a two-sided t test on the same data, so the upper-tail F probability is the two-sided t p value and no one-sided adjustment applies.

The precheck flagged the registry record of NCT01407094 as retrospectively registered. The registry record shows a study first submission date of 2011-07-25, which precedes the recorded start date of 2011-07-29, so the flag does not describe a registration after enrolment began. The flag was not carried into this verdict.

The alternative explanation for the disagreement between the two PE denominators (38 and 34) is that the two sentences describe different subsamples, for example after exclusions for missing outcomes. The text does not state this, so the disagreement is reported here as an unexplained difference. It does not affect the reproduction of any individual p value, because each test is recomputed from its own printed degrees of freedom.

The ML classification accuracies and the clustering stability results depend on feature selection, the sparse clustering algorithm, and the cross-dataset classifier. None of these were recomputed. The fMRI and EEG classification claims are not counted toward the verdict.

## Limitations & Scope of Verdict

The verdict covers only the ten F tests that appear verbatim in the results text, as extracted from the cached JATS full text. The verdict does not cover the classification accuracies, the sparse clustering output, the permutation and gap-statistic results, the fMRI validation, or the healthy-control misidentification analysis, because the cached source contains no tables, confusion matrices, or per-subject data for those analyses. Supplementary figures and tables were referenced but not cached, so no values from them were used.

The F tests were checked for internal consistency between the printed statistic, degrees of freedom, and p value only. The audit does not verify the group sizes that produced each degrees-of-freedom value, because the sample sizes per analysis are not printed in the results text. The two PE denominators (38 and 34) were reported as an unexplained difference rather than as a defect.

Values read from a figure image were not used. Every number in this report is either printed in the source text, derived from printed values, or computed from the F distribution with the rounding bounds stated above. The verdict is limited to arithmetic consistency of the reported tests and makes no statement about the validity of the subtyping method, the clinical interpretation, or the trial outcomes.
