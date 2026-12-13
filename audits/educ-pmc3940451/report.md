# Audit Report: Redefining authentic research experiences in introductory biology laboratories and barriers to their implementation

- Work ID: `educ-pmc3940451`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-08-0169`
- PMCID: `PMC3940451`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

Spell et al. (2014) report a national survey of biology faculty teaching introductory laboratory courses (`N = 279` respondents covering `534` courses across two-year colleges, liberal arts colleges, comprehensive universities, and research universities, plus 9% with unstated institution type; 14% minority-serving institutions). Respondents defined essential components of authentic research (coded into seven themes present in 88% of definitions), estimated the percentage of course time devoted to authentic research, and rated 15 implementation barriers on a 1 to 4 Likert scale. All analyses in the paper were performed in JMP version 9.0.0.

This audit anchors exclusively to the canonical open-access JATS XML record fetched from PubMed Central:

- `pmc_pmc3940451` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3940451&retmode=xml` (SHA-256: `71d8f6dc0d82aab633d178fd3601fac4292b7f1ecf25ab936d72e5179a53ade4`)

The JATS XML front-matter records submission on `2013-10-13`, revision receipt on `2013-12-11`, acceptance on `2013-12-14` (62-day turnaround), and publication in Spring 2014 (`CBE Life Sciences Education`, Vol. 13, No. 1, pp. 102-110).

## Audited Claims & Verbatim Quotes

Nine deterministic checks were anchored to verbatim excerpts in `pmc_pmc3940451`: all six chi-square and Kruskal-Wallis tests reported in the main Results text, the 7x7 Spearman rank correlation matrix in Table 1, the JATS peer-review history, and a full-text residue scan.

1. Course type across institution types (`nhst_coursetype_insttype`): "nonmajors, and mixed (majors and nonmajors) did not differ among institution types (χ 2 = 6.38, df = 6, p = 0.39)."
2. Number of themes across institution types (`nhst_kw_themes_insttype`): "The number of themes (Kruskal-Wallis test, χ 2 = 7.72, df = 3, p = 0.052)"
3. Percent research by number of definition themes (`nhst_kw_themes_research`): "themes included in a respondent's definition of authentic research (Kruskal-Wallis test, χ 2 = 5.28, df = 6, p = 0.44)"
4. Nonmajors course research prevalence (`nhst_nonmajors_research`): "research is much less common in nonmajors courses (χ 2 = 26.93, df = 1, p < 0.001)"
5. Two-year college research prevalence (`nhst_twoyear_research`): "and at 2-yr colleges (χ 2 = 9.87, df = 1, p = 0.002; Figure 4B )."
6. Experimental design theme and student preparation barrier (`nhst_expdesign_studentprep`): "experimental design considered lack of student preparation to be more of a barrier (χ 2 = 4.35, df = 1, p = 0.037)."
7. Theme intercorrelation structure (`corr_table1_psd`): "Table 1. Spearman rank correlations between different themes in the definitions of authentic research"
8. Peer-review chronology (`editorial_review_timeline`): JATS history dates `13 10 2013`, `11 12 2013`, `14 12 2013`.
9. Manuscript text integrity (`llm_prompt_residue_check`): full JATS XML body and abstract scan.

## Deterministic Forensic Verification

Running the deterministic kernel checks against `pmc_pmc3940451` yields one confirmed numerical discrepancy in a reported p-value and eight clean reproductions:

- `nhst_kw_themes_research` (`MINOR_NHST_DRIFT`): For `chi2 = 5.28` with `df = 6`, the exact upper-tail chi-square p-value is `0.508435` (`0.51` at two decimals), whereas the paper reports `p = 0.44`. The absolute discrepancy is `0.068435` (`6.84` percentage points), exceeding two-decimal rounding bounds (`0.005`) by more than thirteenfold and exceeding the kernel's `0.01` (`1`-ULP) drift threshold. Because both `0.44` and `0.5084` exceed `alpha = 0.05`, the non-significant conclusion does not flip.
- `nhst_coursetype_insttype` (`REPRODUCED_CLEAN`): For `chi2 = 6.38` with `df = 6`, the exact upper-tail chi-square p-value is `0.381995` (`0.38` at two decimals), whereas the paper reports `p = 0.39`. Although `0.3820` rounds to `0.38` rather than `0.39`, the absolute discrepancy (`0.008005`) lies within the kernel's `0.01` (`1`-ULP) two-decimal tolerance band (`REPRODUCED_CLEAN`) and does not alter the non-significant decision at `alpha = 0.05`.
- `nhst_kw_themes_insttype` (`REPRODUCED_CLEAN`): `chi2 = 7.72, df = 3` gives `p = 0.052167`, matching reported `p = 0.052` (`delta = 0.000167`).
- `nhst_nonmajors_research` (`REPRODUCED_CLEAN`): `chi2 = 26.93, df = 1` gives `p = 2.11e-7`, satisfying `p < 0.001`.
- `nhst_twoyear_research` (`REPRODUCED_CLEAN`): `chi2 = 9.87, df = 1` gives `p = 0.001680`, rounding to `0.002` (`delta = 0.000320`).
- `nhst_expdesign_studentprep` (`REPRODUCED_CLEAN`): `chi2 = 4.35, df = 1` gives `p = 0.037009`, matching `p = 0.037` (`delta = 0.000009`).
- `corr_table1_psd` (`REPRODUCED_CLEAN`): The 7x7 Spearman rank correlation matrix in Table 1 is symmetric and strictly positive definite, with eigenvalues ranging from `0.44609` to `2.25843` (`min eigenvalue = 0.44609 >= 0`).
- `editorial_review_timeline` (`REPRODUCED_CLEAN`): Submission (`2013-10-13`), revision (`2013-12-11`), acceptance (`2013-12-14`), and publication (`2014-01-01`) follow strict chronological order over a 62-day review period.
- `llm_prompt_residue_check` (`REPRODUCED_CLEAN`): Full-text scan found zero conversational LLM prompt or refusal patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a chi-square distribution with `df = 6`, the distribution mean equals `6.0`, so any test statistic below `6.0` must produce an upper-tail p-value above `0.50`. Consequently, `chi2 = 5.28` with `df = 6` cannot fall below `0.50` under exact asymptotic computation (`0.508435`). Accounting for two-decimal rounding of the test statistic (`5.275 <= chi2 <= 5.285`) confines the exact p-value to `[0.50781, 0.50906]`, leaving the reported `p = 0.44` outside all rounding intervals.

Inverting the `df = 6` chi-square survival function shows that reproducing `p = 0.44` (or `[0.435, 0.445]` under two-decimal rounding) requires a statistic of `chi2 = 5.8518` (interval `[5.8083, 5.8955]`). Notably, a transposition of the second and third digits to `chi2 = 5.82` with `df = 6` yields `p = 0.44365`, which rounds to `0.44`. By comparison, for `chi2 = 6.38, df = 6`, rounding `chi2` across `[6.375, 6.385]` restricts the exact p-value to `[0.38148, 0.38251]` (difference `0.008005` from reported `0.39`, within `0.01` tolerance; reproducing `0.39` exactly requires `chi2 = 6.3042`).

## Falsification Checks & Alternative Explanations

Before classifying the `chi2 = 5.28, df = 6, p = 0.44` discrepancy as numerical drift, four alternative explanations were tested against the Methods section and mathematical bounds:

1. Alternative degrees of freedom: For `chi2 = 5.28`, `df = 5` yields `p = 0.3827`, `df = 6` yields `p = 0.5084`, and `df = 7` yields `p = 0.6258`. No integer `df` reproduces `p = 0.44`.
2. ANOVA F-approximation or one- vs two-tailedness: Chi-square and Kruskal-Wallis approximations are inherently upper-tailed. Computing an F-ratio approximation (`F = 5.28 / 6 = 0.88` with `df1 = 6, df2 = 272`) yields `p = 0.5101`, which remains above `0.50`.
3. Covariate adjustment or multiplicity corrections: The Methods section specifies unadjusted Pearson chi-square and Kruskal-Wallis rank-sum tests in JMP 9.0.0 with no Bonferroni, Holm, or covariate adjustments. Moreover, multiplicity adjustments increase rather than decrease p-values, so an adjusted test could not explain a reported `p = 0.44` below `0.5084`.
4. Exact permutation or Monte Carlo p-values: On `N = 279` observations across seven groups (`df = 6`), Monte Carlo permutation p-values for Kruskal-Wallis track the chi-square approximation closely and would not account for a `0.0684` downward shift. (For the separate 4x3 contingency test at `chi2 = 6.38, df = 6`, an exact contingency p-value could explain the `0.0080` offset between `0.3820` and `0.39`, though the Methods state Pearson chi-square analyses.)

## Limitations & Scope of Verdict

This audit verifies internal numerical and structural consistency of statistics, correlation matrices, editorial metadata, and full text anchored in the canonical PMC JATS XML (`pmc_pmc3940451`). Raw respondent-level survey microdata (`N = 279`, `534` courses) were not deposited in an open repository, so individual Spearman correlations in Table 1, raw contingency cell counts, and exact sample sizes after missing responses (such as the `n` underlying Spearman `r = -0.167, p = 0.0002` across course sections) cannot be independently recomputed from raw data. Supplemental Tables S1 through S5 reside in an external PDF supplement outside `source_snapshot.json` and were not added as anchored checks. The confirmed `p`-value drift finding (`chi2 = 5.28, df = 6`, `0.44` vs `0.5084`) does not change any substantive conclusion or significance decision (`alpha = 0.05`) in the paper.
