# Audit Report: Lifestyle immersion program, gut microbiome and cardiovascular markers

- Work ID: `clin-pmc8539164`
- Track: `clinical-trials`
- DOI: `10.3390/nu13103459`
- PMCID: `PMC8539164`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc8539164` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8539164&retmode=xml`

The paper reports a one-week lifestyle "Immersion Program" (plant-based meals, exercise, stress-management education) in 73 adults with cardiovascular risk. Clinical measures were compared before and after the program (Table 1 and Table 2). Stool samples from a subgroup were analysed by 16S rRNA sequencing (Tables 3 to 5). The trial is registered as NCT03320551. Precheck found five tables, three figures and one registry record. The audit covers the printed statistics in the five tables and the numbers in the Results and Methods text that can be checked against them.

## Audited Claims & Verbatim Quotes

Verbatim quotes were extracted with the desk quote tool. The sex claim reads: "A total of 73 participants completed the immersion program: mean age 46.89 years (+/- 12.38), mean BMI 31.14 (+/- 8.83), 60.7% were women, 76.7% had HTN at day 0." The Methods state: "For the trial, 73 adults (37 male, 36 female) voluntarily applied to participate". The stool-subgroup count in Methods reads: "the dataset comprised of 44 subjects with both T1 and T2 samples". The Table 3 caption reads: "Pairwise Wilcoxon statistics for MT cohort (N = 22)". The Table 5 row reads: "Human Diseases; Metabolic Diseases 0.00106 0.00099 -4.01 <0.00001". The medication row of Table 2 reads: "No. Taking antihypertensive medications (% of total) 17 (21.25%) 2 (2.5%)".

## Deterministic Forensic Verification

Eleven checks were run and sealed. Each binds its numbers to quoted source text.

- chk-1 (nhst, z test): Table 5 metabolic-disease annotation, z = -4.01, printed p < 0.00001. The two-sided normal p for z = -4.01 is 6.1e-5, and the one-sided p is 3.0e-5. Both exceed the printed bound.
- chk-2 (contingency): Table 2 medication percentages. The printed 17 (21.25%) and 2 (2.5%) reproduce on a denominator of 80, not 73. On 73, 17 gives 23.3% and 2 gives 2.7%. The same table's other "% of total" cells reproduce on 73 (56 of 73 = 76.7%; 17 of 73 = 23.3%).
- chk-3 (contingency): the Results sentence "60.7% were women" is attached to the full cohort. Table 2 gives 34 women (60.7%) within the hypertensive subgroup of 56; the whole cohort has 36 women (Methods), and 36 of 73 is 49.3%.
- chk-4 (claim_consistency, matched): the Methods give 44 subjects with both T1 and T2 samples; the Table 3 caption and the abstract give 22. The Methods also give 47 samples (24 at T1, 23 at T2), which cannot hold 44 subjects with two samples each.
- chk-5 (subgroup weighted mean): Table 2 subgroups of 56 (mean age 48.41) and 17 (mean age 41.75) imply an overall mean of 46.859 (range 46.854 to 46.864 under printed rounding). The printed overall mean age is 46.89 (range 46.885 to 46.895). The ranges do not overlap.
- chk-6 and chk-7 (claim_consistency, matched): the Results text says "minor but significant increases were observed" for BMI (0.47) and body weight (1.35 kg). Table 1 prints these changes as -0.47 and -1.35. The magnitudes agree and the signs are opposite.
- chk-8 to chk-10 (claim_consistency, matched): day-6 mean minus baseline mean gives +0.07 for BMI, +0.65 for weight and +0.19 for hsCRP. The Difference column prints -0.47, -1.35 and -0.23.
- chk-11 (claim_consistency, matched): the text attaches +/- 31.86 to the weight change. Table 1 prints an SD of change of 1.15. The text value equals the day-6 SD.

Rows run and sealed: eleven sealed checks. Eleven z values are printed, nine in Table 5 and two for diversity in the Results text. I recomputed each as a two-sided normal p. Ten reproduce within printed rounding (for example z = -3.62 gives 0.0003, and the Simpson index z = -2.68 gives 0.0074 and prints 0.007). The metabolic-disease row is the one exception and is chk-1. Table 1 has 15 change rows. Twelve equal day 6 minus baseline within rounding (SBP, DBP, TC, TRG, HDL, LDL, VLDL, LDL/HDL, waist, hip, glucose, TMAO). BMI, weight and hsCRP do not and are sealed as chk-8 to chk-10. The text shows the same pattern for hip (+/-18.54 against 4.37 in Table 1) and waist ("21/06" against 10.95). Neither printed token can be bound by the kernel, so these two are recorded here and not sealed.

All 67 Table 3 percent changes were recomputed from the printed medians, and all lie within the bounds that the rounding of the medians allows. Lachnospiraceae (17.53% to 27.83%) gives +58.76%, range 58.68 to 58.83; printed 58.78. Ruminococcaceae (9.32% to 16.97%) gives +82.08%, range 81.93 to 82.23; printed 82.05. Bacteroidaceae (27.58% to 11.83%) gives -57.11%, range -57.13 to -57.08; printed -57.09. These three are shown as examples. Table 2 counts sum correctly: 56 + 17 = 73; 34 + 2 = 36 women; 22 + 15 = 37 men. The sequencing read total 9,195,143 over 47 samples gives 195,641.3 per sample, matching the printed 195,641.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counts and denominators involved. If the stated total of 73 is the denominator, the Table 2 medication row would read 23.3% and 2.7%, and the women percentage would read 49.3%. The printed values reproduce only on 80 and 56 respectively. If the Methods count of 44 is read as samples rather than subjects, it matches 22 subjects with two samples each. For the Table 5 row, a z of -4.01 gives a two-sided p of 6.1e-5; the printed bound of 0.00001 would require a z of about 4.42 or larger. For the age subgroup check, the printed overall mean of 46.89 would require the subgroup means to sum to a weighted mean of at least 46.885, which is 0.03 above the value implied by the printed subgroup means.

## Falsification Checks & Alternative Explanations

For chk-1, the alternative that the printed p came from an exact Wilcoxon test was considered. With 22 pairs, z = -4.01 corresponds to a rank sum of 3 and an exact two-sided p of 2.4e-6, which would satisfy the printed bound. The paper does not state an exact test, and the other eight rows of Table 5 match the normal approximation, so the row disagrees with the procedure the rest of the table follows. Tails are not stated; the one-sided p also exceeds the bound. Model adjustment is not described for this test.

For chk-2 and chk-3, the alternative denominators were examined. The medication percentages would reproduce on 80, and no cohort of 80 appears in the paper. The women percentage reproduces on the hypertensive subgroup of 56. The Results sentence opens with "A total of 73 participants" and so attaches it to the full cohort. The paper states no missing-data count for either row.

For chk-4, the alternative that 44 counts samples was examined. The abstract also states n = 22 for the stool subgroup and the Table 3 caption states N = 22, which supports 22 subjects. The Methods also state 47 samples, which cannot hold 44 subjects with two samples each.

For chk-5, the alternative of age missingness was examined. The Table 2 subgroup counts sum to 73, and no missing-age count is stated.

For chk-6 and chk-7, a reversed sign convention was considered. The other change rows are day 6 minus baseline, so a negative entry means a fall. The abstract says there was no reduction in weight, which agrees with the text and with the direction of the printed means, and not with the sign in the Difference column. The size of the change also differs: the means give +0.65 kg, and the text gives +1.35 kg.

For chk-8 to chk-10, the alternative that the two means use different subsets was considered. The footnote states one N for each row (71 for BMI and weight, 61 for hsCRP), so the paper does not support it. For chk-11, the text value matches the day-6 SD, which identifies the likely source of the number but does not change what the sentence states.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in Tables 1 to 5 and the Results and Methods numbers listed above. The p-values in Table 3 and the Wilcoxon p-values in the Results text could not be recomputed, because the test z-values are not printed for those rows. The BH column of Table 1 is not sealed: the family size m is not stated, and the printed values equal k x 0.0125 for ranks k = 1 to 15, which does not match (k/15) x 0.05. The supplementary tables (S1 to S4) were not in the cached source and were not examined. The raw data are deposited at BioProject PRJNA766548; those files were not retrieved. The paper is a preliminary analysis of one week of exposure in a single uncontrolled group, and the audit makes no claim about its causal conclusions.
