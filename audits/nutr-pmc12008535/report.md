# Audit Report: The association between home language, self-identified Hispanic origin, and current e-cigarette use among Hispanic youth in the United States - National Youth Tobacco Survey, 2022-2023.

- Work ID: `nutr-pmc12008535`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pmedr.2025.103065`
- PMCID: `PMC12008535`
- Journal: Preventive medicine reports

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12008535, cached as `pmc_pmc12008535` in `source_snapshot.json`. The article is a cross-sectional analysis of the combined 2022 and 2023 National Youth Tobacco Survey (NYTS) for Hispanic middle and high school students. No trial registration exists for this work, and the record lists no NCT identifiers. The printed analytic sample is 13,724 students. The Methods report 341 schools and 28,291 students in 2022, and 532 schools and 22,069 students in 2023. These sum to 873 schools and 50,360 students (derived), which matches the combined figures printed in the text.

The tables are weighted prevalences with unweighted counts. Table 1 describes the sample by Hispanic origin. Table 2 gives current e-cigarette use by characteristic, with Rao-Scott p-values. Table 3 gives adjusted odds ratios with and without a language-by-origin interaction term.

## Audited Claims & Verbatim Quotes

Six checks were scored. Four check the symmetry of the log-scale confidence interval for odds ratios in Table 3. Two check that weighted prevalences in Table 2 are consistent with the population shares in Table 1.

1. Puerto Rican or Cuban origin versus Mexican origin, adjusted OR: "Puerto Rican or Cuban 1.55 1.10 2.18" (Table 3).
2. Home language not English versus English, adjusted OR without interaction: "Not English 0.81 0.63 1.06" (Table 3).
3. Multiple origin versus Mexican origin: "Multiple Origin 1.20 0.85 1.70" (Table 3).
4. Interaction-model OR, Puerto Rican or Cuban origin with home language not English: "Not English 1.44 0.74 2.83" (Table 3).
5. Overall language-specific prevalence: "Not English 766 (7.8)" (Table 2).
6. Overall gender-specific prevalence: "Male 544 (7.2)" (Table 2).

The text reports the same odds ratios with a different lower bound for item 1. The Results state "aOR = 1.55, 95 % CI: 1.11, 2.18", while Table 3 prints 1.10. That difference was recorded and not scored.

## Deterministic Forensic Verification

All six checks returned REPRODUCED_CLEAN from the kernel.

Checks 1 to 4 used the log-scale midpoint mode with ratio kind OR. For check 1 the printed interval gives a log-scale midpoint of 1.549 (kernel output, derived by this audit as 1.5490). Check 2 gives 0.817 (kernel) and check 3 gives 1.202 (kernel). Check 4 gives 1.447 (kernel). Each printed ratio lies inside its rounding-consistent window. The intervals were scored as symmetric on the log scale, which is the Wald form that Rubin-pooled regression intervals normally take. The Methods do not state a non-Wald method, and the asymmetric-method flag was therefore left false.

Checks 5 and 6 used the subgroup weighted-mean mode with the printed Table 1 population shares as weights, expressed as per-mille integers. For language, weights 697 and 303 and prevalences 0.078 and 0.105 give a weighted prevalence of 0.08618 (derived), against a printed total of 8.6 percent. For gender, weights 509 and 491 and prevalences 0.072 and 0.102 give 0.08673 (derived). That point value lies just above the printed rounding interval for 8.6 percent, and the kernel accepted it within its tolerance. Both checks were run with the kernel's default handling of rounding on the means only; the weights were not separately rounded inside the kernel, so the rounding of the weights was handled in the counterfactual section below.

Several further arithmetic checks were run by hand and are reported here without being scored. The interval for the Table 3 row "Not English 0.81 0.63 1.06" was examined against its rounding grid, and the printed ratio interval overlaps the midpoint range only at the 0.8120 to 0.8150 edge (derived). The Hispanic Black aOR of 1.56 (95 percent CI 1.15 to 2.11), which appears only in the Results and not in any table, has a log-scale midpoint of 1.5575 (derived), consistent with 1.56.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from the NYTS sample to the six checks and the discrepancies that were not scored. The checks would have changed verdict if a printed ratio fell outside the range of log-scale midpoints allowed by two-decimal rounding of its own estimate and both confidence limits. Over that rounding grid the derived midpoint ranges are 1.5433 to 1.5538 for check 1, 0.8120 to 0.8224 for check 2, 1.1968 to 1.2074 for check 3, and 1.4410 to 1.4533 for check 4 (all derived). Each overlaps its printed ratio interval. The narrowest margin is check 2, whose overlap is only 0.8120 to 0.8150 (derived).

For the prevalence checks, the rounding of the Table 1 shares and the Table 2 prevalences was propagated across all combinations of plus or minus half a unit in the last printed digit. For language the derived weighted-prevalence range is 0.08567 to 0.08669 (derived), which overlaps the printed 0.0855 to 0.0865. For gender the derived range is 0.08622 to 0.08724 (derived), which overlaps the printed interval only between 0.08622 and 0.0865. The gender check therefore depends on the input rounding, and its point value is 0.00023 above the printed interval.

## Falsification Checks & Alternative Explanations

Several count and percentage inconsistencies were seen and not scored.

- The Table 2 origin counts sum to 1231 (derived) against the printed total of 1227. The language rows sum to 1232 (derived), the gender rows to 1233 (derived), and the year rows to 1232 (derived). The Table 2 footnote states that missing data were handled by imputing 20 times with SAS Proc MI and pooling with Rubin's rules, and that the Rao-Scott statistics were pooled the same way. Pooled counts from imputed data need not sum exactly, so this footnote is a plausible explanation. The footnote does not say how the reported counts were derived, so the explanation was not verified. The kernel's contingency mode, run for transparency on the language-by-origin counts, flags CONTINGENCY_MARGIN_IMPOSSIBILITY with margin differences of 1 and an inflation ratio of 1.0033 (kernel output). That mode was not used as a scored check.
- The Abstract gives e-cigarette prevalence of 13.9 percent for Puerto Rican or Cuban origin, 8.3 percent for Other Hispanic, and 9.4 percent for Multiple origin. Table 2 and the Results give 14.0, 8.4, and 9.5 percent for the same groups. The Mexican figure of 7.6 percent matches.
- The Abstract and Results give the odds ratio for Puerto Rican or Cuban origin with a lower bound of 1.11, while Table 3 prints 1.10 (see above).
- The Results give 1,304,444 estimated current users out of 15,072,591 Hispanic youth. The ratio is 8.654 percent (derived), which lies outside the interval 8.55 to 8.65 inferred by a printed value of 8.6 percent. The difference is 0.004 percentage points beyond the boundary.
- The Methods state sample sizes of 73 Cuban and 142 Puerto Rican students, which sum to 215 (derived). Table 1 gives 1106 students of Puerto Rican or Cuban origin, and the Methods size would be 19.4 percent of that count (derived). The Methods figures may refer to a different subset, but the text does not say so.
- The Abstract origin shares (49.9, 9.9, 31.5, and 8.7 percent) differ from the unweighted Table 1 counts, which give 53.3, 8.1, 30.6, and 8.0 percent (derived). The shares are presumably weighted, but the weights are not printed, so they cannot be checked from the cached text.
- The Table 1 race column for the total sums to 100.1 percent (derived), which is within rounding.

Benign alternatives for the count differences include pooled imputed counts, different analysis subsets, and weighted versus unweighted reporting. None of these alternatives was confirmed from the cached text.

## Limitations & Scope of Verdict

The verdict covers six deterministic checks on printed values. It does not assess the causal interpretation, the cross-sectional design, the single-item measure of language spoken at home, or the authors' discussion of acculturation. The Rao-Scott p-values in Table 2 and the interaction p-value of 0.80 could not be recomputed because the survey microdata were not in the cache. The Supplemental Table 1 and the archived SAS code linked in the article were not opened. No figure values were read, so no figure-derived number appears in this report. The rounding windows are derived from printed decimals alone, and the kernel's tolerance for the gender prevalence check was accepted at a narrow margin that is recorded above. The checks establish arithmetic consistency of the printed odds ratios and prevalences and do not establish the correctness of the underlying survey weights or imputation procedure.
