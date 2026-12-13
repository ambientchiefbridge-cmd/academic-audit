# Audit Report: Inclusive Biology Curriculum Interventions can Reduce High School Students' Bioessentialist Beliefs.

- Work ID: `educ-pmc13229122`
- Track: `education-policy`
- DOI: `10.1187/cbe.25-09-0207`
- PMCID: `PMC13229122`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

- `pmc_pmc13229122` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13229122&retmode=xml` (SHA-256: `d04a1a74a157865c9b7dc08091d929923e18f7de7206e4c013b6ea32d8d53b05`)

Blake, Ewa, and Eckles (2026) report a quasi-experimental, longitudinal, mixed-methods evaluation of four gender and sexual diversity (GSD)-inclusive high school biology activities implemented in spring 2024 and spring 2025 across classroom and online (Prolific, age 18) cohorts, with a 4-to-6-month follow-up in fall 2025. The manuscript was received 2025-09-16, accepted 2026-04-17 (213-day turnaround), and published 2026-06-01 in *CBE—Life Sciences Education* (handling editor: Sarah Eddy). Quantitative survey scales analyzed in JMP Student Edition 19.01 using generalized linear mixed models (GLMM), Wilcoxon signed-rank tests, and Kruskal-Wallis tests included two 8-item 7-point HABS subscales (normative behavior, alpha = 0.84; essential, binary sex and gender, alpha = 0.92), the 9-item 6-point Transphobia scale (alpha = 0.93), and a 13-item 7-point Gender/Sex diversity affirmation subscale (alpha = 0.97), after excluding the 11-item STEM-CIS interest scale due to poor confirmatory factor analysis fit. Out of 318 collected surveys (93 classroom, 225 online), 127 paired pre- and post-surveys (15 classroom, 112 online), 45 follow-up surveys, and 10 interviews (2 classroom, 8 online) were retained for primary analysis, whereas Table 5 lists `N = 128`.

## Audited Claims & Verbatim Quotes

1. **Table 5 interaction contrast (`Time * LGBTQIA Pre-Post*No-Yes` on `Heteronormative beliefs: essential, binary sex and gender`, `chk-1`)**:
   - Table 5 (`.//table-wrap[@id='T6']`): `"interaction. Parameter estimates ( E ) and standard errors ( SE ) are listed for each effect with significance denoted by * ( p < 0.05 ). N = 128"`
   - Table 5 row (`Fixed: Time * LGBTQIA Pre-Post*No-Yes`, `.//table-wrap[@id='T6']`): `"1.228* 0.446 -0.105 0.288 -0.692 0.396 Fixed: Time * LGBTQIA Pre-Post*No-Yes -0.420* 0.156 0.137* 0.209 0.002 0.135 -0.070 0.186"`
   - Supporting text (`.//body`): `"-0.389 ± 0.09s.e., as compared with LGBTQIA+ students who had a mean change in scores of -0.252 ± 0.159s.e. For students who were LGBTQIA+, this reduction in heteronormative, essential, binary sex"`

2. **Table 2A sociodemographic percentages (`Transgender`, `chk-2`)**:
   - Table 2A (`.//table-wrap[@id='T2']`): `"LGBTQ+ family Transgender Intersex n % n % n % n % Yes 23 18 59 47 8 6 0 0 No 99 78 59 47 114 90 118 93 Maybe 5 4 7 6 2 4 3 2"`
   - Sample size statement (`.//body`): `"This resulted in an ultimate sample size of 127 completed pre- and post-survey pairs from 15 classroom-based participants and 112 online participants."`
   - Optional demographics note (`.//body`): `"Participants also completed optional demographic questions on race, gender, and LGBTQIA+ identity."`

3. **Verified clean control tests (`chk-3` to `chk-6`)**:
   - Main pre-post F-test (`chk-3`, `.//body`): `"to post for the Heteronormative beliefs: essential, binary sex and gender scale ( F 1,126 = 24.6; p < 0.0001)."`
   - Main pre-post F-test (`chk-4`, `.//body`): `"survey scores from pre to post for the Gender/sex diversity affirmation scale ( F 1,125.2 = 21.1; p < 0.0001)."`
   - Table 5 normative behavior interaction (`chk-5`, `.//table-wrap[@id='T6']`): `"Fixed: Time * LGBTQIA Pre-Post*No-Yes -0.420* 0.156"`
   - Presurvey Kruskal-Wallis test (`chk-6`, `.//body`): `"Heteronormative beliefs: normative behavior scale, (χ 2 = 18.2; p = 0.0001)"`

## Deterministic Forensic Verification

All six checks in `proof.json` were evaluated through the deterministic forensic kernel (`tools/forensics/stat_consistency.py`):

- **`chk-1` (`nhst`, `DECISION_P_MISMATCH`)**: In Table 5, the `Time * LGBTQIA Pre-Post*No-Yes` interaction contrast for *Heteronormative beliefs: essential, binary sex and gender* reports `E = 0.137*` and `SE = 0.209`, where the asterisk denotes `p < 0.05`. Recomputing the Wald/t-statistic yields `t = 0.137 / 0.209 = 0.655502`. Evaluated against a Student-t distribution with `df = 124` (based on `N = 128` across 3 identity groups and 2 timepoints), the exact two-sided p-value is `p = 0.513359` (`p = 0.512144` under normal approximation; `p = 0.256679` one-sided). This crosses the stated `alpha = 0.05` threshold in the opposite direction of the significance asterisk.
- **`chk-2` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In Table 2A (`N = 127`), the *Transgender* column reports `Yes = 8 (6%)`, `No = 114 (90%)`, and `Maybe = 2 (4%)`, summing to `124` non-missing responses (3 omitted). Against the stated cohort denominator `127`, `2 / 127 = 1.5748%` (rounds to `2%`), and against the non-missing denominator `124`, `2 / 124 = 1.6129%` (also rounds to `2%`, while `114 / 124 = 91.94%`). The reported `4%` figure diverges from exact arithmetic conservation.
- **`chk-3` (`nhst`, `REPRODUCED_CLEAN`)**: Exact `F(1, 126) = 24.6` yields `p = 2.23e-06 < 0.0001`, with `df2 = 127 - 1 = 126` matching `N = 127` and Table 3 `E = 0.407`, `SE = 0.082` (`t^2 = 24.64`).
- **`chk-4` (`nhst`, `REPRODUCED_CLEAN`)**: Exact `F(1, 125.2) = 21.1` yields `p = 1.047e-05 < 0.0001`, matching Table 3 `E = -0.330`, `SE = 0.072` (`t^2 = 21.01`).
- **`chk-5` (`nhst`, `REPRODUCED_CLEAN`)**: In the same Table 5 row as `chk-1`, the `Normative behavior` contrast `E = -0.420*`, `SE = 0.156` gives `t = -2.6923`, `p = 0.00808 < 0.05`, confirming the asterisk.
- **`chk-6` (`nhst`, `REPRODUCED_CLEAN`)**: Across three LGBTQIA+ response levels (`df = 2`), `chi2 = 18.2` yields `p = 0.000112`, matching the reported `p = 0.0001` within 4-decimal rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, the point estimate `E = 0.137` is independently confirmed by Section 13 of the main text, which reports a mean pre-to-post change of `-0.389 ± 0.09s.e.` for straight (`No`) students and `-0.252 ± 0.159s.e.` for LGBTQIA+ (`Yes`) students: reversing sign to `Pre - Post`, `0.389 - 0.252 = +0.137`. Likewise, across all four columns of Table 5, the standard error of `Time*LGBTQIA[Pre-Post*No-Yes]` scales consistently at `1.106` to `1.116` times the `Time[Pre-Post]` standard error (`0.156/0.141`, `0.209/0.188`, `0.135/0.121`, `0.186/0.167`), confirming that neither `0.137` nor `0.209` is a localized transcription typo. Reproducing `p < 0.05` (`|t| >= 1.9793` at `df = 124`) would require an interaction contrast of at least `|E| >= 0.4136` at `SE = 0.209` (more than triple the observed `0.137`), or `SE <= 0.0692` at `E = 0.137`. Substantively, while straight students' within-group pre-post shift reached statistical significance and LGBTQIA+ students' shift did not, the direct difference-in-differences contrast (`0.137 ± 0.209`, 95% CI `[-0.277, +0.551]`) is consistent with zero difference in slope between the two groups.

For `chk-2`, reproducing `4%` at `N = 127` or `124` requires `n = 5` (`5/127 = 3.94%`, `5/124 = 4.03%`). Holding `n = 2` fixed, `2 / D` rounds to `4%` (`[3.5%, 4.5%)`) only for integer denominators `D` between `45` and `57`, which is incompatible with `No = 114` and `N = 127`. Because `6% + 90% = 96%` and `3 / 127 = 2.36%` participants left the Transgender item blank, the `4%` entry equals `100% - 6% - 90%` (absorbing the 3 omitted responses into `Maybe`, or mirroring the adjacent `LGBTQ+ Maybe` cell `n = 5, 4%`).

## Falsification Checks & Alternative Explanations

We tested benign explanations before classifying either anomaly:

1. **Could the Table 5 asterisk represent the omnibus 2-df `Time * LGBTQIA` F-test rather than the single-parameter t-test?** Refuted directly by Column 1 (*Normative behavior*) of Table 5: in that column, `Time * LGBTQIA Pre-Post*Maybe-Yes` (`E = -0.188`, `SE = 0.333`, `t = -0.565`, `p = 0.573`) has **no** asterisk, whereas `Pre-Post*No-Yes` (`E = -0.420*`, `SE = 0.156`, `t = -2.692`, `p = 0.008`) **has** an asterisk. Thus asterisks denote individual parameter contrasts, not omnibus interaction F-tests. (The 2-df omnibus F-test in Column 2 was driven by the `Maybe-Yes` term `E = 1.228*`, `SE = 0.446`, `p = 0.0068`, representing `N = 5` students from whom the authors explicitly hesitated to draw conclusions.)
2. **Could one-tailed testing or rounding explain `chk-1`?** No. One-tailed `p = 0.2567` remains above `0.05` by a factor of five, and worst-case 3-decimal rounding (`0.1375 / 0.2085 = 0.6595`) yields two-sided `p = 0.5108`.
3. **Could missingness or alternative denominators explain `chk-2`?** No. Neither `N = 127` (`1.57%`) nor non-missing `n = 124` (`1.61%`) rounds to `4%`.
4. **Additional secondary consistency checks (not classified as defects)**:
   - In Table 4 (`N = 45`), the caption states `* (p < 0.0001)`, yet `Fixed: Time Post-Pre` marks `E = -0.563*` (`SE = 0.153`, `t = -3.680`, `p = 0.0004` at `df = 88`) and `E = 0.549*` (`SE = 0.183`, `t = 3.000`, `p = 0.0035`) with `*`, while `Random: ID = 2.745` (`SE = 0.640`, `p < 0.0001`) and `Intercept = 3.160` (`SE = 0.278`, `p < 0.0001`) omit `*`. This pattern matches a caption carryover from Table 3 where `*` in Table 4 actually tracked `p < 0.05` (or `0.01`).
   - Section 11 reports `mean change = -0.633 ± 0.41s.e.` for `N = 4` interviewees on an 8-item scale (`4 * 8 = 32`, where `-20/32 = -0.625` and `-21/32 = -0.656`). Because the Methods explicitly retained surveys with skipped items and coded `"I don't understand the question"` as missing before averaging per respondent, an effective item count such as `30` (`-19/30 = -0.6333`) reproduces `-0.633` cleanly.
   - Supplemental Table 1 CFA RMSEA values (`0.111` to `0.200`) slightly exceed unweighted standard-ML RMSEA (`0.092` to `0.176`), consistent with the disclosed robust maximum-likelihood estimation.

## Limitations & Scope of Verdict

This audit verified the canonical JATS XML record (`PMC13229122`, SHA-256 `d04a1a74a157865c9b7dc08091d929923e18f7de7206e4c013b6ea32d8d53b05`) alongside deterministic checks of all main-text NHST statistics, Wilcoxon signed-rank statistics, Table 2A–5 parameter and margin entries, and benign-explanation checks against the published supplemental PDF (`cbe-25-ar22-s001.pdf`). Raw participant-level survey microdata and JMP analysis scripts were not deposited in the canonical record, preventing exact re-execution of the GLMM models or resolution of the `N = 128` (Table 5) versus `N = 127` (Methods and Tables 2A–3) sample-size discrepancy. All verified main pre-post intervention effects (`F(1,126) = 24.6`, `F(1,125.2) = 21.1`), baseline Kruskal-Wallis group differences, and Wilcoxon signed-rank tests reproduced cleanly; confirmed discrepancies are confined to the Table 5 `Time * LGBTQIA[Pre-Post*No-Yes]` significance flag on the essential/binary scale (`chk-1`) and the Table 2A `Transgender Maybe` percentage (`chk-2`).
