# Audit Report: The project ownership survey: measuring differences in scientific inquiry experiences

- Work ID: `educ-pmc3940455`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-06-0123`
- PMCID: `PMC3940455`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3940455` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3940455&retmode=xml` (SHA-256: `2e4e7ce24c75a9af27d8992b673159f3f12b4e25c964b5377cda2308c9d197d8`)

Hanauer and Dolan (2014) developed and evaluated the Project Ownership Survey (POS) across 114 undergraduate students enrolled in 24 laboratory courses at 21 U.S. higher-education institutions (published March 2014; received July 8, 2013; accepted November 6, 2013). The Methods section reports that 68 participants completed the full 48-item survey (18 new POS items rated on a 5-point Likert scale plus 30 items from the Differential Emotions Scale) and states that analysis was conducted exclusively on those 68 full surveys, whose demographics appear in Table 1 (`n = 68`). For known-groups validity in Table 5, 32 students were classified into traditional laboratory courses and 33 into research-based laboratory courses (`N = 65` total, `df = (1, 63)`). All numerical checks in this audit were anchored directly to the canonical JATS XML file (`PMC3940455_fullText.xml`).

## Audited Claims & Verbatim Quotes

All audited claims are verbatim excerpts from the Methods, Results, Table 2, and Table 5 of the canonical JATS XML source:

> "Students were not offered any incentive to participate in the survey. Of the 114 participants, only 68 completed the full survey. Analysis was only conducted on full surveys. Demographic information for the students is" (`.//body`)

> "survey, the content categories of project ownership were rewritten as statement prompts in a five-point Likert scale (strongly agree-strongly disagree) format. For the emotional scales, a standardized set of self-reported," (`.//body`)

> "correlations for 18 POS scales Mean SD Item-total correlation 1. I designed my own research project. 3.48 1.38 0.08 2. I was responsible for the outcomes of my research. 2.02 1.11 0.45 3. I was in" (`.//table-wrap[@id='T2']`)

> "3.23 1.17 0.46 6. In conducting my research project, I actively sought advice and assistance. 1.95 0.91 0.66 7. My research project was exciting. 2.28 0.99 0.57 8. I faced challenges that I managed" (`.//table-wrap[@id='T2']`)

> "will reveal unique features of the special relationship between these strains and wheat.” Thirty-two students specified they took a traditional laboratory course (12 different specified courses), and 33 specified" (`.//body`)

> "Traditional lab Research lab F (1,63) d My research project was interesting. 2.41 (0.87) 1.94 (0.83) 4.89** 0.55 My research project was exciting. 2.47 (0.84) 2.06 (1.05) 2.97* 0.43 The findings of my research project gave me a sense of personal achievement. 2.47 (1.02) 1.70 (0.68) 12.98*** 0.90 To what extent does the word delighted describe your experience of the laboratory course? 2.94 (1.10) 2.27 (1.09) 5.92*** 0.61" (`.//table-wrap[@id='T5']`)

> "the word joyful describe your experience of the laboratory course? 3.06 (1.16) 2.33 (1.11) 6.70*** 0.64" (`.//table-wrap[@id='T5']`)

> "My findings were important to the scientific community. 2.88 (1.07) 2.21 (0.74) 8.48*** 0.74 My research will help to solve a problem in the world. 3.03 (1.1) 2.42 (0.91) 5.98*** 0.60 I was responsible for the outcomes of my research. 2.25 (1.27) 1.76 (0.87) 3.35* 0.45" (`.//table-wrap[@id='T5']`)

> "Five-point Likert scale: 1 = strongly agree to 5 = strongly disagree. * p < 0.10. ** p < 0.05. *** p < 0.01." (`.//table-wrap[@id='T5']`)

## Deterministic Forensic Verification

Deterministic checks against `proof.json` confirm both clean control results and three classes of verifiable numerical discrepancy across Table 2 and Table 5.

First, for one-way ANOVA `F(1, 63)` tests in Table 5, the headline positive comparisons (`personal achievement`, `F = 12.98***`, exact `p = 0.000622`; `scientific community`, `F = 8.48***`, exact `p = 0.004961`; and `interesting`, `F = 4.89**`, exact `p = 0.030649`) reproduce cleanly against the table's footnote thresholds (`* p < 0.10`, `** p < 0.05`, `*** p < 0.01`). In contrast, three rows starred `***` (claiming `p < 0.01`) fail the `p < 0.01` threshold under exact `F(1, 63)` evaluation: `delighted` (`F = 5.92***`, exact `p = 0.017820`), `joyful` (`F = 6.70***`, exact `p = 0.011957`), and `solve a problem` (`F = 5.98***`, exact `p = 0.017276`). Separately, `advice and assistance` reports `F(1, 63) = 9.65**` (exact `p = 0.002838 < 0.01`), receiving two asterisks rather than three, and `astonished` reports `F(1, 63) = 0.28` (`d = 0.04`), whereas recomputing `F` from its reported group means and SDs (`3.63 (1.26)` vs `3.58 (1.09)`) yields `F = 0.029` (consistent with `d = 0.04`).

Second, under the paper's stated full-survey sample size of `n = 68` on a 1-to-5 whole-number Likert scale, 8 of the 15 item means reported in Table 2 fail GRIM arithmetic feasibility (`3.48`, `2.02`, `2.48`, `3.23`, `1.95`, `2.17`, `2.08`, and `2.77`), and Item 4 (`mean = 2.57`, `SD = 1.05`) passes GRIM (`175/68 = 2.5735`) but fails GRIMMER and MILP SPRITE (`closest_feasible_sd = 1.0554`). Table 2 also titles itself as covering "18 POS scales" while tabulating 15 numbered items (`1` through `15`), omitting three items (`interesting`, `boring`, `did not care`) that appear in Table 3.

Third, in Table 5 (`n1 = 32` traditional, `n2 = 33` research), 7 of 32 group cells fail GRIMMER integer variance bounds (`delighted` traditional `2.94 (1.10)`, plus six research-group items: `exciting` `2.06 (1.05)`, `delighted` `2.27 (1.09)`, `important to me` `2.33 (1.10)`, `amazed` `2.64 (1.02)`, `solve problem` `2.42 (0.91)`, and `personal reason` `3.18 (1.23)`), while clean controls such as `personal achievement` research (`1.70 (0.68)`, `n = 33`) pass exact MILP SPRITE.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

At `df = (1, 63)`, the critical value for `p < 0.01` is `F >= 7.055`. Across maximal rounding bounds of the reported group means and SDs in Table 5, the upper bound on `F(1, 63)` is `6.324` (`p_min = 0.01448`) for `delighted`, `6.969` (`p_min = 0.01044`) for `joyful`, and `6.515` (`p_min = 0.01313`) for `solve a problem` (even allowing 1-decimal SD rounding `[1.05, 1.15]` on `1.1`). Thus, all three remain strictly above `p = 0.01` regardless of rounding. For `astonished`, even maximal rounding of `3.63 (1.26)` vs `3.58 (1.09)` limits `F(1, 63)` to `<= 0.0426` (`d <= 0.0512`), indicating the reported `F = 0.28` is consistent with a decimal-shift transcription error from `0.028`.

For Table 2, scanning all integer sample sizes `N` in `[1, 114]` reveals that `N = 60` is the largest plausible subset below `68` at which all 15 of 15 Table 2 means and SDs pass GRIM, GRIMMER, and exact MILP SPRITE (`N = 65` also passes GRIM on Table 2, but 7 of 9 shared items violate weighted mean conservation against Table 5's `32 + 33 = 65` subgroup means by up to `0.0497`). Furthermore, subtracting the implied `N = 60` item sums from the Table 5 (`N = 65`) sums yields valid 5-respondent integer remainders between `9` and `18` across all 9 shared items (`[5, 25]` bounds), consistent with Table 2 having been computed on `60` respondents rather than the stated `68`.

For Table 5 GRIMMER failures, `exciting` research (`n = 33`, `mean = 2.06`, `SD = 1.05`) forces integer sum `S = 68` (even), so `sum(x^2)` must be even: `Q = 174` gives `SD = 1.0289` (`1.03`) and `Q = 176` gives `SD = 1.0588` (`1.06`), leaving `1.05` (`Q in [175.07, 175.74]`) arithmetically unattainable.

## Falsification Checks & Alternative Explanations

We tested benign explanations for each anomaly before classifying any discrepancy:

1. **One-tailed significance or multiple-testing adjustments (Table 5)**: Halving two-sided `p`-values cannot explain Table 5 because `exciting` (`F = 2.97*`, two-sided `p = 0.0897`) and `responsible` (`F = 3.35*`, two-sided `p = 0.0719`) are explicitly starred `*` (`p < 0.10`) rather than `**` (`p < 0.05`), proving two-sided `F` cutoffs were applied. Any multiplicity correction increases `p`-values and could not move `0.012–0.018` below `0.01`.
2. **Composite-item scoring or sample weighting (Tables 2 and 5)**: Each row in Tables 2 and 5 is an individual 5-point Likert statement (`items_per_score = 1`), and Methods describes no survey weights.
3. **Population SD (`N` divisor) vs sample SD (`N - 1` divisor)**: Re-running GRIMMER and MILP SPRITE with `sample_sd = false` did not resolve Item 4 in Table 2 (`n = 68`) or any of the 7 GRIMMER failures in Table 5 (`n1 = 32`, `n2 = 33`).
4. **Undisclosed item-level missingness in Table 5**: Scanning `n` in `[28, 36]` showed that `delighted` research (`2.27, 1.09`) and `personal reason` research (`3.18, 1.23`) fail GRIMMER for every integer `n` in `[28, 36]`, and the `df = (1, 63)` header holds `n1 + n2 = 65` across Table 5.

## Limitations & Scope of Verdict

This audit evaluates only the published summary statistics, degrees of freedom, and sample descriptions contained in the canonical PMC JATS XML (`PMC3940455_fullText.xml`). Raw item-level survey responses and factor-analysis correlation matrices were not deposited in the article or as supplementary files, preventing direct recomputation of the exploratory factor analysis (Table 3) or Cronbach's alpha (`0.91` for the 48-item survey; `0.92` for the revised 16-item scale). All confirmed discrepancies reflect observable numerical mismatches relative to stated sample sizes, integer Likert granularity, and standard two-sided `F(1, 63)` critical values; they do not establish the cause of the discrepancies and do not alter the qualitative direction of the strongest between-group differences (`personal achievement` `F = 12.98`, `advice and assistance` `F = 9.65`, `scientific community` `F = 8.48`).
