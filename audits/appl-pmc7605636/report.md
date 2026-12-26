# Audit Report: IMARA: A mother-daughter group randomized controlled trial to reduce sexually transmitted infections in Black/African-American adolescents

- Work ID: `appl-pmc7605636`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0239650`
- PMCID: `PMC7605636`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7605636, bound by the source snapshot in this bundle (source identifier `pmc_pmc7605636`). The article reports a two-arm group randomized controlled trial of IMARA, a mother-daughter psychosocial program, against a health promotion control, in Black/African-American girls aged 14 to 18 and their primary caregivers. The article was published in PLOS ONE in 2020.

The trial randomized 199 dyads: 118 to IMARA and 81 to control. Participant flow in Results: 670 dyads screened, 142 ineligible, 528 eligible, 174 declined, 98 without working telephone numbers, and 256 completing the baseline assessment. The article prints one table (Table 1, baseline descriptives) and two figure captions, one of which (Figure 2) prints denominators for STI prevalence.

The trial registry record NCT02958813 was cached from the registry API (last update 2019-04-18). Its listed primary outcomes and enrollment are discussed below. The supplementary files (S1 Dataset, S1 File, S2 File) were not downloaded. The XML also contains the journal's decision letter and the authors' response to reviewers. That material is not part of the article. No sealed check uses it, and the discrepancy noted in the Limitations section is recorded only for transparency.

## Audited Claims & Verbatim Quotes

Partial attendance: "Partial attendance did not differ across intervention arms; 24% in IMARA and 14% in health promotion program, χ 2 (1, 198) = 2.78, p = .103."

Flow: "Of the 528 eligible families, 174 (33%) declined to participate, and 98 (18%) did not have working telephone numbers to schedule appointments."

Primary result: "the risk of a new STI at 12-months was 43% lower for girls from IMARA than the health promotion program, relative risk (RR) = .57, 95% confidence interval (CI) [0.37–0.88], p = .011."

Covariate and ITT results: "the effect of the baseline STI status covariate on STI acquisition by 12-months was RR = 3.24, 95% [CI 1.78–5.93], p <.001" and "a significant protective effect of IMARA against future STIs, RR = 0.63, 95% [CI 0.43–0.91], p = .014."

Retention: "Retention at 12-months was 86% with no difference across arms." (Abstract). The Results give "Retention at 12-months was 84% for IMARA and 90% for the health promotion program."

Table 1 footnote: "Sexual activity in the past 6 months and condom use were assessed only in the subset of girls who reported ever having been sexually active: n = 74 in the full sample, n = 44 in IMARA, and n = 30 in Control." The same footnote, and the Results, state: "All percentages were calculated based on available data."

## Deterministic Forensic Verification

Sealed checks: seven were run and sealed. Five reproduce and are REPRODUCED_CLEAN (chk-1 to chk-5). Two do not reproduce and are sealed as discrepancies (chk-6 and chk-7).

- chk-1, Table 1 demographic rows (Black/African-American race, Hispanic ethnicity, mother income below $30,000). Nine printed percentages were checked against their printed counts and denominators (118, 81 and 199). All nine reproduce at whole-number precision. Example: 117/118 = 99.15%, printed 99%; 91/118 = 77.12%, printed 77%.
- chk-2, Table 1 sexual-activity and condom-use rows, with the footnoted subset denominators 74, 44 and 30. Six percentages reproduce. Examples: 34/44 = 77.27%, printed 77%; 43/74 = 58.11%, printed 58%.
- chk-3, STI prevalence in the Results and the Figure 2 caption (denominators 93 and 71). Four percentages reproduce: 18/93 = 19.35% (19%), 10/71 = 14.08% (14%), 15/93 = 16.13% (16%), 17/71 = 23.94% (24%).
- chk-4, Results subgroup text (denominators 23 and 13): 16/23 = 69.57% (70%), 10/23 = 43.48% (43%), 7/13 = 53.85% (54%).
- chk-5, attendance at both sessions: 160/199 = 80.40%, printed 80%.
- chk-6, discrepancy (MINOR_NHST_DRIFT). A chi-square statistic of 2.78 with one degree of freedom gives p = 0.0955 (range 0.0952 to 0.0958 over the rounding of 2.78). The printed p is .103, which is 0.0075 higher, and the difference is outside the half-unit rounding of p (0.0005). Its alternatives were recomputed: F(1, 198) gives p = 0.0970, and a t distribution with 198 df gives 0.0970. The Results name the test as chi-square, so these are alternatives to the named test only. On counts derived from the printed percentages and the printed total of 160 attending, the table is 28 of 118 (IMARA partial) and 11 of 81 (control partial), a total of 39 = 199 − 160. Derived from that table, Pearson gives χ2 = 3.14 (p = 0.076), Yates gives χ2 = 2.53 (p = 0.112), the likelihood-ratio test gives χ2 = 3.25 (p = 0.071), and Fisher's exact test gives p = 0.101. None of these reproduces the printed χ2 of 2.78 or the printed p of .103.
- chk-7, discrepancy (CONTINGENCY_MARGIN_IMPOSSIBILITY). 98/528 = 18.56% (derived), which rounds to 19%, not the printed 18%. The footnote 'All percentages were calculated based on available data' can only lower the denominator below 528, and any denominator of 528 or less gives 18.56% or more, which rounds to 19%. A denominator of 530 to 560 would be needed to print 18%, and none is printed.

Rows checked by hand, not sealed:

- Primary RR 0.57 (CI 0.37–0.88, p = .011). Derived two-sided p from the log-scale CI: 0.0110 at the printed point estimate, with a range of 0.0100 to 0.0124 over rounding of the limits. Consistent. The CI is log-binomial with a robust (sandwich) variance per the Methods, so the derivation is a Wald calculation.
- ITT RR 0.63 (CI 0.43–0.91, p = .014). Derived p is 0.0157 at the printed limits, with a range of 0.0126 to 0.0156 over rounding of the limits. The printed .014 lies inside that range. Consistent.
- Covariate RR 3.24 (CI 1.78–5.93, p < .001). Derived p = 0.00013. The geometric mean of the limits is 3.249, and the printed 3.24 lies inside the range 3.243 to 3.252 implied by rounding of the limits.
- The Abstract's "43% less likely" equals 1 − 0.57. The "37%" equals 1 − 0.63. Both agree.
- Retention 86% (Abstract). Printed arm percentages imply 99 of 118 (84%) and 73 of 81 (90%), a total of 172 of 199 = 86.4%. Consistent.
- Partial attendance counts: 28 + 11 = 39 = 199 − 160 (derived). Consistent.
- Count sums (count-only, not counted as substantive): 199 = 118 + 81; 36 = 24 + 12; 74 = 44 + 30; 55 = 34 + 21; 43 = 26 + 17; 197 = 117 + 80; 155 = 91 + 64; 3 = 0 + 3; 93 + 71 = 164; 164 = 93 + 71 as stated; 174 + 98 + 256 = 528; 528 − 174 − 98 = 256.
- Age (Table 1): the pooled SD computed from the arm means and SDs with n = 118 and 81 is 1.349, consistent with the printed total SD of 1.35. The mean age is consistent with the arm means. Not sealed: the means have no printed n, and the paper discloses missing data, so the weighted-mean check is inconclusive.
- Mean number of STIs: (118 × 0.25 + 81 × 0.16) / 199 = 0.2134, consistent with the printed 0.21. Not sealed for the same reason.

Printed percentages not sealed, explained by the footnote 'All percentages were calculated based on available data' (the printed denominators are not stated, so these rows are recorded with the implied denominators):

- Ever had sex, 38% (n = 74). Full sample 74/199 = 37.2%. The implied total denominator is 193 to 197. The implied IMARA denominator is 115 to 117 (printed n = 118), and the implied control denominator is 78 to 80 (printed n = 81).
- Positive for any STI, 19% (36) for the full sample, 21% (24) for IMARA and 15% (12) for control. Implied denominators are 185 to 194, 112 to 117 and 78 to 81.
- Text: "only 66%, (n = 23)" among STI-positive girls. The printed STI-positive count is 36, which gives 63.9%. The implied denominator for 66% with count 23 is 35.
- Text: "37% (n = 13)" among STI-positive girls. The printed 36 gives 36.1%. The implied denominator for 37% with count 13 is 35.
- Text: "12% (n = 4)" at one year among STI-positive girls. The implied denominator is 33 or 34.

Counts that could not be bound or tested:

- The missing-outcome comparison, 19% (IMARA) against 11% (control) with p = 0.122. No test is named, and the derived counts are not unique (IMARA 22 or 23 of 118; control 9 of 81). Not sealed.

Automated lead screen. Three percentage leads (control column: ever had sex 30 (38), sexually active 21 (70), condom use 17 (57)) concern the footnoted subset denominators and are explained above. The automated screen also raised four estimate leads. Checked by hand on the log scale, the point estimates lie inside their printed intervals (for example 0.37 < 0.57 < 0.88, 0.43 < 0.63 < 0.91 and 1.78 < 3.24 < 5.93), so the leads are not findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-7, the printed count of 98 would round to 18% at a denominator of 528 only if the count were between 93 and 97 (derived: a count of 97 gives 18.37%). Lowering the printed count by one (98 to 97) would close the discrepancy. The figure cannot distinguish a one-digit error in the count from an error in the percentage, so this is stated as a possibility, not as the cause.

For chk-6, a p of .103 with one degree of freedom corresponds to a chi-square of 2.66, with a range of 2.651 to 2.666 over the printed p rounding (derived). The printed 2.78 is 0.12 above that value. The two printed numbers cannot both hold under a one-degree-of-freedom chi-square test.

The sealed percentage checks chk-1 to chk-5 each have printed counts inside the range that rounds to the printed percentage, so none of them sits at a rounding boundary.

## Falsification Checks & Alternative Explanations

For chk-7, the available-data footnote is the only stated explanation for a denominator other than 528. Any denominator the footnote could allow is at most 528, which makes the rounding to 19% unavoidable. The footnote therefore does not explain the printed 18%.

For chk-6, the alternatives tested were: a different denominator (not applicable, because the statistic and df are both printed), a different df (df is printed as 1, and no other df reproduces 2.78 to .103), a different distribution (F and t give 0.097), and a different test on counts derived from the percentages (Pearson, Yates, likelihood-ratio and Fisher, giving 0.076, 0.112, 0.071 and 0.101). None reproduces 0.103 at the printed precision. The Methods do not describe the attendance test. The Results name it as chi-square with 198 in parentheses, a figure that differs from the 199 randomized. The Methods statement used for the methods quote is "Standardized differences in means or proportions were calculated between arms for each baseline variable." The Results name the test, so the named test is the one assessed.

Both sealed discrepancies concern secondary descriptive results. Both printed p values for attendance (.103 and the implied .095 to .096) exceed .05, so the attendance conclusion (no difference) is unchanged. The flow percentage affects no inferential result.

Mechanism for the discrepancies: the article does not state a cause. This report records what the printed numbers imply and does not infer why they differ.

## Limitations & Scope of Verdict

The overall verdict is FINDING_CONFIRMED on two sealed discrepancies, both secondary: chk-6 (MINOR_NHST_DRIFT) and chk-7 (CONTINGENCY_MARGIN_IMPOSSIBILITY). Five contingency checks reproduce. The verdict says nothing about the trial's primary comparison beyond what the hand checks show. The primary RR of 0.57 is consistent with its printed CI and p, but the test statistic is not printed, so it could not be sealed as a kernel check.

Registry. The cached ClinicalTrials.gov record NCT02958813 (last update 2019-04-18) lists these primary outcomes: "Change in Risky Sexual Behavior" (6 and 12 months), "Change in Incident STI infection" (12 months), "Change in Peer and Partner Processes" (6 and 12 months), "Change in Individual Attributes" (6 and 12 months), and "Change in Family Context" (6 and 12 months). The article states that the biologically determined STI outcome is "the primary outcome of this study" (Discussion). The article does not report the registered risky-sexual-behavior, peer, individual or family outcomes as results in this paper. The registry lists enrollment as 514 (actual), while the article reports 670 screened, 528 eligible and 199 randomized. The registered population is not stated in the registry record. These differences were not run as a registry_diff check, because the cached record is in API form and the outcome names do not match the article's wording. They are reported here as unsealed.

Peer-review material. The XML includes the response to reviewers. That text quotes an earlier version of the manuscript, which reported a covariate RR of 3.24 with a 95% CI of 1.72 to 6.11. The article gives 1.78 to 5.93. This is not part of the article and is noted only for completeness.

Scope. The analysis used the canonical JATS XML and the cached registry record. The supplementary files were not downloaded, the figures were not read from image files, and no value was read from a figure image. Derived values are marked as derived.
