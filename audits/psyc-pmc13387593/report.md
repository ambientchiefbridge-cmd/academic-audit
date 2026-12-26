# Audit Report: Deprexis for Veteran Depression: Open-Label Pilot Trial Examining Feasibility, Acceptability, and Preliminary Efficacy.

- Work ID: `psyc-pmc13387593`
- Track: `psych-behavior`
- DOI: `10.2196/86899`
- PMCID: `PMC13387593`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

- `pmc_pmc13387593` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13387593&retmode=xml` (SHA-256: `acb99d9eead6b0c20a93bc54375844f845ddcbc4c039db0d2349449ce123b9c0`)
- `ctgov_nct06217198` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06217198` (SHA-256: `df4a7f2fe12062596fb099036567e67998fc7f575ca488ae913a013c0f1bae03`)

The paper reports an open-label pilot trial of Deprexis, a self-guided internet cognitive behavioral program, in 19 U.S. military veterans with mild to severe depressive symptoms. Its outcomes are the Quick Inventory of Depressive Symptomatology (QIDS-SR), the WHO Disability Assessment Schedule 2.0 (WHODAS 2.0), and the Sheehan Disability Scale (SDS). The analysis uses multilevel models for the full sample (N = 19) and for completers (n = 14), with repeated-measures ANOVA and paired contrasts as complete-case checks. The printed statistics in Table 1, Table 2 and the Results text were tested. The registered trial record is in the snapshot, but no registry statement was compared in this audit. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 prints the sample characteristics with the denominator "N=19". The Results text states "The final sample consisted of 19 veterans with a mean age of 55.5 (SD 4.5) years". The text on bachelor's degrees reads "The majority were army veterans (n=13, 68%) with at least a bachelor's degree (n=9, 63%)." Table 1 prints Bachelor's degree as 9 (47.4) and Postgraduate as 3 (15.8).

The likelihood-ratio sentences read "Likelihood ratio tests revealed a significant overall time effect (χ²2=13.84; P=.02)", "(χ²2=7.33; P=.03)" and "The overall time effect was nonsignificant (χ²2=2.99; P=.22)". The complete-case paragraph reads "For QIDS-SR, there was a significant effect of time (F2,24=3.79; P=.04)" and "(t12=2.26; P=.05)". Table 2 prints the WHODAS 2.0 total-sample follow-up effect as "0.26 (−0.68 to 0.14)", while the text gives "d=−0.26, 95% CI −0.68 to 0.14".

## Deterministic Forensic Verification

Eighteen checks were sealed: 11 reproduce and 7 do not. The nine statistical tests were recomputed from the printed test statistic and degrees of freedom. Seven reproduce at the printed precision: the WHODAS 2.0 and SDS likelihood-ratio tests, the three complete-case ANOVA tests, the QIDS-SR t(12)=2.10 contrast and the SDS t(9)=3.17 contrast. Two do not: the QIDS-SR likelihood-ratio test and the QIDS-SR baseline-to-posttreatment contrast. Three further checks compare the Abstract with the tables, and none of the three agrees.

The percentage checks recomputed 26 printed percentages from their printed counts and denominators. The Table 1 block (16 percentages with denominator 19), the acceptability percentages (7 values with denominator 18), the attrition figure (4 of 19) and the recruitment yield (19 of 197) reproduce at the printed precision. One does not: the bachelor's-degree figure, where a count of 9 over 19 gives 47.4 percent and the printed value is 63 percent.

Four discrepancies lie within the Results and tables. First, χ²(2) = 13.84 has a survival probability of 0.00099, which rounds to .001, not the printed .02. Second, t(12) = 2.26 has a two-sided probability of 0.043 (0.043 to 0.044 across the rounding interval of the statistic), which rounds to .04, not the printed .05. Third, the WHODAS 2.0 total-sample follow-up effect size is printed as 0.26 with a 95% CI of −0.68 to 0.14. The printed point estimate lies outside its own interval, and the text gives −0.26. Fourth, the text gives the bachelor's-degree count as n = 9, but the printed percentage of 63 corresponds to 12 of 19 (63.2 percent), which is the count of bachelor's and postgraduate respondents together.

Three discrepancies lie between the Abstract and the tables. Fifth, the Abstract reports the completers' (n=14) QIDS-SR change at follow-up as "estimate −2.85, SE 1.19; P=.02; d=−0.70, 95% CI −1.21 to −0.08". Table 2 prints those figures for the total sample (N=19). For completers, Table 2 and the Results text print −3.23, SE 1.56, P=.05, d=−0.79 (−1.43 to 0.08), an interval that includes zero. Sixth, the Abstract prints an SD of 8.2 for age, while Table 1 and the Results print 4.5 beside the same mean of 55.5. Seventh, the Abstract prints an SD of 4.1 for the baseline QIDS-SR score, while Table 2 prints 2.5 beside the same mean of 16.2.

Several printed values were checked by hand and agree with the source, although they are not sealed as separate checks. The male count of 10 (53 percent) matches the female count of 9 of 19, and the adherence figure of 15 of 19 (79 percent) matches the printed value. The ANOVA P values for F(2,24)=3.79, F(2,26)=1.12 and F(2,18)=3.18 each reproduce with the printed denominator degrees of freedom.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the likelihood-ratio statistic, the printed P value of .02 would be reproduced by a chi-square near 7.8 on 2 degrees of freedom, or by a test on different degrees of freedom. Neither is printed, and the other two likelihood-ratio tests in the same paragraph reproduce with 2 degrees of freedom. For the QIDS-SR contrast, a P value printed as .05 (a rounding band of .045 to .055) requires a statistic between about 2.12 and 2.23 on 12 degrees of freedom. The printed statistic is 2.26, which lies outside that band even allowing for rounding of 2.26 itself (2.255 to 2.265).

For the bachelor's-degree sentence, no integer denominator turns a count of 9 into 63 percent (9/14 is 64.3 percent and 9/15 is 60.0 percent). The printed denominator of 19 and the Table 1 rows (bachelor's 9 and postgraduate 3) support 12 as the count behind the percentage. For the WHODAS 2.0 effect size, the sign alone would resolve the containment failure, and the text sign of −0.26 is consistent with the printed interval.

Four further items were not sealed because the printed values are insufficient for a kernel test. The multilevel-model P values do not state degrees of freedom. The completers' WHODAS 2.0 follow-up P of .045 is reproduced by neither a normal reference (.033) nor a t reference on 12 degrees of freedom (.055). The SDS coefficient for completers is +0.90 while its printed effect size is −0.13, a sign disagreement with an interval that spans zero. The completers' QIDS-SR follow-up SD of 15.2 is far from the other QIDS-SR SDs in the table.

## Falsification Checks & Alternative Explanations

The principal explanations for each discrepancy were considered. The paper does not state whether the complete-case contrasts are one-tailed or two-tailed. Its only statement about tails concerns the t tests comparing completers with noncompleters at baseline. The QIDS-SR contrast fails either way, since the one-sided value is .022, and the two sibling contrasts reproduce as two-sided tests. For the likelihood-ratio and contrast P values, the printed test could be a different test (for example, a Wald test or a Satterthwaite degrees-of-freedom adjustment) rather than the one stated in the Methods. The Methods state that multilevel models were used and that complete-case analyses were repeated-measures ANOVA and paired contrasts. A Satterthwaite adjustment would change the degrees of freedom, but no adjusted value is printed, so the statement cannot be confirmed from the text. For the effect size, a sign omission in typesetting is the simplest explanation, because the text gives a negative value and the interval contains it. For the bachelor's-degree sentence, the count may have been taken from a different category than the percentage, which the table supports.

The table footnotes were read. Table 1 footnotes explain that branch counts exceed 19 because some participants served in more than one branch. Table 2 footnotes explain the bootstrapped CIs and completer definition. None of the footnotes describes missing data for the discrepant values, and every Table 1 denominator is 19 with no missing-data count printed, so a missing-data explanation was not supported by the tables.

For the Abstract's completers sentence, the posttreatment figures match the completers row of Table 2 and only the follow-up figures match the total-sample row, so a mix-up of two rows is the simplest explanation. The total-sample result supports an improvement at follow-up as printed. The completers' result in Table 2 is weaker than the Abstract states.

Two statements were not sealed. The Abstract says 18 participants completed follow-up, while the attrition text (4 of 19 dropped out) leaves 15. The Results give a baseline QIDS-SR range of 11 to 23, while the eligibility range is 6 to 20 and participants above 20 were excluded. Neither can be settled from the printed numbers, so both are recorded in the examination inventory as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the cached full-text XML: Table 1, Table 2 the Abstract, and the Results and Discussion text. It does not assess the trial design, the intervention's effectiveness, the adequacy of the sample size, or the multilevel model results beyond the printed values. Degrees of freedom for the multilevel models are not printed, so their P values were not recomputed. Supplementary Multimedia Appendix 1 and Checklist 1 were not retrieved. The seven discrepancies are arithmetic, labeling and transcription findings in the printed text. The audit cannot determine from the printed text whether they reflect a transcription error, a different analysis choice, or a different data version. The primary outcome claims were not reproduced in full, and this report makes no statement about whether the program is effective.
