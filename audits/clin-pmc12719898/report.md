# Audit Report: Clinical and molecular characterization of <i>AXL</i> in colorectal cancer, CALGB (Alliance)/SWOG 80405 and real-world data.

- Work ID: `clin-pmc12719898`
- Track: `clinical-trials`
- DOI: `10.1136/jitc-2025-013186`
- PMCID: `PMC12719898`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

The target is a 2025 Journal for immunotherapy of cancer article reporting AXL expression in colorectal cancer. It combines a retrospective real-world cohort from the Caris database (24,257 CRC patients with NGS data and FFPE samples, drawn from 34,065 CRC patients identified among 287,415 unique patients, as printed in the Methods) with a secondary analysis of the randomized phase III CALGB/SWOG 80405 trial (433 patients randomized, printed as 226 to bevacizumab and 207 to cetuximab; the two printed arm sizes sum to 433, which was checked). The cached JATS XML and the six ClinicalTrials.gov records named in the paper were read directly.

Canonical source anchors used by the kernel:

- `pmc_pmc12719898` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12719898&retmode=xml` (SHA-256: `2789c0c02fddcadfafd374fa3ff99feef82fc12df83e3f938841b4fa1751ccff`)
- `ctgov_nct00265850` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00265850` (SHA-256: `c8bfc8ceb06bb78350fa417d196484256f8ae35babdfda2ba9d2a59f7791e3b6`)
- `ctgov_nct02729298` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02729298` (SHA-256: `ce3b5948510ec26a8e4eec32b6d448ed6ba702ca1a8e3027108bf50ab5cb7dff`)
- `ctgov_nct03539822` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03539822` (SHA-256: `fede33587491b6108a1357964824193e0487a95f9134d3c371401f561492b8d2`)
- `ctgov_nct04458259` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04458259` (SHA-256: `3fb1242ca1050b5069117e4092a9714056c87d926eeacae39294169aafe234fa`)
- `ctgov_nct04842812` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04842812` (SHA-256: `a54c50915b678576efd4b7851ff1d3314b0a1df9d8b01f6777f0be7cf13e097e`)
- `ctgov_nct05425940` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05425940` (SHA-256: `86bb63a4a42885e21f4cca08f35c0050bee07cbe6deaad2fe8711a851b5b8511`)

Editorial dates recorded in the cached JATS metadata are received 2025-07-18, accepted 2025-12-01, and published 2025-12-21. These were taken as printed and were not used in any recomputation.

## Audited Claims & Verbatim Quotes

The audit covers the hazard-ratio (HR) confidence intervals printed in the Results. Nine HR rows with bracketed 95% intervals were identified in the text. Each row was tested for whether the printed ratio lies at the log-scale midpoint of its printed bounds, which is the symmetry a Wald-type Cox interval must satisfy at the stated rounding precision. Three rows were submitted to the kernel as checks. Other rows were recomputed by hand and are discussed below.

Caris bevacizumab overall survival (noted, not counted):

> "with decreased OS in the CRC cohorts treated with bevacizumab (36.8 vs 32.6 months, p=0.013; HR 1.21 (95% CI 1.02 to 1.23))"

Caris overall FOLFOX/FOLFIRI overall survival (clean):

> "HR 1.07, 95% CI 1.01 to 1.14"

CALGB/SWOG 80405 adjusted progression-free survival (clean):

> "T3 vs T1 (reference) adjusted HR 1.53 (95% CI 1.19 to 1.97)"

CALGB/SWOG 80405 adjusted overall survival (clean):

> "adjusted HR 1.73 (95% CI 1.33 to 2.25)"

The Methods statements used as analytic-method anchors are recorded in the falsification fields and the additional locators of the proof. Table 1 (immune-related markers by AXL tertile, N=8005 per arm as printed in the table header) was also transcribed for a separate discrepancy noted below.

## Deterministic Forensic Verification

Kernel: `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, decimals 2, ratio kind HR, asymmetric method not disclosed. Inputs are the printed ratio and printed bounds only. Three rows were submitted as checks and all three reproduced.

| Row (printed) | Printed HR (CI) | Geometric midpoint (derived) | Kernel result |
|---|---|---|---|
| Caris overall FOLFOX/FOLFIRI, OS | 1.07 (1.01 to 1.14) | 1.073 | clean |
| CALGB/SWOG 80405 adjusted PFS | 1.53 (1.19 to 1.97) | 1.531 | clean |
| CALGB/SWOG 80405 adjusted OS | 1.73 (1.33 to 2.25) | 1.730 | clean |

Each printed ratio lies within the 2-decimal rounding envelope of the geometric midpoint of its printed bounds. Two other Caris rows were recomputed and are also centred: the KRAS wild-type row 1.11 (1.01 to 1.23) has midpoint 1.1146 (derived), and the anti-EGFR row 1.21 (1.06 to 1.38) has midpoint 1.2095 (derived).

The Caris bevacizumab row, printed as HR 1.21 (95% CI 1.02 to 1.23), is not centred: the geometric midpoint of its bounds is 1.1201 (derived), about 0.09 below the printed ratio, which is far beyond the 0.005 rounding half-step. This row is not counted as a check, for the reasons given in the falsification section.

Printed values: all HRs and CIs. Derived values: geometric midpoints and rounding envelopes. No value was read off a figure image, and the figure 4 panels were not opened.

Table 1 percentages were compared with printed counts over the printed arm size N=8005. For MSI-H/dMMR, 534 of 8005 is 6.67% (printed 7.9%), and for TMB-H, 1104 of 8005 is 13.79% (printed 14.3%). The Methods state that missing molecular and clinical variables were handled by complete-case analysis, so the printed percentages are most likely taken over non-missing denominators that the table does not state. This discrepancy was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three clean rows the gap between the printed ratio and the derived geometric midpoint is at most 0.003, inside the 0.005 half-step of 2-decimal rounding, so the result does not depend on the rounding convention.

For the bevacizumab row, the printed bounds 1.02 and 1.23 give a midpoint envelope of about 1.115 to 1.125 across rounding (derived), well below the printed 1.21. Placing 1.21 at the log-scale midpoint with lower bound 1.02 would need an upper bound near 1.44 (derived). The printed upper bound of 1.23 is identical to the upper bound of the row printed immediately before it in the same sentence (KRAS wild-type, 1.11 (1.01 to 1.23)), and the printed ratio 1.21 is identical to the anti-EGFR ratio printed immediately after it. Either pattern is consistent with a copy slip of one number between adjacent rows. The printed values alone cannot show which number was carried over.

## Falsification Checks & Alternative Explanations

For the clean checks the required `methods_quote` field cites the Methods statement that Cox proportional hazards models were used for the HRs. No benign explanation is needed for rows that reproduce.

The bevacizumab row was first recorded as an arithmetic impossibility and was then reviewed against the alternatives. Rounding does not explain it, since the gap is about 0.09 against a 0.005 half-step. An undisclosed asymmetric interval method is possible but unstated. The most direct explanation is a transcription slip in a single printed number: the upper bound 1.23 repeats the adjacent row's bound, and every other HR row in the paper is centred. Because a typo-level transcription cannot be excluded from the source text, and the figure 4 panels were not opened to resolve it, the row is reported as an uncounted discrepancy and does not support a defect verdict.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three HR rows. The clean checks establish only that those printed HRs and intervals are internally consistent at 2-decimal precision. They do not establish that the underlying analyses were correct.

The bevacizumab OS row does not reproduce and is disclosed above as a likely transcription discrepancy; which printed number is in error was not determined. The figure 4 panels and supplementary tables were not examined. The audit did not evaluate the tertile cut-offs, the Benjamini-Hochberg q-values, the immune-marker analyses, or the biology. The Table 1 percentage-to-count gap is reported but not counted, because complete-case analysis is disclosed. The six ClinicalTrials.gov records were cached and were not used for any recomputation.
