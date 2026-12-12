# Audit Report: Different Risk for Hypertension, Diabetes, Dyslipidemia, and Hyperuricemia According to Level of Body Mass Index in Japanese and American Subjects.

- Work ID: `nutr-pmc6115805`
- Track: `nutrition-epi`
- DOI: `10.3390/nu10081011`
- PMCID: `PMC6115805`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a cross-sectional comparison published in Nutrients in 2018. It reports 90,047 Japanese adults from a single health check-up center (St. Luke's International Hospital, Tokyo; 2004 to 2010) and 14,734 adults from three pooled NHANES waves (2001 to 2006). The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and pinned by the SHA-256 value below. Two tables in that record were parsed: Table 1 (subject characteristics, `nutrients-10-01011-t001`) and Table 2 (BMI odds ratios, `nutrients-10-01011-t002`). The Methods and Results paragraphs were used only for the verbatim quotes in the next section.

- `pmc_pmc6115805` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6115805&retmode=xml` (SHA-256: `7a4ee973124923a0292749868afe5913003d71e1ef67c7b87d56ab1f7fa8d4a3`)

Every value used in this audit is one of three kinds, labelled throughout. Printed values were read from the XML tables or text. Derived values were computed by the audit from printed values, for example integer counts obtained by multiplying a printed percentage by a printed denominator. No value was read off a figure image. Figures 2 and 5 were not used as numeric sources.

## Audited Claims & Verbatim Quotes

The Methods state the test families and the significance rule. The first quote below is the Table 1 comparison method and the second is the significance rule.

- "Comparisons between two groups were performed with t -tests for normally distributed variables, and χ 2 analyses for categorical data." (Methods, `sec2-nutrients-10-01011`)
- "Statistical significance was defined as p = 0.05, and all statistical analyses were two-sided." (Methods, `sec2-nutrients-10-01011`)

The audit tested four printed values. Table 1 reports the hyperuricemia row as "Hyperuricemia 13.5% 12.8% 0.020", where the columns are Japan, U.S., and p. Table 2 reports the BMI odds ratio for hypertension as "Body mass index per 1 kg/m 2 increased 1.230 1.222-1.239 <0.001 1.068 1.060-1.077 <0.001" (Japan, then U.S.). The Results text reports the lean Japanese diabetes odds ratio as "DM (OR: 0.727, 95% CI, 0.593-0.890)".

The Table 1 sex row, "Sex (male) 49.1% 50.0% 0.090", was also extracted and tested. It is discussed in the verification section and is not counted toward the verdict.

## Deterministic Forensic Verification

Four checks were sealed. Each uses the printed values and the kernel named in the check type.

1. Check `chk-1` (`contingency`) tested the Table 1 hyperuricemia row. Derived counts of 12,156 of 90,047 (Japan) and 1,886 of 14,734 (U.S.) reproduce the printed percentages to one decimal. The uncorrected chi-square p-value is 0.0209, the Yates-corrected value is 0.0216, and the Fisher exact value is 0.0210. The printed p = 0.020 matches. Verdict: REPRODUCED_CLEAN.
2. Check `chk-2` (`table_ratio_and_subgroup`, log-ratio midpoint) tested the Japan hypertension odds ratio of 1.230 (1.222 to 1.239). The geometric midpoint of the interval is 1.23047, which rounds to 1.230. Verdict: REPRODUCED_CLEAN.
3. Check `chk-3` (same mode) tested the U.S. hypertension odds ratio of 1.068 (1.060 to 1.077). The geometric midpoint is 1.06847, which rounds to 1.068. Verdict: REPRODUCED_CLEAN.
4. Check `chk-4` (same mode) tested the Results-text odds ratio of 0.727 (0.593 to 0.890) for lean Japanese diabetes. The geometric midpoint is 0.72648. At three decimals this rounds to 0.726, so the printed 0.727 is reproduced only at the edge of the rounding bounds. Verdict: REPRODUCED_CLEAN.

Held item, not counted. The Table 1 sex row (49.1% and 50.0%, printed p = 0.090) was run through the same contingency kernel with derived counts of 44,213 and 7,367. Under the stated unweighted chi-square method, the kernel returns DECISION_P_MISMATCH: the uncorrected p is 0.0428, the Yates value is 0.0437, and the Fisher value is 0.0436, all below 0.05 while the printed value is above it. This row was not sealed as a defect because the Methods state that the NHANES sample "had already used an appropriate weight", which means the U.S. percentages may be survey-weighted and the printed p may come from a design-based test. The printed values cannot distinguish these cases, so the row is an open item.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the hyperuricemia row, the rounding bounds were computed over every integer count pair that rounds to the printed percentages: Japan 12,112 to 12,201 and U.S. 1,879 to 1,893. Across that grid the uncorrected p-value ranges from 0.0086 to 0.0462, so the printed 0.020 lies inside the bounds. A decision-changing value would need the true p to exceed 0.05, which the grid never does for this row.

For the odds-ratio checks, the midpoint bounds assume each printed interval bound can move by half a unit in its third decimal. For Japan hypertension the midpoint spans 1.22997 to 1.23097. For U.S. hypertension it spans 1.06797 to 1.06897. For the Results-text diabetes value it spans 0.72597 to 0.72699. All three printed point estimates fall inside their respective spans.

For the sex row, the unweighted chi-square statistic from the derived counts is 4.104. Reproducing p = 0.090 under that same test would require a chi-square of 2.874, which is a variance scale factor of about 1.43 (derived: 4.104 divided by 2.874). Across the full rounding grid, the uncorrected p-value ranges from 0.0249 to 0.0708, so no rounding of the printed percentages reaches 0.090 under the unweighted test. A design-based test with a design effect near 1.43 would produce the printed value, but that design effect is not reported and was not verified.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the held sex row is survey weighting. The NHANES sample is described as pooled from three waves that "had already used an appropriate weight". If the U.S. percentages are weighted and the test is design-based, the unweighted recomputation would not be expected to match. The paper does not state the weighting or test used for Table 1, so this explanation cannot be checked from the printed text.

The weighting explanation is weakened by check `chk-1`. The hyperuricemia row in the same table matches the unweighted chi-square test (p = 0.0209, derived). If the same variance scale factor of about 1.43 that would reconcile the sex row were applied to the hyperuricemia statistic of 5.335 (derived), its p-value would be about 0.053 (derived), which does not match the printed 0.020. Weighting can therefore explain both rows only if the design effect differs between the two variables, which is possible in a design-based analysis but is not described in the paper. The sex row remains unresolved, and a reader should not treat it as explained.

A second explanation is that the derived counts differ from the true counts. Integer counts were obtained by multiplying printed percentages by printed denominators. The rounding grids above show the sensitivity to that choice. The hyperuricemia result is stable across the grid, and the sex result is not reproduced anywhere on the grid.

The odds-ratio checks test symmetry and internal consistency of the printed intervals. They do not test the adjusted model, its covariates, or whether the reported estimates are correct. Table 2 footnotes state that each row is adjusted for the other cardio-metabolic conditions, and these footnotes were not tested.

Three notational issues were seen and not counted. The Results text prints the U.S. hyperuricemia odds ratio as "0396", which lacks a decimal point; its interval midpoint is 0.39594, which rounds to 0.396. Table 1 prints p values of "<0.000" for triglycerides and "<0.003" and "<0.002" for two lipid rows. Those bounds are valid as stated, but "<0.000" is not a conventional p-value form. These items do not change any verdict.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the four sealed checks: one contingency p-value and three odds-ratio intervals. It does not certify the adjusted regression models, the covariate sets, the NHANES weighting, or any causal interpretation. No raw data were available, so all counts are derived from printed percentages and denominators.

The Table 1 sex p-value (0.090) is an open item. It is not reproduced by an unweighted chi-square or Fisher test on the printed data, and the paper states that survey weights were used for the U.S. sample. Resolving it requires the weighting and test details, which the printed paper does not give. If those details become available, the row should be rechecked before the audit is treated as complete.

The audit read only the PMC XML record. No supplementary files were examined, and no figure images were used as sources of numeric values.
