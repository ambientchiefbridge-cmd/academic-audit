# Audit Report: Empirical assessment of published effect sizes and power in the recent cognitive neuroscience and psychology literature.

- Work ID: `psyc-pmc5333800`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.2000797`
- PMCID: `PMC5333800`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

- `pmc_pmc5333800` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5333800&retmode=xml` (SHA-256: `1c924f256e988d32e83ff7a77f7e1783ec1c8a76294d3e658c111f6d5aa3a825`)

Szucs and Ioannidis (2017) used automated text extraction in Matlab 2015b (`PdfToolbox`) to collect t-test statistics, degrees of freedom (`df`), p-values, and reported Cohen's d effect sizes from PDF articles published between January 2011 and August 2014 across 18 journals: 10 categorized as cognitive neuroscience, 5 as psychology, and 3 as medically oriented. After excluding 7 records with `df > 10,000`, the authors retained 27,414 potential records and analyzed 26,841 records from 3,801 papers that reported both `df` and t-values. Using a mixture model of one-sample/matched t-tests and two-sample t-tests (`93%` one-sample/matched for `df <= 10` and `72%` for `df > 10`), the study computed statistical power per record at `alpha = 0.05` for small (`d = 0.2`), medium (`d = 0.5`), and large (`d = 0.8`) effects and summarized the subfield and pooled results in Table 1 (`pbio.2000797.t001`).

The JATS XML header records submission on `2016-08-10`, acceptance on `2017-02-06` (180-day turnaround), and electronic publication on `2017-03-02`, handled by academic editor Eric-Jan Wagenmakers. The XML `<front>` metadata also includes a `<related-article>` forward link to a 2021 correction notice (`10.1371/journal.pbio.3001151`, `PMC7935231`), whose text is not part of the `PMC5333800` XML snapshot.

## Audited Claims & Verbatim Quotes

Table 1 (`pbio.2000797.t001`) reports record counts, article counts, median power, and mean power across the three subfields and for the combined sample:

> "Large effect Subfields or other surveys Records/Articles Median Mean Median Mean Median Mean Cognitive neuroscience 7,888/1,192 0.11 0.14 0.40 0.44 0.70 0.67 Psychology 16,887/2,261 0.16 0.23 0.60 0.60 0.81"

> "16,887/2,261 0.16 0.23 0.60 0.60 0.81 0.78 Medical 2,066/348 0.15 0.23 0.59 0.57 0.80 0.77 All subfields 26,841/3,801 0.11 0.17 0.44 0.49 0.73 0.71 Cohen (1962) 2,088/70 0.17 0.18 0.46 0.48 0.89"

Methods specifies that fixed-effect power was evaluated at the individual record level across all 26,841 records:

> "Of these records, 26,841 from 3,801 papers had both degrees of freedom and t -values reported. We used this data for the effect size analysis. 17,207 t -test records (64.1%) were statistically significant ( p <= 0.05) and 9,634 (35.9%) t -test records were statistically nonsignificant ( p > 0.05). 2,185 t -test records also reported Cohen's d as a measure of effect size (1,645 records with p <= 0.05 [75.3%] and 540 records with p > 0.05 [24.7%])."

> "Power was computed for each extracted statistical record, taking into account the extracted degrees of freedom, a fixed (small, medium, or large) effect size with a significance level of alpha = 0.05."

In addition, the Abstract reports an overall small-effect median power of `0.12`, differing by `0.01` from the `0.11` entry in Table 1 (`All subfields`):

> "Median power to detect small, medium, and large effects was 0.12, 0.44, and 0.73, reflecting no improvement through the past half-century."

Results also reports subfield `df` quartiles showing smaller `df` in cognitive neuroscience (`df = 10-28`) than in psychology (`df = 17-60`) and medical journals (`df = 15-54`):

> "lower degrees of freedom in cognitive neuroscience than in psychology and medicine ( Fig 3A ; 25th and 75th centiles for all records for cognitive neuroscience journals: df = 10-28; psychology: df = 17-60; medical journals: df = 15-54)."

## Deterministic Forensic Verification

Three deterministic `table_ratio_and_subgroup` checks (`mode = subgroup_weighted_mean_conservation`) tested whether the `All subfields` mean power entries in Table 1 (`0.17`, `0.49`, `0.71`) obey exact arithmetic conservation over the three disjoint subfield partitions (`7,888 + 16,887 + 2,066 = 26,841` records; `1,192 + 2,261 + 348 = 3,801` articles).

1. **Small effect (`d = 0.2`) mean power (`table1_small_effect_weighted_mean`)**: With printed counts (`n1 = 7,888`, `n2 = 16,887`, `n3 = 2,066`) and subfield means (`0.14`, `0.23`, `0.23`), the record-weighted mean is `0.20355` (`0.204` rounded), compared with the published `0.17`. The discrepancy of `0.03355` exceeds the maximum two-decimal rounding ceiling (`0.010`) by `3.36x`, returning `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. **Medium effect (`d = 0.5`) mean power (`table1_medium_effect_weighted_mean`)**: With subfield means (`0.44`, `0.60`, `0.57`), the record-weighted mean is `0.55067` (`0.551` rounded), compared with the published `0.49`. The discrepancy of `0.06067` exceeds the `0.010` rounding ceiling by `6.07x`, returning `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
3. **Large effect (`d = 0.8`) mean power (`table1_large_effect_weighted_mean`)**: With subfield means (`0.67`, `0.78`, `0.77`), the record-weighted mean is `0.74690` (`0.747` rounded), compared with the published `0.71`. The discrepancy of `0.03690` exceeds the `0.010` rounding ceiling by `3.69x`, returning `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.

Three control checks in the same bundle reproduced cleanly (`REPRODUCED_CLEAN`):
- `contingency_sig_nonsig_totals`: `17,207 + 9,634 = 26,841` (`64.1%` vs. `35.9%`) and `1,645 + 540 = 2,185` (`75.3%` vs. `24.7%`) sum exactly to stated row totals.
- `editorial_review_timeline`: submission (`2016-08-10`), acceptance (`2017-02-06`), and publication (`2017-03-02`) reflect a 180-day turnaround with no chronological inversion.
- `llm_prompt_residue_scan`: zero assistant prompt or refusal patterns appeared in the JATS XML text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under two-decimal rounding (`[m_i - 0.005, m_i + 0.005]`), the record-weighted `All subfields` mean must lie within `[0.1986, 0.2086]` for small effects, `[0.5457, 0.5557]` for medium effects, and `[0.7419, 0.7519]` for large effects. Every published `All subfields` mean (`0.17`, `0.49`, `0.71`) falls `0.0286` to `0.0557` below its lower feasible bound.

A direct counterfactual transposition reproduces all three pooled means: if the `Records/Articles` counts in the first two rows of Table 1 were swapped (`16,887/2,261` belonging to the 10 cognitive neuroscience journals and `7,888/1,192` to the 5 psychology journals, with `2,066/348` in the 3 medical journals), the record-weighted means become:
- Small effect: `(16,887 * 0.14 + 7,888 * 0.23 + 2,066 * 0.23) / 26,841 = 0.17338`, rounding directly to `0.17`.
- Medium effect: `(16,887 * 0.44 + 7,888 * 0.60 + 2,066 * 0.57) / 26,841 = 0.49703` (feasible interval `[0.49203, 0.50203]`, consistent with `0.49` when unrounded subfield means sit near `0.436` and `0.595`).
- Large effect: `(16,887 * 0.67 + 7,888 * 0.78 + 2,066 * 0.77) / 26,841 = 0.71002`, rounding directly to `0.71`.

Independent internal evidence aligns with that transposition. Under the paper's noncentral-t mixture model, `df = 10-28` (cognitive neuroscience) yields power near `0.11`, `0.40`, and `0.70`, confirming that the power values sit on the correct subfield rows. Moreover, having `62.9%` of records (`16,887/26,841`) in cognitive neuroscience rather than psychology explains why the overall median `df` across all records is `19-20` (yielding `All subfields` median power `0.11`, `0.44`, `0.73`).

## Falsification Checks & Alternative Explanations

We tested four alternative hypotheses that could explain the Table 1 mean discrepancy without an error in the printed table:

1. **Article-level weighting instead of record-level weighting**: Weighting the subfield means by article counts (`1,192`, `2,261`, `348`, sum `3,801`) yields `0.20178` (small), `0.54708` (medium), and `0.74459` (large). All three remain `0.0318` to `0.0571` above the reported `0.17`, `0.49`, and `0.71` values and fail conservation.
2. **Unweighted averaging across subfields or journals**: Taking the unweighted mean of the three subfield rows gives `0.200`, `0.537`, and `0.740`, and weighting by the number of journals (`10`, `5`, `3`) gives `0.180`, `0.506`, and `0.717`. Neither reproduces `0.17`, `0.49`, `0.71`, and Methods explicitly specifies record-level power calculation.
3. **Undisclosed exclusions or missing records**: The three subfield record counts sum exactly to `26,841` and article counts sum exactly to `3,801`, matching both `All subfields` and the Methods sample size after removing the 7 `df > 10,000` outliers.
4. **Rounding accumulation**: Maximum rounding drift across any weighted combination of three two-decimal means is `+/- 0.005` on the implied mean (`0.010` kernel tolerance), whereas observed gaps are `0.03355`, `0.06067`, and `0.03690`.

## Limitations & Scope of Verdict

This audit verified internal mathematical conservation and structural consistency from the canonical JATS XML (`pmc_pmc5333800`) and the precheck metadata snapshot. Supporting files listed in the PMC manifest (`pbio.2000797.s005.mat`, `pbio.2000797.s006.m`, `pbio.2000797.s003.docx`, `pbio.2000797.s004.docx`) and the linked 2021 correction (`PMC7935231`) were not cached in the local workspace and were not downloaded or executed. The verdict therefore establishes that Table 1 as published in `PMC5333800` contains a verified subgroup weighted-mean impossibility across all three effect-size columns, alongside a `0.12` vs. `0.11` small-effect median discrepancy between the Abstract and Table 1, and identifies row-count transposition between Cognitive neuroscience and Psychology as the minimal arithmetic counterfactual, without asserting how the table assembly error occurred or evaluating whether the 2021 correction addressed those entries.
