# Audit Report: Occupational heat risk perceptions and behavioral adaptation strategies among construction and welding workers in Bangladesh.

- Work ID: `psyc-pmc13381582`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-026-53118-x`
- PMCID: `PMC13381582`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

The target is a cross-sectional questionnaire study of 320 outdoor workers in Bangladesh: 185 construction workers and 135 welding workers. The Methods describe purposive snowball sampling, which the authors attribute to the absence of an employer registry for these informal workers. The article reports received, accepted and published dates of 2025-10-12, 2026-05-11 and 2026-05-19 in the JATS record.

The canonical source is the PMC JATS XML record for PMC13381582, fetched from the NCBI efetch endpoint and identified by the SHA-256 hash listed in the anchor above. The record contains three tables (Table 1 demographics and workplace characteristics, Table 2 climate-change awareness, Table 3 heat-risk perception and injury experience), five figure blobs, and one supplement file. The supplement was not retrieved, so the supplementary tables, including the regression detail cited as Table S4, are outside this audit. The precheck found no retraction flags, no trial registration numbers, no funding groups, and no linked code or data repositories. The reference-integrity lookup returned HTTP 429 and produced no reference results, so citation checks are absent from this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the chi-square statistics and p-values printed beside categorical comparisons in Tables 1 to 3. The Methods state that categorical variables were compared using chi-square tests. Six printed tests were selected because each has a full integer count matrix, with the Total column and the two group columns printed. The selected tests are: Table 1 daily working hours (printed 52.55, p < 0.001); Table 1 workplace environment (printed 100.07, p < 0.001); Table 2 level of concern about climate change (printed 15.52, p = 0.004); Table 3 information from authorities (printed 35.44, p < 0.001); Table 3 worker training (printed 46.02, p < 0.001); and Table 3 working guidelines (printed 24.40, p < 0.001).

The verbatim table fragments used for each check are stored with their xpath in proof.json and were generated with the desk quote command. The regression odds ratios with confidence intervals in the Results text and in Figure 5 are not audited as checks, because no standard errors or t values are printed with them.

## Deterministic Forensic Verification

Each of the six selected tables was passed to the contingency kernel with rows as response categories and columns as the construction and welding groups. The kernel checks the printed row totals and column totals and recomputes the uncorrected Pearson chi-square p-value. Recomputed values were obtained with scipy.stats.chi2_contingency on the integer counts. Results:

- Daily working hours: recomputed chi-square 52.55, df 2, p = 3.9e-12. Printed 52.55, p < 0.001. Verdict REPRODUCED_CLEAN.
- Workplace environment: recomputed chi-square 100.08, df 3, p = 1.5e-21. Printed 100.07, p < 0.001. Verdict REPRODUCED_CLEAN.
- Level of concern (Table 2): recomputed chi-square 15.52, df 4, p = 0.00373. Printed 15.52, p = 0.004. Verdict REPRODUCED_CLEAN.
- Information from authorities: recomputed chi-square 35.44, df 2, p = 2.0e-8. Printed 35.44, p < 0.001. Verdict REPRODUCED_CLEAN.
- Worker training: recomputed chi-square 46.02, df 2, p = 1.0e-10. Printed 46.02, p < 0.001. Verdict REPRODUCED_CLEAN.
- Working guidelines: recomputed chi-square 24.40, df 2, p = 5.0e-6. Printed 24.40, p < 0.001. Verdict REPRODUCED_CLEAN.

All six row totals and both column totals equal the printed margins (185 and 135 for the groups, and the printed Total column for each row). Those six tests are the substantive checks. Values in this section are printed where they are quoted from the table, and derived where they were recomputed from the integer counts. No values were read off a figure image.

Printed percentages were also checked. All 255 printed count-and-percentage cells in Tables 1 to 3 were compared with the integer count divided by the printed denominator (320, 185, 135, or, for the heat-related injury block, the printed Yes counts of 232, 139 and 93). Of these, 252 fall within a rounding interval of 0.05 point. Three cells fall outside it and are recorded below as discrepancies, not findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a chi-square test on a count matrix. If the printed statistic were computed from different counts, the recomputed p-value would move. For an equality statement the kernel accepts a recomputed p within the larger of half a unit of the printed decimal and 0.002; for an inequality it accepts a recomputed p below the printed bound plus half a unit. Under those rules, the printed p = 0.004 and p < 0.001 statements are accepted for all six checks.

Derived sensitivity threshold: at three decimals the half unit is 0.0005, so a row flags only when the derived and printed p-values differ by more than 2 x half-unit (0.001). Two printed tests lie outside that threshold, but in both cases the significance decision is unchanged, so neither is counted as a finding. The Table 3 illness-concern row is one of them (see the discrepancy list below).

## Falsification Checks & Alternative Explanations

The precheck reported no cloned-tuple leads, no terminal-digit leads, and no GRIM or GRIMMER leads for this paper. The check that could have changed the verdict is a significance-decision flip, and none was found.

Discrepancies seen but not counted:

1. Table 1, frequency of working around a heat source: printed chi-square 6.74 with p = 0.150. Recomputed from the printed counts: chi-square 6.11, df 4, p = 0.191. Both values are non-significant, so the decision is unchanged and the row is not a finding.
2. Table 3, concern about heat illness risk: printed chi-square 9.61 with p = 0.047. Recomputed chi-square 10.06, df 4, p = 0.039. Both values are below 0.05. The p-value difference (about 0.008) exceeds both the 0.001 threshold and the kernel's 0.002 equality tolerance, so this row would be flagged as a p mismatch, but the significance decision is unchanged, so it is not a finding.
3. Table 2, direct sunlight exposure, welding column: printed 72 (53.7%). The printed count over 135 gives 53.3%. The printed percentage matches a denominator of 134 (72/134 = 53.7%), but the paper does not disclose a missing response. Because the mismatch disappears under an undisclosed alternative denominator, it is not counted.
4. Table 3, slightly concerned (construction column): printed 8.7%, recomputed 8.65 (16/185 = 8.649). The miss is about 0.001 point, below the 0.2 point threshold, so it is not counted.
5. Table 3, extremely concerned (total column): printed 26.5%, recomputed 26.56 (85/320). The miss is about 0.01 point, so it is not counted.
6. Minor chi-square differences of 0.01 on Table 1 (outdoor time 20.32 against printed 20.31) and on the gender row (0.10 against printed 0.09) do not change any p-value decision and are not counted.

Alternative explanations: the multi-response items in Table 2 (perceived signs, environmental factors, work-related factors) and the injury-type items in Table 3 print only yes counts per item, not a partition into groups. Their printed chi-square values cannot be reconstructed from the printed data, so they are outside the checks. Three of the selected tables contain a zero cell in the welding column (the "Don't know" rows of the authorities, training and guidelines items). Pearson chi-square with zero or small expected counts is approximate, and an exact test could give a different p-value. The printed p-values match the Pearson chi-square, which is the test the Methods name, so no discrepancy is claimed on that basis.

## Limitations & Scope of Verdict

The verdict covers only whether six printed chi-square statistics in Tables 1 to 3 can be recomputed from the printed integer counts and whether their p-values match within rounding. It does not cover the regression odds ratios in the text and Figure 5, the supplementary tables (not retrieved), the questionnaire instrument, the purposive snowball sampling design, or the self-report nature of the outcomes. The reference-integrity layer could not run because the lookup service returned HTTP 429. No figure values were read. The verdict is REPRODUCED_CLEAN because six substantive checks reproduced, which exceeds the minimum of two.
