# Audit Report: Persistent mental and physical health impact of exposure to the September 11, 2001 World Trade Center terrorist attacks.

- Work ID: `appl-pmc6373081`
- Track: `applied-econ`
- DOI: `10.1186/s12940-019-0449-7`
- PMCID: `PMC6373081`
- Journal: Environmental health : a global access science source

## Target Work & Canonical Source Anchors

- `pmc_pmc6373081` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6373081&retmode=xml` (SHA-256: `6d44ef8efe7b6dc4a29744563e1d0a00df1456ad7286105bb29b9ea291130072`)

The target study is a 2019 cohort report from the World Trade Center Health Registry. Wave 4 questionnaires were sent to 67,504 enrollees, and 36,864 (54.6 percent) participated, as stated in the Results text and in Table 5. After excluding proxy completions, withdrawals and participants under 18 on 9/11 or missing age, the analysis sample was 35,897. The audit used only the JATS full-text XML from the anchor above. No supplement was available in the cache, and no figure image was used for any number in this report.

## Audited Claims & Verbatim Quotes

The Methods state that participants and non-participants were compared with chi-square tests. The Results report that the dust cloud exposure proportions were similar (52.1 percent vs. 51.2 percent, P = 0.02), and that PTSD at enrollment was lower among participants (15 percent vs. 18 percent, P < 0.01). Table 5 prints the counts, column percentages and p-values behind these statements. The three audited comparisons were the sex, dust cloud exposure and Wave 1 PTSD rows of Table 5.

The sex row of Table 5 reads, verbatim from the source: "Sex Male 22,291 60.5 18,280 59.7 .03 Female 14,573 39.5 12,360 40.3". The dust cloud row reads: "Dust cloud exposure Yes 19,121 52.1 15,602 51.2 .02 No 17,575 47.9 14,873 48.8". The PTSD row reads: "PTSD b at Wave 1 Yes 5386 15.0 5285 18.2 <.01 No 30,629 85.1 23,690 81.8". Each quote was extracted with the verified quote tool and is stored as the source_locator of its check.

## Deterministic Forensic Verification

Three contingency checks were run on 2 by 2 tables with rows of participants and non-participants and columns of the two categories. Each recomputed Pearson chi-square p-value was compared with the printed p-value. The values below are derived by recomputation from printed counts unless stated otherwise. All printed counts and percentages come directly from Table 5.

- chk-t5-sex-chi2: table [[22291, 14573], [18280, 12360]]. Uncorrected chi-square 4.551, dof 1, derived p = 0.0329; Yates-corrected p = 0.0335. Printed p = .03 (rounding interval [0.025, 0.035)). Both derived values fall inside the interval. Row totals 36,864 and 30,640 equal the printed Overall counts. Derived column percentages 60.47 (printed 60.5) and 59.66 (printed 59.7) fall inside their rounding intervals. Result: REPRODUCED_CLEAN.
- chk-t5-dust-cloud-chi2: table [[19121, 17575], [15602, 14873]]. Uncorrected chi-square 5.526, dof 1, derived p = 0.0187; Yates-corrected p = 0.0191. Printed p = .02 (interval [0.015, 0.025)). Both derived values fall inside the interval. Derived percentages 52.11 (printed 52.1) and 51.20 (printed 51.2) fall inside their rounding intervals. Result: REPRODUCED_CLEAN.
- chk-t5-ptsd-w1-chi2: table [[5386, 30629], [5285, 23690]]. Uncorrected chi-square 126.26, dof 1, derived p = 2.7e-29; Yates-corrected p = 3.0e-29. Printed p < .01, and both derived values are below the bound. Derived percentages 14.955 (printed 15.0) and 18.240 (printed 18.2) fall inside their rounding intervals. Result: REPRODUCED_CLEAN.

The choice between uncorrected and Yates-corrected chi-square does not change any decision in these three rows. The Methods do not specify the correction, so both variants were treated as admissible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is direct: the printed counts in each row of Table 5 determine the chi-square statistic, and the printed p-value follows from that statistic. Under the uncorrected test, the sex comparison would need a p-value of at least 0.035 to fall outside the printed .03 rounding interval; the derived value is 0.0329, a margin of 0.0021. The dust cloud comparison would need a p-value of at least 0.025 or below 0.015 to fall outside the printed .02 interval; the derived value is 0.0187, a margin of 0.0063 from the lower edge. These margins describe the sensitivity of the printed p-values to rounding, and the Yates correction moves each derived p-value by less than 0.001.

No value in this section was read from a figure image. The Wave 1 PTSD comparison is not sensitive to these choices at any plausible level.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a p-value mismatch is a different test, a different correction, or a different denominator. None was needed for these three rows, because the uncorrected and Yates-corrected values agree with the printed p-values under both variants. Had the printed p-values required a different correction, the same recomputed values would have been flagged rather than counted; they were not.

The denominators used for the percentages are the row sums of the printed counts. For the PTSD row the Yes and No counts sum to 36,015 for participants and 28,975 for non-participants, which is smaller than the Overall participant count of 36,864 and the non-participant count of 30,640. The difference is consistent with missing responses on PTSD at enrollment, which the paper does not state. The percentages reproduce under the row sums, so this denominator was used.

Several discrepancies were seen but not counted, because the rules for non-findings apply or because no plausible denominator was identified. The PTSD non-participant "No" percentage would be 85.05 (printed 85.1), a miss of less than 0.2 point. Table 1 crude percentages for newly diagnosed asthma (4556 of 31,951; 14.26 derived, 15.4 printed), newly diagnosed GERD (20.60 derived, 22.3 printed) and persistent lower respiratory symptoms among post-9/11 asthma cases (72.83 derived, 76.5 printed) do not reproduce from the printed counts under the obvious denominators. Table 2 crude PTSD and depression percentages (13.92 and 14.22 derived, 14.3 and 15.3 printed) and Table 4 subgroup percentages (for example 45.90 derived and 47.1 printed for asthma with more than 14 poor-health days) also do not reproduce. No denominator was identified that closes these gaps, so they are recorded here as unresolved and are not included in the checks.

## Limitations & Scope of Verdict

The verdict covers only the three chi-square comparisons in Table 5 and the Wave 4 participation comparison they describe. It does not cover the prevalence estimates in Tables 1, 2 and 4, the age-adjusted percentages, the projections in Table 3, or the annualized rates described in the Methods, because the denominators and weighting for those values are not disclosed in the text. The supplementary materials and the registry data were not available to the audit. The verdict does not assess whether the registry sample represents the exposed population, and it makes no claim about the causal interpretation of the reported associations.
