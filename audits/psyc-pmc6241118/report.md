# Audit Report: Gastroesophageal reflux disease in an area with low Helicobacter pylori infection prevalence.

- Work ID: `psyc-pmc6241118`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0205644`
- PMCID: `PMC6241118`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6241118` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6241118&retmode=xml` (SHA-256: `3ad0776153f659ca13694f9f5affa64aadf2d9c8b4f7216c9b8f10258960f2b0`)

The target paper reports a study of 104 patients in Surabaya, Indonesia, classified as GERD (n = 56) or non-GERD (n = 48). It presents demographic and lifestyle associations (Table 2), GERDQ symptom comparisons (Table 3), serum pepsinogen levels (Table 4) and genotype frequencies for two interleukin polymorphisms, IL-1β -511 and IL-8-251 (Table 5). The canonical source is the PMC JATS XML listed above. The source contains five tables and no figures, so no values were read off an image.

Each value in this report is labelled as printed (taken verbatim from a table or the Results text) or derived (computed by the audit from printed counts or statistics). The Methods state that categorical data were analysed with the chi-squared test or Fisher's exact test, and that Hardy-Weinberg compliance was tested with a chi-squared test. The audit recomputes three tests that the Methods and Results make checkable from the printed counts. Two of them (Table 3) are counted checks. The third (the IL-1β -511 Hardy-Weinberg test) is reported as an uncounted discrepancy, for the reason given in the falsification section.

## Audited Claims & Verbatim Quotes

The Results state that the IL-1β -511 and IL-8-251 variants conformed to Hardy-Weinberg equilibrium. The verbatim sentence, extracted with the source-locator tool, is: "predicted genotype frequencies, we found that genetic variants of IL-1β -511 and IL-8-251 conformed to the Hardy-Weinberg law ( χ 2 = 2.48, P = 0.115, and χ 2 = 0.01, P = 0.920, respectively)." The printed IL-1β -511 genotype counts in Table 5 are TT 43 (41.4%), CC 25 (24.0%) and CT 36 (34.6%), with totals of 104 subjects, 56 GERD and 48 non-GERD. The printed Table 5 allele counts are T 122 and C 86. These counts are the input to the derived test below.

The Methods sentence governing the test reads: "were calculated using the Hardy-Weinberg Equilibrium equation ( p 2 + 2 pq + q 2 = 1) and tested for compliance using the chi-squared test." The Methods also state that categorical data were analysed with "the chi-squared test or Fisher's exact test" and that significance was determined at P less than 0.05.

For Table 3, the printed row for heartburn gives 18 of 56 GERD subjects (32.1%) and 5 of 48 non-GERD subjects (10.4%), with printed P = 0.008. The regurgitation row gives 8 of 56 (14.3%) and 1 of 48 (2.1%), with printed P = 0.027.

## Deterministic Forensic Verification

Hardy-Weinberg recomputation (not counted; see the falsification section). The printed statistic is chi2 = 2.48 with P = 0.115, which the paper reads as conformance. The derived statistic from the Table 5 IL-1β -511 counts is chi2 = 8.525 on 1 degree of freedom, giving P = 0.0035. The derivation uses the T allele frequency 122/208 = 0.5865 (derived), expected counts TT 35.78, CT 50.44 and CC 17.78 (derived), and the standard genotype-sum chi-squared. This comparison is not entered as a check. The kernel has no Hardy-Weinberg check type, and an alternative scheme comes close to the printed value (see below).

Check chk-2 (contingency, REPRODUCED_CLEAN). The 2 x 2 table of heartburn by GERD status, [[18, 38], [5, 43]], gives an uncorrected Pearson P of 0.0078 (derived), which rounds to the printed 0.008. Check chk-3 (contingency, REPRODUCED_CLEAN). The table for regurgitation, [[8, 48], [1, 47]], gives an uncorrected Pearson P of 0.0274 (derived), which rounds to the printed 0.027. Both checks use the printed counts in Table 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares the printed IL-1β -511 genotype counts with the counts expected under Hardy-Weinberg at the derived T allele frequency. The largest contributions to the derived statistic come from the heterozygote class (observed 36, expected 50.44, contribution about 4.13) and the TT class (observed 43, expected 35.78, contribution about 1.46). The CC class contributes about 2.93. Summing these gives 8.525 (derived).

Rounding bounds. The printed P = 0.115 has a rounding interval of 0.1145 to 0.1155, and the printed chi2 = 2.48 has an interval of 2.475 to 2.485. The derived P of 0.0035 lies far outside the printed interval. Rounding the allele frequencies to the 0.59 and 0.41 stated in the text gives chi2 = 8.582 (derived), so rounding does not reduce the discrepancy. The genotype counts are integers, so no counting rounding applies.

The IL-8-251 test shows a smaller gap. The printed chi2 = 0.01 (P = 0.920) does not match the derived chi2 of about 0.0003 from the Table 5 counts (derived). Using the rounded frequency 0.60 stated in the text gives chi2 = 0.013 (derived), which matches the printed value to the stated precision. Both IL-8 conclusions (conformance) are unchanged, so this gap is not counted.

## Falsification Checks & Alternative Explanations

Alternative schemes for the IL-1β -511 test. A Yates-corrected chi-squared gives 7.657 (P = 0.0057, derived). The exact Hardy-Weinberg test (Wigginton-type enumeration) gives P = 0.0044 (derived). Treating the statistic as 2 degrees of freedom gives P = 0.014 (derived). Using the GERD-only genotype counts (21, 21, 14) gives chi2 = 3.175 (P = 0.075, derived); using the non-GERD-only counts (22, 15, 11) gives chi2 = 5.560 (P = 0.018, derived). A Yates-corrected test on the GERD-only counts gives chi2 = 2.492 (P = 0.1144, derived), and with the rounded GERD T frequency 0.56 it gives 2.490 (derived). These are within about 0.01 of the printed 2.48 (P = 0.115), although the minimum over T frequencies is about 2.49, so the printed value is not reproduced exactly. A two-by-three comparison of observed and expected counts gives chi2 = 4.29 on 2 df (P = 0.117, derived). The paper describes the test as applying to the whole population and states no subgroup or correction. Because a plausible undisclosed scheme (case group only, Yates correction) comes within about 0.01 of the printed statistic and reaches the same conformance decision, the discrepancy is reported here and is not counted as a finding. On the full sample of 104, all schemes tested reject conformance at the 0.05 level.

Discrepancies seen but not counted. These follow the rules for non-findings and are listed for transparency.

- Table 2, antibiotic row: the printed OR of 1.60 does not match the printed counts (11/9 against 45/39 gives OR 1.06, derived). The printed CI of 0.398 to 2.822 is consistent with OR 1.06, so this is a single-cell typo.
- Table 2, IL-8 AT row, non-GERD percentage printed as 28.0%; 19 of 50 is 38.0% (derived). Single-cell percentage typo.
- Table 2, IL-8 T-carrier row: printed 60.5% and 39.5%; the printed counts 49 and 38 give 56.3% and 43.7% (derived). The printed OR and CI match the counts.
- Table 2, IL-1β T-carrier block: the GERD counts printed as 32 (T carrier) and 24 (CC) differ from Table 5 (42 and 14). The printed OR 1.12, CI and P 0.804 match the Table 5 counts (derived), so the block appears to be a transcription discrepancy.
- Table 2, economic rows: printed ORs 3.08 and 4.08 differ from crude ORs of 3.45 and 4.38 from the printed counts (derived). The Results describe these as adjusted ORs, which cannot be reproduced from the table.
- Table 2, atrophy rows: printed OR 0.18 (antrum) and 1.17 (corpus) are the reciprocals of the ORs obtained with the No category as reference (5.62 and 0.855, derived). The reference category is swapped.
- Table 2, percentages within 0.2 point: married 54.6% (derived 54.55%), IL-8 TT 48.7% (derived 48.65%), and others.
- Table 2 P values differ from uncorrected Pearson P values by up to about 0.01 (for example sex: printed 0.088, derived 0.086). The printed values may come from logistic regression, which cannot be recomputed from the table.
- Table 3, drug intake: printed P = 0.105; derived uncorrected 0.034, Yates 0.097, Fisher 0.060. The decision (not significant) is unchanged.
- Table 4 (not counted, decision unchanged): the t-tests were recomputed from summary statistics assuming 56 and 48 subjects. PG I/II gives P 0.034 to 0.038 (printed 0.047); PG I gives 0.21 to 0.22 (printed 0.295); PG II gives 0.41 to 0.43 (printed 0.822). The Results describe 97 serum samples, and with 53 and 44 subjects the PG I/II P would be 0.041 to 0.045. Methods for these tests are not stated.
- The GERDQ ROC metrics (sensitivity 75.0%, specificity 75.0%) are consistent with 42 of 56 and 36 of 48 (derived). The PG ROC metrics are consistent with a 53 and 44 subset (derived). These are reported as consistency observations only.

## Limitations & Scope of Verdict

The verdict covers deterministic recomputation from the printed counts and printed statistics in the JATS XML. No raw study records, supplementary files, or serum measurement files were available. The IL-1β Hardy-Weinberg discrepancy is reported but not counted, because an undisclosed subgroup-and-correction scheme comes close to the printed value. A reader who verifies the Table 5 counts against the raw genotype data would be able to confirm or reject the counts as the source of the difference.

The printed ORs from logistic regression and the Table 2 adjusted models cannot be recomputed from the printed table. Printed P values from those models are therefore outside scope. The Methods for the Table 4 tests are not stated, so the t-test recomputations are indicative only and are not counted.

The audit makes no claim about the authors' intent or about the study's conclusions beyond the recomputed values reported above. The verdict rests on the two counted checks, which cover Table 3 only.
