# Audit Report: Clevidipine infusion for blood pressure management after successful revascularisation in acute ischaemic stroke: the CLEVER study.

- Work ID: `clin-pmc12911921`
- Track: `clinical-trials`
- DOI: `10.1093/esj/aakag005`
- PMCID: `PMC12911921`
- Journal: European stroke journal

## Target Work & Canonical Source Anchors

- `pmc_pmc12911921` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12911921&retmode=xml` (SHA-256: `7ce72878e95ac5090d4b567015d85403501424d6679640700d2b7d458e94e24b`)
- `ctgov_nct05175547` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05175547` (SHA-256: `f2aed6972ec057add2d6b7910d39823b9ce8073abf02bab7667be85a49326b3f`)

The CLEVER study is a single-centre, open-label, randomised pilot trial of 80 participants who had successful thrombectomy (mTICI 2c or greater) for acute ischaemic stroke. Participants were randomised 1:1 to an intensive systolic blood pressure target of 90 to 120 mmHg or a standard target of 90 to 160 mmHg, with 40 participants per arm. The article reports the primary endpoints as time to target blood pressure and the incidence of any haemorrhagic conversion at 24 hours. The registry record NCT05175547 lists an actual enrolment of 80, the same two primary endpoints, and a study status of completed. The cached article has two tables and three figures. The two tables were used in full. The figures were not used, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages and p-values in Table 1 (baseline and angiographic characteristics), and the printed odds ratios, confidence intervals and p-values in Table 2 (primary and secondary outcomes). The verbatim locators used by the checks are the Table 1 row "Final revascularisation grade (mTICI) .18 2c 16 (40.0%) 23 (57.5%)", the Table 1 row "Statin or other lipid lowering drug 18 (45%) 23 (57.5%) .37", the Table 1 row "IV thrombolysis (%, n) 20 (50%) 18 (45%) .82", and the Table 2 entries "1.80 (0.42-7.8) .43" for functional independence, "3.01 (0.45-20.1) .26" for excellent outcome, and "0.93 (0.30-2.85) .89" for any haemorrhagic transformation. The statistical-methods sentence used as the methods locator reads "Categorical variables were presented using frequencies and percentages", and the confidence-interval sentence reads "If applicable, CIs were provided with descriptive statistics to assess the precision of estimates."

## Deterministic Forensic Verification

Six checks were run, and all six returned REPRODUCED_CLEAN. Printed values are the counts, percentages, odds ratios, confidence limits and p-values in the two tables. Derived values are the exact and continuity-corrected chi-square p-values computed from the printed counts with each group of 40, and the Wald p-values implied by each printed odds ratio and its 95% confidence interval.

Three Table 1 contingency checks use the printed counts. For the final mTICI grade (16 of 40 at grade 2c and 24 of 40 at grade 3 in the intensive arm; 23 of 40 and 17 of 40 in the standard arm), the printed p of 0.18 matches the Yates-corrected value (0.1796) and the Fisher exact value (0.1793), but not the uncorrected chi-square value (0.1174). For statin use (18 and 22 versus 23 and 17), the printed 0.37 matches the Yates value (0.3709) and the Fisher value (0.3711), but not the uncorrected value (0.2634). For IV thrombolysis (20 and 20 versus 18 and 22), the printed 0.82 matches the Yates value (0.8228) and the Fisher value (0.8230), but not the uncorrected value (0.6543). The methods do not name the test, so each check is counted as reproduced under the exact or continuity-corrected variant the printed value matches.

Three Table 2 odds-ratio checks use the printed values. The functional independence odds ratio of 1.80 (95% CI 0.42 to 7.8) has an implied Wald p of 0.4303 against a printed 0.43. The excellent-outcome odds ratio of 3.01 (95% CI 0.45 to 20.1) has an implied Wald p of 0.2556 against a printed 0.26. The haemorrhagic transformation odds ratio of 0.93 (95% CI 0.30 to 2.85) has an implied Wald p of 0.8994 against a printed 0.89. In each case the printed confidence interval contains the point estimate, and the log-scale midpoint of the interval is within rounding of the printed estimate. The adjustment model behind these odds ratios is not described, so the checks test internal consistency only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No defect was confirmed, so no counterfactual value is asserted. The sensitivity of the reproduced p-values to the choice of test is nonetheless relevant. The mTICI comparison would print approximately 0.12 under an uncorrected chi-square test, and the printed 0.18 is reproduced only under the Yates or Fisher variants. The same pattern holds for statin use and IV thrombolysis. These sensitivities are reported as variant choices, not as discrepancies, because the methods do not name the test.

The Table 1 antihypertensive row is a discrepancy that was not counted. The printed percentages of 28.9% and 17.9% correspond to denominators of 38 and 39 (11 of 38 is 28.9%, and 7 of 39 is 17.9%). Under the printed group size of 40, the same counts give 27.5% and 17.5%. The Fisher exact p-value for the counts with denominators of 38 and 39 is 0.2914, matching the printed 0.29, while the 40-per-arm version gives 0.4225. The mismatch therefore disappears under a denominator the paper does not disclose.

The diagram shows the recomputation path from printed counts or odds ratios to the implied p-value and the comparison with the printed value. Values read from the diagram are not used in any calculation.

## Falsification Checks & Alternative Explanations

No DECISION_P_MISMATCH or other defect verdict was reached, so the falsification fields for a defect were not required. The reproduced checks were tested against the alternative explanations that a reader would expect. For the three Table 1 comparisons, the printed p-values match the exact or Yates variants, and the uncorrected variant does not. This is noted above and does not change any decision at the 0.05 level, since every one of these p-values is above 0.05 in all variants.

Several discrepancies were seen but were not counted. The Table 1 primary-occlusion counts sum to 41 in the intensive arm (22, 8, 9 and 2) and to 42 in the standard arm (16, 16, 8 and 2), against 40 per arm. The Tandem row may overlap the other categories, but the paper does not define the categories, so the mismatch cannot be attributed to a single printed cell and is not counted. The Table 2 rows for "Mortality within 3 mo" and "Any haemorrhagic transformation" appear twice, with identical odds ratios, intervals and p-values. This is a whole-row duplication and is treated as a table copy-paste error, not as a cloned-tuple finding. The text gives the atrial fibrillation sensitivity odds ratio as 3.97 (95% CI 1.01 to 18.2; P = .058). The Wald p implied by that interval is 0.0616, a difference of 0.004 that does not change the decision at 0.05, so it is not counted. The Table 2 median-based primary outcome and the text percentages of measurements within range (72% and 93%) cannot be recomputed from the printed summaries.

## Limitations & Scope of Verdict

The verdict covers six checks on the printed tables and the stated methods. Individual-level records were not available. The paper does not name the statistical test used for the Table 1 p-values or the model behind the adjusted odds ratios, so the checks test printed values against the exact and continuity-corrected alternatives only. The Table 2 median-based comparison, the sensitivity analysis in the supplementary Table SII, and the adjusted overall blood pressure difference reported in the text could not be checked from the cached material. The supplementary file listed for this article was not examined. Figures were not used. The registry record was compared with the article for enrolment and primary endpoints only. The verdict is that the six checked values reproduce, and it makes no claim about the trial's conduct or the authors' reporting choices beyond the printed numbers.
