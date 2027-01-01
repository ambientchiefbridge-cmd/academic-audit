# Audit Report: How Linked Interdisciplinary CUREs Impact Student Social Networks and Thinking About the Value of Other Disciplines.

- Work ID: `educ-pmc12699787`
- Track: `education-policy`
- DOI: `10.1187/cbe.25-01-0004`
- PMCID: `PMC12699787`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

The target is an education study of three linked course-based undergraduate research experiences (CUREs) at one institution: microbial ecology (biology), groundwater hydrology (engineering) and hydrogeology (geology). The canonical source is the PMC JATS XML record (`pmc_pmc12699787`, SHA-256 `5bcd577e4ac0bb87bc9b1fe313b4cd93e677ec15dcfeadff9d80688e91fee1f3`). The sample is 36 undergraduates (biology 15, engineering 11, geology 10), who wrote a rubric-scored interdisciplinary writing prompt, and 9 student teams (4, 3 and 2 by discipline) whose survey ties were analysed as social networks.

The paper has four tables and four figures. The supplementary material was not retrieved, and the network figures were not examined. Precheck found no retraction, expression of concern or external scrutiny, and the leads scan returned no count/percentage leads and no estimate-versus-interval leads. Precheck's statistics scan found no test statistics, but the text prints two Kruskal-Wallis chi-squares and several permutation p values, so the text was read directly.

## Audited Claims & Verbatim Quotes

The demographic table prints "Female 17 (47%)", "PEER 9 (25%)" and "Pell Eligible 15 (42%)" against N = 36. The methods note reads "Demographics collected utilizing institutional records."

The results print "( χ 2 [3] = 49.47, p < 0.001)" for the Kruskal-Wallis test across four constructs, with mean ranks of 99.83, 92.54, 55.04 and 42.58. The methods state that "Kruskal-Wallis tests were used to determine whether there were significant differences in the scores among constructs."

The results also print "The total IDSR scores also did not differ significantly by discipline" with chi-square [2] = 3.79 and p = 0.151.

Table 3 prints criterion means and SDs by discipline, with an "Overall Mean" row (biology 2.0, engineering 1.6, geology 1.7). The methods state that "Scores were analyzed for all four subscales on the rubric: Objective, Disciplinary Grounding, Integration, and Broader Awareness." The paper also says the rubric produces "one overall score" (Discussion), which does not define the Overall Mean row.

Table 4 prints whole-network densities of 0.250, 0.444 and 0.597 and E-I indices. The methods say the network ties were weighted "based on the number of undirected connections that existed between two teams."

## Deterministic Forensic Verification

Six kernel checks were run, and all six returned REPRODUCED_CLEAN. The rows and checks:

1. Contingency on Table 1, three rows (counts 17, 9 and 15 against N = 36, printed as 47, 25 and 42 percent). Computed: 17/36 = 47.2%, 9/36 = 25.0% and 15/36 = 41.7%, which round to the printed values. One check covers all three rows.
2. NHST (chi-square, 3 degrees of freedom) on the Kruskal-Wallis statistic 49.47 with p < 0.001. The recomputed p is about 1.0 x 10^-10. Printed values: 49.47, 3 and 0.001. Derived: the p value.
3. to 5. Subgroup weighted-mean conservation on Table 3, one check per discipline. Each treats the four criteria as subgroups with n equal to the number of students, and tests the printed Overall Mean as their weighted mean. Biology: weighted mean 1.95 against 2.0 printed, gap 0.05. Engineering: 1.575 against 1.6, gap 0.025. Geology: 1.80 against 1.7, gap 0.10.
6. NHST (chi-square, 2 degrees of freedom) on the comparison of total scores by discipline, 3.79 with p = 0.151. The recomputed p is 0.1503, and the rounding range of the statistic (3.785 to 3.795) gives 0.1499 to 0.1507, which includes values that round to 0.151.

Rows run: 3 Table 1 percentages, 2 chi-square p values and 12 Table 3 criterion means plus 3 Overall Means in the conservation checks. Rows passed: all. Checks sealed: 6, counted by the script after the last edit.

The Kruskal-Wallis mean ranks average 72.50, which equals (144 + 1) / 2 and so fits 36 observations per construct. Computed from the printed mean ranks, the uncorrected H is 48.56; the printed 49.47 is larger by 0.91, consistent with a tie correction whose tie counts are not printed. The text's description of the construct means as about 2 and about 1 matches the student-weighted means 2.47, 2.27, 1.36 and 1.08 when rounded to whole numbers. The text's E-I values and its "nearly doubled" density statement match Table 4 (0.444 divided by 0.250 is 1.78). Each printed criterion mean, 12 in total, reproduces as a whole-number total over n at one decimal; this was not sealed because GRIM at one decimal with n of 10 or more is not a substantive check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The conservation checks assume the Overall Mean is the unweighted average of the four criterion scores. The paper does not state this definition, so the checks test it as a reading rather than a fact. Under that reading, the biology and engineering overall means reproduce within rounding.

The geology check is the closest to the tolerance. The kernel allows a gap of two half-units at one decimal, which is 0.10, and the geology gap is exactly 0.10. The four printed geology criterion means (2.5, 2.0, 1.4 and 1.3) average 1.80, so the printed 1.7 differs from that average by one tenth. Each criterion score combines two or three rubric items, so the unrounded means are not known, and an average just under 1.75 is possible within rounding. The kernel passes this because its tolerance allows the gap, and the check is sealed as a pass. It is flagged here for review and is not sealed as a finding, because the paper does not define the Overall Mean and the kernel does not fail it.

Reading the printed overall mean as 1.8 instead of 1.7 would remove the gap. Alternatively, the printed geology criterion means would have to average 1.7, which they do not.

## Falsification Checks & Alternative Explanations

Each sealed check carries the methods sentence the kernel requires. For the conservation checks it is the rubric sentence quoted above, and the definition of the Overall Mean is the unstated element discussed in the mechanism section.

The chi-square p value is checked against the Kruskal-Wallis test the paper names. The p value depends on the degrees of freedom of 3, which the paper prints as chi2[3].

Unsealed items, each with the reason:

1. Table 4 learn-network density, 0.597. The methods describe undirected ties over 36 team pairs for 9 teams. Under that design, 0.597 cannot be produced by any whole number of ties (0.5965 to 0.5975 contains no k/36). It is produced by 43 of 72 directed pairs. The Introduction describes a tie as a directional arrow, while the Methods weight ties by undirected connections, so the paper does not settle the denominator. No kernel mode recomputes network density, so it is not sealed. This is for reviewer attention.
2. Kruskal-Wallis tie correction. The uncorrected H of 48.56 is below the printed 49.47, which is the expected direction. The tie counts are not printed, so the corrected value cannot be recomputed.
3. Permutation p values (p < 0.001 twice, p = 0.244), interrater kappas (0.879 and 0.671), and the per-construct comparisons by discipline (all p > 0.05). None of these statistics is printed with enough detail to recompute.
4. Table 1 institution percentages (61%, 27%, 45%). These are printed without counts or a denominator.
5. Standard deviations in Table 3. The Overall SD cannot be derived from the criterion SDs.

## Limitations & Scope of Verdict

The verdict covers the demographic percentages, the two chi-square p values, and the internal consistency of the Table 3 overall means with their criterion means. It does not test the study's conclusions about interdisciplinary thinking, the network claims, or the qualitative content analysis. Sample sizes are small (9 teams and 36 students), so the conservation checks have little power to detect a problem.

The supplementary material was not retrieved. The network figures were not examined. The Overall Mean definition is not stated, so the three conservation checks rest on a reading the paper does not confirm.
