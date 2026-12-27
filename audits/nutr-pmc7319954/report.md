# Audit Report: A randomized, double-blind, active placebo-controlled study of efficacy, safety, and durability of repeated vs single subanesthetic ketamine for treatment-resistant depression.

- Work ID: `nutr-pmc7319954`
- Track: `nutrition-epi`
- DOI: `10.1038/s41398-020-00897-0`
- PMCID: `PMC7319954`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc7319954` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7319954&retmode=xml` (SHA-256: `a4283e1b05b0af3cb9917cbc46ccdf3c6889c92aee48ef1a91fd7fabebe5031d`)

The target is a 2020 randomized, double-blind trial in Translational Psychiatry comparing six intravenous ketamine infusions with five midazolam infusions followed by one ketamine infusion, in patients with treatment-resistant depression. The article reports 58 randomized subjects, four of whom dropped before baseline data collection, leaving 54 analysed (25 in the six-ketamine group and 29 in the midazolam group). The audit relies on the article XML in the cached canonical source. The supplementary figures (Fig. SF 1, SF 2 and SF 3) were not downloaded. The baseline characteristics are in Table 1, which prints a mean and SD for eight continuous rows and a count and percentage for each categorical row, with column headers giving N = 25, N = 29 and N = 54.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 cells and the text statements that describe the same participants. The table caption and the Results text state the group sizes. The Results text states: "Five midazolam plus single ketamine group was composed by 29 subjects; a total of 25 subjects were in the six-ketamine group." The same paragraph states: "All 54 subjects with baseline assessment, initiated study interventions and completed primary outcome end point." No missing-data count is printed for the baseline table.

The Tobacco disorder row prints "Tobacco disorder 22 88.0 23 79.3 51 94.4". The Anxiety spectrum row prints "Anxiety spectrum 4 17.4 5 20.0 9 16.7". The Family history of Mood disorder row prints "Mood disorder 19 76.0 18 62.1 37 68.6". The Previous psychiatric hospitalization row prints "Previous psychiatric hospitalization 17 58.6 18 72.0 35 64.8". The Age of first MDE row prints "Age of first MDE (years) 25.6 11.6 25.0 10.1 25.3 10.4".

The Results text reports the MADRS change analysis of the six-ketamine group split by benzodiazepine use, with 11 participants taking benzodiazepines and 13 not taking them. Table 1 prints 12 benzodiazepine users of 25 in the same group, so the text and the table differ by one participant in that group. The text's two groups sum to 24, one less than the group size, and the paper does not state the reason.

## Deterministic Forensic Verification

Rows run: 25 categorical rows (75 printed cells, each checked against its count and the N in the header) and 8 continuous rows (each checked as a weighted mean and as a pooled SD from the two group values). Rows sealed: 13 checks in total. Four categorical rows fail and each is sealed as a separate `contingency` check (Tobacco disorder, Anxiety spectrum, Family history of Mood disorder, and Previous psychiatric hospitalization). The 21 passing categorical rows are sealed together in one `contingency` check, which also tests that each row's two group counts sum to the printed overall count. One continuous row fails: the overall SD for Age of first MDE is sealed as `subgroup_weighted_mean_conservation`. The other seven continuous rows pass the weighted-mean test and the pooled-SD test and are each sealed as a passing check.

Failing rows, with derived values from the printed counts:

- Tobacco disorder: the group counts 22 and 23 sum to 45 (derived), while the printed overall count is 51. The printed percentages reproduce from their own denominators (22 of 25 = 88.0, 23 of 29 = 79.3, 51 of 54 = 94.4), so the mismatch is in the counts.
- Anxiety spectrum: 4 of 25 gives 16.0 (derived), printed 17.4; 5 of 29 gives 17.2 (derived), printed 20.0. The overall 9 of 54 = 16.7 reproduces.
- Family history of Mood disorder, overall: 37 of 54 gives 68.5185 (derived), printed 68.6. The arm cells 19 of 25 = 76.0 and 18 of 29 = 62.1 reproduce.
- Previous psychiatric hospitalization: 17 of 25 gives 68.0 (derived), printed 58.6; 18 of 29 gives 62.1 (derived), printed 72.0. The printed values equal 17 of 29 and 18 of 25, so the two group denominators are exchanged. The overall 35 of 54 = 64.8 reproduces.
- Age of first MDE, overall SD: the printed group means (25.6 and 25.0) and SDs (11.6 and 10.1) with N = 25 and N = 29 imply an overall mean of 25.278 (derived), which agrees with the printed 25.3. The pooled SD by the within-plus-between identity with sample SDs is 10.72 (derived). Over the rounding intervals of the four group values the implied overall SD lies between 10.669 and 10.771 (derived). The printed 10.4 lies outside that range.

The passing continuous rows (Age, Level of education, Number of lifetime MDE, Duration of current MDE, Number of adequate antidepressant trials, Lifetime number of antidepressant trials, IDS-C) each have an overall mean inside the rounding bound of the weighted mean, and an overall SD inside the range implied by the group values (derived). The Duration row has the closest mean: the weighted mean is 81.844 (derived) against the printed 81.9, a gap of 0.056, inside the allowed 0.10.

Text-against-table: the Results text prints a 95% CI and mean for each group in the CGI and MADRS analyses. The midpoints of those intervals reproduce the printed means (for example 21.0 from 17.2 to 24.8 and 17.2 from 13.2 to 21.2, both derived). The text's F tests were recomputed with scipy at the rounding bounds of F, and each printed p value lies inside the resulting range. Those p values are listed in the falsification section and were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing row the printed percentage was tested against the exact value at the printed decimals, with the printed group sizes (25, 29 and 54) as the only denominators. The Tobacco row is the only count-sum failure: a single-digit change to either group count would close the sum to 51 (22 to 28, or 23 to 29), but each such value implies a percentage that is not printed (28 of 25 = 112.0 and 29 of 29 = 100.0, derived), so the printed percentages do not support those values. The Anxiety row admits no integer count over 25 that prints as 17.4 and no count over 29 that prints as 20.0 (derived). The Mood disorder overall cell admits no integer count over 54 that rounds to 68.6 (derived). The Previous psychiatric hospitalization row reproduces exactly when the two group denominators are exchanged (derived). The Age of first MDE SD does not reproduce under either sample-SD or population-SD conventions (derived).

Sensitivity: the Mood disorder overall cell is 0.0315 percentage points outside its rounding interval, and the Age of first MDE SD is about 0.27 outside the implied range (derived). Neither sealed discrepancy changes a group mean, a group count or a comparison reported in the text. The sealed rows are descriptive and the paper's outcome analyses use the individual-level data rather than these summaries.

## Falsification Checks & Alternative Explanations

Each sealed contingency failure was rerun under the alternative denominators the paper could plausibly use. The group sizes printed in the header (25, 29 and 54) are the only sizes in the article, and the text states that all 54 subjects were analysed and does not declare missing or excluded baseline data. Under these conditions no denominator explains the Tobacco or Mood overall cells. The two Anxiety percentages do reproduce on smaller bases, 4 of 23 = 17.4 and 5 of 25 = 20.0 (derived), as they would if some participants had no anxiety rating. No footnote says so, both columns are headed 25 and 29, and the overall cell of the same row uses all 54, so the row stays sealed as a mismatch with its stated bases. The Previous psychiatric hospitalization cells are explained only by the exchange of denominators, which is a transcription error in the table rather than a benign alternative, so the row stays sealed.

The footnote and text checked for every contingency failure is the statement quoted in the Audited Claims section, which says that all 54 subjects with baseline assessment were analysed. No table footnote is printed in Table 1.

The Results text reports F tests and p values. Recomputed with scipy at the rounding bounds of F, each is consistent with its printed p: F(1,52) = 2.41 gives p from 0.1262 to 0.1270 (printed 0.13); F(1,52) = 0.19 gives 0.661 to 0.669 (printed 0.66); F(1,52) = 0.03 gives 0.852 to 0.875 (printed 0.86); F(1,22) = 0.01 gives 0.904 to 0.944 (printed 0.94); F(1,54.83) = 3.59 gives p = 0.0634 (printed 0.06); F(5,238.34) = 1.29 gives 0.267 to 0.271 (printed 0.27); F(1,95.7) = 6.28 gives 0.0139 (printed 0.014); F(1,96.7) = 6.58 gives 0.01185 (printed 0.012); F(1,95.7) = 3.94 gives 0.05001 (printed 0.050). These rows were not sealed, because the degrees of freedom in several of them are non-integer and the model terms are not listed in full.

The benzodiazepine difference (text 11 and 13, table 12 and 13 in the six-ketamine group) is listed as unsealed. One benzodiazepine user could have been excluded from the MADRS analysis of that group, which would give exactly the text's counts, but the paper does not say so. The primary MADRS comparison (F(1,52) = 2.41, P = 0.13) is recomputed above but not sealed, because the repeated-measures model's fixed-effect table is not in the cached text.

## Limitations & Scope of Verdict

This verdict covers the article XML in the cached canonical source and the Table 1 values and text statements it contains. The supplementary figures were not downloaded and were not examined. Every sealed check uses printed values only; derived values are arithmetic on those printed values and are labelled as derived. Rounding bounds were computed for every continuous row. No check re-analyses the trial's individual-level data, which are not in the article.

The verdict is FINDING_CONFIRMED with severity tier 2 (table arithmetic). The four categorical failures and the continuous SD failure are descriptive baseline discrepancies. The paper's outcome analyses and their reported estimates do not use these rows, so the headline impact is recorded as does_not_affect_headline. The verdict does not address the trial's efficacy, safety or durability conclusions.
