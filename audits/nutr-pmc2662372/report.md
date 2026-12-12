# Audit Report: Body-mass index and cause-specific mortality in 900 000 adults: collaborative analyses of 57 prospective studies.

- Work ID: `nutr-pmc2662372`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(09)60318-4`
- PMCID: `PMC2662372`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC2662372, cached as source `pmc_pmc2662372` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2662372&retmode=xml` (SHA-256: `ed03dd1535dcaeecf2cb4c7073b972fb7bef0c7b26371158cd9fc7387c369718`). The work is a 2009 Lancet collaborative analysis of prospective cohort studies. It reports hazard ratios (HR) for all-cause and cause-specific mortality per 5 kg/m2 higher baseline body-mass index, in two baseline ranges, 15 to 25 and 25 to 50 kg/m2. The cached editorial metadata gives a published date of 2009-03-28.

The audit covers the two numeric tables in the JATS record and the Methods sentence that names the estimation method. Table 1 gives all-cause deaths and HRs by sex, age at risk and smoking status. Table 2 gives deaths and HRs by cause. The webappendix cited in the Table 2 footnote was not part of the cached source and was not examined. The seven figure images were not read, and no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The quotes below are the source locators returned by the desk quote tool. Each is a verbatim substring of the cached JATS record, with the middle dot used as the decimal separator as in the source.

- Table 2 closing rows: `Unknown cause † 4961 0·72 (0·66-0·79) 5349 1·22 (1·16-1·28) All causes 35 256 0·79 (0·77-0·82) 37 493 1·29 (1·27-1·32)`. These rows supply the all-cause totals and the all-cause HRs used in checks 1 and 4 and 5.
- Table 1 sex rows: `Female 8536 0·80 (0·75-0·85) 9510 1·26 (1·23-1·30) 3360 0·87 (0·78-0·97) 5038 1·27 (1·22-1·32)`. This row supplies the female counts used in check 3.
- Table 1 age-at-risk rows: `Age at risk (years) 35-59 9333 0·76 (0·71-0·81) 8386 1·37 (1·31-1·42)`. The remaining age bands in the same table supply the counts used in check 2.
- Methods sentence: "Associations between baseline BMI and mortality were estimated by Cox regression, with stratification for study, sex, age at risk (in 5-year groups), and baseline smoking". This sentence is recorded as the methods quote for the HR checks.

Counts and HRs in the tables are printed values. The column sums, row sums, geometric midpoints and rounding intervals in the next section are derived by the audit, and the kernel outputs cited there are computed by the deterministic code.

## Deterministic Forensic Verification

Five checks were sealed. All five returned REPRODUCED_CLEAN.

1. `contingency` on Table 2: 13 cause rows by two BMI bands, with reported column totals of 35,256 and 37,493. The recomputed column sums are 35,256 and 37,493 (derived), so the residual is zero in both columns. The 13 cause rows sum exactly to the printed All causes row.
2. `contingency` on Table 1, age bands: four age-at-risk rows by two BMI bands, with reported column totals of 35,256 and 37,493. The recomputed sums match both totals (derived).
3. `contingency` on Table 1, sex rows: male and female rows by two BMI bands. The recomputed sums are 35,256 and 37,493 (derived), matching the printed All participants totals.
4. `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode for HR 0.79 (0.77 to 0.82). The geometric midpoint sqrt(0.77 x 0.82) is 0.7946 (derived). Each printed bound carries a rounding half-step of 0.005. Over all rounding combinations the midpoint lies between 0.7896 and 0.7996 (derived), and the ratio lies between 0.785 and 0.795. These intervals overlap between 0.7896 and 0.795. The kernel reports an asymmetry z of 0.3623 and no anomalies.
5. `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode for HR 1.29 (1.27 to 1.32). The geometric midpoint is 1.2948 (derived), with a rounding range of 1.2898 to 1.2998 (derived). The ratio range is 1.285 to 1.295, and the overlap is 1.2898 to 1.295. The kernel reports an asymmetry z of 0.3738 and no anomalies.

Beyond the sealed checks, I scanned all 56 printed HR and CI pairs in the two tables (7 rows by 4 columns in Table 1 and 14 rows by 2 columns in Table 2), using the same rounding-bound test (derived, not sealed). Every pair overlaps its rounding bounds. The narrowest case is the 80 to 89 row of Table 1 for 15 to 25 kg/m2 (HR 0.89, CI 0.80 to 0.97): its midpoint range is 0.8759 to 0.8859 (derived) and its ratio range is 0.885 to 0.895, so the overlap is only 0.8850 to 0.8859. That row was not sealed as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two arithmetic relations. For the counts, a change of one death in any cause, age or sex row would move a column sum off the printed total by one, so the zero residual is sensitive at integer resolution. For the hazard ratios, the value that would reproduce the printed point estimate exactly under a symmetric log-scale interval is the geometric midpoint. For HR 0.79 that value is 0.7946 (derived), which rounds to 0.79. For HR 1.29 it is 1.2948 (derived), which rounds to 1.29. Both midpoints lie inside the range that the rounding bounds allow for the printed interval, so no counterfactual adjustment to the printed numbers is needed to make the table internally consistent.

The sensitivity to rounding is the main limit. The printed CIs have two decimals, so the midpoint is known only to within plus or minus 0.005 on the HR scale (derived from the 0.7896 to 0.7996 range). The check does not test whether the intervals were computed symmetrically on the log scale; it tests only whether the printed values can be jointly consistent with that assumption.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed totals were taken from a different denominator than the cause rows. This is not supported: the cause rows sum exactly to the printed totals in both BMI bands, and the age and sex breakdowns also sum to the same totals.

The second alternative is that the intervals use an asymmetric method, such as profile likelihood, which would break the log-scale midpoint relation. The kernel input `asymmetric_method_disclosed` was false because the Methods sentence names Cox regression but does not state an interval method. Under that assumption the midpoint relation holds for both sealed HRs. The Cox-regression Methods quote was recorded for the HR checks as the falsification field required for a clean verdict.

No falsification check returned a contradiction. The methods quote for the contingency checks is the Table 1 footnote sentence for the age and sex checks and the Table 2 footnote sentence for the cause check, recorded in each proof entry.

## Limitations & Scope of Verdict

The verdict covers five sealed checks on two tables. It does not cover the abstract's pooled-category HRs. The abstract reports vascular mortality at 1·41 (1·37-1·45), neoplastic mortality at 1·10 (1·06-1·15) and other mortality at 1·20 (1·16-1·25). These categories are combinations of rows in Table 2 and cannot be recomputed from the printed HRs, because combining hazard ratios requires the study-level person-time and event counts, which are not in the cached source. They were not counted and were not used in any check.

The webappendix and the figures were not examined. The check results describe arithmetic consistency of the printed values only. They do not assess the study design, the choice of covariates, the completeness of the 57 cohorts, or the reliability of the underlying data. The verdict is limited to the printed values in the two tables and the sealed kernel outputs listed above.
