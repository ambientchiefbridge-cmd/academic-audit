# Audit Report: clin-pmc12066606

## Target Work & Canonical Source Anchors

This audit examines Raeghan L. Mueller, Jake F. Hooper, Jarrod M. Ellingson, Aviva K. Olsavsky, Rachael Rzasa-Lynn, Angela D. Bryan, L. Cinnamon Bidwell, and Kent E. Hutchison, "A preliminary randomized trial of the safety, tolerability, and clinical effects of hemp-derived cannabidiol in alcohol use disorder," Frontiers in Psychiatry 2025;16:1516351 (`DOI: 10.3389/fpsyt.2025.1516351`, `PMCID: PMC12066606`, `PMID: 40357520`, `NCT04873453`, received `2024-10-24`, accepted `2025-03-26`, published `2025-04-28`, editorial turnaround `153 days`, cited `8` times in the catalog snapshot).

One canonical record is pinned by SHA-256 in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc12066606`, `PMC12066606`): SHA-256 `523c43f0b9bd560b44610b93bd3eb26917c15ac88123965dffcf647e166b0ff5`.

Inspection of JATS `<contrib>` and `<author-notes>` tags confirms eight entries with `contrib-type="author"` and one handling editor recorded in `/pmc-articleset/article/front/article-meta/author-notes/fn[1]`, Liana Fattore (`CNR Neuroscience Institute (IN), Italy`), alongside three named reviewers (`Elena Martin-Garcia`, `Kelly Sagar`, and `Francisco Navarrete Rueda`).

## Audited Claims & Verbatim Quotes

Six source-anchored claims in `PMC12066606` were verified verbatim against the canonical JATS XML:

- Check 1 (`chk-icsfc-interaction-p-flip`, `/pmc-articleset/article/body/sec[3]/sec[3]/sec[5]/p`): Results state: "There was a significant linear time-by-condition interaction on the Impaired Control Scale-Failed Control (ICS-FC) (F 4,35 = 2.539, p = .048)".
- Check 2 (`chk-audit-interaction-p-drift`, `/pmc-articleset/article/body/sec[3]/sec[3]/sec[4]/p`): Results state: "There was not a significant time-by-condition interaction on the Alcohol Use Identification Test (AUDIT) (F 4,35 = 1.751, p = .149)."
- Check 3 (`chk-table1-audit-fscbd-grimmer`, `/pmc-articleset/article/body/sec[3]/sec[1]/table-wrap`): Table 1 carries the column header `Characteristic [% or Mean (Standard Deviation)]` across `Full-Spectrum CBD (fsCBD, n=13)`, `Broad-Spectrum CBD (bsCBD, n=15)`, and `Hemp Seed Oil (Placebo, n=16)`, and prints `Baseline AUDIT scores 17.08 (1.51) 18.47 (1.41) 17.06 (1.36)`.
- Check 4 (`chk-table1-pacs-fscbd-grimmer`, `/pmc-articleset/article/body/sec[3]/sec[1]/table-wrap`): Table 1 prints `Baseline PACS scores 12.69 (1.35) 11.8 (1.26) 14.06 (1.22)`.
- Check 5 (`chk-table1-ads-fscbd-clean`, clean control): Table 1 prints `Baseline ADS scores 12.69 (6.06) 13.07 (4.16) 11.44 (4.56)`.
- Check 6 (`chk-blinding-week4-chi2-clean`, clean control): Blinding validity Results (`/pmc-articleset/article/body/sec[3]/sec[2]/sec[4]/p`) report: "Chi-squared tests indicated no relationship between condition assignment and guesses made (correct vs. incorrect) at weeks 4 (chi2 = 3.846, p = .146)".

## Deterministic Forensic Verification

Running `tools/verify_audit.py` confirms four defects across three verdict codes and two reproducing control checks:

- Check 1 (`chk-icsfc-interaction-p-flip`, `nhst`): Evaluating `F(4, 35) = 2.539` yields exact `p = 0.057153`, which exceeds `alpha = 0.05` and crosses the statistical significance threshold opposite to the claimed `p = .048`, verdict `DECISION_P_MISMATCH`.
- Check 2 (`chk-audit-interaction-p-drift`, `nhst`): Evaluating `F(4, 35) = 1.751` yields exact `p = 0.160944` rather than `p = .149` (`abs_p_delta = 0.011944`), verdict `MINOR_NHST_DRIFT`.
- Check 3 (`chk-table1-audit-fscbd-grimmer`, `grimmer`): For integer 10-item AUDIT scores at `n = 13`, `mean = 17.08` and `SD = 1.51` yield `feasible = false` (closest feasible sample SD `1.4979`, delta `0.0121`), verdict `ARITHMETIC_IMPOSSIBILITY`.
- Check 4 (`chk-table1-pacs-fscbd-grimmer`, `grimmer`): For integer 5-item PACS scores at `n = 13`, `mean = 12.69` and `SD = 1.35` yield `feasible = false` (closest feasible sample SD `1.3775`, delta `0.0275`), verdict `ARITHMETIC_IMPOSSIBILITY`.
- Checks 5 and 6 (`REPRODUCED_CLEAN`): Baseline ADS in `fsCBD (n=13)` reproduces cleanly (`12.69 (6.06)`, exact integer witness `sum_y = 165`, `sum_y2 = 2535`, `exact_sd = 6.0606`), as does Week 4 blinding `chi2(2) = 3.846` (`recomputed_p = 0.1462` vs `.146`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two distinct reporting mechanisms explain the verified anomalies with exact numerical precision:

- Denominator degrees of freedom substitution in repeated-measures `F` tests: Across all three time-by-condition interactions printed with `F(4, 35)`, recomputing exact upper-tail probabilities at `df2 = 68` (`2 * 34` observation-level residual degrees of freedom across 3 post-baseline visits) reproduces every printed `p`-value to three decimal places: `ICS-FC` `F(4, 68) = 2.539` gives `p = 0.04769 -> .048`, `AUDIT` `F(4, 68) = 1.751` gives `p = 0.14897 -> .149`, and `PACS` `F(4, 68) = 5.47` gives `p = 0.000705 < .001` (whereas `F(4, 35) = 5.47` gives `p = 0.001576`, contradicting `p < .001`). The text thus paired observation-level `p`-values with subject-level denominator degrees of freedom (`35`).
- Pooled-ANOVA standard errors mislabeled as standard deviations in Table 1: Multiplying each arm's parenthetical dispersion value by `sqrt(n)` across `n = 13, 15, 16` produces a constant pooled SD in six baseline rows (`Age`: `7.14, 7.17, 7.16`; `DPDD`: `1.62, 1.63, 1.64`; `PACS`: `4.87, 4.88, 4.88`; `AUDIT`: `5.44, 5.46, 5.44`; `ICS-FC`: `5.48, 5.50, 5.48`). Those rows therefore printed pooled-ANOVA standard errors (`sigma_pooled / sqrt(n)`) under a column explicitly labeled `Mean (Standard Deviation)`. By contrast, `Baseline ADS scores` printed actual sample SDs (`12.69 (6.06)` and `11.44 (4.56)` both pass GRIMMER cleanly, with `val * sqrt(n)` varying widely across `21.85, 16.11, 18.24`). Two additional factual inconsistencies appear in the same section: Results prose states "The majority of participants in each condition were Female (>90%)" while Table 1 lists `53.33%` Female in `bsCBD` and `81.25%` in `Placebo`; and `Baseline ADS` in `bsCBD` (`13.07 (4.16)`) fails GRIMMER parity at stated `n = 15` (`4.15` or `4.17` feasible), though an unstated single missing ADS response (`n = 14`) would yield `4.1596`, so `bsCBD ADS` was excluded from the confirmed checks.

## Falsification Checks & Alternative Explanations

We ran four adversarial falsification checks:

1. Possible baseline missingness in `fsCBD (n=13)`: For `AUDIT` (`17.08`) and `PACS` (`12.69`), GRIM fails for every integer sample size `1 <= n <= 12` and succeeds uniquely at `n = 13` (`222/13 = 17.0769` and `165/13 = 12.6923`). Zero missing observations occurred in `fsCBD`, so missingness cannot explain the `AUDIT` or `PACS` GRIMMER failures.
2. Table 1 footnotes and SE disclosures: Table 1 contains three footnotes (`a`, `b`, `c`) covering liver enzyme reference ranges, blinding percentages, and capsule compliance; neither the table nor the text states that parenthetical values are standard errors.
3. Alternative F-test parameterizations: Under any valid `F(4, 35)` distribution, `F = 2.539` has a unique upper-tail probability of `0.057153`, regardless of whether the linear mixed model used Kenward-Roger or Satterthwaite estimation (which would alter the printed denominator `df` itself, not the `F(4, 35)` tail area).
4. Clean controls verified: `Baseline ADS` in `fsCBD` (`n=13`) and `Placebo` (`n=16`) pass GRIMMER cleanly, and Week 4 (`chi2 = 3.846, p = .146`) and Week 8 (`chi2 = 1.548, p = .461`) blinding chi-square tests reproduce accurately.

## Limitations & Scope of Verdict

This audit establishes objective numerical inconsistencies strictly from the SHA-256-pinned JATS XML of `PMC12066606`: an `alpha = 0.05` decision flip between printed `F(4, 35) = 2.539` and claimed `p = .048` (`DECISION_P_MISMATCH`), a matching `F(4, 35)` probability drift on `AUDIT` (`MINOR_NHST_DRIFT`), and two `n = 13` GRIMMER impossibilities caused by mislabeling pooled-ANOVA standard errors as standard deviations in Table 1 (`ARITHMETIC_IMPOSSIBILITY`). Participant-level trial records are not publicly deposited, so this audit does not re-estimate the longitudinal mixed-effects models or infer intent.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.
