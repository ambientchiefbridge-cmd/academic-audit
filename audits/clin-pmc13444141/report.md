# Audit Report: Mutant KRAS peptide vaccine with dual checkpoint blockade in metastatic colorectal cancer: a phase I trial.

- Work ID: `clin-pmc13444141`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-026-74711-8`
- PMCID: `PMC13444141`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited article reports the mCRC cohort of a single-arm phase I trial (NCT04117087) of a pooled mutant KRAS long-peptide vaccine (mKRAS-VAX) given with nivolumab and ipilimumab to 13 treated patients with previously treated MMRp/MSS metastatic colorectal cancer. The canonical source is the PMC JATS full-text record listed in the source snapshot (`pmc_pmc13444141`, `jats_xml`, SHA-256 `e69a149ba415089437bd6a4117afeff53b785352b3ca085e4e8c85ea328089bb`). The two ClinicalTrials.gov records in the snapshot were not used for any value in this report. The supplementary files (five listed by precheck) were not inspected, and no figure image was used for any value.

Printed values are the values that appear in the article text or in the two JATS tables. Derived values are computed in this audit from printed counts. The article reports 14 enrolled patients, 13 patients who received at least one dose (the safety and efficacy population), and 12 biomarker-evaluable patients. The article does not state the disposition of the fourteenth enrolled patient. Table 1 and Table 2 are both labelled with n = 13.

## Audited Claims & Verbatim Quotes

The abstract states the immunogenicity result as a count over a denominator and a percentage:

> "mKRAS-VAX elicited an increase in tumor-specific mKRAS-reactive T-cells in 8/12 biomarker-evaluable patients (75%)"

The Results repeat the same count: "Of these, eight responses (75%) exceeded the threshold for a true increase beyond baseline variability." The biomarker-evaluable population is defined in the Results as "The biomarker-evaluable population consisted of 12 patients, excluding one patient who withdrew prior to on-treatment biomarker sample collection as per protocol." The Discussion repeats the 75 percent figure: "elicited tumor-specific mKRAS-reactive T-cell responses in 75% of patients".

Table 1 and Table 2 cells that were tested include the following printed strings. Table 1: "White 10 (77) Black 2 (15) Other 1 (8)", "III 4 (31) IV 7 (54)", "Colon, right 2 (15) Colon, left 3 (23) Rectum 8 (62)", "G12V 5 (38) G12D 4 (31) G13D 2 (15) G12C 1 (8) G12R 1 (8)", and "Baseline ECOG PS, n (%) 0 8 (62) 1 5 (38)". Table 2: "Treatment-related AEs 13 (100) 4 (31)" and "Immune-related AEs 9 (69) 4 (31)". Results response statements: "Two patients (15%) achieved a partial response" and "the disease control rate (DCR) was 38% (5 of 13 patients)". Results immunology statement: "two (17%) had both CD4+ and CD8+ T-cell responses". The Methods define the efficacy population: "The efficacy-evaluable population included all patients who received at least one dose of study drug."

## Deterministic Forensic Verification

The contingency kernel in `tools/forensics/stat_consistency.py` was applied to each printed count and percentage. Ten checks are counted in `proof.json`. The 8-of-12 statement was also examined and is described as an uncounted discrepancy.

1. Not counted: the abstract 8-of-12 statement gives an exact value of 66.67 percent (derived), and no integer denominator gives 75 percent for a count of 8 (derived).
2. `chk-t1-race-counts-and-percentages`, `chk-t1-stage-counts-and-percentages`, `chk-t1-location-counts-and-percentages`, `chk-t1-kras-counts-and-percentages`, and `chk-t1-ecog-counts-and-percentages` tested Table 1 row totals (each equal to 13) and nine categorical percentages. All reproduced under half-up or half-even rounding to whole percent. Verdict: REPRODUCED_CLEAN for each.
3. `chk-t2-trae-percentages` and `chk-t2-irae-percentages` tested the Table 2 percentages for treatment-related AEs (13 of 13, 100 percent; 4 of 13, 31 percent) and immune-related AEs (9 of 13, 69 percent; 4 of 13, 31 percent). Verdict: REPRODUCED_CLEAN for each.
4. `chk-dcr-5-of-13-38pct`, `chk-orr-2-of-13-15pct`, and `chk-cd4-2-of-12-17pct` tested the Results percentages. Verdict: REPRODUCED_CLEAN for each.

Across the clean checks, 23 printed percentages and 5 row totals were recomputed, and all matched. The uncounted discrepancy is confined to the 8-of-12 statement and to the 75 percent figure that repeats it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arithmetic path from the printed count and denominator to the printed percentage. Eight of twelve is 66.67 percent (derived). Nine of twelve is 75.00 percent (derived). No integer denominator produces a rounded 75 percent from a count of 8, because the interval that rounds to 75 percent, 74.5 to 75.5, contains no value of 8 divided by an integer denominator (derived by the kernel's search over denominators from 8 upward).

The printed numbers therefore point to two alternatives. If the count of 8 and the denominator of 12 are correct, the percentage is 66.7. If the percentage of 75 is correct under the denominator of 12, the count is 9, and no integer denominator paired with a count of 8 gives 75 percent. The article's Results sentence gives 8 responses and the Discussion gives 75 percent, so the text does not resolve the discrepancy.

The sensitivity of this comparison to rounding is small. The percentage is printed without decimals, so the rounding half-width is 0.5 percentage points (derived). The 8-of-12 value of 66.67 sits 7.83 points below the lower edge of that interval (74.5), so rounding cannot account for the gap.

## Falsification Checks & Alternative Explanations

For the 8-of-12 statement, the footnotes to Tables 1 and 2 do not define the biomarker denominator or the 75 percent figure. The biomarker-evaluable definition quoted above fixes the denominator at 12 by excluding one patient who withdrew before on-treatment sampling. No other denominator for this statement is printed.

Alternative explanations considered: a typographical error in the count or the percentage in the abstract and Results; a denominator different from 12 used for the percentage only, which no integer denominator reproduces; and a different definition of responder used for the percentage but not the count. The audit does not determine which of these applies. Because a single-digit slip in one repeated statement is a plausible benign explanation, the item is reported here and not counted as a finding.

The clean checks indicate that the counts in the two tables are internally consistent with n = 13, so the discrepancy is not evidence that the tables themselves are inconsistent.

Other discrepancies were observed and are not counted as checks. The Methods state a power of 81 percent for 12 biomarker-evaluable patients, a CV of 100 percent, a correlation of 0.2, and a two-sided paired t-test at alpha 0.05. Under a raw-scale reading with a 2.5-fold post-treatment value, the derived power is 96.2 percent. Under a log-scale reading with the same CV, the derived power is 78.3 percent. Neither reproduces 81 percent, and the Methods do not specify the scale, so this item is recorded as ambiguous rather than as a finding. The Results describe 14 enrolled patients but 13 treated patients, and the article does not describe the disposition of the remaining patient.

## Limitations & Scope of Verdict

The audit covers the printed values in the JATS record and the arithmetic that follows from them. It did not access individual-level records, the ELISpot or flow cytometry raw data, the TCR sequencing outputs, or the supplementary files, and it did not evaluate the trial design, safety assessments, or clinical interpretation. The sample has 13 patients, so each percentage corresponds to a small number of patients, and a single count change alters the percentage substantially.

The verdict is REPRODUCED_CLEAN on the ten counted checks. The 8-of-12 (75 percent) statement is reported as an uncounted discrepancy that may be a one-digit slip; the audit does not establish which value is correct. The clean results cover the printed tables and most Results percentages. They do not validate the immunogenicity analysis, the TCR analysis, or the survival estimates, which the audit did not recompute.
