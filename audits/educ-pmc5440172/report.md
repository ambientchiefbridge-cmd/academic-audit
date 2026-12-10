# Audit Report: Each to Their Own CURE: Faculty Who Teach Course-Based Undergraduate Research Experiences Report Why You Too Should Teach a CURE

- Work ID: `educ-pmc5440172`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v18i2.1260`
- PMCID: `PMC5440172`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

- `pmc_pmc5440172` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5440172&retmode=xml` (SHA-256: `d2a0eba758bbbeb7e2c7c14286d6347bb11fb5fb189c793cfc1f00b7a6ca1f18`)

Shortlidge, Bangera, and Brownell (2017) interviewed 61 undergraduate biology faculty members teaching course-based undergraduate research experiences (CUREs) across two mutually exclusive categories: 39 faculty who developed an independent CURE and 22 faculty who implemented a pre-developed network CURE. Each participant answered three open-ended focal questions about motivations (Table 2, `n = 61`), realized benefits (Table 3, `n = 61`), and colleague pitches (Table 4, `n = 58`, comprising 37 developers and 21 implementers). Responses were coded into binary presence indicators across four categories crossing tangible versus intangible outcomes with student-centered versus faculty-centered focus (Table 1). According to JATS editorial metadata, the manuscript was received on 2016-10-28, accepted on 2017-02-17, and published on 2017-05-26 (112-day editorial turnaround; `work_meta` lists `2017-04-01`). All audited claims trace directly to the canonical JATS XML record `pmc_pmc5440172`.

## Audited Claims & Verbatim Quotes

- Cohort partition (`n = 61`, Results):
  > "Results are presented from interviews with 61 faculty members who either developed an independent CURE ( n = 39) or implemented a network CURE ( n = 22)."
- Table 2, Faculty Motivations (`Develop`, `Implement`, `Overall`, and footnotes):
  > "Student-Centered Faculty-Centered All Tangible Student-Centered Faculty-Centered All Intangible Develop n = 39 15 20 28 13 18 29 % 38 a 51 a 72 b 33 46 74 Implement n = 22 3 5 8 7 14 16 % 14 a 23 a 36 b 31 64 72 Overall"
  > "13 18 29 % 38 a 51 a 72 b 33 46 74 Implement n = 22 3 5 8 7 14 16 % 14 a 23 a 36 b 31 64 72 Overall n = 61 18 25 36 30 32 45 % 30 41 59 33 52 74 a p ≤ 0.05. b p ≤ 0.01. Statistical differences are specific to the difference"
- Table 3, Realized Benefits (`Develop` and `Implement` counts and footnotes):
  > "Student-Centered Faculty-Centered All Tangible Student-Centered Faculty-Centered All Intangible Develop n = 39 0 25 25 5 31 31 % 0 64 b 64 b 13 a 79 79 Implement n = 22 0 5 5 8 19 21 % 0 23 b 23 b 36 a 86 95 Overall n"
  > "Overall n = 61 0 30 30 13 50 52 % 0 49 49 21 82 85 a Indicates p ≤ 0.05. b Indicates p ≤ 0.003."
- Table 4, Colleague Pitches (`n = 58`):
  > "Student-Centered Faculty-Centered All Tangible Student-Centered Faculty-Centered All Intangible Develop n = 37 7 12 16 7 20 25 % 19 32 43 19 54 68 Implement n = 21 4 5 9 4 12 13 % 19 24 43 19 57 62 Overall n =58 11 17"
- Figure 1b and Results `t`-test on tangible-to-intangible statement ratios (`n = 61`):
  > "Participants who developed CUREs tangible:intangible ratios are significantly higher ( t = 2.36, p = 0.02; n = 61) than those who implemented pre-developed CUREs."
  > "T -tests indicate significant differences between the mean ratios of tangible to intangible statements made by participants who develop CUREs (1.1 ± 0.16 SEM) and those who implement pre-developed CUREs (0.49 ± 0.15 SEM; t = 2.36; p = 0.03; n = 61; Fig. 1b)."

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` were executed against the canonical JATS XML using the verification kernel (`stat_consistency.py`).

1. **`chk-1` (`contingency`, Table 2 Intangible Student-Centered -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Using `table = [[13, 26], [7, 15]]` (`Develop n = 39`, `Implement n = 22`, `stated_subject_n = 61`), the kernel computes column totals `[20, 41]` and `grand_total = 61`. Table 2 prints an Overall count of `30` (`reported_col_totals = [30]`) alongside an Overall share of `33%`. Two arithmetic conservation failures follow: first, `13 + 7 = 20` differs from `30` by `+10` respondents (`+50%` relative discrepancy); second, `30 / 61 = 49.18%` contradicts the printed `33%` in the row directly below (`16.18` percentage-point gap). In the same Table 2 `Implement` row (`n = 22`), `7 / 22 = 31.82%` is printed as `31%` rather than rounded `32%` (and `16 / 22 = 72.73%` in `All Intangible` is printed as `72%` rather than `73%`).
2. **`chk-2` (`contingency`, Table 2 All Tangible -> `REPRODUCED_CLEAN`)**: `table = [[28, 11], [8, 14]]` conserves all subgroup and overall totals (`28 + 8 = 36`, `72%`, `36%`, `59%`). Recomputed p-values are `fisher_exact_2sided = 0.013709` and `chi2_uncorrected = 0.006884` (`chi2 = 7.3029`), consistent with Table 2 footnote `b` (`p <= 0.01`) within rounding tolerance.
3. **`chk-3` (`contingency`, Table 3 Tangible Faculty-Centered -> `REPRODUCED_CLEAN`)**: `table = [[25, 14], [5, 17]]` conserves all totals (`25 + 5 = 30`, `64%`, `23%`, `49%`), and two-tailed Fisher's exact test returns `p = 0.003044`, matching Table 3 footnote `b` (`p <= 0.003`).
4. **`chk-4` (`contingency`, Table 4 All Intangible -> `REPRODUCED_CLEAN`)**: `table = [[25, 12], [13, 8]]` (`n = 58`) conserves `25 + 13 = 38` and percentages `68%`, `62%`, and `66%`. Across all 18 columns of Tables 2–4, every column except Table 2 Intangible Student-Centered sums exactly (`Develop + Implement = Overall`).
5. **`chk-5` (`nhst`, Figure 1b `t`-test -> `REPRODUCED_CLEAN`)**: For `t = 2.36` and `df1 = 59` (`n = 61`, 2 groups), the exact two-tailed p-value is `0.021602`, matching Figure 1b (`p = 0.02`). Note that the Results text prints `p = 0.03` for the same `t = 2.36` (`|0.0216 - 0.03| = 0.0084`, within the same `p < 0.05` decision), and in Table 3 Intangible Student-Centered (`[[5, 34], [8, 14]]`), two-tailed Fisher's exact test yields `p = 0.049593` (matching Table 3 footnote `a`, `p <= 0.05`), whereas Figure 2 and Results text report `p = 0.03` (matching uncorrected Pearson chi-square `p = 0.031071` or one-tailed Fisher `p = 0.035253`). A Results paragraph also cites `Table 3, Fig. 2` when summarizing motivations (`p = 0.01`, which appears in Table 2 rather than Table 3).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under exact integer conservation for mutually exclusive subgroups of sizes `39` and `22` summing to `61`, the Table 2 Intangible Student-Centered overall count must equal `13 + 7 = 20`. Dividing `20` by `61` yields `32.79%`, which rounds to `33%`—the exact percentage printed in Table 2 directly beneath `30`. Conversely, for `30` to be the true overall count out of `61` respondents, the overall percentage would be `49.18%` (`49%`) and the two subgroup counts would need to increase by `+10` total respondents (for example, `23` of `39` developers or `17` of `22` implementers), both ruled out by the printed `13` (`33%`) and `7` (`31%`) subgroup cells. The pair `(30, 33%)` therefore points to a single-digit typographical substitution of `30` for `20` during table assembly. Sensitivity testing shows zero inferential impact: Fisher's exact test for Table 2 Intangible Student-Centered (`[[13, 26], [7, 15]]`, `p = 1.000`) uses only the two subgroup rows and never reads the Overall total.

## Falsification Checks & Alternative Explanations

Before classifying `chk-1` as `CONTINGENCY_MARGIN_IMPOSSIBILITY`, two benign explanations were tested and ruled out against the canonical text:

1. **Missing-data or subgroup-overlap footnote (`table_footnotes_checked = true`)**: All Table 2 footnotes were checked (`"Statistical differences are specific to the difference between those teaching each CURE type (develop or implement) at each category"`). No footnote states that additional uncategorized respondents were included in the `Overall` row or that respondents could belong to both `Develop` and `Implement`. Methods and Results explicitly define the two CURE types as mutually exclusive (`39 + 22 = 61`).
2. **Alternative denominator or cross-table transposition**: Checking all 47 percentage cells in Tables 2–4 shows that 45 cells follow standard nearest-integer rounding (`0.5` ULP), while only two cells in Table 2's `Implement` row (`7/22 = 31.82% -> 31%` and `16/22 = 72.73% -> 72%`) reflect integer truncation by 1 percentage point. No row or column in Table 3 (`5 + 8 = 13`) or Table 4 (`7 + 4 = 11`) sums to `30` for Intangible Student-Centered statements.

## Limitations & Scope of Verdict

This audit examined the canonical JATS XML full text (`pmc_pmc5440172`) and published statistical tables (`statistical_tables`: Tables 2–4 and inline NHST statistics). Unexamined layers include the supplemental PDF (`JMBE-18-29-s001.pdf`, Appendices 1–3), raw interview transcripts and qualitative coding spreadsheets (not publicly deposited), pixel-level digitization of Figures 1–3, reference-by-reference citation verification, and competing-interest or textual-overlap screening. Within that scope, the confirmed finding is strictly a descriptive arithmetic discrepancy in one Overall cell of Table 2 (`30` printed for `20`, inconsistent with its accompanying `33%` share), alongside two 1-point integer-truncation percentages in the same table and minor cross-text p-value/table-reference reporting differences. None of these discrepancies overturn the study's statistical hypothesis tests or substantive qualitative conclusions.
