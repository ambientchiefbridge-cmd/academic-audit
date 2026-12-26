# Audit Report: Effect of a low-cost, behaviour-change intervention on latrine use and safe disposal of child faeces in rural Odisha, India: a cluster-randomised controlled trial.

- Work ID: `appl-pmc8850376`
- Track: `applied-econ`
- DOI: `10.1016/s2542-5196(21)00324-7`
- PMCID: `PMC8850376`
- Journal: The Lancet. Planetary health

## Target Work & Canonical Source Anchors

- `pmc_pmc8850376` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8850376&retmode=xml` (SHA-256: `f0f55c4987b8b0a6379df5592c1d341fcfceffbc082e1565bfb2b5860941a409`)
- `ctgov_nct03274245` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03274245` (SHA-256: `a7683c16fecd35d785b6643664cdbe368aa804a47a8e2ac15729a16e34ca0109`)

The study is a cluster-randomised trial in 66 rural villages of Puri district, Odisha, with 33 villages per arm, run from January 2018 to February 2019. The analysed sample is 14,181 individuals. The article reports a difference-in-differences effect on reported latrine use of 6.4 percentage points (95% CI 2.0 to 10.7) and on JMP-defined safe disposal of child faeces of 15.2 points (7.9 to 22.5). The registry record for NCT03274245 is cached, but its registered outcomes were not compared with the article in this audit, so no registry statement is made here.

## Audited Claims & Verbatim Quotes

The audited claims are the participant counts in Table 2 and Table 4, the analysed-sample totals in the Results text, the per-village means in Table 2, and the Results-text lower confidence limit for enumerator-observed latrine use. Each sealed check carries its verbatim source window in `proof.json`. The windows come from the cached JATS full text, and the percentage decimals in that text are middle dots, as printed. Table 2 and Table 4 rows are split across several windows, so each sealed sum anchors on the printed numbers that share one window; the remaining rows of the same block are recorded in the check description and were summed by hand.

Sealed checks: 34 count-sum partitions (the Table 2 blocks for intervention, control and total, the arm totals, the Table 4 sample sizes by sex, and the Results-text analysed sample), 2 per-village subgroup mean checks, and 1 text-to-table matched claim. Two of the count sums fail, and they are listed under the verification section.

## Deterministic Forensic Verification

Sealed checks ran 37 in total. Of these, 35 reproduce cleanly and 2 are sealed defects. The defects are:

1. Analysed control arm: the Results text prints 7260. The Table 4 control rows give 6862 aged 5 or older and 397 children under 5, which sum to 7259. The gap is 1 person, and the paper prints no excluded count. The intervention arm, printed the same way, sums exactly (6544 + 377 = 6921). Sealed as SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY.
2. Analysed total: the Results text prints 14,181. The same paragraph prints 13,406 aged 5 or older and 774 children under 5, which sum to 14,180. Sealed as SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY.
A third discrepancy is not sealed. The lower 95% limit for enumerator-observed latrine use is 1.0 in the Results text and 0.6 in Table 4, for the same fully adjusted difference of 4.3 points. The gap is 0.4, against a combined half-unit tolerance of 0.10, so by hand it is a defect. The matched-claim check needs both values bound to their printed strings, and this source prints its decimals as middle dots, which cannot be bound. It is listed as unsealed.

One text-to-table comparison is sealed as passing because the gap equals the kernel tolerance. The Results text gives 2049 eligible control households and Table 2 gives 2050. The matched-claim check allows a gap of 1 between whole numbers, but the two printed counts are not the same. The upper limit for females aged 5 or older is 11.0 in the text and 11.1 in Table 4; the gap of 0.1 equals the tolerance at one decimal, and it is listed as unsealed because its decimals cannot be bound. The Table 2 per-village means for households (86.2, 91.4, 88.8) and population (392.4, 406.1, 399.2) reconcile with their printed standard deviations, and both are sealed as clean.

Printed percentages were not sealed, because this source prints its decimals as middle dots, and the kernel cannot bind them. They were recomputed by hand. Of 68 Table 2 percentage cells, 4 miss at their printed decimal: control 'Other backward caste' 899 (printed 44.0; 43.9 exact), intervention 'None or unknown' subsidy 492 (printed 25.6; 25.5), control 'Primary' education 445 (printed 21.8; 21.7498), and control 'Secondary' education 570 (printed 27.8; 27.9). Of 54 Table 4 percentage cells, 2 miss: control baseline males aged 5 or older, 1884 (printed 55.6; 55.7), and intervention endline JMP safe disposal, 226 of 377 (printed 60.0; 59.9). No integer count over 377 gives 60.0. All 18 Table 3 percentage cells reproduce. In the Results text, 268 of 358 receiving repairs gives 74.9, not the printed 74.8; the five repair-type percentages reproduce on a denominator of 272, which is not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two count-sum defects share one cause. The intervention arm sums exactly (6544 + 377 = 6921). In the control arm, the printed 7260 and 14181 are each one more than the parts. Changing the printed control count of 6862 aged 5 or older to 6863 closes the control-arm sum (6863 + 397 = 7260). The printed 13,406 in the text would then have to read 13,407 for the total sum to close (13,407 + 774 = 14,181). Changing the control JMP count from 397 to 398 closes the control-arm sum, but the printed 774 would then disagree with its parts (377 + 398 = 775). The kernel tolerance for count sums is exact, so any nonzero gap fails.

The percentage misses are sensitive to rounding only: each differs from its printed value by 0.1 point or less. The kernel's half-unit rounding bound is 0.05 at one decimal, so each miss lies just outside that bound. No integer denominator reproduces a printed 74.8 from the count of 268: the denominator would have to lie between 358.1 and 358.6, and the paper prints 358.

## Falsification Checks & Alternative Explanations

For the two count sums, the first question is whether the parts make up the whole. The text splits the 14,181 individuals into those aged 5 years and older (94·5%) and the children assessed for JMP-defined disposal (5·5%), and these shares add to 100%. A child with latrine-use data but no JMP result could have been left out of the second group. The Table 4 footnote speaks against this: for the JMP analysis, "we included all children younger than 5 years at baseline". The age split therefore covers everyone, and the intervention arm sums exactly.

The remaining alternative explanation is an excluded control participant who appears in the arm total but in no outcome group. The paper states that it did not impute missing data and that missingness occurred, but it prints no count of excluded individuals. The gap therefore cannot be resolved from the paper, and the sums are sealed as printed.

For the confidence-limit mismatch, the table footnote states that effects come from fully adjusted models, and the text sentence follows a paragraph about fully adjusted difference-in-differences models. A different model would explain the gap only if the paper printed a second interval for this outcome. It prints none, so the mismatch stands. The Table 4 limits (0.6 to 8.0) are centred on 4.3, and the text limits (1.0 to 8.0) are centred on 4.5, so the table version fits the estimate. The upper limits agree at 8.0, and the point estimate is the same in both places.

For the Table 2 percentage misses, the alternative denominator was tested. The control caste and education blocks each sum to 2046, so the text's control eligible figure of 2049 does not reproduce the other rows in those blocks. On 2049, 445 gives 21.7 and 570 gives 27.8. The alternative therefore does not clear the 27.8 miss, and it would create new misses. The repair percentages are sensitive to denominator, and no printed denominator of 272 appears in the paper.

The Results-text percentages 87.8 (1405 respondents) and 2.9 (50 respondents) have denominators that are not printed. The intervention figure implies a denominator of 1600 or 1601, and the control figure implies one between about 1695 and 1754. Neither is stated, so these claims are not testable and are not sealed.

The 3723 households enrolled in the abstract, with 1807 intervention and 1916 control, do not match the Table 2 enrolled counts of 1927 and 2046. The 1807 figure matches the both-rounds panel in Table 3, which has a different definition. The 1916 figure is printed nowhere else. The paper does not state that the two counts describe the same population, so no discrepancy is sealed.

## Limitations & Scope of Verdict

The verdict covers 37 sealed checks, two of which are defects. The adjusted estimates, their 95% intervals and the p values for the difference-in-differences terms cannot be tested, because the paper prints no standard errors, test statistics or model degrees of freedom. The sex-specific latrine-use counts in Table 4 reproduce by hand, but their male and female rows fall in separate quote windows, so no latrine-use count sum was sealed. The two figures were not examined, and no value was read from them. The registered outcomes in NCT03274245 were not compared with the article. None of the sealed defects touches the headline latrine-use or child-disposal estimates, and the headline impact is recorded as does_not_affect_headline.
