# Computational audit of PMC7790395 (PLOS ONE)

## Target Work & Canonical Source Anchors

This audit evaluates the open-access social science survey study "Psychological impacts from COVID-19 among university students: Risk factors across seven states in the United States" published in PLOS ONE (DOI `10.1371/journal.pone.0245327`, PMCID `PMC7790395`). Every numerical input and textual quote is anchored byte-for-byte to the canonical NCBI PubMed Central JATS full-text XML (`PMC7790395_fullText.xml`) recorded by SHA-256 in `source_snapshot.json`. JATS editorial metadata records a 146-day submission-to-acceptance turnaround and lists Academic Editors `Chung-Ying Lin` and `Christine M Wickens`.

## Audited Claims & Verbatim Quotes

Three quantitative claims in Table 2 (`(//table-wrap)[2]`, titled "Characteristics of student respondents (N = 2,534)a") were tested by the base-branch deterministic forensic kernel:

1. Socioeconomic Status, `Educational Achievement (paternal)`: `Mean (SD)` is reported as `4.55 (1.64)`, `Possible` range as `1 (less than high school) -7 (doctorate)`, and `Actual` range as `1-5`.
2. Socioeconomic Status, `Educational Achievement (maternal)`: `Mean (SD)` is reported as `4.51 (1.50)`, `Possible` range as `1 (less than high school) -7 (doctorate)`, and `Actual` range as `1-5`.
3. `Academic Status` and `Sociodemographic Factors`: `Graduate Student` is reported as `19.8% (n = 499)`, `Undergraduate Student` as `81.0% (n = 2053)`, and `Female` as `60.8% (n = 1502)`. Footnote `a` states verbatim: "complete data for gender and race/ethnicity are available for 2,140 students."

## Deterministic Forensic Verification

Executing `tools/forensics/sprite_feasibility.py::check_bounded_moment_feasibility` on both Educational Achievement rows confirms `BOUNDED_DISTRIBUTION_INFEASIBLE` via the exact Bhatia–Davis variance bound $\sigma^2 \le (M - \mu)(\mu - m)$:

- For paternal educational achievement (`n = 2534`, stated actual bounds `[1, 5]`, `mean = 4.55`, `sd = 1.64`), the absolute mathematical ceiling on sample standard deviation across the rounding interval `[4.545, 4.555]` is `1.27028`. No dataset bounded in `[1, 5]` with mean `4.55` can attain `SD = 1.64` (exceeds ceiling by `+0.36972`).
- For maternal educational achievement (`n = 2534`, stated actual bounds `[1, 5]`, `mean = 4.51`, `sd = 1.50`), the absolute mathematical ceiling on `[1, 5]` is `1.317444`, which `SD = 1.50` exceeds by `+0.182556`.

Executing `tools/forensics/stat_consistency.py::verify_contingency` on the `Academic Status` and `Female` entries confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY`:

- Summing the two mutually exclusive academic-status counts yields `499 + 2053 = 2,552`, exceeding the entire reported respondent sample `N = 2,534` by 18 students (`19.8% + 81.0% = 100.8%`), while `499 / 2534 = 19.692%` rounds to `19.7%`, not `19.8%`.
- For `Female (n = 1502)`, neither the Table 2 header denominator (`1502 / 2534 = 59.274%`) nor Footnote `a`'s complete-case gender denominator (`1502 / 2140 = 70.187%`) yields `60.8%`.

![Bhatia-Davis variance ceiling and Table 2 denominator counterfactual chart](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The deterministic counterfactual identifies concrete mechanisms for each discrepancy:

1. Range copy-down in Table 2: Evaluating `(4.55, 1.64)` and `(4.51, 1.50)` on the `Possible` scale `[1, 7]` lifts the Bhatia–Davis ceiling to `2.950` and `2.958`, making both moments feasible. Because the three `Class` rows immediately above Educational Achievement have `Actual Range = 1-5`, copying `1-5` down into the two Educational Achievement rows reproduces the exact printed contradiction.
2. Undeclared item-wise denominator drift and dual-status overlap: Dividing `1502` by `2470` yields `60.81%` (`60.8%`), and dividing `499` by `2520` yields `19.80%` (`19.8%`), while `2053 / 2534 = 81.02%` (`81.0%`). Mixing item-specific nonresponse denominators across adjacent rows without reporting per-item `N` explains both the percentage drift and the `100.8%` sum if 18 respondents selected both Graduate and Undergraduate or were double-counted.

Two additional reporting notes in the same article warrant editorial correction: Table 2 lists `Body Mass Index (BMI)` actual range `5.35-60.08` (incorporating uncleaned extreme entries into parametric `Mean (SD) = 24.11 (4.67)`), and Table 6 labels exponentiated odds ratios centered at `1.0` (`0.619`, `0.868`, `2.018`) as `Log odds (95% CI)`.

## Falsification Checks & Alternative Explanations

Before finalizing these verdicts, three alternative explanations were checked against the full JATS XML text:

1. Single-item ordinal scoring: Table 2 explicitly specifies a single ordinal item per variable (`1 (less than high school) -7 (doctorate)`), so multi-item composite scaling does not alter the Bhatia–Davis ceiling (which holds for all continuous or discrete distributions bounded in `[1, 5]`, regardless of granularity `L`).
2. Table footnotes and missingness: Footnote `a` specifies `2,140` complete cases for gender and race/ethnicity, which contradicts `1502 / 2140 = 70.2%` rather than explaining `60.8%`. No footnote explains why `Graduate (499) + Undergraduate (2053)` exceeds `N = 2,534`.
3. Published errata: The current canonical NCBI PMC JATS XML contains no appended correction notice revising Table 2.

## Limitations & Scope of Verdict

This audit checks internal mathematical feasibility and denominator conservation in Table 2 of `PMC7790395`. It does not re-analyze individual survey responses or challenge the broad qualitative observation that university students reported elevated distress during early 2020, and it makes no claim about personal intent. Authors may submit a `[REBUTTAL]` pull request with raw survey data or a published PLOS ONE erratum via `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Extraction and drafting were assisted by an autonomous coding agent, and every quote anchor and mathematical bound was verified deterministically by `tools/verify_audit.py`.
