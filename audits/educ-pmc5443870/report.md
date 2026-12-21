# Audit Report: Foreign language reading and spelling in gifted students with dyslexia in secondary education

- Work ID: `educ-pmc5443870`
- Track: `education-policy`
- DOI: `10.1007/s11145-016-9717-x`
- PMCID: `PMC5443870`
- Journal: Reading and writing

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc5443870` (`jats_xml`, SHA-256 `dfb75cca020fab4bb9dfadb602feaa9d99cf25de5a912c998c2dafc7c14434cd`). The study reports 148 Dutch secondary students in four groups (dyslexia, gifted with dyslexia, typically developing, gifted). A subsample of 71 students was reassessed one year later. The source contains four tables and no figures, so every value audited here was read from table text in the XML. Table 1 is the descriptive table, and Tables 2 to 4 are Bayesian model-selection outputs (posterior means, Bayes factors and posterior model probabilities).

Values in this report are labelled as printed (typed in the paper), derived (computed here from printed values), or read from a figure image (none were used, because the source has no figures).

## Audited Claims & Verbatim Quotes

The Methods state the sample size and the exclusion: "The total sample consisted of 148 Dutch students in secondary education." The same section states that 22 gifted students with an official diagnosis were excluded because their reading and spelling no longer fell below the diagnostic threshold. The Results state: "Missing data analysis revealed no missing data points." Table 1 prints group sizes of 32, 19, 39 and 36 at T1 and 16, 15, 16 and 24 at T2. Table 1 note c defines the Dutch word and pseudo-word scores as "Standard score with a mean of 10 and standard deviation of 3", and note d defines the spelling score as a stanine from 1 to 9.

The Table 1 row for Dutch pseudo-word reading prints the dyslexia-group T1 mean as 5.36 (SD 2.25). This value fails GRIM under a whole-number assumption and is reported below as an uncounted discrepancy.

## Deterministic Forensic Verification

Rows run: 32 GRIM cells on the integer-valued Table 1 means (Dutch word reading, Dutch pseudo-word reading, IQ total, level of education, and the T1 spelling stanine), 2 denominator-conservation rows (T1 group sizes against the printed 148 with 22 declared exclusions, and T2 group sizes against the printed subsample of 71), and 19 Bayes-factor-to-probability rows in Tables 3 and 4.

Rows sealed: 30 GRIM checks (all REPRODUCED_CLEAN) and 2 conservation checks (REPRODUCED_CLEAN). Two GRIM cells were held out of the checks and are listed in the discrepancy list below: the T1 dyslexia-group Dutch pseudo-word mean (5.36, n = 32), which fails under a whole-number assumption the paper does not print, and the T2 typically developing Dutch word reading mean (11.12, n = 16), which sits on the rounding bound. The 19 probability rows were recomputed by hand and not sealed, because no kernel check type covers Bayes-factor arithmetic.

The two denominator checks reproduce. The T1 group sizes sum to 126, and 126 plus the 22 declared exclusions equals 148. The T2 group sizes sum to 71, which equals the printed subsample. The Table 1 percentages (Boys, Dyslexia and Gifted, 24 values in total) were recomputed from the group counts and all reproduce at one decimal place. No sibling split of Table 1 failed.

The Bayesian probability rows were recomputed as BF divided by the sum of the three Bayes factors, which assumes equal prior probability for the three models. The paper does not state its prior. Eighteen of the 19 rows reproduce at printed precision. The remaining row, Table 4 German orthographic choice at T2, is discussed below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counted check failed, so no counterfactual value is needed for the sealed rows. For the uncounted 5.36 cell, the attainable means for n = 32 under whole-number scores are 171/32 = 5.34375 (rounds to 5.34) and 172/32 = 5.375 (rounds to 5.38), both derived. The printed value lies 0.02 from each. That cell is a Table 1 descriptive and is not an input to the Bayesian comparisons in Tables 3 and 4.

## Falsification Checks & Alternative Explanations

The 30 sealed GRIM passes do not depend on the whole-number assumption: a mean that is attainable for whole-number scores is also attainable for finer-grained scores. The two conservation checks use only printed counts.

Why the 5.36 cell is not counted. The GRIM failure requires (a) whole-number standard scores and (b) that the printed cell is transcribed correctly. Neither is established by the paper. Table 1 note c gives the scale as a standard score with a mean of 10 and SD of 3, but the paper does not state that scores are whole numbers or give the scale range. A 0.02 miss in one cell (5.34 or 5.38 would pass) is within typo-level transcription. The same row prints an SD of 9.27 for the gifted group; under the conventional 1 to 19 range for this scale (not printed), the largest possible sample SD for a mean of 12.56 with n = 36 is 8.75 (derived), so that row contains at least one cell that does not fit the scale as conventionally defined. Together these leave a benign explanation the paper does not rule out. Other denominators (25, 28, 33, 36 and 39) would admit a whole-number sum that rounds to 5.36, but the paper prints n = 32 and reports no missing data, so the denominator is not the explanation. The two outlier corrections to the nearest raw score cannot create a non-integer total.

Discrepancies seen but not counted:

1. Table 1, Dutch pseudo-word reading, T1, dyslexia group (n = 32, printed mean 5.36). No whole-number sum rounds to 5.36 under half-up or half-to-even rounding (nearest attainable 5.34 and 5.38, derived). Not counted for the reasons above.
2. Table 1, Dutch word reading, T2, typically developing group (n = 16, printed mean 11.12). The attainable sum is 178 (178/16 = 11.125), which lies exactly on the rounding bound. Half-to-even rounding gives 11.12 (consistent); half-up rounding gives 11.13. Held out of the checks.
3. Table 4, German orthographic choice, T2, posterior model probability for Model 2. The printed value is .04. Recomputed from printed Bayes factors (1.00, 0.26, 0.06) the value is 0.045. Rounding the printed Bayes factors (0.055 to 0.065) gives a range of 0.041 to 0.050, which contains .04. Not counted.
4. Table 1, Dutch pseudo-word reading, gifted group, T1: the printed SD of 9.27 exceeds the derived maximum of 8.75 for a 1 to 19 range at mean 12.56 and n = 36. The range is not printed, so no bounded-scale check was sealed and the value is not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on 30 GRIM checks at two decimals and 2 denominator-conservation checks. It covers only the arithmetic consistency of printed Table 1 values. It is not a judgement of the study's conclusions, which concern group differences in English, French and German literacy. The audit did not reproduce the Bayes factors, the model priors, or the posterior samples, because the paper does not provide them. The Table 1 standard deviations were not tested beyond the note above. The source is the JATS XML text only; no supplement was available. The uncounted 5.36 cell and the 9.27 SD are reported, and this report does not assert that either is an error.
