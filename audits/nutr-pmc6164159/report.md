# Audit Report: Prenatal Exposure to Perfluoroalkyl Substances and Birth Outcomes; An Updated Analysis from the Danish National Birth Cohort.

- Work ID: `nutr-pmc6164159`
- Track: `nutrition-epi`
- DOI: `10.3390/ijerph15091832`
- PMCID: `PMC6164159`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors


- `pmc_pmc6164159` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6164159&retmode=xml` (SHA-256: `4a32d1eb91b5a4410632760a008b456cbdd6ab201236a3a9b3990186d80c70fe`)

The target is a 2018 analysis in the International Journal of Environmental Research and Public Health that pools three sub-samples of the Danish National Birth Cohort (DNBC) and estimates associations between maternal plasma perfluoroalkyl substances (PFAS) in early pregnancy and birth weight, gestational age, low birth weight (LBW), and preterm birth. The printed total is 3535 mother-infant pairs. Table 1 gives sample-level strata; the three sample totals of 1398, 545, and 1592 are derived by summing the printed age strata and agree with the sums of every other categorical block in Table 1. The pooled regressions in Table 2 report n = 3507 for birth weight and n = 3522 for gestational age, which equal the non-missing totals for LBW and preterm outcomes in Table 1 (3507 and 3522, derived). The cached full text is the only source used. Supplementary Tables S2 to S7 were not used. The Figure 2 curves were not read.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audited claims are the printed sample composition in Table 1, the quartile counts and denominators in Table 3, and the odds-ratio intervals for per-doubling PFOS and the top PFOA quartile on preterm birth. The methods state that logistic regression was used "to estimate the adjusted odds ratio (OR) and 95% confidence interval (CI) for LBW and preterm birth according to PFASs exposures." Table 1 prints the female newborn count for the full cohort as "Female 1559 (44.1)" with sample values "688 (49.2)", "110 (20.2)", and "761 (47.8)". Table 3 prints "Q4 19 (2.2%)" for PFOS and LBW and "Q4 22 (2.5%)" and "1.9 (1.0, 3.6)" for PFOA in the top quartile. The text reports that the preterm-birth odds ratio for the top PFOS and PFOA quartiles is "an about 2-fold increase" over the lowest.

Printed values are those in the tables and text above. Derived values are those I computed from printed values, for example the sample totals, the quartile percentages recomputed from counts and denominators, and the geometric midpoints of the odds-ratio intervals. No value was read off Figure 2, and the p-values printed in the Figure 2 caption were used only to check text statements in the falsification section, not as inputs to any kernel check.

## Deterministic Forensic Verification

Five checks were run. Three contingency checks test printed counts against printed denominators: sample sex composition (chk-1), PFOS low-birth-weight quartile counts against the Table 2 birth-weight denominators (chk-2), and PFOA preterm quartile counts against the gestational-age denominators (chk-3). The sex check gives female percentages of 49.2, 20.2, and 47.8 percent for the three samples, matching the printed values. The PFOS LBW check gives 1.1, 1.8, 1.8, and 2.2 percent for the four quartiles, matching the printed values. The PFOA preterm check gives 2.0, 3.7, 3.5, and 3.5 percent, matching the printed values.

Two checks test whether odds-ratio intervals on the log scale are arithmetically feasible given the printed one-decimal values. For PFOS per doubling, the printed OR of 1.5 with interval (1.1, 2.2) has a geometric midpoint of 1.556 (derived). Allowing each printed value to vary by plus or minus 0.05 gives a feasible range for the midpoint of 1.502 to 1.609, which overlaps the rounding interval of the printed estimate (1.45 to 1.55). For PFOA top quartile on preterm birth, the printed OR of 1.9 with interval (1.0, 3.6) has a geometric midpoint of 1.897 (derived), inside the feasible range.

Additional hand and script checks were run on the full Table 3 and Table 1 blocks. Every printed quartile percentage in Table 3 equals its count divided by the matching Table 2 denominator (birth-weight n for LBW, gestational-age n for preterm) to one decimal place. Event counts sum to 61 (LBW) and 112 (preterm) for PFOS and PFOA and to 37 and 59 for the four pooled sample 2 and 3 exposures. Every Table 2 quartile block sums to the printed per-doubling n. Every categorical block in Table 1 sums to the sample totals of 1398, 545, and 1592, and to 3535 overall. The Table 2 per-doubling and quartile estimates were also checked for interval midpoint feasibility, and all 48 linear intervals and all 48 odds-ratio intervals admit a rounding-consistent midpoint.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram summarizes the path from the printed tables through the five checks to the verdict. For each of the eleven printed percentages used in the three contingency checks, exactly one integer count rounds to the printed value given the printed denominator. For example, 20.2 percent of 545 is 110.1 and no neighboring integer rounds to 20.2, and 1.8 percent of 875 admits only 16 (16 of 875 is 1.83 percent; 15 gives 1.71 and 17 gives 1.94). For the PFOS per-doubling preterm OR, the printed estimate of 1.5 is feasible only for geometric midpoints between 1.502 and 1.55 (derived), which is a narrow band near the lower edge of the rounding range. This is consistent with the table and does not indicate a discrepancy.

Sensitivity to a single cell is limited. Because every printed percentage admits one integer count, no single-cell alternative is consistent with the printed table. The verdict is therefore stable with respect to rounding of the printed values.

## Falsification Checks & Alternative Explanations

The falsification step examined the sample composition. Sample 2 is about 80 percent male (435 of 545, derived) against about 50 percent male in samples 1 and 3. The text attributes this to over-sampling of male infants by design, which is a stated alternative explanation and is consistent with the printed counts. This was not counted as a discrepancy.

The second candidate concerns a claim about gestational age. The Results state that "PFOS, PFOA, PFNA and PFHpS were also associated with a small decrease in gestational age in days at delivery." The printed per-doubling interval for PFOA gestational age is -0.4 (-1.0, 0.3) days, which includes zero. The PFOS, PFNA, and PFHpS intervals exclude zero. The statement is therefore broader than the per-doubling PFOA interval supports. This is a wording discrepancy about inference, not an arithmetic one, and it was noted but not counted.

The third candidate concerns the preterm-birth summary. The Results and abstract describe an "about 2-fold" or "nearly 2-fold" increase for the top three quartiles of PFOS and PFOA. The printed preterm odds ratios for those quartiles range from 1.7 to 3.3, with PFOS Q3 at 3.3 (1.8, 5.8) and PFOA Q2 at 3.2 (1.8, 5.6). The summary understates the upper end of the printed range. This is also noted but not counted.

The fourth candidate concerns the non-linearity claims. The text states that non-linearity with p less than 0.10 was found for PFOA, PFHxS, PFNA, and PFDA for preterm birth. The Figure 2 caption prints p-values of 0.01, 0.01, 0.05, and 0.01 for those four, and 0.10 for PFOS and 0.69 for PFHpS, so the text list is consistent with its own threshold. The text also says a non-linear response for LBW was found for PFDA, where the caption prints p of 0.05. That is consistent with the same threshold, which the text does not state for LBW.

## Limitations & Scope of Verdict

This verdict covers the printed tables and the printed text of the cached full-text XML. Figure 2 spline curves, Figure 1, and supplementary Tables S1 to S7 were not checked, so claims that depend on them are outside the verdict. No value was read off a figure image. The verdict confirms that the printed counts, percentages, sample totals, and odds-ratio intervals are arithmetically consistent under printed rounding. It does not assess the causal interpretation, residual confounding, the multiple-imputation procedure, the inverse-probability weighting, or the choice of exposure cut-points, all of which the paper discusses itself. The two wording discrepancies noted above are recorded here for transparency and are not counted as defects in the verdict.
