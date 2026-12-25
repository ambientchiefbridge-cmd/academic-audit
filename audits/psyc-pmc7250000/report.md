# Audit Report: APOE4 leads to blood-brain barrier dysfunction predicting cognitive decline.

- Work ID: `psyc-pmc7250000`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-020-2247-3`
- PMCID: `PMC7250000`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7250000` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7250000&retmode=xml` (SHA-256: `53e5b0cba98eeb85fee15f53c99e9cd7108094fad688ca01a86007f92a5321c5`)

The paper reports a cohort of 435 participants recruited at three sites, in which a lumbar puncture was performed in 350, blood-brain barrier permeability was measured by DCE-MRI in 245, amyloid PET in a subset of 74, and tau PET in a subset of 96. The printed counts are split across Extended Data Tables 1, 2 (panels a and b) and 3, and in the Introduction and Methods text. The Supplementary Information was not retrieved, so the regression and mixed-model outputs it contains were not checked. Figure images were not read. Every audited number below comes from the JATS full text of the article.

## Audited Claims & Verbatim Quotes

The Methods state the cohort size: "All participants (n=435) underwent neurological and neuropsychological evaluations". They then give the lumbar puncture count: "A lumbar puncture (LP) was performed in 350 participants (81%)". The Introduction gives the PET subsets: "in a subset of 74 and 96 participants". The Methods give the composition of the PET subset: "This includes those who received both amyloid and tau (n=58), only amyloid (n=9) or only tau (n=29)." Extended Data Table 2, panel b, prints "No. of participants 60 37" for the tau subset. Extended Data Table 2, panel a, prints "No. of participants 45 29" for the amyloid subset, which sums to the printed 74.

Two checks were run on these statements, and each failing check is sealed as a separate contingency row. The composition sentence was reconciled by hand against the figure legends. The Methods also state the cognitive-domain exclusions: "Participants were excluded from cognitive domain analyses if they had less than 90% complete neuropsychological test data (i.e., 53, 24, and 82 participants were excluded for MRI, PET, and CSF analyses, respectively)."

## Deterministic Forensic Verification

Rows run: two substantive rows, both of which fail and are sealed as contingency checks. Each one is a count or percentage that the paper prints and that the kernel recomputes from printed numbers.

1. Lumbar puncture percentage: 350 of 435 printed as 81%. Recomputed 350/435 = 80.46%, which rounds to 80% (`chk-lp-count-percentage-81`).
2. Tau subset total: Extended Data Table 2b rows 60 + 37 = 97, against 96 in the text (`chk-tau-n-table2b-total`).

Count-only reconciliations that pass and are not counted toward the verdict: the twelve vascular risk factor rows (for example 77 + 53 = 130 and 10 + 15 = 25) reproduce the printed "No. of participants" in every column, and the FBB and FBP splits (5 + 40 = 45 and 9 + 20 = 29) reproduce the amyloid subset sizes. The total of 245 in Extended Data Table 1 matches the DCE-MRI count in the text, and the total of 350 in Extended Data Table 3 matches the lumbar puncture count. The printed percentage 245/435 = 56.3% matches the printed 56%.

One female percentage is recorded as unsealed. The tau panel prints 66.6% for 60 APOE3 participants; 40 of 60 is 66.7%, and no whole number of 60 gives 66.6%. No female count is printed, so no check can be bound to it.

Rows not tested: the remaining "Female, %" values cannot be recomputed because no female counts are printed. Only achievability can be checked for them, and that is not a test. The ages and education means with SDs are not testable by GRIM or GRIMMER, because the paper does not state that the underlying values are integers. The ε4/ε4 shares (14%, 18%, and 82 to 86% ε3/ε4) have no genotype counts printed. The text p values (for example pHC = 0.19 and pPHG = 0.54) have no test statistic or degrees of freedom printed, so `nhst` cannot bind them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: 350, 81, 435, 60, 37 and 96. Derived values: 350/435 = 80.46%; 60 + 37 = 97.

For the lumbar puncture percentage, the printed 81% at the printed n = 435 requires 351 to 354 participants (derived by solving 81% rounded to whole numbers). With the printed 350 participants, 81% requires a denominator of 430 to 434. The paper states 435 for all participants, so the printed percentage does not reproduce under the paper's own denominator.

For the tau subset, the table total of 97 is one more than the text's 96. Changing either printed cell by one (60 to 59, or 37 to 36) reproduces 96. The paper does not state which cell is correct.

## Falsification Checks & Alternative Explanations

Each sealed finding was rerun under the benign alternatives the paper leaves open. For the lumbar puncture percentage, a denominator of 434 reproduces 81%, but the paper prints 435 for all participants and does not describe a smaller analysis set, so the alternative is not supported by the text. The finding is kept, with the denominator stated. For the tau subset, a cell of 59 or 36 reproduces 96. The paper does not state an exclusion that removes one participant, so this is recorded as an unexplained one-count difference and not cleared.

The composition sentence (58 both, 9 only amyloid, 29 only tau) gives 67 amyloid and 87 tau participants, against tracer totals of 74 and 96. This is explained by a different denominator and is not sealed. The sentence describes participants whose Ktrans constant was determined. Its groups sum to 58 + 9 + 29 = 96, which equals the hippocampal Ktrans count in the figure legends (65 + 31). The amyloid groups, 58 + 9 = 67, equal the orbitofrontal Ktrans count (44 + 23), and the tau groups, 58 + 29 = 87, equal the inferior temporal Ktrans count (59 + 28). The tracer totals in the same legends are 45 + 29 = 74 for amyloid and 60 + 37 = 97 for tau.

Rows checked and explained, with no kernel failure: the cognitive-domain counts reproduce the stated exclusions. For MRI, 245 - (97 + 58 + 14 + 23) = 53, which matches the stated 53. For CSF, 350 - (113 + 81 + 31 + 43) = 82, which matches the stated 82. For amyloid PET, 74 - (28 + 22) = 24, which matches the stated 24.

Row recorded as inconclusive, not sealed: the tau PET cognitive-domain counts (33 + 22 = 55 of 97) imply 42 exclusions. The Methods state one PET exclusion figure, 24, without naming the tracer. It matches the amyloid table, so the tau exclusion count has no stated figure to test against. The row is not sealed.

Not tested: the statistics printed in Figures 1 to 4 and the Extended Data figures, because the figure images were not read. The Supplementary Information regression and mixed-model tables were not retrieved.

## Limitations & Scope of Verdict

The verdict covers only the internal count and percentage consistency of the printed participant numbers in the full text and tables. It does not test the blood-brain barrier estimates, the cerebrospinal fluid measurements, the mixed-model or ANCOVA results, or the figure statistics. The two sealed findings concern one participant count and one percentage in the Methods and Extended Data tables. Neither enters the permeability comparisons, so the effect on the headline claim is recorded as none. Nothing here establishes why a count differs.
