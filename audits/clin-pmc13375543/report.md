# Audit Report: Bispecific 10E8.4/iMab broadly neutralizing antibody in people with or without HIV-1: a partially randomized phase 1 trial.


- Work ID: `clin-pmc13375543`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04472-w`
- PMCID: `PMC13375543`
- Journal: Nature medicine


## Target Work & Canonical Source Anchors

This audit covers the first-in-human, partially randomized phase 1 report of the bispecific antibody 10E8.4/iMab in people with and without HIV-1 (Nature Medicine, 2026). The trial enrolled 54 participants across four arms and eleven groups: arm 1 (n = 9), arm 2 (n = 18), arm 3/3a (n = 9) and arm 4 (n = 18). The canonical sources are the PMC JATS XML and the two ClinicalTrials.gov records named below. The JATS XML supplied Table 1 (baseline demographics), Table 2 (solicited and unsolicited adverse events within two weeks) and Table 3 (population PK/PD estimates). The body of Extended Data Tables 1 to 4 is not present in the cached XML and was not examined.

- `pmc_pmc13375543` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13375543&retmode=xml` (SHA-256: `ad2e6c87bfc26098556e040c7fa29d5a0145d9d8c967b366c46d84550c91b5e2`)
- `ctgov_nct03875209` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03875209` (SHA-256: `c64ef881bf816f42eda7f67b6040393226167e3feb35fe36767aacb2be469d9c`)
- `ctgov_nct05890963` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05890963` (SHA-256: `3383797ce381289835e8f1f734e31b62ced836a9dafba96465a3bf92bdb9acae`)

The ClinicalTrials.gov records were not compared with the published outcome list in this pass, so no registry check was sealed.

## Audited Claims & Verbatim Quotes

The sealed checks test the printed counts and percentages of three demographic blocks in Table 1 and of the count rows in Table 2:

- Sex at birth, with the Gender block repeating the same values: "Female 6 (67) 9 (50) 0 (0) 11 (61)" and "Male 3 (33) 9 (50) 9 (100) 7 (39)".
- Ethnicity: "Hispanic or Latino 3 (33) 9 (50) 4 (44) 5 (28)".
- Race: "Asian 2 (22) 0 (0) 1 (11) 6 (33)", with the Black, White and Other rows in the same table.
- Adverse events, Table 2: "Any AE 2 (66.7) 2 (66.7) 3 (100.0) 4 (66.7) 5 (83.3) 6 (100.0) 2 (66.7) 5 (83.3) 4 (66.7) 6 (100.0) 5 (83.3)", followed by the related, grade, solicited, unsolicited, serious and laboratory rows.

The methods state the analysis plan: "Statistical analysis of study data was planned to be primarily descriptive, with emphasis placed on tabular and graphical displays." That sentence is the methods basis for the four checks, since no inferential test is reported for these tables. Two further checks test the race percentages printed in the Results text.

Text claims that name a count and a table row were also compared. The Results text gives "Asian (8/54, 14.8%)" and "multiracial (1/54, 1.8%)", while Table 1 has no multiracial row. The percentages are tested in checks 5 and 6. The difference in counts between text and table is reported below and not sealed.

## Deterministic Forensic Verification

Six contingency checks were sealed: five reproduce and one fails. Checks 1 to 3 cover the Table 1 partitions (sex, ethnicity, race). Each partition's column totals were set to the printed arm sizes, 9, 18, 9 and 18, and each count row sums to those totals, so the partitions are complete. Every printed percentage was recomputed as the count divided by its arm denominator and rounded half-up to the printed precision, which is zero decimals in Table 1. Check 4 covers the 25 count rows of Table 2 across its eleven group columns, with denominators equal to the printed group sizes (3, 3, 3, 6, 6, 6, 3, 6, 6, 6, 6) and one decimal place. Table 2 rows are not partitions, so no totals or p values were tested.

Results: 32 Table 1 cells and 275 Table 2 cells were run, for 307 cells in total. All 307 reproduced at the printed precision, with no failures and no count out of range.

Check 5 fails. The Results text prints multiracial as 1/54, 1.8%. The count over the denominator is 1.852% (derived), which rounds to 1.9 at one decimal. The printed 1.8 is a truncation. Check 6 covers two sibling percentages in the same sentence, Asian 8/54 (14.815, printed 14.8) and other/unknown/refused 9/54 (16.667, printed 16.7), and both reproduce. The other two race percentages, 27/54 (50.0) and 9/54 (16.7), also reproduce.

 The printed counts and percentages are the inputs. The column sums and the percentage denominators are derived from the printed counts. No value was read from a figure image.

Sibling variables were all run: sex, ethnicity and race each passed in Table 1. The Gender block repeats the Sex block, and its Other row is all zeros; I checked these by hand, they are identical to the Sex block, and they were not counted as a second check.

Several text values reconcile with Table 1 or Table 2 by addition, computed by hand and not sealed. Twenty-six participants were assigned female at birth (6 + 9 + 0 + 11), which is 48.1% of 54. Twenty-one participants reported Hispanic or Latino ethnicity (3 + 9 + 4 + 5), which is 38.9%. The White count is 27 (5 + 14 + 2 + 6), or 50.0%. The Black count is 9 (1 + 3 + 3 + 2), or 16.7%. The Other count is 9 (1 + 1 + 3 + 4), or 16.7%. The abstract's 10/54 (18.5%), 18/54 (33.3%), 12/54 (22.2%) and the 37/54 (68.5%) figure each reproduce at the printed precision. Among the two-week adverse events in Table 2, the Related and grade 2 rows total one local and six systemic participants, which matches the abstract. The sum of the "Any unsolicited AE" row across groups is 24 participants, which differs from the 37 in the text. The text refers to the whole follow-up period, and Table 2 covers the two-week window, so they are not the same quantity and no finding is made.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows what each sealed check tested and which text values were left unsealed. Nothing in the sealed checks depends on a choice of model: each check recomputes a printed proportion from printed counts. A sensitivity question would matter only for the unsealed items. For the race items, the two readings are that the one participant described as multiracial in the text is counted as Asian in Table 1, or that Table 1 classifies that participant differently. The paper does not state which, so the count cannot be settled from the cached text. For the occupancy values, the model used for the text figures is not stated, so the sensitivity of those values to the choice of parameter set is reported in the next section rather than as a finding.

## Falsification Checks & Alternative Explanations

For check 5, the denominator is printed in the same parentheses as the count, and it reproduces the sibling percentages, so a subgroup denominator does not explain the value. The percentage would need a denominator of 55 or more, or an unrounded value below 1.85, and neither is printed. The gap is 0.052 percentage points, just outside the half-unit of 0.05. It is a minor rounding slip and does not affect the headline results.
Table 1 alternatives were checked. A printed percentage could fail if its denominator were a subgroup rather than the arm size; none failed, so the arm sizes are the denominators the table uses. The Gender and Sex blocks are identical, so they describe the same quantity and were counted once. The race and ethnicity partitions each reconcile to the arm sizes, which rules out a missing category in those blocks.

Table 2 alternatives were checked. The rows are nested (related is a subset of any adverse event, and grade 2 is a subset of related), so a partition test would be wrong and none was run. Each percentage reproduces from its own count and column denominator, so there is no evidence that a different denominator was used. Because no row was summed to a total, no row could fail by addition.

Unsealed items and their reasons:

1. Race, Results text against Table 1. The text gives Asian 8 of 54 (14.8%) and multiracial 1 of 54 (1.8%), and Other/unknown/refused 9 of 54. Table 1 gives Asian counts of 2, 0, 1 and 6, which sum to 9, and Other counts of 1, 1, 3 and 4, which sum to 9. Table 1 has no multiracial row. The text and the table do not use the same category definitions, so the counts are not sealed as a finding. The two are compatible if the multiracial participant is counted as Asian in the table (8 + 1 = 9). Both values are printed in the cached source.
2. Overall median age of 27.5 years. The overall median cannot be derived from the arm medians of 28, 33.5, 47 and 25, so it is not testable from the cached text.
3. Related solicited adverse event percentages in the Results text (33.3%, 66.7%, 33.3%, 50.0%, 66.7%, 66.7%, 33.3%, 100.0%, 50.0% for placebo, and 66.7% and 83.3% for PLWH) cite Extended Data Table 1, which is not in the cache. The same percentages match the "Related" row under "Any AE" in the main Table 2, which is the row for all related events, not solicited-only events. The two labels cannot be reconciled from the cached text, so this is not sealed.
4. Population PK/PD values in the Results text. The text gives a concentration of 0.34 (the EC50) for 50% occupancy, and 0.79, 4.3 and 15 micrograms per millilitre for 80%, 99% and 99.9% occupancy. Recomputed from Table 3 with C = EC50 times (occupancy divided by (100 minus occupancy)) to the power of 1/h, the base PLWH parameters (EC50 0.34, h 1.80) give 0.34, 0.73, 4.37 and 15.8. The covariate-adjusted parameters (EC50 0.38, h 1.90) give 0.38, 0.79, 4.27 and 14.4. The 80% and 99% values match the covariate-adjusted set, the 50% value matches the base set, and the 99.9% value matches neither. At 1 microgram per millilitre the text gives 86.1% occupancy, against 86.3% (covariate-adjusted) and 87.5% (base). The text also gives 22.7% occupancy at zero concentration, while a Hill term gives 0% at zero concentration. The model used for these predictions is not stated and no kernel tests occupancy curves, so nothing is sealed.
5. Anti-drug antibodies. The Discussion says 63% of participants developed ADAs, including 23% with elevated functional titers, without printing a denominator. One reading fits both. Six of the 54 participants received placebo, which leaves 48 who received the antibody (derived). The treatment-induced or boosted responses printed in the Results are 25 of 39 (64%) and 5 of 7 (71%), or 30 in total; 30/48 is 62.5%, and the 11 participants with reduced antibody activity give 11/48, or 22.9% (all derived). The 40 participants selected "Based on ADA positivity in the binding assay" are a wider group than those 30, because the text describes 30 participants as definitively treatment-boosted or treatment-induced. The denominator is inferred and not printed, so nothing is sealed.
6. Extended Data Tables 1 to 4 and Supplementary Tables 1 to 4 were not retrieved or not present in the cache, so the claims that rest on them are untested.

## Limitations & Scope of Verdict

The verdict covers only the printed counts and percentages in Tables 1 and 2 and the race percentages in the Results text of the cached JATS XML. It does not assess trial conduct, the adequacy of the randomization, the safety conclusions, or the pharmacokinetic and pharmacodynamic models, which have no deterministic kernel check in this pass. Confidence intervals printed in Table 2 are not used as checks. The Extended Data Tables and Supplementary Information were not examined, and the ClinicalTrials.gov records were not compared with the published outcomes. The FINDING_CONFIRMED verdict rests on one text percentage (check 5). The five other sealed checks reproduce, and no discrepancy was found in Tables 1 and 2. The verdict does not clear the unsealed items listed above.
