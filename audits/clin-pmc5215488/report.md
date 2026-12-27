# Audit Report: Efficacy and Safety of Continued Hydroxycarbamide Therapy Versus Switching to Ruxolitinib in Polycythaemia Vera (RELIEF)

- Work ID: `clin-pmc5215488`
- Track: `clinical-trial`
- Journal: British Journal of Haematology (2017)
- Source: cached JATS XML full text (`PMC5215488`), `jats_xml`, source snapshot in `source_snapshot.json`

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, double-dummy trial of 110 patients with polycythaemia vera (ruxolitinib n = 54; hydroxycarbamide, HC, n = 56) with a primary endpoint of at least 50 percent improvement from baseline in the Myeloproliferative Neoplasm Symptom Assessment Form total symptom score, cytokine cluster (MPN-SAF TSS-C), at Week 16. The paper prints six tables: baseline characteristics (Table 1), responder proportions for the total score and five individual symptoms (Table 2), median percentage changes (Table 3), responders by screening-to-baseline ratio (Table 4), responders by dose change (Table 5), and blinded-phase adverse events (Table 6). The audit used the cached JATS XML of the article and the cached ClinicalTrials.gov record NCT01632904 (`ctgov_nct01632904`), which posts the primary result. The text was read for the numbers it quotes; the abstract and supplement were not compared line by line.

## Audited Claims & Verbatim Quotes

The audited claims are the primary-endpoint result (43.4 percent against 29.6 percent, odds ratio 1.82, 95 percent CI 0.82 to 4.04, P = 0.139), the itching result (odds ratio 2.51, 1.10 to 5.71, P = 0.027), the post hoc subgroup result (47.4 percent against 25.0 percent, P = 0.0346, and 33.3 percent against 50.0 percent, P = 0.4422), and the baseline and adverse-event counts. The methods paragraph states that the efficacy endpoints were evaluated in the intent-to-treat population, with the exception that individual symptom analyses excluded patients whose baseline and Week 16 scores were both zero or missing. That statement governs how the denominators in Table 2 and Table 5 relate to the randomized arm sizes, and it is quoted in the methods field of each sealed check.

## Deterministic Forensic Verification

Nine checks were sealed: one finding and eight that reproduce. The finding is the Table 2 'Sweats while awake' interval, printed as 2.27 with limits 0.96 and 40.38, whose log-scale midpoint is 6.23. Two clean checks cover the primary endpoint: the registry odds ratio 1.82 (0.82 to 4.04) is centred on the log scale, and the Table 2 counts 23/53 and 16/54 give the registry percentages 43.4 and 29.6. The other six are whole-number count reconciliations. Four check the Table 1 blocks for ECOG performance status, WBC count, platelet count and haematocrit: in each block the counts across the categories sum to the printed arm sizes of 54 (ruxolitinib) and 56 (HC). Two check Table 5: the dose-change denominators sum to 54 and 56, and the dose-change responders sum to 23 (ruxolitinib) and 16 (HC), which are the TSS-C responder numerators printed in Table 2 (23/53 and 16/54). The Table 5 responder reconciliation is the only check that links two tables; the denominators differ between those tables (Table 5 uses randomized patients; Table 2 uses evaluable patients), and the methods and the Table 2 footnote explain that difference.

Rows run: 4 Table 1 count blocks sealed, 2 Table 5 checks sealed, 6 Table 2 odds-ratio rows checked, 12 Table 2 responder cells checked, 6 Table 2 p-values checked, 4 Table 4 strata checked for percentages and two P values checked, 24 Table 1 percentage cells checked in the four blocks above, 6 Table 5 percentage cells checked, and 24 Table 6 percentage cells checked. Rows sealed: 9. Rows that reproduce by hand but cannot be bound in the kernel are listed as unsealed below.

The percentages in every sealed block were recomputed by hand from the printed counts and reproduce at one decimal place, and the other five Table 2 intervals match their printed odds ratios on the log scale within rounding. The middle-dot decimal format used throughout the source (for example 43·4) prevents numeric binding of the paper's percentages, so those rows are reported by hand. The ratio kernel does not need such bindings, and the sweats row is anchored to the printed tokens in the source quote.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed finding is the upper confidence limit of the sweats-while-awake row in Table 2. The printed odds ratio is 2.27 with a 95 percent CI of 0.96 to 40.38. On the log scale the midpoint of that interval is the square root of 0.96 times 40.38, which is 6.23, not 2.27. Two standard methods applied to the same 2 by 2 counts (23 of 42 against 16 of 46) give upper limits near 5.4 (Wald) and 5.9 (conditional likelihood), and the lower limit 0.96 agrees with the Wald method. An upper limit of about 5.4 would reproduce the printed odds ratio, which suggests a typesetting or transcription error, but that value is an assumption. The sealed check tests only the printed values and does not depend on that reconstruction.

If the printed upper limit were correct, the sweats row would be the only symptom whose interval is far wider than its counts imply. Removing that row from the analysis does not change the primary endpoint, which uses the TSS-C row with its own interval (0.82 to 4.04) that reproduces.

## Falsification Checks & Alternative Explanations

The methods statement that efficacy endpoints were evaluated in the intent-to-treat population, with the stated exception for individual symptoms, explains why Table 2 denominators (53 and 54 for TSS-C) are smaller than the randomized sizes (54 and 56) while the Table 5 denominators are the randomized sizes. The responder counts are the same in both tables, so the difference is in the denominators only. The alternative reading, that the excluded patients were responders in one table and not in the other, is contradicted by the printed counts.

For the Table 4 subgroup P values, the methods say that P values were calculated with the chi-square test. The printed P = 0.0346 for the ratio of 2 or less matches the uncorrected chi-square on the implied counts, but the printed P = 0.4422 for the ratio above 2 matches the two-sided Fisher exact test (0.4422) and not the uncorrected chi-square (0.4047) or the Yates-corrected value (0.6769). The responder counts for Table 4 are not printed, so this mismatch is listed as unsealed. The alternative explanation is that the authors used Fisher's exact test for small cells, which the paper does not state.

The Discussion compares the mean JAK2 V617F allele burden in RESPONSE and RELIEF as 76.2% and 29.0%. Table 1 prints a ruxolitinib mean of 47.7 with a standard deviation of 29.0, so the text quotes the standard deviation in place of the mean. The matched-value kernel requires numeric bindings, and the middle-dot decimals cannot be bound, so this is reported here and unsealed.

For the sweats interval, an asymmetric exact method was considered. The conditional exact limits on the printed counts are 0.89 and 5.86, so a different method does not explain 40.38, and the paper names no such method.

## Limitations & Scope of Verdict

The verdict rests on one sealed finding, the upper confidence limit of the sweats-while-awake row in Table 2. That row is a secondary symptom result, its P value of 0.059 reproduces, and the interval includes 1 under either upper limit, so the primary endpoint and the paper's conclusion are unaffected. The other eight sealed checks reproduce. This does not state that every other printed number is correct. The middle-dot decimals in Tables 1, 2, 4, 5 and 6 prevented binding of most percentages, so those were recomputed by hand. The Table 4 P value of 0.4422 and the allele burden quoted in the Discussion are listed as unsealed. The raw trial data and the supplement were not available, so the medians in Table 3 and the summary statistics in Table 1 could not be checked. The abstract was not compared line by line.
