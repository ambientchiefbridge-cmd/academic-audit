# Audit Report: Comparison of psychedelic and near-death or other non-ordinary experiences in changing attitudes about death and dying.

- Work ID: `psyc-pmc9401141`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0271926`
- PMCID: `PMC9401141`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc9401141` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9401141&retmode=xml` (SHA-256: `0d74e768c4a564bfaf3c874f4a95f54acf04edf21f3b57ea1450b0b339b234e7`)

The target is an online survey study published in PLOS ONE on 2022-08-24. Participants described one experience that altered their beliefs about death. The study sample is n = 3192 in five groups: a non-drug group (n = 933) and four drug groups, psilocybin (n = 766), LSD (n = 904), ayahuasca (n = 282), and DMT (n = 307). The four drug-group sizes sum to 2259, which equals the printed psychedelic-group n. The canonical source is the PMC JATS XML record pinned by the SHA-256 hash above. Only the article text and the twelve tables were used. Supplementary files and the data deposit linked in the editorial metadata were not opened.

## Audited Claims & Verbatim Quotes

Three arithmetic relationships among printed values were audited. Each tests whether a combined psychedelic-group value in Table 1 is the n-weighted combination of the four drug-group values in Table 2. The first is mean age at study participation. The printed Table 1 row reads "Mean age at study participation in years (SD) 55.2 (13.5) 31.7 (13.5)". The printed Table 2 row reads "Mean age at study participation in years (SD) 55.2 (13.5) 31.3 (12.2) a 30.5 (14.8) a 37.8 (11.6) b 30.6 (12.9) a". The second is mean age at the time of the experience, printed in Table 1 as "Mean age at time of experience in years (SD) 32.0 (16.4) 25.0 (9.5)" and in Table 2 as "32.0 (16.4) 24.5 (9.1) a 21.7 (6.7) b 34.6 (11.0) c 26.6 (9.3) a". The third is the share of male participants, printed in Table 1 as "Male 32% 78%" and in Table 2 as "Sex (% male) 32% 80% a 80% a 63% b 82% a". The Methods sentence used as the falsification anchor for all three checks reads "Descriptive statistics for demographic variables and survey measures are reported for the Non-Drug Group and the Psychedelic Group, as well as separately for each drug group".

An earlier draft of this bundle also ran GRIM tests on two questionnaire item means (n = 933 and n = 2259, two decimals). At those sample sizes every mean reported to two decimals is attainable from integer sums, so GRIM cannot detect an inconsistency there. Those two tests were removed and are not part of the verdict.

## Deterministic Forensic Verification

Check c1 (kernel mode subgroup_weighted_mean_conservation) used the four printed drug-group n and mean values for age at participation with the printed pooled n, mean and SD. The subgroup n values sum to 2259, matching the printed total, so no N-conservation anomaly was raised. The n-weighted mean of the subgroup means is 31.696 (derived). The printed pooled mean is 31.7. The kernel's feasible pooled SD range is 13.464 to 13.574 (derived), which contains the printed 13.5. The kernel verdict is REPRODUCED_CLEAN.

Check c2 (same mode) used the printed values for age at the time of the experience. The n-weighted mean is 24.926 (derived), and under a plus or minus 0.05 band on each subgroup mean it lies in [24.876, 24.976] (derived). The printed pooled value 25.0 has the band [24.95, 25.05), so the two overlap in [24.95, 24.976]. The agreement is narrow but holds. The kernel's feasible pooled SD range is 9.379 to 9.498 (derived), which overlaps the band of the printed 9.5. The kernel verdict is REPRODUCED_CLEAN. The check assumes every participant reported an age at the time of the experience; the article does not print a separate n for that row.

Check c3 (same mode, percentages as means with zero decimals) used the printed male shares. The n-weighted share is 78.15 percent (derived), with a derived band of [77.65, 78.65] under plus or minus 0.5 points per subgroup. The printed Table 1 value is 78 percent. The kernel verdict is REPRODUCED_CLEAN. Because the shares are printed as whole percentages, this check has one-point resolution only.

One further derived comparison was computed and is reported without being counted. The psychedelic United States residence share printed as 61 percent compares with a derived n-weighted value of 61.80 percent from the Table 2 shares. The derived band is [61.30, 62.30] and the printed band is [60.5, 61.5), so the overlap is [61.30, 61.50).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. Printed subgroup means and shares enter an n-weighted average, and the printed pooled value must fall within the rounding band of that average. Under a plus or minus 0.05 rounding band on each subgroup mean, the derived weighted age at participation moves by at most 0.05, giving [31.649, 31.749] (derived). The printed pooled mean band [31.65, 31.75) overlaps that range. The SD checks use the same rounding logic: the pooled SD combines the within-group SDs with the spread of the group means, and the derived feasible range is compared with the printed SD band.

Sensitivity is highest for check c2. If the printed pooled age at experience had been 25.1, or if one subgroup mean had been printed 0.1 lower, the bands would no longer overlap. As printed, they do. A difference of that size could also arise from a few missing responses in the age-at-experience item, which the tables do not report, so a narrow overlap here is not evidence of an error. Check c3 is insensitive at the printed precision: a whole-point change in any single subgroup share moves the weighted share by at most 0.40 points (derived, for the LSD group).

## Falsification Checks & Alternative Explanations

The precheck fabrication-indicator stage returned baseline-type (Carlisle) leads on Tables 5 and 7, reported as six flagged items. These were not counted. The Carlisle-type method compares baseline distributions against those expected under random allocation. The two groups in this study were defined by the type of experience reported and were not randomized, so the method does not apply to these tables. No p-value from Table 5 or Table 7 was recomputed.

One alternative explanation for any small mismatch is that the pooled values were computed on a slightly different sample from the one in the n column, for example through missing responses. All three checks are consistent within rounding without that assumption, so it is not needed to explain the printed values, though it could account for the narrow overlap in check c2. A second alternative is that the Table 1 values were computed directly from individual records and the Table 2 values were rounded separately. That is the expected procedure and is what the rounding bands model. A third alternative is that the regression-adjusted p-values and odds ratios in Tables 1, 3, 5 and 7 were computed with covariates that are not reported in the tables. Those values were not recomputed, and no verdict in this report depends on them.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the three deterministic checks listed above, all of which test agreement between the combined and subgroup demographic summaries. They establish internal arithmetic consistency of Tables 1 and 2, not the correctness of the outcome analyses. The verdict does not cover the adjusted regression results, the questionnaire item means, the sensitivity of the reported effects to the covariates, or the interpretation of the findings. Only the JATS text and tables were used. Figure 1 was not used. The supplementary material and the OSF data deposit were not opened, so the individual-level responses could not be examined. The rounding bounds reported here are derived from the printed decimal places and are not inferred from any source data. Values in this report are labelled as printed (taken directly from the tables or text), derived (computed in this audit from printed values), or read from a figure (none were used).
