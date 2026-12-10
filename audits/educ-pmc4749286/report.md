# Audit Report: Males Under-Estimate Academic Performance of Their Female Peers in Undergraduate Biology Classrooms

- Work ID: `educ-pmc4749286`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0148405`
- PMCID: `PMC4749286`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4749286` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4749286&retmode=xml` (SHA-256: `94cbe1c7d34cd926f2cd69e990921f6fa05655cf6b2e316d69cee20d57536891`)

Grunspan et al. (2016) analyzed peer mastery nominations across three iterations of an introductory undergraduate biology course at the University of Washington: Class A (`n = 196`, 2 surveys), Class B (`n = 759`, 4 surveys), and Class C (`n = 760`, 5 surveys). Students listed classmates they viewed as strong in course material, and the authors fit exponential random graph models (ERGMs) controlling for mutuality, lab-section homophily, 0-indegree propensity, nominee course grade, and instructor-rated outspokenness. According to JATS editorial metadata, the manuscript was received on 2015-06-06, accepted on 2016-01-14, and published in `PLOS ONE` on 2016-02-10 under handling editor Cheryl S. Rosenfeld.

## Audited Claims & Verbatim Quotes

Two demographic and outspokenness percentage claims in Table 1 (`pone.0148405.t001`) and Results (`sec007`) conflict with the reported class counts:

> "iterations of the same large introductory undergraduate biology class ( n = 196 , 759 , and 760 , corresponding to class A , B , and C , respectively )" (`sec002`)

> "Class A Class B Class C Female Male Female Male Female Male Total students 110 (56%) 86 (44%) 431 (55.4%) 328 (44.6%) 444 (58.4%) 316 (41.6%)" (`pone.0148405.t001`)

> "Table 1 . All three classes consisted of a numerical female majority; classes A, B, and C were 56%, 55.4%, and 58.4% female, respectively." (`sec007`)

> "Number of students listed as outspoken 16 (14.5%) 16 (16.3%) 64 (14.8%) 52 (15.8%) 98 (22.1%) 95 (30.1%)" (`pone.0148405.t001`)

Three comparison claims were also audited from the canonical XML: the Class C grade t-test (`p = 0.0171; unpaired t-test`), the Class A S3 male nomination mean and standard deviation (`1.69 (2.95)` for `n = 86`), and the Table 2 ERGM Male-male bias coefficient for Course C Survey S5 (`0.32 (0.14, 0.51)`).

## Deterministic Forensic Verification

Five deterministic checks ran against `pmc_pmc4749286` via `tools/verify_audit.py`. Two contingency checks confirmed arithmetic conservation errors (`CONTINGENCY_MARGIN_IMPOSSIBILITY`), and three checks reproduced cleanly (`REPRODUCED_CLEAN`):

1. `chk_table1_class_b_gender_pct` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Class B, `431` female and `328` male students sum to `759`, matching Methods (`n = 759`). Dividing by `759` yields `56.785%` (`56.8%`) female and `43.215%` (`43.2%`) male, diverging by `1.385` percentage points from the reported `55.4%` and `44.6%`.
2. `chk_table1_class_a_outspoken_pct` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Class A, `16` outspoken males out of `86` males equals `18.605%` (`18.6%`), diverging by `2.305` percentage points from the reported `16.3%`.
3. `chk_results_class_c_grade_ttest` (`nhst` -> `REPRODUCED_CLEAN`): From Table 1 Class C grades (`2.75 ± 0.82`, `n = 444` females; `2.89 ± 0.76`, `n = 316` males), a pooled-variance unpaired t-test gives `t = -2.3909`, `df = 758`, two-sided `p = 0.01705`, matching the reported `p = 0.0171`.
4. `chk_table1_nominations_grimmer` (`grimmer` -> `REPRODUCED_CLEAN`): For Class A S3 male nominations (`n = 86`, mean `1.69`, SD `2.95`), integer-count feasibility holds with sum `145` (`1.6860`) and sum of squares `983` (sample SD `2.9476`). All 22 nomination mean-SD cells in Table 1 pass GRIM and GRIMMER.
5. `chk_table2_ergm_male_bias_c_s5` (`regression_consistency` -> `REPRODUCED_CLEAN`): In Table 2 Course C S5, `0.32 (0.14, 0.51)` has CI midpoint `0.325`. All 99 ERGM parameter-CI cells in Table 2 satisfy containment and symmetry.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies exceed 1-decimal rounding tolerance (`±0.05` percentage points) by more than an order of magnitude. For Class B, reproducing `55.4%` and `44.6%` with `431` females requires a denominator of `778` (`431 / 778 = 55.398%`) and `347` males (`347 / 778 = 44.602%`), which implies `19` missing males relative to `n = 759`. Conversely, keeping `n = 759` requires `420` or `421` females (`55.34%` or `55.47%`) and `338` or `339` males.

For Class A outspoken males, reproducing `16.3%` requires either a numerator of `14` out of `86` (`14 / 86 = 16.279%`) or a denominator of `98` (`16 / 98 = 16.327%`, implying `12` additional males). Independent recalculation of the paper's 3-stratum Cochran-Mantel-Haenszel test across Classes A, B, and C gives continuity-corrected `p = 0.02580` with `16 / 86` (matching the reported `p = 0.0258`), whereas `14 / 86` yields `p = 0.03606`. Thus `16` and `86` were the exact integers used in the statistical test, while `16.3%` reflects either a stale pre-exclusion denominator (`98`) or a transcription error.

## Falsification Checks & Alternative Explanations

We checked Table 1's caption, the Materials and Methods section, and the supplementary `S1 Appendix` (`pone.0148405.s001.docx`) for missing-data exclusions, opt-out counts, or alternate denominators. Table 1 has no footnotes, and its caption states that numerical counts are accompanied by total percentages in the class. Although Materials and Methods notes that students could opt out by submitting a form, neither the main text nor `S1 Appendix` records any opt-out counts, pre-exclusion roster sizes (`778` or `98`), or post-roster exclusions for Classes A or B. Moreover, across all three classes combined, `(110 + 431 + 444) / (196 + 759 + 760) = 985 / 1715 = 57.43%` female, matching the `57.4%` overall female figure stated in Materials and Methods and confirming that `759` is the active Class B denominator.

One minor precision difference was excluded as non-substantive: Class B outspoken males (`52 / 328 = 15.854%`) rounds to `15.9%` rather than the reported `15.8%`, a `0.054` percentage-point difference consistent with single-decimal truncation. Class A (`p = 0.0638`) and Class B (`p = 0.05002`) grade t-tests also match the claim that only Class C reached significance. Finally, the abstract cites an average grade-equivalent male bias of `0.57` points whereas Results computes `0.765` across all 11 surveys (note that the unweighted mean across the 9 surveys in Classes B and C is `0.571`).

## Limitations & Scope of Verdict

This audit covers the canonical JATS XML (`pmc_pmc4749286`), its embedded summary tables and statistical claims, and text inspection of `S1 Appendix` (`pone.0148405.s001.docx`) for exclusion disclosures. Raw student-level roster, grade, and directed-nomination network matrices were not archived with the article, so the ERGM MCMC estimates in Table 2 could not be re-executed from individual-level data. The confirmed findings establish two local percentage-conservation errors in Table 1 (`Class B` gender percentages and `Class A` male outspokenness percentage) and do not alter the direction or statistical significance of the Class C grade comparison, the Mantel-Haenszel outspokenness test, or the Table 2 ERGM coefficients.
