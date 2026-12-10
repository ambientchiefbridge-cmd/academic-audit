# Audit Report: A Meta-Analysis of the Effects of Teacher Personality on Teacher Effectiveness and Burnout

- Work ID: `educ-pmc6407857`
- Track: `education-policy`
- DOI: `10.1007/s10648-018-9458-2`
- PMCID: `PMC6407857`
- Journal: Educational psychology review

## Target Work & Canonical Source Anchors

- `pmc_pmc6407857` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6407857&retmode=xml` (SHA-256: `19292c9b362a22ddbbf7651acdf350eed1e119c7db6e9f4723a76b25f0283e84`)

Kim, Jörg, and Klassen (2019) conducted a random-effects meta-analysis in *Educational Psychology Review* (published January 2019; PMC6407857) examining how Big Five teacher personality domains relate to teacher effectiveness (18 studies) and teacher burnout (7 studies) across 25 included studies (study sample sizes `N = 16` to `2,671`, `M = 251.77`, `SD = 528.27`). Individual Pearson `r` values were transformed to Fisher's `z`, averaged within study and moderator category to preserve independence, and analyzed in Meta-Essentials (Suurmond et al. 2017). The audit anchors directly to the canonical JATS XML full text (`pmc_pmc6407857`) covering `Sec8` (hypotheses), `Sec10` (literature search and methods), `Sec14` (results), `Tab1` (study-level characteristics and effect sizes), and `Tab2` (meta-analytic summary and moderator estimates).

## Audited Claims & Verbatim Quotes

1. **Table 2, Emotional stability x Evaluations of teaching (`EoT`) heterogeneity (`chk-1`, `.//table-wrap[@id='Tab2']`)**:
   > "stability Teacher effectiveness 16 0.10 (0.01, 0.18) 44.63 0.00 66.39 EoT 10 0.13 (- 0.01, 0.26) 16.46 0.04 51.39 SPS 2 0.01 (- 0.97, 0.97) 2.99 0.08 66.51 CO 6 0.06 (- 0.09, 0.21) 17.42 0.00 71.29"

2. **Results, Educational level moderator comparison (`chk-2`, `.//sec[@id='Sec14']`)**:
   > "tertiary levels for each Big Five domain ( z = 0.02 to 0.67, p > .05). The exception was that extraversion at tertiary level was stronger than at secondary level ( z = 1.73, p < .05), which indicated little support for H5."

3. **Results, Overall teacher effectiveness heterogeneity (`chk-3`, `.//sec[@id='Sec14']`)**:
   > "Q-statistic (or Cochrane’s Q ) was significant for each of the Big Five domains, Q (14 to 17) = 22.76 to 159.16, p < .001, indicating that there were significantly different effect sizes across studies."

4. **Results, Included study publication types (`chk-4`, `.//sec[@id='Sec14']` vs. `.//table-wrap[@id='Tab1']`)**:
   > "of all of the included studies is reported in Table 1 . The majority of the studies (64% or 16/25) were PhD dissertations, with 32% (8/25) published in academic journals, and 4% (1/25) published"

5. **Method, Literature search abstract count (`chk-5`, `.//sec[@id='Sec10']`)**:
   > "Tze’s meta-analysis. The electronic search resulted in a total of 1121 abstracts (PsycINFO 551 articles, Web of Science 90 articles, Proquest Dissertation Global 256 articles, ERIC 324 articles) and 11 additional"

6. **Table 2, Source of personality report for Conscientiousness (`chk-6`, `.//table-wrap[@id='Tab2']`)**:
   > "Self-reported 16 0.06 (0.00, 0.12) 31.12 0.01 51.80 Conscientiousness 22 0.20 (0.00, 0.37) 101.61 0.00 80.32 Other-reported 6 0.29 (0.12, 0.44) 8.90 0.11 43.83 Self-reported 15 0.11 (0.02,"

7. **Clean controls (`chk-7`, `chk-8`, `chk-9`)**: Table 2 Openness teacher effectiveness (`k = 14`, `Q = 22.76`, `p_Q = 0.04`), source-of-report comparisons (`z = 2.15 to 3.50, p < .05`; emotional stability `z = 1.48, p > .05`), and country distribution (`15` USA plus `10` across 8 countries = `25`) were extracted from `Tab2` and `Sec14`.

## Deterministic Forensic Verification

Nine deterministic kernel checks were executed against the canonical XML source (`pmc_pmc6407857`):

- **`chk-1` (`nhst`, `DECISION_P_MISMATCH`)**: Evaluating `Q = 16.46` under the printed `k = 10` (`df = k - 1 = 9`) gives `chi2.sf(16.46, 9) = 0.057874` (`p = 0.06 > 0.05`), reversing the significance decision against `alpha = 0.05` relative to the reported `p_Q = 0.04`. Under `df = 9`, `I^2` equals `(16.46 - 9) / 16.46 = 45.32%` rather than the reported `51.39%`.
- **`chk-2` (`nhst`, `DECISION_P_MISMATCH`)**: Evaluating `z = 1.73` under a standard two-tailed normal test (`tails = 2`) yields `p = 0.083630` (`> 0.05`), contradicting the reported `p < .05` across the `alpha = 0.05` threshold.
- **`chk-3` (`nhst`, `MINOR_NHST_DRIFT`)**: Evaluating `Q = 22.76` for Openness teacher effectiveness (`k = 14`, `df = 13`) gives `p = 0.044646` (matching `p_Q = 0.04` in Table 2), which deviates by `0.04365` from the text claim `p < .001`. Two additional domains in the same range (`Conscientiousness`, `Q = 28.11, df = 13, p = 0.0087`; `Agreeableness`, `Q = 33.14, df = 14, p = 0.0028`) also exceed `0.001`, and the inline notation `Q(14 to 17)` substitutes `k` for `df = k - 1`.
- **`chk-4` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Enumerating all 25 rows of Table 1 by the `Type` column yields `9` dissertations (`36%`), `15` journal articles (`60%`), and `1` report (`4%`), contradicting the Results text claim of `16/25` (`64%`) dissertations and `8/25` (`32%`) journal articles.
- **`chk-5` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Summing the four electronic database counts (`551 + 90 + 256 + 324`) yields `1,221` abstracts, exceeding the stated total of `1,121` by `100`.
- **`chk-6` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In Table 2 (`Source of personality report`), Conscientiousness `Other-reported` (`k = 6`) and `Self-reported` (`k = 15`) sum to `21` rather than the printed overall `k = 22`.
- **`chk-7`, `chk-8`, `chk-9` (`REPRODUCED_CLEAN`)**: Table 2 Openness teacher effectiveness (`Q = 22.76, df = 13, p = 0.04465`), source-of-report z-tests (`z = 2.15`, `p = 0.03156 < 0.05`; `z = 1.48`, `p = 0.13887 > 0.05`), and study country counts (`15 + 2 + 2 + 1 + 1 + 1 + 1 + 1 + 1 = 25`, USA `60%`) reproduced cleanly. Note also that Table 2's `Educational level` row for Emotional stability (`k = 15`, `Q = 52.01`) prints `I^2 = 70.45%` where `(52.01 - 14) / 52.01 = 73.08%`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, Table 1 contains only `9` studies reporting Emotional stability with evaluations of teaching (`EoT`): Chan (2003), Chu (2003), Cutchin (1998), Isaacson et al. (1963), Job (2004), Kim et al. (2018), Kim & MacCann (2018), Murray (1975), and Murray et al. (1990) (Radmacher and Martin 2001 reported only Extraversion). Under `k = 9` (`df = 8`), `Q = 16.46` yields `p = 0.036222` (rounds to `0.04`) and `I^2 = (16.46 - 8) / 16.46 = 51.40%` (matching `51.39%` within rounding), showing that `p_Q` and `I^2` were computed on `9` studies while `k` was misprinted as `10`. Under `df = 9`, reproducing `p <= 0.04` requires `Q >= 17.61`.

For `chk-2`, across the 2-decimal rounding interval `[1.725, 1.735)`, two-tailed `p` ranges from `0.08453` to `0.08274`, remaining well above `0.05`. Reaching two-tailed `p < 0.05` requires `|z| >= 1.9600`. Only an unstated one-tailed test (`p_1 = 0.04182`) falls below `0.05`. For `chk-3`, reaching `p < 0.001` at `df = 13` requires `Q >= 34.528`. For `chk-4`, even if dissertation and journal labels were swapped, `15` vs. `16` and `9` vs. `8` still differ by `1` study. For `chk-6`, `I^2 = 80.32%` matches `(101.61 - 20) / 101.61 = 80.317%` (`df = 20`, `k = 21`), confirming that `21` (`6 + 15`) was used in the computation while `22` was printed.

## Falsification Checks & Alternative Explanations

All required falsification checks in `catalog/taxonomy.json` were evaluated against the Methods and Table 1/Table 2 text:

- **One-tailed testing (`chk-2`)**: Methods (`Sec10` and `Sec13`) states random-effects Fisher's `z` meta-analysis in Meta-Essentials and declares no one-tailed hypothesis tests anywhere in the article. Although Meta-Essentials outputs both one-tailed and two-tailed `p`-values alongside `z`-statistics, Hypothesis H5 (`Sec8`) predicted stronger associations at *lower* educational levels (`"expect that the association between teacher Big Five domains and the outcomes to be the strongest in lower educational levels"`), opposite to tertiary > secondary. A directional test aligned with H5 therefore could not yield `p < .05` for tertiary > secondary.
- **Alternative df or model adjustment (`chk-1`, `chk-3`)**: Cochrane's `Q` follows a chi-square distribution with `df = k - 1` under standard fixed/random-effects inverse-variance weighting; Table 2's footnote defines `k` as number of effect sizes and lists no covariate adjustments or excluded rows for `Q`. The exact match of `p_Q = 0.04` and `I^2 = 51.39%` to `df = 8` confirms `k` was `9` in the underlying software output and `10` in the printed column.
- **Subsample or footnote exclusions (`chk-4`, `chk-5`, `chk-6`)**: Table 1 lists all 25 included studies with explicit `Type` labels summing to `15` journal articles, `9` dissertations, and `1` report, with no footnote reclassifying any journal article as a dissertation. Methods gives no duplicate-removal note inside the parenthetical database breakdown (`551 + 90 + 256 + 324 = 1,221` vs. `1,121`). Table 2's Conscientiousness `I^2 = 80.32%` independently confirms `k = 21` (`6 + 15`) rather than an unlisted 22nd effect size.

## Limitations & Scope of Verdict

This audit verified the published JATS XML full text (`pmc_pmc6407857`), including study-level inputs in Table 1, aggregate meta-analytic statistics in Table 2, and inline results in `Sec10` and `Sec14`. Raw primary-study correlation matrices beyond the study-level summaries in Table 1, unrounded Meta-Essentials workbook files, and the Fig. 1 flowchart image internals were not deposited as machine-readable supplements and are outside the scope of this bundle. The findings document specific arithmetic conservation errors (`1,221` vs. `1,121` abstracts; `9/15/1` vs. `16/8/1` study types; `6 + 15 = 21` vs. `22` effect sizes) and printed-statistic versus `p`-value mismatches (`k = 10` vs. `9` for Emotional stability `EoT`; two-tailed `z = 1.73`; inline `Q` `p < .001`) without inferring authorial intent.
