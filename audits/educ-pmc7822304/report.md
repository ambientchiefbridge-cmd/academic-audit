# Audit Report: The longitudinal and concurrent relationship between caregiver sensitivity and preschool attachment: A systematic review and meta-analysis

- Work ID: `educ-pmc7822304`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0245061`
- PMCID: `PMC7822304`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

![Mechanism diagram](diagrams/mechanism.svg)

- `pmc_pmc7822304` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7822304&retmode=xml`

The target is a systematic review and meta-analysis of caregiver sensitivity and preschool attachment, reported under PRISMA and registered in PROSPERO (CRD42017073417). Table 1 lists 36 included articles with their per-study sample sizes (printed as Nc), quality percentages and sample characteristics. The Methods state that eight separate random-effects meta-analyses were run with the metaphor package in R, after Hedges g effect sizes were calculated. The Results report, for each meta-analysis, a pooled Hedges g with its confidence interval, a heterogeneity Q statistic, and moderator tests printed as Q b with p values. Several of these statistics are derived from the same per-study sample sizes, which makes them checkable against the printed table.

## Audited Claims & Verbatim Quotes

The following passages were taken from the cached full text and were checked against the printed table and statistics.

- Pooled total for the unidimensional secure versus insecure analysis: "from a total sample of 2, 050 caregiver-child dyads, that consisted of four clinical samples [ 44 , 59 , 60 , 66 ] and six normative samples [ 16 , 50 , 62 , 63 , 65 , 67 ]".
- Pooled total for the multidimensional secure versus insecure analysis: "from a total of 1, 528 child-caregiver dyads".
- Mean quality score: "The mean quality score for the 36 studies was 71.90%."
- Table 1 footnote c: "Study sample size reflective of that used in the present quantitative and qualitative analysis."
- Heterogeneity for the five-study multidimensional organized analysis: "( Q = 4.22, p = .37, I 2 = 0.01%)".
- Moderator statistic for socioeconomic status: "(Q b = 0.36, p = 0.16). Of note, the moderator analysis for socioeconomic status included one less study [ 62 ]".
- Moderator statistic for quality score: "(Q b = 0.00, p = 0.24)".
- Moderator statistic for sample type: "(clinical vs. normative; Q b = 0.05, p = 0.80)".
- Moderator statistic for child age at attachment: "(Q b = 1.56, p = 0.22)".

## Deterministic Forensic Verification

Nine checks were sealed. Four pooled totals and the mean quality score returned a discrepancy, and four pooled totals reproduced the printed value. The heterogeneity and moderator statistics below were recomputed but not sealed, because the printed output does not include the degrees of freedom the chi-square check requires.

Pooled sample totals were compared with the sum of the per-study sample sizes printed in Table 1 for the studies the text names. Eight totals were checked. Four reproduced exactly: 448 (three normative studies), 320 (two studies), 1,528 (five studies) and 1,377 (three studies). Four did not. The unidimensional secure versus insecure total of 2,050 is stated for ten studies whose printed sizes sum to 1,907, a difference of 143. The unidimensional organized versus disorganized total of 2,001 is stated for nine studies whose sizes sum to 2,002. The multidimensional secure versus insecure total of 1,665 is stated for seven studies whose sizes sum to 1,677. The multidimensional organized versus disorganized total of 1,465 is stated for five studies whose sizes sum to 1,468. The footnote to Table 1 describes the printed sizes as the sample used in the analysis, so the paper does not explain these differences.

The Results state: "The mean quality score for the 36 studies was 71.90%." The 36 scores printed in Table 1 average 68.59%, a gap of 3.31 points against an allowed rounding gap of 0.01. This is sealed as chk-mean-quality-score. The text also gives 17 studies a higher quality judgment and 19 a lower one, while Table 1 prints Higher for 19 and Lower for 17. Those row counts are tallies and not printed values, so no kernel check compares them and they are unsealed.

Heterogeneity statistics were recomputed as chi-square upper tails. Eight printed Q p values were checked. Seven reproduce within rounding when the degrees of freedom are taken as the number of entries minus one (study [53] was entered twice in two of the analyses, as the text states). The Q = 4.22 statistic with four degrees of freedom gives p = 0.377, which rounds to .38, not the printed .37. This is listed as a discrepancy seen but not sealed.

Moderator Q b values were recomputed with one degree of freedom. Thirty-two printed pairs were checked, and twenty-eight agree within rounding. Four pairs differ from their printed statistics. They are listed as unsealed. Q b = 0.36 with p = 0.16 gives p = 0.55. Q b = 0.00 with p = 0.24 gives p = 1.00. Q b = 0.05 with p = 0.80 gives p = 0.82. Q b = 1.56 with p = 0.22 gives p = 0.21. For the first three, more degrees of freedom only raise the computed p, so no choice of degrees of freedom gives the printed value. They stay unsealed because the chi-square check needs a printed degrees-of-freedom cell and the paper prints none.

The z-based p values derived from the printed confidence intervals for the eight pooled effects agree with the printed p values within rounding. They were not sealed, because the interval construction is not stated.

## Counterfactual Mechanism & Sensitivity Analysis

For the four pooled totals, the stated value would be reproduced by a different set of per-study sizes. Adding 143 dyads to the unidimensional secure versus insecure sum would match 2,050. Study [17], printed with 144 dyads, is not among the ten studies named for that analysis. If its size were 143 and it had been added, the total would be 2,050, and the organized versus disorganized total, which does include study [17], would be the stated 2,001. The paper does not confirm this. The other differences (one, twelve and three dyads) are smaller and could arise from a study being counted differently in the pooled analysis than in the table. The pooled effects themselves depend on study-level variances that are not printed, so the size of any effect on the estimates cannot be determined from the printed values.

For the heterogeneity statistic, the printed p of .37 corresponds to Q of about 4.24 or more with four degrees of freedom. The printed Q of 4.22 would reproduce a p of .38, so either the statistic or the p was rounded or reported from a different run.

For the moderator tests, the printed p values would be reproduced by different Q b values: about 1.97 for p = .16, about 1.38 for p = .24, about 0.064 for p = .80 and about 1.50 for p = .22. The text states that the socioeconomic status moderator included one less study. That changes the number of studies in the model but not the chi-square reference distribution, so it does not reconcile the printed pair. The Q b = 0.00 case cannot be reconciled in any form, because a zero statistic gives p = 1.00.

## Falsification Checks & Alternative Explanations

The table footnote describes the sample sizes as the sample used in the analysis. One alternative is that the text totals count dyads or samples not shown in the table, for example a second sample from a study whose size is printed once. The table does not allow this to be tested. A second alternative is that the NICHD cohort, which appears in several rows at 1,140 dyads, was counted once in the text and once in the table. The text does not say how overlapping samples were handled.

A further alternative for the moderator results is a different degree-of-freedom convention, for example a model with more than one term for a categorical moderator. The text describes each moderator as a single test, and the printed pairs reproduce under one degree of freedom in 28 of 32 cases, so this convention is not supported for the four differing pairs. The heterogeneity and moderator rounding ranges were computed explicitly, and the four differing pairs lie outside them.

Quality percentages in Table 1 fit k divided by d for integer d from 14 to 16, which is consistent with the checklist. For the mean quality score, the sentence names the 36 studies and all 36 rows print a score, so a missing study does not explain the gap. Weighting the scores by sample size gives 75.00 percent, which does not match 71.90 either. The text lists study [17] among the clinical samples while Table 1 labels it Normative; this is a label with no number to test, so it is unsealed.

## Limitations & Scope of Verdict

The degrees of freedom for the Q and moderator tests are not printed, so those tests were recomputed under the stated df assumptions and not sealed. The verdict covers the printed Table 1 sample sizes and quality scores, the eight pooled totals named in the Results text, the printed heterogeneity and moderator statistics, and the confidence intervals printed in Table 2. The supplementary files counted by the precheck were not examined. The pooled effect sizes, the I squared value and the Egger test were not recomputed, because study-level effect sizes and sampling variances are not printed. The PRISMA flow counts and the overall sample total were not recomputed from printed values. The precheck surfaced no retraction, expression of concern or public scrutiny for this DOI, and the registry record for CRD42017073417 was not retrieved. The verdict is limited to internal arithmetic and statistical consistency of the printed values. It does not assess the quality of the included studies or the validity of the meta-analytic method.
