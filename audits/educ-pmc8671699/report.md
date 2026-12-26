# Audit Report: The Impact of Ecological Civilization Theory on University Students' Pro-environmental Behavior: An Application of Knowledge-Attitude-Practice Theoretical Model

- Work ID: `educ-pmc8671699`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2021.681409`
- PMCID: `PMC8671699`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a cross-sectional questionnaire study of university students at two universities in Liaoning Province, China. It tests a model that treats the ecological civilization theory (ECT) as a form of environmental knowledge, alongside science-oriented environmental knowledge (SEK), pro-environmental attitude and pro-environmental behavior, within a Knowledge-Attitude-Practice framework. The Data Collection section describes four student groups by the courses they had taken: ECT courses only, SEK courses only, both, and neither. It states that 421 questionnaires were completed and returned, that 16 were invalid and excluded, and that 405 valid questionnaires were used for research. Table 2 reports six Pearson correlations among ECT, SEK, attitude and behavior, with the footnote "p < 0.05". Table 1 lists the ECT scale items and has no numerical results. The article has six figures, which were not used for numerical checks.

Canonical source: the JATS XML cached for `PMC8671699` (`pmc_pmc8671699`, `jats_xml`). The XML was retrieved from the NCBI E-utilities endpoint for this PMCID. Supplementary material was not retrieved; the precheck recorded no supplement files for this article.

## Audited Claims & Verbatim Quotes

Two claims were sealed as kernel checks, one reproduced and one failing, each quoted from the JATS text.

1. Group sizes against the returned total. The Data Collection paragraph reads: "Some of the students ( n = 105) had only taken environmental education courses related to ECT. Some of the students ( n = 107) had only taken environmental education courses related to SEK. Some of the students ( n = 95) had taken both. Some of the students ( n = 114) were yet to take any environmental education courses." The next sentences read: "Among the 421 questionnaires that were completed and returned, 16 were invalid and thus excluded based on the data verification requirements, hence 96.1% of the returned questionnaires (405 questionnaires) were valid and used for research."

2. Valid share. The same sentence gives the valid share as 96.1% of returned questionnaires, with 405 valid of 421 returned.

Other audited statements are listed in the examination inventory with their dispositions. These include the six Table 2 correlations, which match the Results text value for value, and the overall four-group means printed in the Results text (knowledge 3.322, attitude 3.305, behavior 2.986). The Results text reports the knowledge, attitude and behavior means for groups A, B and C together (3.619, 3.548 and 3.262) and for group D alone (2.431, 2.579 and 2.159).

## Deterministic Forensic Verification

Two checks were run. C01 reproduces and C02 is sealed as a failure.

Check C01 (flow mode, `REPRODUCED_CLEAN`) takes the four printed group sizes, 105, 107, 95 and 114, as exhaustive and disjoint parts of the returned sample. They sum to 421, the number of questionnaires completed and returned. The sum is 16 above the 405 valid questionnaires, and 16 is the number the paper states were excluded, so the printed group sizes count students before exclusion. That is a gap in reporting (no group sizes after exclusion are printed), not an arithmetic mismatch.

Check C02 (contingency mode, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, Tier 3) tests the printed 96.1% as the share of 405 valid questionnaires out of 421 returned. The exact value is 405 / 421 = 96.199%, which rounds to 96.2% at one decimal. The printed value is 96.1%, 0.099 points below the exact value, which is outside the half-unit tolerance of 0.05. The kernel reports a mismatch.

The overall four-group means were tested by hand, and this comparison is inconclusive rather than sealed. Each overall mean implies that group D makes up about one quarter of the sample: the implied share is 0.2500 for knowledge, 0.2508 for attitude and 0.2502 for behavior, with rounding ranges of 0.249 to 0.251. Group D is 114 of 421 (0.271) or 114 of 405 (0.281) on the printed group sizes, which does not reproduce any of the three overall means. The paper discloses the exclusion of 16 questionnaires and prints no group sizes after exclusion and no n for the overall means. Under those conditions a subset of group D after exclusion can reproduce the printed values, so the comparison is recorded as inconclusive.

The six Table 2 correlations were checked against the Results text, and all six match. Their significance was checked by hand at n = 405, the analysed sample stated in Data Collection. The two-tailed p values are 1.4 x 10^-5 for r = 0.214, 1.1 x 10^-12 for r = 0.344, 2.7 x 10^-21 for r = 0.447, 6.0 x 10^-35 for r = 0.561, 2.0 x 10^-36 for r = 0.571 and 5.0 x 10^-44 for r = 0.618. All are consistent with the printed p < 0.05. The paper does not state one- or two-tailed testing, and both values are reported: one-tailed values are half of these. The correlations were not sealed as kernel checks because the analysed N for the correlations is not printed.

Summary of rows: two kernel checks were run, one reproduced and one failing. Hand computations covered the six Table 2 correlations and their p values, the three overall means against the group sizes, the four group sizes, and the valid share. The verdict rests on the one sealed failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For C01, the group sizes match the returned total exactly. The paper does not print how the 16 were distributed across groups, so the analysed group sizes cannot be given. The knowledge and behavior means are consistent with a group D of 101 of 405 at their rounding bounds, which would mean 13 of the 16 excluded questionnaires came from group D; the attitude mean is not consistent with any integer group D at n = 405 within its rounding bounds. Either way these are readings of the means, not findings, and they are not sealed.

For C02, the printed 96.1% would match 405 / 421 if the figure were truncated rather than rounded. That is the only benign reading under the stated counts, and it is recorded as not cleared. No other printed denominator for the valid share is given.

Printed values used: 105, 107, 95, 114, 421, 16, 405 and 96.1%, all read from the JATS text. Derived values: the sum of 421, the 16 difference, 405 / 421 = 96.20%, the group-D shares of about 0.25 implied by the means and the two-tailed p values. No value was read from a figure image. The headline comparison of the ECT and SEK correlations is not changed by the sealed finding, because the correlations are significant at n = 405 and at n = 421 and none of them uses the valid share.

## Falsification Checks & Alternative Explanations

For C01, the group sizes were also compared with the 405 valid questionnaires. The difference of 16 is fully explained by the printed exclusion count, so it is not a finding.

For C02, the table footnote and the exclusion sentence were checked. The only footnote that bears on the count is the exclusion sentence itself. The alternative explanation checked is truncation. It is recorded as not cleared.

Rows not sealed, with reasons. The overall four-group means are inconclusive because the paper discloses exclusions and prints no n for the overall values. The six correlations are not kernel-tested because the analysed N for the correlations is not printed, and the hand-computed p values are consistent with the printed footnote. The abstract prints no numerical results. Figures 5 and 6 were not read for numerical values, and no claim depends on them.

## Limitations & Scope of Verdict

The verdict covers the one sealed discrepancy, the one reproduced sum and the hand-computed statements above, based on the cached JATS XML of the article. It is not a judgement of the study design, of the scale development, or of the causal interpretation the paper draws from its correlations. The supplement was not retrieved. Figures 5 and 6 were not used for numerical checks. The verdict is FINDING_CONFIRMED, and the sealed discrepancy is a last-digit difference (Tier 3) classified as not affecting the headline. The finding is provisional and remains open to a counter-proof from the authors or the published record.
