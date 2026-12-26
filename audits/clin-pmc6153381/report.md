# Audit Report: Electrical brain stimulation in different variants of primary progressive aphasia: A randomized clinical trial.

- Work ID: `clin-pmc6153381`
- Track: `clinical-trials`
- DOI: `10.1016/j.trci.2018.08.002`
- PMCID: `PMC6153381`
- Journal: Alzheimer's & dementia (New York, N. Y.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6153381` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6153381&retmode=xml` (SHA-256: `f8d18be4927d6bdbaa5b20d7b82bb7f0535e54ee01eafc461ed0fd64aebbebef`)
- `ctgov_nct02606422` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02606422` (SHA-256: `25135aa4f43e19ee5948cae0889c4e19028b951faf25e097f982679dcb080141`)

The study is a within-subjects crossover trial of anodal tDCS over the left inferior frontal gyrus paired with written naming and spelling therapy, compared with sham. Thirty-six participants were enrolled: 14 with nonfluent/agrammatic PPA, 12 with logopenic PPA and 10 with semantic variant PPA. The paper prints two baseline tables, both captioned N = 36. Table 1 groups the baseline tasks by first-phase condition and reports F(1, 34) tests. Table 2 groups them by variant and reports F(2, 33) tests. The registry record gives a start date of 2013-04 and a first submission date of 2015-11-11, so registration came about 954 days after the start date (counted from the first day of the start month). The publication date in the source is 2018-09-05.

## Audited Claims & Verbatim Quotes

The Methods state the group sizes as "14 with nfvPPA, 12 with lvPPA, and 10 with svPPA." The Methods also state that comparisons of baseline characteristics used "t and F tests for continuous variables." The Table 2 caption reads "Means (standard deviations) for baseline tasks grouped by variant (N = 36)", and its header reads "F (2, 33) P value". One representative row reads "Object naming (BNT, 30 total) 18.18 (10.26) 17.54 (9.81) 2.90 (3.04) 10.672 .000". One representative Table 1 row reads "Verbal learning (RAVLT Delayed Recall, 15 total) [42] 5.75 (2.19) 3.71 (2.63) 2.684 .125".

The efficacy claims in Section 3 (GEE effect sizes, confidence intervals and permutation p-values) were compared only where the printed values allow a check. The midpoints of all eight printed effect-size confidence intervals agree with the printed effect sizes within rounding. These comparisons were made by hand and were not sealed, because containment-only or midpoint agreement is not a substantive kernel test. The generalized estimating equation estimates and permutation p-values depend on the outcome data and the permutation scheme, which are not printed, so they cannot be recomputed.

## Deterministic Forensic Verification

Thirty F-tests were run: 14 in Table 1 with F(1, 34) and 16 in Table 2 with F(2, 33). The degrees of freedom are those printed in the table headers. Sixteen do not reproduce their printed p-value at the printed F, and none of the sixteen flips the decision at alpha .05. Each sealed row was also tested by hand against the rounding interval of its printed F: a row counts as consistent only when some F in that interval gives a p that rounds to the printed value. The largest gap is Table 1 Verbal learning, F = 2.684 with printed p = .125, where the computed p is 0.1106. The smallest gap is Table 1 Semantic fluency, F = 0.538 with printed p = .469, where the computed p is 0.4683. The rounding bounds of that F leave the closest computed value at 0.468496, which is 0.000004 short of 0.4685. The row is sealed because the point estimate differs from the printed value by 0.00071, and the rounding-interval test leaves it short by 0.000004 as well. The other 14 F-tests reproduce their printed p-values within rounding. Sealed Table 1 rows: Semantic fluency, Object semantics, Action semantics, Sentence repetition, Verbal learning, Spelling words, Spelling nonwords. Sealed Table 2 rows: Letter fluency, Semantic fluency, JHU sentence anagrams, Object semantics, Action semantics, Sentence repetition, Syntactic comprehension, Verbal learning, Spelling nonwords.

The whole-number task means in Table 2 were also tested by hand at the enrolled variant sizes (12, 14 and 10), assuming whole-number scores. Of 42 cells, 29 are not possible under those two assumptions: 9 of 14 for lvPPA, 13 of 14 for nfvPPA and 7 of 14 for svPPA. These cells are not sealed. The next section shows that smaller row counts, which the paper does not print, reproduce all of them. The Table 1 means were not tested, because the sizes of the tDCS-first and sham-first groups are not printed.

Two further checks were computed by hand and are not sealed. First, the grand mean of each Table 2 row, weighted by the variant sizes 12, 14 and 10, lies outside the range of the two Table 1 group means for four rows: Object naming 13.69 against 13.38 to 13.50, Action naming 14.92 against 14.94 to 15.00, JHU sentence anagrams 5.64 against 5.57 to 5.61, and Object semantics 13.37 against 13.60 to 13.63. The gap is larger than the rounding error of a weighted mean of two-decimal means, which is at most 0.005. No kernel mode accepts two split tables without a printed overall value, so this check is reported but not sealed. Second, the power paragraph of Section 4.3 states that n = 43 gives 80% power for the trained-item effect. Using the paper's own formula with se 0.13 and N = 36, 43 participants give 79.2% power and 44 give 80.1%. This is a statement in the text, not a table value, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mismatches share one plausible cause: fewer than 36 participants in some rows. For Verbal learning, the only total that reproduces the printed p is 15 participants in both tables, which gives F(1, 13) in Table 1 and F(2, 12) in Table 2 (derived). For the other sealed rows, totals between 25 and 35 reproduce the printed p-values (derived).

The Table 2 means point the same way. Sentence repetition means of 26.45, 21.60 and 30.80 fit group counts of 11, 10 and 10, a total of 31, and the printed p for that row fits a total of 31 or 32 (derived). Action semantics means of 12.82, 12.83 and 10.67 fit counts of 11, 12 and 9, a total of 32, and the printed p fits 31 or 32 (derived). Syntactic comprehension means of 28.44, 25.55 and 28.63 fit counts of 9, 11 and 8, a total of 28, and the printed p fits 27 to 33 (derived). The span-task means also need half-point scores: 3.65 and 3.15 for lvPPA fit 10 participants with half points, and no whole-number total gives them at any count up to 12 (derived). Because the group means can all be reproduced this way, they are not treated as a defect.

The F-test rows remain sealed because the tables themselves print the degrees of freedom. The column headers state F(1, 34) and F(2, 33) for every row, and both captions state N = 36. The printed p-values in 16 rows do not follow from those headers.

## Falsification Checks & Alternative Explanations

For the F-test checks, the Methods state that baseline comparisons used t and F tests, with no adjustment, and the tables are one-way comparisons, so the unadjusted F test is the stated method. The alternative explanation is that some participants had no score on some baseline tasks. The evidence above supports it, but the paper gives no per-row count and no missing-data statement for the baseline tables. Under that explanation the p-values may be correct and the header degrees of freedom would be wrong for the affected rows. Under either reading, the printed F, degrees of freedom and p do not agree, which is what the sealed checks record. No multiplicity adjustment is described for these comparisons.

The GEE estimates and permutation p-values in Section 3 were not checked as findings, because they depend on the working correlation, the robust variance and the permutation scheme, none of which is printed in full. The supplementary tables (Supplementary Tables 1A, 1B and 2) were not retrieved, so the group-level denominators used in the GEE models cannot be checked.

## Limitations & Scope of Verdict

This bundle covers the two printed baseline tables and the Methods group sizes. The efficacy analyses are outside its scope. Figure 1, the participant flow chart, was not read as an image, so any per-arm counts printed there were not used. The trial registry record was not compared field by field with the publication, and the registration lag is reported only as a date difference. Sixteen F-test p-values do not reproduce from the printed values. The verdict covers only those printed values. It does not assess the trial's conclusions, which depend on analyses that were not recomputable from the printed material. The finding does not show which printed number is wrong in each row.
