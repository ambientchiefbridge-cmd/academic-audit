# Audit Report: Comparing the Ratio of Therapist Support to Internet Sessions in a Blended Therapy Delivered to Trauma-Exposed Veterans: Quasi-experimental Comparison Study.

- Work ID: `appl-pmc9096630`
- Track: `applied-econ`
- DOI: `10.2196/33080`
- PMCID: `PMC9096630`
- Journal: JMIR mental health

## Target Work & Canonical Source Anchors

The target is a multisite quasi-experimental noninferiority comparison of two dosing schedules of a blended therapy (webSTAIR) for trauma-exposed veterans: 5 biweekly therapist sessions (Coach5, n=101) and 10 weekly sessions (Coach10, n=101). The canonical source is the JATS XML of the article, cached from the PMC efetch endpoint listed in `proof.json` (`source_snapshot.json`). Table 1 (baseline characteristics), Table 2 (repeated-measures means) and Table 3 (between-group ANCOVA results) were read from that XML. The article text was read for the Results statements that restate counts or percentages. The publisher PDF and the supplement were not retrieved.

## Audited Claims & Verbatim Quotes

Eleven contingency and weighted-mean checks and two test-statistic checks were sealed. Each of the eleven quotes the printed row of Table 1, the Results text, or the Discussion that carries the printed count and percentage. Table 1 rows checked: completion (Completed study), gender, race (Asian and Hispanic rows), education (Some college and 4-year degree rows), and relationship status (Married/partnered row). Table 1 age was checked as a weighted mean. Text rows checked: the Results completion-rate sentence for Coach10 (67/101, 66.4%), the Results completer comparison for rural residence (53/100, 67%), and the Discussion completion sentence for Coach10 (51/101, 51%).

Table 1 printed percentages for the rows listed above were recomputed from the printed counts and the printed arm sizes (101 per arm, 202 overall). Where a printed count and its printed percentage disagree, the percentage was also tested against the count implied by the arm sum.

## Deterministic Forensic Verification

Rows run: every printed count and percentage cell of Table 1 (23 categories by 3 columns, 69 cells, including the overall column), the Results and Discussion percentages with counts listed above, and the weighted mean of age. The Table 3 F tests and the t and chi-square results printed in the text were also recomputed from their statistics and degrees of freedom. Rows sealed: 13 checks, covering ten checks on counts and percentages, one weighted mean and two printed test results.

Sealed discrepancies:
- Completed study, Coach5: printed 54 (52.5%). 54/101 is 53.5%; 53/101 is 52.5%. The arm counts then sum to 101 against an overall printed count of 100, and 53 plus 47 gives the printed 100. Recomputing the printed p of .40 with counts 53 and 47 gives an uncorrected chi-square of 0.71 (df 1), p = .40 (derived). With 54 the same test gives p = .32. The printed count of 54 is therefore most likely 53 (derived).
- Gender, Coach5: the three category counts sum to 100 against a printed group size of 101; the overall categories sum to 201 against 202. The printed percentages reproduce on 101 and 202, so the missing participant is counted in the denominator but not in any category. No missing-data statement appears.
- Race, Asian, Coach10: printed 1 (2%). 1/101 is 0.99%, which rounds to 1%.
- Race, Hispanic: overall 11 (5.6%) where 11/202 is 5.4%; Coach10 5 (4.6%) where 5/101 is 5.0%. Coach5 6 (5.9%) reproduces.
- Education, Some college, Coach5: printed 56 (55.6%); 56/101 is 55.4%.
- Education, 4-year degree, overall: printed 51 (25.3%); 51/202 is 25.2%.
- Relationship, Married, Coach10: printed 62 (62.4%). 62.4% of 101 is 63; 63/101 is 62.4%. With 63 the Coach10 column sums to 101 and the overall Married row sums to 115 (52 plus 63), matching the printed overall count. With 62 both sums fall short by one.
- Age, overall: printed mean 44.10. The two arm means (44.96 and 43.06, n=101 each) give 44.01. The completer and noncompleter means quoted in the Results (46.11, n=100; 41.95, n=102) also give 44.01. The gap of 0.09 exceeds two half-units of the printed precision (0.01). The printed SD of 11.73 is reproduced by the pooled formula. Sibling variables in the same table were run through the same weighted-mean check: PCL-5 (50.66), PHQ-9 (15.64), DERS-36 (108.74), IIP-32 (1.865 against 1.86) and WHODAS-21 (47.175 against 47.17) all pass within tolerance.
- Results, completion, Coach10: printed 67/101 (66.4%); 67/101 is 66.3%.
- Results, completer comparison, rural residence: printed 53/100 (67%). 53/100 is 53%. The printed 67% with 53/102 for noncompleters gives an uncorrected 2x2 chi-square of 4.74 (p = .029, derived), matching the printed P = .03. The count 53 in the first group is therefore most likely a transcription error for 67 (derived).
- Discussion, completion, Coach10: printed 51/101 (51%). 51/101 is 50.5%, which rounds to 50%. The Results give 52/101 (51.5%), and 52/101 rounds to 51%, so the printed Discussion count of 51 is most likely 52 (derived).

- Results, web usage: printed "t20 = 2.02, P = .16". For t = 2.02 with 20 degrees of freedom the two-sided p is .057 (rounding range .056 to .058). With 200 degrees of freedom, the value expected for 202 participants, it would be .045. The printed .16 matches neither.
- Results, all 10 modules: printed chi-square(1) = 0.93, P = .32. A statistic of 0.93 gives p = .33 (rounding range .334 to .336). The printed counts 59/101 and 52/101 give an uncorrected chi-square of 0.98 with p = .32, so the printed p fits the counts and the printed statistic does not.

Not sealed, with reasons:
- Gender, education, employment and relationship p-values (printed .08, .47, .26, .12). Uncorrected Pearson p-values on all listed categories are .13, .55, .33 and .26. Each printed value is reproduced once some categories are combined: men versus all others gives .08; the two school-level groups combined and the two degree groups combined gives .47; working versus not working gives .26; married or partnered (with the count 63) versus all others gives .12. The paper does not state which categories were combined, so these p-values are explained and not sealed. The race p-value (.12) reproduces on the listed categories.
- Abstract: "Coach5 was not inferior to Coach10 in any outcome." The Results describe the interval for the IIP at posttreatment and for the PHQ at 3 months as inconclusive. The interval bounds appear only in Figure 2, so no numeric check was run.
- Table 2, Cohen's d for Coach10 PCL-5 at 3 months: "1.00 (0.67-10.33)". The interval is asymmetric about the estimate and its upper limit is implausible given the other intervals in the table; probably 1.33. No kernel tests a Cohen's d interval, so this is reported only.
- Table 2, IIP-32 and WHODAS-21 means were not GRIM-tested. IIP-32 scores are item means, and WHODAS-21 appears to be a rescaled score, so integer-grid feasibility does not apply. The PCL-5, PHQ-9 and DERS-36 means at 2 decimals pass a GRIM feasibility check at their printed n (101, 49, 46, 45 and 40).
- Table 3: all ten printed P values reproduce from their printed F and degrees of freedom within rounding.
- Results, alliance: t(128) = 1.34, P = .18. Recomputed with the printed means and SDs, the t value depends on the variance assumption and the per-arm n, neither of which is printed, so it was not tested.
- Results, therapist session time: t(28) = 28.44, P < .001. The unit of analysis (therapist, session or site) is not stated, so the df cannot be interpreted; not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed count or percentage, the implied value is the one that makes the printed percentage round to the printed value over the printed denominator, or the one that makes the arm sum match the printed total. The alternative denominators tested were the printed arm size (101), the overall size (202), and the block sum (100 or 101 in an arm). For the printed counts in the sealed percentage rows, neither printed denominator gives the printed percentage. Rounding bounds were derived from the printed precision: a percentage printed to one decimal can differ from the exact value by at most 0.05 points. Sensitivity of the age weighted mean: the printed 44.10 over 202 participants implies a sum of about 8,908; the printed arm means give 8,890. The difference of about 18 years is far outside the 0.01 mean tolerance.

## Falsification Checks & Alternative Explanations

For each percentage check, the alternatives considered were: a different denominator (arm, overall, or block total), a rounding convention (half-up or half-even), and a one-digit transcription error in the count or percentage. No denominator printed for the sealed rows removes the difference, so the discrepancy is most plausibly in a printed count or percentage. The rural and Discussion checks depend on the implied count derived from a printed p value or a second printed section; those implied counts are marked derived above and were not treated as printed.

The age check considered two alternatives: that the overall mean was computed on a different participant set, and that the arm means were computed on completers. The completer split (n=100 and n=102) gives the same 44.01 weighted mean, so the first alternative would need a set of 202 participants with a different mean, which the paper does not describe.

Benign alternatives that were not run because the kernel does not model them: Yates correction for the 2x2 completion table (gives p = .40 on 53, same as uncorrected) and Fisher exact tests on sparse r x c tables (not implemented for r x c in this kernel). These do not change any sealed finding.

## Limitations & Scope of Verdict

The verdict covers only the descriptive Table 1 counts and percentages, the Table 1 age weighted mean, and the Results and Discussion percentages restating those counts. It does not cover the noninferiority analyses, the ANCOVA estimates in Table 3, the mixed-model estimates, the within-group effect sizes or their intervals, or the alliance and session-time tests. The source was the cached JATS XML; the publisher PDF was not retrieved, and the supplement was not retrieved. Four Table 1 p-values depend on category groupings the paper does not state and are listed as unsealed. The findings are arithmetic and transcription discrepancies in descriptive tables; none of them alters the reported noninferiority decisions, which were not recomputed here. Derived values in this report (for example the implied counts 53, 63 and 67, and the recomputed p-values) are stated as derived and were not printed by the paper.
