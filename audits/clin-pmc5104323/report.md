# Audit Report: Lack of Effect of Oral Sulforaphane Administration on Nrf2 Expression in COPD: A Randomized, Double-Blind, Placebo Controlled Trial.

- Work ID: `clin-pmc5104323`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0163716`
- PMCID: `PMC5104323`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5104323` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5104323&retmode=xml` (SHA-256: `c586d9649043f6f3c44c8dde5f70bf6accb63f65d04aafe78a9e9eec121815dd`)
- `ctgov_nct01335971` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01335971` (SHA-256: `ada39fa953fdd36f4cbc0db4f597557a0bdc74ec7c43980768915ab8d3db2990`)

The target is a phase 2, three-arm, randomized, placebo-controlled trial of oral sulforaphane (25 or 150 micromoles daily, or placebo) in patients with COPD, run at three academic centers. The results state that 135 individuals were assessed for eligibility, 46 were excluded at screening or during run-in, and 89 were randomized, with 31, 29 and 29 participants in the placebo, 25 micromole and 150 micromole arms. The registry record for NCT01335971 lists an actual enrollment of 89, which agrees with the paper. The cached sources were the JATS full text and the registry JSON. The precheck found no retracted references and no linked code repository, but its reference lookup was not completed, so that count is not relied on.

## Audited Claims & Verbatim Quotes

The participant flow is stated as: "Between July 2011 and 29 May 2013,135 individuals were assessed for eligibility ( Fig 1 ); 46 were excluded either at screening or during the run-in period. Eighty-nine participants who met the eligibility criteria were randomized into one of the three treatment groups."

Table 1 is captioned "Baseline characteristics of randomized participants by treatment group." Its rows include "N randomized 31 29 29 89", "Male, n (%) 16 (52%) 17 (59%) 21 (72%) 54 (61%)", and "Smoke cigarettes now 20 (65%) 16 (55%) 18 (62%) 54 (61%)".

The Results also describe the sample: "Most participants were white (57%) and male (61%)", and "Sixty-one percent of participants were current smokers at baseline". The registry record lists the enrollment as 89 with an actual count type.

## Deterministic Forensic Verification

Three checks were run and each returned REPRODUCED_CLEAN.

The first check tests the participant flow. The screened count minus the excluded count is 135 minus 46, which is 89 (derived). This equals the printed randomized total. The three printed arm sizes, 31, 29 and 29, also sum to 89 (derived).

The second check tests the male counts in Table 1. The table does not print female counts, so the female count for each arm was derived as arm size minus male count, giving 15, 12 and 8 (derived; total 35). With those values, the printed male percentages are reproduced at integer precision: 16 of 31 is 51.6 percent, which rounds to 52; 17 of 29 is 58.6, which rounds to 59; 21 of 29 is 72.4, which rounds to 72; and 54 of 89 is 60.7, which rounds to 61 (all derived). The printed male counts sum to 54, which matches the printed total.

The third check tests the current-smoker row. The printed counts 20, 16 and 18 sum to 54 (derived), matching the printed total. The printed percentages 65, 55, 62 and 61 are reproduced at integer precision from the arm sizes (20 of 31 is 64.52; 16 of 29 is 55.2; 18 of 29 is 62.1; 54 of 89 is 60.7, all derived). Non-smoker counts were derived as arm size minus current smokers.

The printed values are the arm sizes, the screened, excluded and randomized totals, the counts, and the percentages. The derived values are the female and non-smoker counts, the subtractions and sums, and all recomputed percentages. No value was read off a figure image.

Several discrepancies were observed and are not counted as findings. First, the Results state that all 95 percent confidence intervals for the post-to-pre ratios included 1.0 and cite Table 3. Table 3 prints medians and interquartile ranges only, and no interval is printed, so this statement could not be checked. Second, the Results state that "most" participants used inhaled corticosteroids, long-acting beta-agonists, or both at 82 percent. Table 1 prints 7 inhaled corticosteroid users, 5 long-acting beta-agonist users, and 40 users of both, a combined maximum of 52 of 89 (58.4 percent, derived). The 82 percent figure requires a denominator of no more than about 63, and the paper does not state one. This is not counted because the denominator is undisclosed.

Third, the placebo cell for "10 or more pack years" reads 30 (100%) against 31 randomized. The value 30 of 31 is 96.8 percent (derived). A denominator of 30 would give 100 percent, so the discrepancy disappears under a plausible denominator and is not counted. Fourth, the bad-taste comparison reports 7 percent for placebo, while 2 of 31 is 6.5 percent (derived, rounds to 6); 2 of 30 would give 6.7 percent (derived, rounds to 7). This is also not counted for the denominator reason, and the P value of 0.05 cannot be recomputed because the test is not named.

Fifth, several typographical errors appear in Table 3 and Table 4, for example "1.09 (0.94.1.08)", "1.03 (0071–1.30)", and "1.03 (0.83- .21)". These are single-cell formatting errors and were not counted. Sixth, the Table 2 serum count for the 25 micromole arm is 28, while the Results name only one non-completer, in the placebo arm. The gap may reflect missing specimens, and it was not counted.

Seventh, the registry record differs from the Methods in the primary outcomes, and this is the most material item. The registry lists six primary outcomes, including Nrf2 expression in bronchial epithelial cells and Keap1 expression in bronchial epithelial cells, and it describes the Nrf2 measures as analysis of Nrf2 protein. The Methods name four primary genes (NQ01, HO1, AKR1C1, AKR1C3) in both tissues and describe Nrf2 and Keap1 as other genes. The Methods describe qRT-PCR gene expression, and no protein assay is described. The registry_diff check compares primary outcome names by token overlap and flags only a near-disjoint outcome, so it does not flag a subset difference or a change of analyte. No check in the kernel encodes this comparison, so it is recorded here and not sealed as a finding. It is flagged for reviewer attention.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the path from printed counts to recomputed totals and percentages, and then to the verdict. For the participant flow, the printed randomized total is reproduced only if the exclusion count is 46: a count of 47 would give 88 (derived). For the male percentages, the placebo value of 52 is reproduced with the arm denominator of 31 and not with 30, since 16 of 30 is 53.3 percent (derived). For the current-smoker row, the arm denominators of 31, 29 and 29 reproduce all printed integer percentages.

The rounding ranges were checked at integer precision. For each percentage, the exact value lies within half a percentage point of the printed integer under the stated denominator (derived). No counterfactual value was needed to reproduce a printed figure beyond the denominators already stated in the table.

## Falsification Checks & Alternative Explanations

The first alternative is that the randomized count includes participants who were later excluded. The arm sums and the registry enrollment of 89 agree with the Results, and the text states that only one participant did not complete the study, so this alternative does not change the flow arithmetic.

The second alternative is that the Table 1 percentages use completers rather than randomized participants. For the male and smoker rows the printed percentages match the randomized arm sizes, so the randomized denominator is the one that reproduces them.

The third alternative is that the female and non-smoker counts in the checks differ from those in the source. Those counts are not printed, so the checks tested only the printed quantities against derived complements, and no check depends on a printed female count.

The methods quotes used are the statement that 89 participants were randomized and the caption of Table 1, which identifies the table as baseline characteristics of randomized participants. Together they establish the denominator used in each recomputation.

## Limitations & Scope of Verdict

The verdict covers three checks: the participant flow arithmetic, and two count and percentage checks on Table 1. It does not cover the Nrf2 gene expression results, the Kruskal-Wallis P values in Tables 3 and 4, or the sample-size calculation, because the test scale and effect definition are not stated in a form that permits a deterministic recomputation. The 80 percent power claim for a fold change of 0.41 with SD 1.01 was not recomputed for that reason. No individual-level data were available, and the supplementary tables (seven supplement files) were not in the cache.

The verdict is limited to internal arithmetic consistency between printed counts, percentages, and the registry enrollment. It does not evaluate the registered primary outcome difference, the 82 percent treatment-use statement, or the confidence-interval statement, all of which are recorded above as discrepancies that were not counted. It does not evaluate the trial design, the dosing, or the clinical interpretation of the null result.
