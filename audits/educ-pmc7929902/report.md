# Audit Report: Flipped classroom in the second decade of the Millenia: a Bibliometrics analysis with Lotka's law

- Work ID: `educ-pmc7929902`
- Track: `education-policy`
- DOI: `10.1007/s10639-021-10457-8`
- PMCID: `PMC7929902`
- Journal: Education and information technologies

## Target Work & Canonical Source Anchors

- `pmc_pmc7929902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7929902&retmode=xml` (SHA-256: `b8f2121b7de7177e08828d347781c4b03e6773c7cc6c9668624781f8772c71a9`)

Kushairi and Ahmi (2021) present a bibliometric review of flipped-classroom and flipped-learning literature indexed in Scopus as of 9 December 2019. The title-based query `(TITLE("flipped learning" OR "flipped classroom"))` returned 1,557 documents spanning 2012 through early 2020, comprising 12,190 citations and 3,593 author-occurrences across 12 productivity strata (`x` = 1 to 17 publications per author, totaling 4,304 author-document pairs). According to the JATS XML metadata, the manuscript was received on 2020-11-07, accepted on 2021-02-01 (an 86-day editorial turnaround), and published online on 2021-03-04.

The paper's headline statistical inference evaluates whether author productivity follows Lotka's inverse-power law (`x^n * y = C`). Using linear least squares on log-transformed counts across `N = 12` non-empty productivity classes in Table 14, the authors estimate `n = -3.1619550` and `C = 0.85` (exact `1 / sum(x^-n) = 0.85460`), and then apply both a Kolmogorov-Smirnov (K-S) test (Table 15) and a Pearson chi-square goodness-of-fit test (Table 16). This audit verified the JATS XML tables, equations, and statistical tests deterministically.

## Audited Claims & Verbatim Quotes

For the Lotka's law chi-square goodness-of-fit test (`chk-1`), Section 3 ("Chi-square test", Table 16) reports 12 observed frequency rows `Fi` totaling 3,593, expected counts `Pi` totaling 3,665 (unrounded sum `3,664.87`, calculated as `3132 * x^-3.1619550`), and test statistic `X^2 = 24.99024`:

> "13 1 1 0 0.00348 0.00370 17 1 0 1 0.35653 0.88490 Total 3593 3665 -1487 1332.11676 24.99024 The calculated value of chi-square obtained is 24.99024, and the critical value at 5% level of significance is 28.30. In comparison, it is found that the calculated value of Chi-square is less than the critical value of chi-square. Thus, again it is concluded that the Lotka's law fits the data under study."

For publication languages (`chk-2`), Table 7 ("Languages used for publications") reports 14 rows with a footnote stating that 17 documents are bilingual:

> "7 Languages used for publications Language Total Publications (TP) Percentage (%) English 1502 96.47 Spanish 31 1.99 Chinese 8 0.51 Russian 6 0.39 Italian 5 0.32 German 4 0.26 Portuguese ... 3 0.19 Croatian 2 0.13 Japanese 2 0.13 Japanese 2 0.13 Korean 2 0.13 Finnish 1 0.06 Total 1573 100.00 *17 documents have been prepared in dual languages"

Clean control claims verified in the same XML include Table 2 (`chk-3`: 12 document types summing to 1,557 documents, led by Articles at `825` or `52.99%` and Conference Papers at `521` or `33.46%`), Table 4 (`chk-4`: 4 source types summing to 1,557: Journals `921`, Conference Proceedings `457`, Books `107`, Book Series `72`), the 86-day editorial timeline (`chk-5`), and full-text screening for unedited LLM boilerplate (`chk-6`).

## Deterministic Forensic Verification

Six deterministic forensic checks were executed against the SHA-256-verified JATS XML (`pmc_pmc7929902`):

1. **Chi-square goodness-of-fit decision flip (`chk-1`, `nhst`)**: Table 16 evaluates `k = 12` categories with `X^2 = 24.99024` (exact sum from unrounded `3132 * x^-3.1619550` is `24.990248`). With `k = 12`, the maximum degrees of freedom without subtracting estimated parameters is `df = 11` (and `df = 10` or `df = 9` when subtracting 1 or 2 fitted parameters). At `alpha = 0.05`, `stats.chi2.sf(24.99024, 11) = 0.009147` (critical value `19.6751`), and at `df = 10`, `p = 0.005364` (critical value `18.3070`). Because `24.99024 > 19.6751` (`p = 0.0091 < 0.05`), the chi-square test rejects the Lotka's law fit at the 5% significance level, opposite to the published non-rejection.
2. **Table 7 language margin and percentage impossibility (`chk-2`, `contingency`)**: Summing the 14 printed language counts (`1502 + 31 + 8 + 6 + 5 + 4 + 4 + 3 + 3 + 2 + 2 + 2 + 2 + 1`) yields `1,575`, which differs from the printed column total `1,573` and from `1,557 + 17 = 1,574` implied by the dual-language footnote. Moreover, `"Japanese (2, 0.13)"` is printed twice consecutively, and the percentages (computed using denominator `1,557` rather than `1,573`) sum to `101.16%` against the printed `100.00%` total (`1502 / 1573 = 95.49%` vs. reported `96.47%`).
3. **Table 2, Table 4, editorial timeline, and LLM boilerplate controls (`chk-3` to `chk-6`)**: Table 2 counts sum to `1,557` with every percentage matching `count / 1,557` to two decimal places; Table 4 counts sum to `1,557` with matching percentages; the 86-day review window (`2020-11-07` to `2021-02-01` to `2021-03-04`) is chronologically valid; and full-text screening found zero unedited LLM prompt or refusal artifacts.

Outside the six `proof.json` kernel checks, full-table inspection identified three additional arithmetic discrepancies in the manuscript:
- **Table 1 (2013 row)**: `TP = 28`, `NCP = 28`, and `TC = 1,830` imply `C/P = C/CP = 1830 / 28 = 65.36`, whereas Table 1 prints `261.43` (`= 1830 / 7`, dividing by 7 years rather than 28 papers).
- **Table 6 (institutional `C/CP`)**: National Taiwan Normal University (`TC = 246`, `NCP = 13`) prints `C/CP = 19.92` instead of `246 / 13 = 18.92`; Universiti Teknologi Malaysia (`TC = 49`, `NCP = 9`) prints `C/CP = 4.22` instead of `49 / 9 = 5.44`.
- **Table 15 (K-S test) and Table 16 (`Fi - Pi` total)**: Table 15 computes `1 / x^n` and `fe = C(1/x^n)` using `n = 2.507` and `C = 0.75` (matching its footnote) instead of the paper's Equation (2)-(3) estimates (`n = 3.1619550`, `C = 0.85`), divides `yx` by `~15,970` so observed cumulative proportions reach only `0.26949` instead of `1.00000`, and compares a signed negative difference `-0.55389` (ignoring both absolute value and the larger `-0.72165` at `x = 13`) as if `-0.55389 < 0.026969` indicated model fit. In Table 16, the `Fi - Pi` column sums to `-71` (or `-71.87` unrounded), not the printed total `-1487`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In `chk-1`, the printed 5% critical value `28.30` equals `stats.chi2.ppf(0.995, 12) = 28.2995` to two decimal places. That is the **0.5% (`alpha = 0.005`)** critical value at `df = 12`, rather than the 5% (`alpha = 0.05`) critical value at `df = 11` (`19.6751`) or `df = 10` (`18.3070`). To fail to reject at `alpha = 0.05` with `df = 11`, the test statistic `X^2` would have needed to remain below `19.6751` (or below `18.3070` at `df = 10`). Note that row `x = 3` alone contributes `10.60772` (`42.4%` of total `X^2`), because 65 authors published 3 papers whereas the fitted curve predicts `97.09`.

In Table 15, the printed critical value `0.026969` matches `1.63 / sqrt(3593 + sqrt(3593)) = 0.0269691`, arising from omitting the `/ 10` divisor inside the inner square root of Nicholls's (1986) formula (`1.63 / sqrt(3593 + sqrt(3593 / 10)) = 0.0271217`). Paradoxically, when the K-S test is recomputed cleanly from the raw counts in Table 14 using `y_i / 3593` and the Equation (2)-(3) parameters (`n = 3.1619550`, `C = 0.85460`), the actual maximum absolute deviation is `D_max = 0.01709` at `x = 1` (`|0.87169 - 0.85460|`), which is genuinely below `0.02712`. Thus, the K-S test passes when computed properly, whereas the Pearson chi-square test rejects because Pearson chi-square weights tail-bin deviations inversely by small expected counts.

## Falsification Checks & Alternative Explanations

We tested every benign model and rounding alternative for `chk-1`:
1. **Alternative degrees of freedom**: For `k = 12` categories, `df = 12` (`p = 0.01487`, critical value `21.0261`), `df = 11` (`p = 0.00915`, critical value `19.6751`), `df = 10` (`p = 0.00536`, critical value `18.3070`), and `df = 9` (`p = 0.00298`, critical value `16.9190`) all reject at `alpha = 0.05`. Even treating every integer `x = 1..17` as 17 separate bins (`df = 16`, critical value `26.2962`; `df = 15`, critical value `24.9958`) does not reproduce `28.30`, and including the 5 empty bins (`x = 10, 11, 14, 15, 16`) adds `sum(P_i) = 1.98` to `X^2` (`~26.97 > 26.2962`), still rejecting at `alpha = 0.05`.
2. **Proper probability normalization**: In Table 16, `P_i = 3132 * x^-3.1619550` sums to `3,664.87` rather than `N = 3,593`. Rescaling `P_i = 3593 * C * x^-3.1619550` (`sum P_i = 3,593`) yields `X^2 = 24.05259`, giving `p = 0.01251` (`df = 11`) and `p = 0.00746` (`df = 10`) — still rejecting at `alpha = 0.05`.
3. **Cochran tail-pooling for `P_i < 5`**: Pooling `x >= 7` under normalized `P_i` leaves 7 bins with all expected counts `>= 10.64` and gives `X^2 = 21.42208` (`p = 0.00154` at `df = 6`; `p = 0.00067` at `df = 5`). Pooling `x >= 8` under the paper's unnormalized `P_i` leaves 8 bins and gives `X^2 = 22.57592` (`p = 0.00202` at `df = 7`; `p = 0.00095` at `df = 6`). Every sensitivity variant strengthens rejection of Lotka's law.

For `chk-2` (Table 7), the dual-language footnote (`*17 documents have been prepared in dual languages`) explains why percentages computed over `1,557` documents sum above `100%` (`101.16%`), because 17 papers appear in two language rows. However, it does not reconcile the row sum (`1,575`) with either the printed total (`1,573`) or `1,557 + 17 = 1,574`, nor does it resolve the duplicate consecutive `"Japanese (2, 0.13)"` row.

## Limitations & Scope of Verdict

This audit examined the canonical PubMed Central JATS XML (`PMC7929902`) and all numeric tables, equations, and metadata embedded therein. Raw Scopus `.csv` and `.ris` export files were not archived with the publication, so the underlying author-disambiguation counts (`x, y` in Table 14) and citation counts (`TC`) could not be independently recomputed from source records. Likewise, external reference-level DOI resolution (`citation_integrity_leads`) was rate-limited (`HTTP 429`) during automated precheck, so bibliography-wide DOI metadata checks remain outside the sealed scope of this audit. All confirmed findings rest strictly on internal mathematical verification of the paper's published tables and test statistics.
