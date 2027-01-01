# Audit Report: Did awarding badges increase data sharing in BMJ Open? A randomized controlled trial

- Work ID: `appl-pmc7137948`
- Track: `applied-econ`
- DOI: `10.1098/rsos.191818`
- PMCID: `PMC7137948`
- Journal: Royal Society Open Science (2020)

## Target Work & Canonical Source Anchors

The audited article reports a parallel-group randomized trial of an offer of an Open Data Badge, run with BMJ Open from June 2017 to March 2018. Two hundred and two authors consented to take part. Forty-two papers were excluded before randomization, which left 160 papers, and 80 were allocated to each arm. After follow-up, 26 control papers and 23 intervention papers were excluded, leaving 54 control and 57 intervention papers for analysis. The primary outcome was whether a paper's data were directly available in a public repository.

The canonical source is the PMC JATS XML for PMC7137948, cached with the digest recorded in `source_snapshot.json`. The article has three tables, and the audit sealed nine checks against them and against the Methods and Results text. The four figures were not read, and the electronic supplementary material (recruitment email and data) was not retrieved.

## Audited Claims & Verbatim Quotes

The central claim is stated as: "Badges did not noticeably motivate researchers that publish in BMJ Open to publicly share their raw data as the odds ratio of awarding badges in the intervention group relative to the control is close to 1 (0.9)." Table 2 gives the badge counts, and the text reads "2 out of 54 papers in the control group received a badge, 4% of papers, which is the same number as in the intervention group who were awarded a badge (2 out of 57 papers)." The Results also state: "No statistically significant differences in awarding badges were found between intervention and control groups (Fisher's exact test, p-value = 1)."

Table 1 prints baseline counts and percentages for study type, publication status, article acceptance and participant withdrawal. Table 3 prints the type of final data sharing statement. The Results give the allocation and exclusion counts: "26 papers were excluded post randomization for the control group and 23 for the intervention group, which left 54 papers and 57 for the control and intervention group, respectively." The Methods give the allocation size: "with 80 research articles per group, with a total of 160 research articles."

## Deterministic Forensic Verification

The audit sealed nine checks: six contingency checks covering Tables 1, 2 and 3, and three claim-consistency flow checks covering the allocation counts. All nine reproduced. Across the three tables, 36 printed percentages were tested, 26 from Table 1 (twelve for study type, six for publication status, four for article acceptance and four for participant withdrawal), four from Table 2 and six from Table 3. Each percentage was divided by its printed denominator (80 for Table 1, 54 or 57 for Tables 2 and 3) and compared with the printed value at zero decimals. Every one of the 36 values matched under half-up or half-even rounding. Where an exact value ends in .5, such as 18 of 80 (22.5), the printed value is the even rounding, which the kernel accepts as a variant.

The Table 2 two-by-two table was also tested for the Fisher exact p-value. The two-sided test gives exactly 1.0, which matches the printed value. The Table 2 and Table 3 totals are printed in the table and agree with the counts in each row (54 and 57 in both tables). The three flow checks confirm that 54 analysed and 26 excluded papers sum to 80 in the control group, that 57 and 23 sum to 80 in the intervention group, and that the two allocations of 80 sum to the 160 randomized papers.

Counts of results, taken from the verify output after sealing: nine checks, nine reproduced, zero findings. The kernel counted 36 percentages and one p-value across the contingency checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the denominator. Every Table 1 percentage is a count divided by 80, the printed allocation per group, and every Table 2 and Table 3 percentage is a count divided by the analysed size of 54 or 57. If a different denominator were used, the printed percentages would change. For example, 2 of 54 is 3.7 percent, while 2 of 57 is 3.5 percent. The printed 4 percent matches both, so the sensitivity test does not distinguish the two denominators at this precision. The Table 1 percentages do distinguish them: the control group's 18 of 80 is 22.5 percent, printed 22. Dividing the same count by 54 would give 33.3 percent, and by 57 would give 31.6 percent, so the printed value identifies the 80-paper base.

The sample size statement was tested for sensitivity to the effect size. The text gives 171 papers per group for 90 percent power to detect 8 percent versus 20 percent at a two-sided 5 percent level. The normal approximation gives 170.5 per group, which rounds up to 171. With 80 per group the same comparison has 60.3 percent power, which matches the printed 60 percent. For 8 percent versus 37.5 percent the power is 99.7 percent, which also matches. These three statements were recomputed but are not sealed, because they are not kernel checks.

## Falsification Checks & Alternative Explanations

The first alternative is that Table 1 uses a smaller base for each row, for example only the papers with a recorded answer. That alternative is not supported by the printed percentages, which all use 80 as the base, including the accepted and withdrawn rows. The counts in those two blocks fall short of 80, which is the unsealed discrepancy described below, and the paper does not say whether the missing papers are non-responses or are counted elsewhere. The second alternative is a rounding rule other than half-up or half-even. Neither produced a value outside the two accepted variants, so no rounding rule is needed beyond the two tested.

The odds ratio and its confidence interval were checked separately. The odds ratio of intervention to control is 52/55 = 0.945, which rounds to the printed 0.9. The printed interval of 0.1 to 9.0 does not match a Woolf (log-normal) interval, which gives 0.13 to 6.96, or an exact conditional interval, which gives about 0.07 to 13.5. The interval method is not stated, so the printed interval is listed as inconclusive and not as a failure.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. All nine sealed checks passed, and no kernel check failed. Three sets of items are not sealed and are reported as unresolved. First, the Table 1 accepted rows sum to 71 (control) and 72 (intervention) and the withdrawn rows sum to 55 and 59, against a group size of 80. The printed percentages use 80 as the denominator, so 8 to 25 papers per row are unaccounted for. No total or missing-response row is printed, so the kernel margin check cannot be applied. Second, the participant withdrawn row (one per group) does not clearly match the 26 and 23 excluded papers described in the Results, and the intervention 'no' count of 58 exceeds the analysed size of 57. Third, the odds ratio's confidence interval does not match either standard method. The figures, the rate ratio and the supplementary files were not tested. These items may change the scope of the verdict if the authors clarify them, but none of them is an arithmetic failure within the printed tables.
