# Audit Report: Social media impact and smartwatch monitoring: Prevalence and early markers of PTSD and anxiety following mass traumatic events.

- Work ID: `psyc-pmc12798574`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmen.0000195`
- PMCID: `PMC12798574`
- Journal: PLOS mental health

## Target Work & Canonical Source Anchors

- `pmc_pmc12798574` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12798574&retmode=xml` (SHA-256: `172dea1173336d27d09eda63628f5ba236d8ab52ecc1603d4ae1f2a9e08f0cc8`)

The paper reports a panel survey of Israeli adults (2,536 recruited, 1,773 completing the second survey) and a prospective smartwatch study of 4,806 enrolled users, with 746 participants classed as not directly exposed among the 803 who completed the PTSD survey. The panel was surveyed about seven to eight weeks after October 7, 2023 and again about seven months later. PTSD was defined from the PCL-5 questionnaire (total score of 33 and DSM-5 diagnostic rule) and anxiety from the GAD-7 total score. The only table in the main text is Table 1. Supplementary appendices S1 to S4 were not in the cached source and were not examined. The precheck reported one table, no printed test statistics (`nhst_scanned=0`), and four supplements.

## Audited Claims & Verbatim Quotes

Table 1 and the text give the panel prevalences. The first-survey claim is quoted from the Results: "Among the 2,341 participants who were indirectly exposed to the atrocities and filled out the first PTSD survey, the estimated prevalence of PTSD was 22.90% [95% CI: 21.19%-24.60%]". The second-survey claim is quoted from the Results: "Of the initial sample, 1,773 completed the second PTSD survey; 1,577 of these participants were indirectly exposed. PTSD prevalence continued to remain considerably high, with estimated PTSD prevalence of 15.98% [95% CI: 14.20%-17.82%]". Table 1 prints "Total N 2,341 1,388" above the percentage rows of both columns. The prospective claim is quoted from the Results: "In this sample of 746 participants who completed the survey and were indirectly exposed, 16.22% [95% CI 13.67%-18.90%] were diagnosed with PTSD". The Methods define the panel prevalence as "the proportion of individuals with PTSD", which is the basis for the GRIM tests below.

The printed values are the Total N cells (2,341; 1,388), the percentages in the Table 1 cells, and the sentences quoted above. Counts in the table were not printed. Every count shown in this report was derived by testing whole-number counts against the printed percentage at the printed precision.

## Deterministic Forensic Verification

Fifteen GRIM checks were run on printed percentages, each with one item per score and a 0 to 1 scale. Seven checks use the second-survey column with the printed Total N of 1,388. All seven fail: no whole-number count out of 1,388 prints as the printed percentage at two decimals. Seven checks use the first-survey column with N = 2,341 and all pass, each with a whole-number count (PTSD 536; no anxiety 987; mild 717; moderate 416; severe 221; any anxiety 1,354; moderate-to-severe 637). One check uses the prospective 16.22% with N = 746 and passes with the count 121. Sealed: 15 of 15 rows run. Failing rows: 7 of 7 in the second-survey column.

The same seven second-survey percentages were then tested against every denominator from 100 to 4,000. Up to the 1,773 second-survey completers, only 1,577 reproduces all seven values (the next fits, from 2,396 upward, exceed the number of completers), and the counts that give them sum consistently. The counts are 252 (PTSD), 922 (no anxiety), 397 (mild), 179 (moderate), 79 (severe), 655 (any anxiety, equal to 397 + 179 + 79) and 258 (moderate-to-severe, equal to 179 + 79). The sum of the four anxiety categories is 1,577. These counts are derived, not printed. Within the range of possible sizes (at most the 1,773 second-survey completers), 1,577 is the only denominator that fits all seven values; 1,388 and 1,773 both fail. The Table 1 total of 1,388 therefore differs from the denominator that the printed percentages, the Results text (1,577 indirectly exposed) and the Methods (1,577 included in the follow-up analysis) all support.

Within the second-survey column, the printed value 1,388 is not a one-digit change of 1,577; the two numbers differ in two digits. The check is therefore recorded as a denominator conflict in the printed table, not a typographic slip that could be closed by one digit.

Not sealed, with the computed values: the printed 95% CIs. The Table 1 footnote says each "95% CI was obtained under the assumption of binomial distribution". Taking the 2.5% and 97.5% quantiles of a binomial distribution with the derived count and N, and dividing by N, reproduces every printed interval: all seven first-survey intervals at N = 2,341, all seven second-survey intervals at N = 1,577 (for example PTSD, counts 224 to 281 of 1,577, 14.20%-17.82%), and the prospective interval at N = 746 (counts 102 to 141, 13.67%-18.90%). The intervals therefore show no discrepancy, and the second-survey intervals are further evidence that 1,577 was the denominator used. No kernel check covers a single binomial interval, so these are reported here and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram has three parts: the printed Total N, the printed percentages, and the GRIM feasibility test. Under the Methods' definition, each printed percentage is a proportion of one binary category, so the test asks whether an integer count over the printed N rounds to the printed value. At N = 1,388 the counts either side of each printed value print as: PTSD 15.92 and 15.99 (printed 15.98); no anxiety 58.43 and 58.50 (printed 58.47); mild 25.14 and 25.22 (printed 25.17); moderate 11.31 and 11.38 (printed 11.35); severe 4.97 and 5.04 (printed 5.01); any anxiety 41.50 and 41.57 (printed 41.53); moderate-to-severe 16.35 and 16.43 (printed 16.36). None of these counts prints as the printed value. At N = 1,577 every second-survey value is reproduced exactly by an integer count, with a total that agrees with the text.

Rounding bounds: at two decimals, half a unit is 0.005 percentage points. A count out of 1,388 moves the percentage in steps of about 0.072 points, so a printed value is feasible only if one of those steps lands within 0.005 of it. None does for the seven printed values, so the infeasibility does not depend on the rounding convention; none of the three rounding conventions tested (half-up, half-even and truncation) gives a feasible count for any of the seven printed values, so the result does not depend on the rounding rule.

The value that would have reproduced the printed second-survey percentages is N = 1,577. That value is the one the text gives. The printed percentages are otherwise unchanged. The paper's headline prevalence numbers in the abstract (15.9% after seven months) and in the Results text are reproduced with that denominator, so the discrepancy is confined to the Total N row.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a different denominator: the seven second-survey values were tested against all integers from 100 to 4,000 and only 1,577 fits, apart from 2,396 and larger values that exceed the 1,773 completers. The Methods describe no other second-survey denominator that is consistent with the printed percentages.

Alternative explanation 2, survey weighting: a weighted proportion would not generally reproduce integer counts. The Methods describe quota-based recruitment and do not describe weights for the panel prevalence estimates. The only weighted average in the paper (workday and free-day averages, weights 5/7 and 2/7) applies to the prospective smartwatch indicators, not to Table 1. The GRIM result therefore holds under the stated unweighted definition.

Alternative explanation 3, excluded participants: the Methods state an extra exclusion of participants who evacuated their homes. Such an exclusion would change the denominator of the percentages, but the percentages reproduce with 1,577, so the 1,388 figure is not the denominator from which they were computed. The main text does not state the number excluded for evacuation; S2 Appendix was not available, so this cannot be checked further.

Alternative explanation 4, rounding convention: the seven values were rechecked at N = 1,388 under half-up, half-even and truncated two-decimal rounding; none gives a feasible count under any of the three.

Other discrepancies seen, not sealed. (a) The abstract gives PTSD prevalence ranges of 22.9-36.0% at seven to eight weeks and 15.9-24.7% after seven months. The 22.90% and 15.98% values are in the paper. The 36.0% and 24.7% values do not appear in the main text; they are described as least-conservative definitions in S4 Appendix, which was not available. (b) The Results describe the 1,577 second-survey participants as "indirectly exposed", while the Methods describe them as "not directly exposed" and define indirect exposure more narrowly. The wording differs, but both passages give 1,577 as the number analysed; neither mentions 1,388. (c) The anxiety sentence in the Results refers to "those not directly exposed" for the first-survey Table 1 column, whose N is given as indirectly exposed. (d) The four anxiety categories in Table 1 sum to 100.00% in both columns.

## Limitations & Scope of Verdict

The verdict covers the one table in the main text, Table 1, and the three percentages in the Results text that have printed denominators. Fifteen GRIM rows were run and sealed. The prospective smartwatch analysis, the change-score ANOVA results and the least-conservative prevalence figures depend on supplementary appendices that were not in the cached source, so they were not audited. The mixed ANOVA and logistic regression results were not recomputable from the main text.

The verdict depends on the printed 1,388 being the Total N for the second survey. The paper does not state an explanation for 1,388 in the main text, and the appendix that might define it was not available. The verdict therefore describes an internal inconsistency in the printed table; it does not establish why the number was printed. The percentages themselves, and the headline prevalence values, reproduce.

The GRIM tests assume that the printed percentages are unweighted proportions of integer counts. That assumption is stated in the Methods for the panel prevalence and is not contradicted elsewhere in the main text. No counts from the paper's table were printed, so every count reported here is derived. Confidence intervals were not sealed because no kernel mode checks a single binomial interval; the computed values are given above for the reader.
