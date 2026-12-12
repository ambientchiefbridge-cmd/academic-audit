# Audit Report: Analysis of 100,000 human cancer genomes reveals the landscape of tumor mutational burden.

- Work ID: `nutr-pmc5395719`
- Track: `nutrition-epi`
- DOI: `10.1186/s13073-017-0424-2`
- PMCID: `PMC5395719`
- Journal: Genome Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5395719` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5395719&retmode=xml` (SHA-256: `1550dbd8038236d4b8e1f6d734015205ac9c87d02514a3813c5a3c8c7d14c8be`)

The target paper analyzes tumor mutational burden (TMB) across a large set of cancer specimens, with high TMB defined in the printed table as more than 20 mutations per megabase. The main text identifies the cohort by its title, "100,000 human cancer genomes", and its single printed table, Table 1, lists disease types with more than 5% of specimens showing high TMB. Each row gives a specimen count, a median mutations per megabase, the percentage of specimens with high TMB, and a 95% confidence interval on that percentage. The table has 47 rows. The cached source lists 13 supplementary files, but none of them is in the cache. The XML contains only a description of Additional file 3, Table S1, which states the interval method. The figures were not read, and no figure value is used in this audit.

## Audited Claims & Verbatim Quotes

The Table 1 rows used for the checks print the counts and percentages as follows: "Head and neck melanoma 59 6.3 25.4 (14.7-36)", "Stomach adenocarcinoma intestinal type 58 5.0 19 (10.9-30.9)", "Ureter urothelial carcinoma 88 5.4 6.8 (2.5-12.6)" and "Penis squamous cell carcinoma (SCC) 60 4.5 6.7 (2.6-15.9)". Each printed percentage is the share of specimens of that disease type with high TMB.

The text summarizes the table with counts of disease types. It states that "we identified 20 tumor types affecting eight tissues with greater than 10% of patients who had high TMB and 38 tumor types affecting 19 tissues with greater than 5% of patients with high TMB". The supplementary description of the table says the file provides "95% binomial confidence intervals on the percentage of cases with TMB >20 are provided".

Every quotation above was extracted with the verified quote tool against the cached JATS file. No figure value was used.

## Deterministic Forensic Verification

Four GRIM checks were run, each with the verdict REPRODUCED_CLEAN. Each check treats the printed percentage as a proportion of a binary outcome, high TMB yes or no, over the printed specimen count, and asks whether a whole-number count reproduces the printed value at the printed precision.

1. Head and neck melanoma (`chk-1`): n = 59 and proportion 0.254 at three decimals. The only whole-number count that rounds to 0.254 is 15, since 15/59 = 0.2542.
2. Stomach adenocarcinoma of the intestinal type (`chk-2`): n = 58 and proportion 0.190. The only count that rounds to 0.190 is 11, since 11/58 = 0.1897.
3. Ureter urothelial carcinoma (`chk-3`): n = 88 and proportion 0.068. The only count that rounds to 0.068 is 6, since 6/88 = 0.0682.
4. Penis squamous cell carcinoma (`chk-4`): n = 60 and proportion 0.067. The only count that rounds to 0.067 is 4, since 4/60 = 0.0667.

I also ran the same reachability test on all 47 rows of Table 1, using half-up rounding at one decimal in percent. Every row has at least one whole-number count that reproduces the printed percentage. Two rows print 6.3 for counts that give exactly 6.25 percent (10 of 160, and 14 of 224), and these are consistent only under half-up rounding. Python's default round() on these values returns 6.2, so the half-up convention was used throughout.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed rows to the four checks. For these four rows, one specimen moves the percentage by 1.69 points (n = 59), 1.72 points (n = 58), 1.14 points (n = 88) and 1.67 points (n = 60). Because each count is unique at the printed precision, a single-specimen change in any of these four rows would move the printed value out of its rounding window, which is the sensitivity the GRIM test relies on.

The rounding bounds were computed rather than assumed. A printed 25.4 corresponds to a percentage in [25.35, 25.45), which contains 15/59 = 25.42 only. The bounds for the other three rows are [18.95, 19.05) for 19.0, [6.75, 6.85) for 6.8 and [6.65, 6.75) for 6.7, and each contains exactly one whole-number count for its denominator.

Two discrepancies were found and not counted. First, the printed interval for head and neck melanoma, 14.7 to 36, does not match the standard binomial intervals computed from 15 of 59. The Wilson interval is 16.1 to 37.8 and the Clopper-Pearson interval is 15.0 to 38.4. The mismatch is not confined to this row. Across all 47 rows, the Wilson interval computed from the reachable count reproduces the printed interval at one decimal in 30 rows and comes within 0.15 points in 3 more, while at least one printed bound differs by more than 0.15 points in the other 14 rows. Those 14 include the ureter urothelial carcinoma row used in chk-3, which prints 2.5 to 12.6 against a Wilson interval of 3.2 to 14.1 and a Clopper-Pearson interval of 2.5 to 14.3. The supplementary description calls the intervals binomial without naming the method, and the supplementary file is not in the cache, so the cause of these 14 mismatches cannot be determined here. Second, the text counts 20 tumor types above 10 percent and 38 above 5 percent, while the table as printed has 28 rows above 10 percent and 47 rows above 5 percent. The text may group rows into tumor types differently from the table, and the grouping is not described in the cached text, so these tallies were not counted.

## Falsification Checks & Alternative Explanations

The methods quote for each check is the supplementary description of the percentage and its binomial interval, quoted above. The main alternative explanation for the head and neck interval and the other 13 unmatched intervals is that it was computed with a different binomial method, a different denominator, or a manual transcription error. None of these can be tested from the cached main text. The alternative explanation for the text tallies is that they count grouped tumor types rather than table rows. Both alternatives are disclosed, and neither changes the GRIM results, which depend only on the printed counts and percentages.

The GRIM checks treat each row as a binary proportion. If a row's percentage were computed from a different denominator, such as an evaluable subset, the printed count would not be the denominator used. The printed specimen counts are used as the denominators because the table presents them that way. The checks therefore rule out a whole-number count mismatch for the printed denominators only.

## Limitations & Scope of Verdict

The verdict covers four GRIM reachability checks on rows of Table 1 and a full reachability pass on all 47 rows. GRIM tests only whether a whole-number count can reproduce a printed percentage at a given precision. The test has low power for large denominators, and the checks here use specimen counts from 58 to 88, where a single specimen moves the percentage by more than one point. The checks do not test the median mutations per megabase, the 95% intervals as a set, the figures, the sequencing or variant-calling pipeline, or the sum of specimen counts across all disease types, which is not printed in the cached main text. The supplementary files were not used. The verdict is REPRODUCED_CLEAN for the four checks listed, with the 14 unmatched intervals and the text tallies disclosed and not counted.
