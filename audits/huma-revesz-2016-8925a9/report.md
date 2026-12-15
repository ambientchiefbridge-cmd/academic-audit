# Audit Report: Effects of Task Complexity on L2 Writing Behaviors and Linguistic Complexity

- Work ID: `huma-revesz-2016-8925a9`
- Track: `humanities`
- DOI: `10.1111/lang.12205`
- PMCID: ``
- Journal: Language Learning

## Target Work & Canonical Source Anchors

The target is Révész, Kourtali and Mazgutova (2017), a two-condition study of L2 writing in which a simple task (content ideas supplied) was compared with a complex task (no ideas supplied). The canonical source is the open-access accepted version held in White Rose Research Online, recorded as `pdf_huma-revesz-2016-8925a9` (kind `oa_pdf`, SHA-256 `46d38e245a21826913e16f9b97aaa56f793824d2ee2b26bc81773b9cbf596000`). The file is a 50-page PDF of about 12,843 words. The results tables (Tables 1 to 7) are appended at PDF pages 40 to 50. The first page states that the file is the post-peer-reviewed version, not the typeset publisher version, so the audit does not cover any later changes made during copy-editing.

Sample sizes printed in the table headers are the basis for all recomputation. Table 2 (perception questionnaire) reports simple n = 31 and complex n = 34, summing to 65, which is consistent with the printed t(63). Tables 3 and 6 (keystroke and text measures) report simple n = 35 and complex n = 38, giving df = 71 where those tables are tested. Table 3 uses smaller cell counts for some pause and revision rows (for example 33 and 37, or 27 and 25), and each row was recomputed with its own printed N.

All table values were read from the PDF text layer. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The audit covered the paper's significance claims for the printed t tests. The results text states that task complexity produced significant differences in perceived mental effort, task difficulty and planning difficulty. Mental effort is reported as t(63) = -3.21, p = .002 (PDF page 21). It states that "only three tests yielded significant results" among the lexical and syntactic measures (PDF page 23). It states that the complex condition showed significantly more pauses between sentences (Discussion, PDF page 25), and that a significant effect was found for pauses between sentences and for revisions below the word level (PDF page 22).

The methods section states the alpha level as .05 for all tests (PDF page 21). Quotations in this report are limited to short fragments; the full source locators are in `proof.json`.

Four printed t statistics were sealed as checks: the Table 2 mental-effort test, the Table 3 test of pauses between sentences (log scale), and the Table 6 tests of K1 words and words per t-unit. The claim in the text that supports each check is the printed statistic itself, with its df and p value.

## Deterministic Forensic Verification

Each row was recomputed with a pooled-variance Student t from the printed means, standard deviations and sample sizes. Two-tailed p values were taken from the t distribution at the printed df. Cohen's d used the pooled standard deviation. Rounding bounds were computed by moving each printed mean and standard deviation by plus or minus half of its last printed decimal place and taking the minimum and maximum t across all sign combinations. These bounds are derived values, not printed values.

Rows run: 33 printed t-test rows across Tables 2, 3 and 6. Of these, 31 had usable rounding bounds. Two rows were not testable: the Table 3 minutes-per-character row prints an SD of 0.00, and the Table 3 minutes-per-word row prints means and SDs to two decimals so that the rounding range spans roughly -17 to 0. Of the 31 testable rows, 29 printed t values lie inside the derived rounding bounds. Two do not (see Falsification Checks). Rows sealed: 4.

Sealed checks (all REPRODUCED_CLEAN, two-tailed):

- chk-1, Table 2, mental effort: printed t = -3.21, df 63, p = .002. Derived t = -3.19 (bounds -3.23 to -3.16), derived p = .0022. Printed d = .79, derived d = 0.79.
- chk-2, Table 3, pauses per 100 words between sentences (log): printed t = -2.19, df 71, p = .03. Derived t = -2.18 (bounds -2.27 to -2.09), derived p = .032. The printed 95% CI of [-.59, -.03] matches the derived difference CI of [-0.593, -0.027].
- chk-3, Table 6, K1 words: printed t = -3.56, df 71, p = .001. Derived t = -3.55 (bounds -3.57 to -3.54), derived p = .0007. The printed difference CI of [-5.35, -1.51] matches the derived [-5.35, -1.51].
- chk-4, Table 6, words per t-unit: printed t = 2.84, df 71, p = .006. Derived t = 2.84 (bounds 2.83 to 2.85), derived p = .0059. The printed difference CI of [.81, 4.61] matches the derived [0.81, 4.61].

The Table 3 pause-between-sentences row (log scale, not the pauses-per-100-words row) gives printed t = -0.20 and p = .84. Its printed means are both 8.67, so the derived t lies within [-0.14, 0.14] and the derived p within [0.89, 1.00]. The printed t and p do not fall within those bounds, and the printed CI is much narrower than the printed SDs imply. This row is recorded as a discrepancy below and is not sealed.

Table 7 (Pearson correlations) was not recomputed as a check. The table does not print the sample size for any correlation, and no single n reproduces both the printed p value and the printed CI under the Fisher interval (see Falsification Checks). Table 2 and Table 6 per-group confidence intervals were not used as checks because their printed half-widths differ from those implied by the printed SD and n. The paired difference CIs for the sealed rows do reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for each sealed check is the pooled t statistic, t = (M1 - M2) / (sp * sqrt(1/n1 + 1/n2)), with df = n1 + n2 - 2. A printed significance decision would change only if the rounding bounds crossed the alpha threshold of .05. For all four sealed rows the derived p values stay on the same side of .05 across the whole rounding range, so the printed decisions for those rows are not sensitive to rounding.

Three rows are sensitive to rounding, and they were not sealed as checks:

- Table 3, revisions below the word level: printed t = 1.97, df 71, p = .05. Derived t = 2.01 (bounds 1.93 to 2.09), derived p = .048, with a bounds range of .040 to .058. A printed t of 1.97 corresponds to a two-tailed p of about .053, which is above .05. The printed means and SDs cannot settle whether this effect is significant at alpha .05. The paper treats it as significant.
- Table 6, structural similarity: printed t = -1.34, df 71, p = .18. Derived t = -2.13, but the means print to two decimals (0.07 and 0.08), so the bounds run from -5.69 to 0.00. The printed value lies inside the bounds; the derived central value would give p = .036. The printed means cannot determine which value is correct.
- Table 2, difficulty in planning content: printed t = -2.03, df 63, p = .047. Derived p runs from .044 to .050 across the rounding bounds, so the decision at .05 is stable but the margin is narrow.

For the two rows outside their bounds, a printed t of -0.20 with identical 8.67 means would require a mean difference of about 0.014 on the log scale, which two-decimal printing cannot represent. For the pause-total row (log scale), the printed t of +0.04 has the opposite sign to the simple-minus-complex convention used elsewhere in the table, and the printed p of .97 lies inside the derived range of .58 to 1.00.

## Falsification Checks & Alternative Explanations

The printed p values for all four sealed rows match the two-tailed reading. A one-tailed reading would halve each p value and would not reproduce the printed p values, so the two-tailed assumption is supported by the printed numbers. The methods text does not state the tailedness, and the report relies on the reproduction.

The printed df t(63) for Table 2 matches a pooled-variance Student t with n 31 and 34. The Table 3 and Table 6 rows print no df, but the N-based df of 71 reproduces their printed p values under the same test. A Welch test would generate non-integer df.

Discrepancies recorded and not counted. Each item below either misses its rounding bound by less than the threshold the brief allows, changes no significance decision, or depends on a denominator the paper does not print.

1. Table 3, pause length between sentences (log): printed t = -0.20, p = .84, derived bounds [-0.14, 0.14] and [0.89, 1.00]. Printed CI [-.01, .07] is about 0.3 times the width implied by SDs .28 and .32 at n 33 and 37. Decision unchanged (not significant). Possible explanation: outlier trimming of pause data (described on PDF page 21) applied to the SDs or to the CI differently from the means.
2. Table 3, pause total (log): printed t = +0.04, p = .97. Means 8.44 and 8.45 give derived t in [-0.56, 0.00]. The printed sign is opposite to the simple-minus-complex convention used in the same table (for example between clauses, -0.56 for means 8.43 and 8.47). Derived p range [0.58, 1.00] contains the printed .97. Decision unchanged.
3. Results text (PDF page 22) says the significant revision effect is "below the clause level". Table 3 prints below-clause t = 1.53, p = .13 and below-word t = 1.97, p = .05. The Discussion (PDF page 25) refers to the word level. The text sentence conflicts with the table cell and the Discussion, which fits the single-cell or single-sentence error pattern the brief excludes.
4. Table 3, revisions below the word level: near-threshold p (see Counterfactual section). Not counted.
5. Table 3, revisions below the clause level: printed p = .13, derived p = .110 (bounds .083 to .143). Printed t = 1.53 lies inside its bounds. p mismatch does not change the decision.
6. Table 3, revisions at the clause level and above: printed t = 0.62, p = .54; derived t = 0.585, p = .56 (bounds t .48 to .69). The printed complex CI "[.–.23, .02]" contains a typographic character error. Decision unchanged.
7. Table 3, revisions per character (overall ratio): printed p = .50, derived p = .72 at central values, with t = 0.69 inside bounds [0.00, 0.74] because means print to two decimals. Rounding-limited.
8. Table 6, structural similarity: rounding-limited (see Counterfactual section).
9. Per-group confidence intervals in Table 2 are narrower than the printed SD and n imply. Simple mental effort: printed half-width about 0.55 versus derived 0.59 at n 31. Complex mental effort: printed about 0.45 versus derived 0.49 at n 34. The same pattern appears in several other Table 2 rows and in Table 6 K1 words. Table 3 per-group intervals for log-scale pause measures are asymmetric (for example simple between sentences printed as [1.09, 1.51] about a mean of 1.25), which SD and n alone do not reproduce. A trimmed-sample or log-scale back-transformation explanation is plausible but cannot be tested from the printed material.
10. Table 7, Pearson correlations: sample sizes are not printed. For the complex academic-words correlation (r = -.50, printed p = .005, printed CI [-.74, -.22]), the p value corresponds to n of about 30 under the t test, the CI does not match any single n, and n = 25 (the complex clause-and-above N in Table 3) gives p = .011, above the paper's stated correlation alpha of .01. The printed simple-condition and complex-condition correlations show the same pattern. Because the denominator is not disclosed, the decision for these rows depends on an assumption the paper does not state. Not counted.

Not run: GRIM and GRIMMER. The Table 2 perception ratings may be single-item integer scales, but the methods do not state the item format in a form that allows the integer assumption to be verified, so GRIM was not run.

## Limitations & Scope of Verdict

The verdict covers four printed t statistics reproduced from the text layer of the accepted PDF. It does not cover the seven Table 7 correlations, the per-group confidence intervals, the participant-level material in Appendices S2 to S5 (the supplement is not in the PDF and was not audited), the keystroke raw data, or the published typeset version. Of 33 recomputed t-test rows, 29 printed t values were consistent with their printed means, SDs and N under rounding. Four were sealed as nhst checks. The remaining rows are listed as discrepancies in the Falsification section and carry no finding.

The report makes no claim about the study design, the coding scheme, or the choice of tests. It reports only what the printed numbers do and do not reproduce.
