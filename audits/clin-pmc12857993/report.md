# Audit Report: Standardizing postpartum family planning counseling guidance in Ghana: A stepped-wedge cluster randomized implementation effectiveness trial.

- Work ID: `clin-pmc12857993`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0340482`
- PMCID: `PMC12857993`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12857993` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12857993&retmode=xml` (SHA-256: `05c3d71aae62628e6477b478fe03656b8ce59c8af586f2af156ad84a7d4c2c4c`)
- `ctgov_nct04306029` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04306029` (SHA-256: `013a624d7bf901d6aba82675d4d1461775e9f9e16ae295bb5d8555e75002b70f`)

The target is a prospective hybrid type 2 implementation and effectiveness study. It uses a stepped-wedge cluster randomized design at three district hospitals in Greater Accra and the Eastern region of Ghana, with steps every three months over a study period from October 2020 to October 2021. The intervention is a restructured one-on-one postpartum family planning counseling model with the WHO Medical Eligibility Criteria app. The paper reports 2,096 patients and 191 providers, with 945 pre-intervention and 1,151 post-intervention patient encounters. The printed tables report odds ratios from a generalized linear mixed model. The ClinicalTrials.gov record was retrieved but not used for any counted check.

## Audited Claims & Verbatim Quotes

Three printed odds ratios with 95% intervals were checked for log-scale symmetry, which a Wald-type interval from a model should satisfy. The first is the adjusted odds ratio for discussion of when to start a method, printed in Table 4 as "0.17 [0.17-0.38]". The Discussion text repeats it as "(aOR 0.17; 95% CI 0.17, 0.38; Table 4)". The second and third are the adjusted odds ratio of 4.45 (95% CI 2.85 to 6.93) for a method decision before discharge, reported in the Results abstract, and the unadjusted odds ratio of 4.62 (95% CI 3.14 to 6.80) for the same outcome in Table 5. The Statistical analysis section states that the generalized linear mixed model "yielded estimated odds ratios with 95% confidence intervals."

## Deterministic Forensic Verification

The `table_ratio_and_subgroup` kernel was run in log-ratio midpoint mode with the printed point estimate and bounds as inputs.

- Discussion of when to start a method, adjusted (point 0.17, bounds 0.17 and 0.38): reported as a discrepancy and not counted in the verdict; the kernel returns an arithmetic impossibility for this cell when run alone. The implied log-scale midpoint of the printed bounds is 0.254, and rounding each printed value by at most 0.005 does not reconcile it with 0.17. This is a derived value.
- Adjusted odds ratio for a method decision before discharge (point 4.45, bounds 2.85 and 6.93): consistent. The derived geometric midpoint is 4.44, within rounding of the printed 4.45.
- Unadjusted odds ratio for a method decision before discharge (point 4.62, bounds 3.14 and 6.80): consistent. The derived midpoint is 4.62.

Printed percentages in Tables 2 and 5 were also recomputed from the printed counts and denominators. Two Table 2 values do not match the printed totals at one decimal: 377 of 1151 is 32.75 percent, printed as 32.7, and 854 of 945 is 90.37 percent, printed as 90.3. In Table 5, 47 of 945 is 4.97 percent, printed as 5.00, and 86 of 1151 is 7.47 percent, printed as 7.50. These percentages are reported as discrepancies and are not counted in the verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed point estimate and bounds on a log scale. The printed point estimate 0.17 sits at the lower bound, and the log-scale midpoint of the printed bounds is 0.254 (derived). With the printed upper bound 0.38 held fixed, a lower bound between about 0.072 and 0.081 (derived) would make the printed 0.17 the log-scale midpoint within rounding. The printed unadjusted row for the same outcome, 0.17 [0.08-0.36], is internally consistent (derived midpoint 0.170), which suggests that a transcription issue in the adjusted bound is one possible explanation, but the paper does not state this.

The sensitivity of the verdict to the interval method is high. If the authors used an interval method that is not symmetric on the log scale, such as a profile-likelihood or a bootstrap percentile interval, the impossibility would not apply. The paper does not describe any such method, so the statement rests on the Wald-type symmetry expected from the GLMM description.

## Falsification Checks & Alternative Explanations

The required falsification fields for the arithmetic impossibility were completed. The statistical analysis section describes a GLMM with 95% confidence intervals and names no asymmetric or profile-likelihood method. The missing-outcome footnote in Table 4 is attached to a different row. The printed values are the same in the Table and in the Discussion text, so the Discussion appears to quote the table rather than independently confirm it.

Alternative explanations include a transcription error in the lower bound, an asymmetric interval method that is not described, and an adjusted model different from the one in the Methods section. The first explanation is consistent with the printed unadjusted row, whose point estimate is also 0.17. Because a copied point estimate or bound is a sufficient transcription-level explanation, and because the printed interval excludes 1 under either reading, this cell is not counted as a finding. The second and third explanations are not described in the paper and were not tested.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the two odds ratio checks that reproduce; the adjusted when-to-start cell is reported as an uncounted discrepancy. The percentage discrepancies in Tables 2 and 5 are reported but not counted, because the sample denominators for missing-data rows are not stated. The unadjusted odds ratios in Table 3 are not reproduced from the printed pre-intervention and post-intervention counts. For example, the printed counts for "all appropriate family planning methods discussed" give a crude odds ratio of about 2.68, while Table 3 prints 1.53. The Methods section describes these as GLMM estimates with time as a random effect, so the crude comparison is not the stated estimand, and the difference is not counted.

The supplementary information and the data file referenced in the Data Availability statement were not retrieved, so the adjusted model specification and the interval method could not be checked against them. Whether the adjusted when-to-start cell reflects a transcription slip or another cause cannot be settled from the printed text, which is why it is disclosed but not counted.
