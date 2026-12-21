# Audit Report: Prevalence and new onset of depression and anxiety among participants with AMD in a European cohort.

- Work ID: `psyc-pmc7075932`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-020-61706-8`
- PMCID: `PMC7075932`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc7075932` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7075932&retmode=xml` (SHA-256: `88ff8dbfbe0d8b2ad6a5ef5408bc8ea5100c7d97f494086b4a863d8c293e3547`)

The target is a cross-sectional analysis of 11,834 participants aged 35 to 74 years from the baseline of the Gutenberg Health Study (2007 to 2012), with 1,089 (9.2%) participants classified as having AMD. Depression (PHQ-9 of 10 or more) and generalized anxiety (GAD-2 of 3 or more) are reported as prevalence and, for a subset, as new onset at five-year follow-up. The cached JATS full text contains 10 tables and no figures. Every value below is either printed (read from the table or text), derived (computed here from printed counts and percentages), or both. No figure image was read. The supplement file listed in the cache (Supplementary Tables S1 and S2) was not analysed. Editorial metadata give receipt on 14 November 2019, acceptance on 27 February 2020 and publication on 16 March 2020.

## Audited Claims & Verbatim Quotes

The Table 6 sensitivity analysis (participants with visual acuity worse than 0.3 logMar in the worse eye) prints the following cells, quoted verbatim from the JATS table:

- Depression (no), N = 1370: "AMD 17.8% (244)", "Early AMD (1-3) 13.4% (184)", "Late AMD (4) 2.2% (30)".
- Anxiety (no), N = 1376: "AMD 18% (248)", "Early AMD (1-3) 13.4% (185)", "Late AMD (4) 2.3% (32)".
- Depression (yes), N = 106: "AMD 16% (17)", "Early AMD (1-3) 10% (11)", "Late AMD (4) 4.7% (5)".

The stage definitions are stated in the methods: "were categorized as early (stages 1a, 1b, 2a, 2b, 3) and late (stages 4a and 4b) maculopathy. Maculopathy unrelated to AMD, for example due to vascular diseases or diabetes, was categorized as stage 5."

Table 1 prints "Age (years) 54.4 ± 11.0 53.6 ± 10.8 61.8 ± 9.9" and "SES 13.02 ± 4.44 13.12 ± 4.42 12.02 ± 4.55". The Results text prints the SES of the AMD group as "12.92 ± 4.55", which differs from the table. The Discussion prints "The new onset of depression and anxiety was 2.8% and 3.7% in AMD subjects", while the abstract and Table 2 print 2.6% and 3.6%. The Results text also prints stage 2b as "3% (39)".

## Deterministic Forensic Verification

Rows run: 4 kernel rows. Rows sealed: 4. Verdicts: 2 FINDING_CONFIRMED (both claim_consistency flow rows on Table 6), 2 REPRODUCED_CLEAN (both table_ratio_and_subgroup weighted-mean rows on Table 1).

Finding 1, Table 6 depression (no), N = 1370. The printed AMD count is 244 (17.8%). The printed early (1-3) count is 184 (13.4%) and the late (4) count is 30 (2.2%). The parts sum to 214, which is 30 below 244. Rounding bounds derived from the printed percentages: 17.8% of 1370 gives 243.2 to 244.6, so only 244 is feasible; 13.4% gives 182.9 to 184.3 (183 or 184); 2.2% gives 29.5 to 30.8 (30 only). The largest parts sum that all three printed percentages allow is 214. Kernel row chk_t6_dep_no_stage_sum (claim_consistency, mode flow, parts [184, 30], reported_total 244) returns CLAIM_CONSISTENCY_MISMATCH.

Finding 2, Table 6 anxiety (no), N = 1376. The printed AMD count is 248 (18%), with feasible values 241 to 254. The printed early count is 185 (13.4%, feasible 184 to 185) and the late count is 32 (2.3%, feasible 31 to 32). The parts sum to 217, which is 31 below the printed 248 and below every feasible AMD count. Kernel row chk_t6_anx_no_stage_sum (parts [185, 32], reported_total 248) returns CLAIM_CONSISTENCY_MISMATCH.

Passing row 1, Table 1 age. Subgroup weighted mean of 53.6 (n 10745) and 61.8 (n 1089) gives 54.355 against the printed all-participant mean 54.4 (n 11834). The feasible range for the pooled SD is 10.92 to 11.03, which contains the printed 11.0. Kernel row chk_t1_age_weighted_mean returns REPRODUCED_CLEAN. These are raw, unweighted means, so the row is substantive.

Passing row 2, Table 1 SES. Subgroup weighted mean of 13.12 (n 10745) and 12.02 (n 1089) gives 13.019 against the printed 13.02. The feasible pooled SD range is 4.438 to 4.449, which contains the printed 4.44. Kernel row chk_t1_ses_weighted_mean returns REPRODUCED_CLEAN.

Count-sum rows run by hand and not sealed. Table 3 age strata sum to the Table 2 totals for AMD depression (8 + 18 + 27 + 25 = 78) and AMD anxiety (3 + 12 + 15 + 16 = 46). Non-AMD depression has feasible counts summing to 863 to 870, which contains the printed 864. Non-AMD anxiety has feasible counts summing to 747 to 754, which does not contain the printed 745. This sibling failure is listed here and is not counted; see the falsification section. Because the non-AMD anxiety sibling fails, none of the Table 3 conservation rows is sealed as a pass.

Rows that miss or sit near a rounding threshold, none counted: Table 1 arterial hypertension (48.6% against 48.54%; AMD 65.0% against 64.92%); Table 1 employed (all 62.7% against 62.46%; no-AMD 65.1% against 64.89%; AMD 38.8% against 38.48%); Table 1 good health (AMD 65.6% against 65.38%) and panic disorder (AMD 5.1% against 4.87%); Table 2 anxiety (no AMD 7.0% against 6.93%) and severe depression (AMD 0.30% against 0.28%); Table 9 employed (no depression 38.5% against 38.18%), good health (67.7% against 67.46%) and antidepressants among depressed AMD participants (19.5% against 19.23%); Table 10 employed (no anxiety 38.6% against 38.28%). Rows that miss by 0.2 point or more beyond the printed bound (Table 1 AMD employed, Table 9 employed and antidepressants, Table 10 employed) each reproduce under a denominator smaller than the column N, namely about 1,080, 1,002, 77 and 1,028 to 1,029. The paper does not disclose missing counts for these rows, so they are discussed, not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a partition shortfall. In each Table 6 column, the early and late AMD counts are printed with their own percentages, and each percentage reproduces from its printed count over the column N. The three counts therefore cannot be a single mis-typed cell: changing one count to satisfy the total would break its own percentage. For the depression (no) column to balance at 244, the early count would have to be 214 (about 15.6%, against the printed 13.4%), or the late count would have to be 60 (about 4.4%, against the printed 2.2%). Neither value is consistent with the printed percentages. The same holds for the anxiety (no) column: with the late count at 32, the early count would have to be 216 (about 15.7% of 1376, against the printed 13.4%).

Rounding does not close either gap. The depression-column AMD count is fixed at 244 by its percentage, and the parts sum cannot exceed 214. The anxiety-column AMD count can range from 241 to 254, but the parts sum cannot exceed 217. The p-values printed in Table 6 were not recomputed, because the non-AMD counts needed for a 2 by 2 test are not printed for each stratum.

Values printed in the table: all counts and percentages in Table 6. Values derived here: feasible count ranges, the parts sums (214 and 217) and the gaps (30 and 31). No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The verdict CLAIM_CONSISTENCY_MISMATCH requires the falsification fields matched_context and alternative_explanation_checked, recorded in proof.json for both findings. The findings are provisional, and each was rerun under the alternatives the paper does not rule out.

Unstaged AMD participants. An unstaged category would close both gaps only if it held 30 participants in the depression column and 31 in the anxiety column. The paper rules this out: Table 1 prints early AMD 1,037 and late AMD 52, which sum to 1,089, the full AMD count. A subsample of the cohort cannot contain staged AMD participants that the full cohort does not have. The methods assign maculopathy unrelated to AMD to stage 5, which is not counted as AMD.

Eye-level staging. Across the two outcome splits the shortfall is the same: in the depression split the AMD counts are 244 plus 17 (261) and the staged counts are 214 plus 16 (230); in the anxiety split they are 248 plus 11 (259) and 217 plus 11 (228). Both splits therefore leave exactly 31 AMD participants without an early or late label, so the gap behaves like one fixed group of participants rather than an isolated mis-typed cell. One reading the paper does not rule out is that the Table 6 stage labels refer to the eye with reduced visual acuity, while the AMD row counts participants with AMD in either eye. Table 1 stages AMD per participant, and the methods do not describe eye-specific staging, so this reading is not supported by the paper; under it the printed rows would still not partition the printed AMD total without an undisclosed rule. The finding is therefore recorded as an unexplained partition shortfall in the printed table, not as evidence of how the 31 participants were classified.

Overlap between early and late. Counting one person in both categories would raise the parts sum, not lower it, so it cannot explain a shortfall.

Alternative denominators. Each column shares one N across its rows, and the printed percentages reproduce from the printed counts over that N. No single alternative denominator reproduces the three printed percentages together with the shortfall.

Discrepancies seen and not counted, with reasons.

1. Table 3, non-AMD anxiety age strata. Printed percentages (8.6% of 2664, 8.4% of 3115, 6.1% of 2802, 4.1% of 2164) imply counts summing to 747 to 754, against 745 in Table 2 (which prints 7.0%; 745 of 10745 is 6.93%). The mismatch disappears if 11 non-AMD participants with missing anxiety scores are excluded from the age-stratum denominators (2 in 45 to 54 and 9 in 55 to 64). The paper does not disclose these exclusions, but its anxiety models print smaller N values (11,719 and 11,409 against 11,834), so missing scores exist. The mismatch therefore depends on an undisclosed exclusion and is not counted.
2. Table 2, non-AMD anxiety 7.0%. The printed count 745 gives 6.93%, which misses the bound by 0.02 point.
3. Results text, SES of AMD participants. The text prints 12.92; the table prints 12.02, and the table value is the one that reproduces the all-participant mean. A weighted mean with 12.92 gives 13.10 against the printed 13.02. This is a text value contradicted by the table and the other cells, so it is treated as a single-value typo.
4. Discussion, new onset. The Discussion prints 2.8% and 3.7%; the abstract and Table 2 print 2.6% and 3.6%. new-onset denominators are not printed in the paper, so these text values cannot be tested.
5. Results text, stage 2b. The text prints "3% (39)". The count 39 of 1,089 is 3.6%, and the stage counts 230, 534, 142, 39 and 92 sum to the printed 1,037, so the percentage is a single-cell typo.
6. Table 6, depression (yes), N = 106. The printed AMD count 17 (16%, which reproduces only as 17) differs by one from the parts 11 (10%) and 5 (4.7%), which sum to 16. This is a one-count difference with each printed percentage reproducing from its own count, so it is treated as a single-count discrepancy and not counted. The anxiety (yes) column (11 against 8 plus 3) sums correctly, but it is a sibling of the depression (yes) column, so it is not counted either.
7. Table 1 and Table 9 and Table 10 percentages near the threshold (listed above). Each reproduces under a denominator that is a few participants below the column N, which the paper does not disclose.
8. Table 4 Model 2 for AMD (OR 0.93, 95% CI 0.70 to 1.20, p = 0.62) and Table 5 Model 2 (OR 0.67, CI 0.47 to 0.93, p = 0.02). The paper does not state whether confidence intervals are Wald or profile-likelihood. A Wald interval on the log scale gives a midpoint near OR 0.92 and p near 0.60 for Table 4 Model 2, so the printed values match only under a profile-likelihood or other unstated method. Not counted.
9. Table 9, age (p = 0.0089) and Table 10 continuous rows. The paper names both the t-test and the Mann-Whitney U-test for continuous variables without assigning them row by row, so no p-value check was run.

## Limitations & Scope of Verdict

This verdict uses only the printed JATS tables and text. No individual-level data, supplementary tables S1 and S2, or figure images were available or analysed. Two claim_consistency findings concern a sensitivity subsample in Table 6. They are arithmetic mismatches between printed counts and do not, on their own, show how the counts arose or change the main-text associations in Tables 2, 4 and 5, which were not recomputed from raw data. The severity tier is tier 2 (table arithmetic) and the headline impact is recorded as not affecting the headline. The two passing rows test the Table 1 age and SES means only. Other rows were checked by hand against rounding bounds, and the rows listed as discrepancies were not sealed. The constant 31-participant gap across both outcome splits suggests a classification rule the paper does not state; if the authors staged a different eye in Table 6 than in Table 1, the shortfall would reflect undisclosed labelling rather than miscounting. The verdict does not address the validity of the depression or anxiety instruments, the measurement timing, or the causal interpretation given in the Discussion.
