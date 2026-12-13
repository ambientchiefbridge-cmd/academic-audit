# Audit Report: Randomised clinical trial: Pemafibrate, a novel selective peroxisome proliferator-activated receptor α modulator (SPPARMα), versus placebo in patients with non-alcoholic fatty liver disease.

- Work ID: `clin-pmc9292296`
- Track: `clinical-trials`
- DOI: `10.1111/apt.16596`
- PMCID: `PMC9292296`
- Journal: Alimentary pharmacology & therapeutics

## Target Work & Canonical Source Anchors

The target is a 72-week, placebo-controlled, double-blind, parallel-group phase 2 trial of pemafibrate 0.2 mg twice daily in adults with non-alcoholic fatty liver disease, conducted at 16 centres in Japan. The published text reports 118 randomised patients (60 placebo, 58 pemafibrate), a full analysis set of 118, and a safety set of 118. The primary endpoint is the percentage change in MRI-PDFF liver fat from baseline to week 24.

Canonical sources used for this bundle:

- `pmc_pmc9292296` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9292296&retmode=xml` (SHA-256: `94fdeb987137ffef64eb2727f7d0f8316fd8aace434ca51ffcb4959f49a7b14c`)
- `ctgov_nct03350165` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03350165` (SHA-256: `9e35eab02e8106118d856da5e53836f5da73cb46492299359ea6df7e954b8a3f`). This is the registration of the trial reported in the paper (the registry lists enrollment 118, ACTUAL).
- `ctgov_nct03071692` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03071692` (SHA-256: `4eb22263237b23887e512a62c046dc421c7b7a34f2b60836ede2fdaf2c6aa939`). The paper cites this record as the separate PROMINENT outcomes trial in its Introduction. It was retrieved with the bundle but was not compared against the reported trial, so no check uses it.

## Audited Claims & Verbatim Quotes

The claims audited were the response-rate p-values in Table 2, the footnoted significance of the polyunsaturated fatty acid row in Table 1, the registered primary outcome and enrollment, and the text statements that no baseline parameter other than polyunsaturated fatty acid use differed between arms and that no individual adverse event differed significantly.

Verbatim quotes used as check anchors:

- Table 2 responder row (week 48 MRE): "37.9 (22) [25.5, 51.6] 25.9 (15) [15.3, 39.0]" with the paired p-value row "0.024*".
- Table 2 responder row (week 72 MRI-PDFF): "11.7 (7) 11.7 (7) 20.7 (12) 10.3 (6) 22.4 (13)" with p-value row "0.14".
- Table 1 footnote: "c P < 0.05, in comparison between the treatment groups by Fisher's exact test."
- Methods: "Response rates were compared using Fisher's exact test."
- Methods: "The primary efficacy endpoint was the percentage change in liver fat content measured by MRI-PDFF from baseline to week 24."
- Methods: "This trial is registered with ClinicalTrials.gov, number NCT03350165."

## Deterministic Forensic Verification

Four checks were run. Each recomputes a value from printed counts or registry fields. Printed values come from the paper's tables. Derived values were computed in Python with SciPy from those printed counts. No figure image was read, so no value in this report was taken from a figure.

Response-rate checks (contingency, two-sided Fisher exact test on the 2x2 counts of responders and non-responders):

- Week-48 MRE-based stiffness responders, 11 of 60 placebo and 22 of 58 pemafibrate: derived p = 0.0238. The printed value 0.024 is consistent. The rounding interval for 0.024 is [0.0235, 0.0245), which contains 0.0238. The printed p is below 0.05, consistent with the text. Under the same counts with a denominator of 57 for the pemafibrate arm (the imaging-analysed count), the derived p would be 0.0231, which does not match the printed 0.024 at three decimals; the printed value matches the denominator of 58 used in the table.
- Week-72 MRI-PDFF responders, 7 of 60 placebo and 13 of 58 pemafibrate: derived p = 0.1448. The printed value 0.14 has rounding interval [0.135, 0.145), which contains 0.1448. The derived p is not below 0.05, consistent with the text reporting no significant MRI-PDFF responder difference.
- Polyunsaturated fatty acid row, 6 of 60 placebo and 0 of 58 pemafibrate: derived p = 0.0275, below the footnoted threshold of 0.05.

Registry check (registry_diff against NCT03350165): the registered primary outcome is percent change from baseline to week 24 in MRI-PDFF hepatic fat fraction, which matches the paper's primary endpoint. The registered actual enrollment is 118, which matches the 118 patients in the full analysis set.

Sweeps that were not counted as checks. Derived Clopper-Pearson 95% intervals for the responder counts 11/60, 7/60, 9/60, 12/58, 6/58, 13/58, 22/58, 15/58, and 11/58 matched the printed intervals to one decimal. Derived Fisher exact p-values for the other responder rows matched the printed values: week 24 MRI-PDFF 0.8184 (printed 0.82), week 48 MRI-PDFF 1.0000 (printed 1.00), week 24 MRE 0.6287 (printed 0.63), and week 72 MRE 0.1730 (printed 0.17). Derived Welch t-tests from the printed means and SDs for all 32 continuous baseline rows gave p-values from 0.071 (MRE stiffness) to 0.960 (FIB-4), so none reached 0.05. Derived two-sided Fisher p-values for the binary baseline rows were all at least 0.1113 except polyunsaturated fatty acid (0.0275), consistent with the text. Derived Fisher p-values for the 28 individual adverse-event rows were all at least 0.0553 (rash), so the text statement of no significant individual differences holds. The transcribed count-percentage cells of Tables 1 and 3 were recomputed; 98 cells were checked and one did not match (see the falsification section).

Text-derived values recomputed from printed numbers: 43/118 = 36.4% and 68/118 = 57.6% (text values match); weighted baseline liver fat 18.395% and stiffness 3.128 kPa (text reports 18.4% and 3.1 kPa); weighted baseline ALT 88.8 U/L (matches); 10/58 = 17.2% and 7/60 = 11.7% adverse drug reactions (match the text).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed responder counts to the recomputed p-value and the rounding interval. The week-48 MRE result is the only responder comparison that is significant in both the printed p-value and the recomputed p-value. For the week-48 comparison, the rounding interval for the printed 0.024 is [0.0235, 0.0245), and the derived value 0.0238 lies inside it, so the printed value is reproduced without an adjustment.

For the week-72 MRI-PDFF comparison, the derived value 0.1448 lies inside the rounding interval [0.135, 0.145) only by a margin of 0.0002 at the upper edge. Single-count changes in either arm move the derived p outside that interval: placebo 6 of 60 gives 0.0820, placebo 8 of 60 gives 0.2338, pemafibrate 12 of 58 gives 0.2161, and pemafibrate 14 of 58 gives 0.0943. This result is therefore sensitive to the exact printed counts.

The sample-size statement in the Methods was also recomputed. A two-sided 5% test with 80% power for a 20-point difference and SD 33 gives a normal-approximation requirement of 42.7 patients per group, and a t-based requirement of 43.7 per group. The printed 44 per group is consistent with the t-based calculation and was not counted as a finding.

## Falsification Checks & Alternative Explanations

Discrepancies that were seen but not counted under the audit rules:

- Table 1, DPP-4 inhibitor row, placebo cell "9 (6.7)". The count 9 of 60 is 15.0%, while 6.7% corresponds to 4 of 60. The pemafibrate cell "3 (5.2)" and the other placebo cells in the row are consistent with n = 60. This is a single-cell inconsistency within one cell and was treated as a typo, not a finding. No inferential test in the paper depends on this row.
- Results text, week-24 MRI-PDFF: "-5.3% vs placebo -4.2%" with a reported least-squares difference of -1.0%. The printed rounded means bound the difference to the interval [-1.2, -1.0], which contains -1.0, so this is within rounding and is not counted.
- Study period. The Methods state the study was conducted "from November 2017 to March 2020". The registry lists a start date of 2017-12-27, a primary completion of 2019-04-03, and a study completion of 2020-06-30. The November 2017 date coincides with the registry's first submission (2017-11-09) and may refer to pre-enrollment activity. The March 2020 end date does not match the registry completion date, and the difference may reflect the database lock or follow-up closure. The record does not settle which convention applies, so this was not counted.
- Imaging denominators. The Results state that one pemafibrate patient had no post-treatment imaging and was excluded from imaging analyses. The printed MRI-PDFF and MRE responder percentages use a denominator of 58, not 57. The Methods state that a patient without an on-treatment value is treated as a non-responder, so the 58 denominator is consistent with that rule. Under a denominator of 57 the other checked rows change little (week-72 MRI-PDFF 0.142, week-72 MRE 0.1702, week-24 MRE 0.6263), and no significance decision at 0.05 changes. The Methods' non-responder rule supports the denominator of 58, so this is not counted.

Alternative explanations for the checked results: the Fisher test was applied to 2x2 counts, while the paper's analysis used analysis of covariance and mixed models for continuous endpoints. The responder p-values were checked against the stated test only, not against a model.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the published article and two registry records retrieved on the audit date. It does not cover the supplementary tables (Tables S1 to S6), Figures 1 to 4, or Figures S1 to S6, because no figure image was read and the supplement was not used. The within-group p-values reported in the text and the subgroup analyses were not recomputed, since they depend on unpublished model outputs. Liver histology was not part of the trial and is not part of this audit. The registry comparison covers the trial named in the Methods; the PROMINENT record was not compared with the reported trial. The verdict is REPRODUCED_CLEAN on the checks listed above. It says nothing about efficacy, clinical meaning, or the correctness of the randomisation procedure, which the paper describes in prose and which was not verifiable from the published data.
