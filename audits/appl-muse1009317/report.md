# Audit Report: What Does the Infection Fatality Rate Really Measure?

- Work ID: `appl-muse1009317`
- Track: `applied-econ`
- Venue: Observational Studies, Vol. 12, Issue 3, 2026, pp. 363–372
- External link: `https://muse.jhu.edu/article/1009317`

## Target Work & Canonical Source Anchors

This audit evaluates Ivan Korolev (2026), *What Does the Infection Fatality Rate Really Measure?*, accepted July 15, 2026 in *Observational Studies* (`12.3:363-372`). The article is a 10-page theoretical note applying the Rubin potential-outcomes framework (assuming SUTVA, conditional unconfoundedness given discrete covariates `X_i` in `{x_1, ..., x_G}`, and positive group infection probabilities) to relate the infection fatality rate (IFR) to CATE, ATE, ATT, and excess mortality, followed by two synthetic two-group numerical examples (Tables 1 and 2).

Because the published paper is hosted on Project MUSE under `CC BY-NC-ND 4.0` behind an interactive verification gate, neither the PDF binary nor the full text is redistributed in this repository. Instead, `source_snapshot.json` anchors the article as a linked external source:

- `muse_1009317` (`linked_external_source`): `https://muse.jhu.edu/article/1009317`

## Audited Claims & Verbatim Quotes

- Table 1 (Population Composition, p. 368): `"when the virus spreads primarily among younger individuals, the IFR equals 0.231% in the younger population but 0.280% in the older population. When the virus spreads primarily among older individuals, the IFR rises to 0.429% and 0.520%"` (`muse_1009317`).
- Table 2 (Selection into Infection, pp. 368–369): `"Despite being less lethal than virus B, virus A has an IFR of 0.250%. By contrast, virus B has an IFR of 0.225%. ... the aggregate IFR increases from 0.225% to 0.233%"` (`muse_1009317`).
- Algebraic equivalence and scaling invariance (pp. 366–367): `"Comparing equations (10) and (7), the IFR coincides with the ATT when pg(0) = 0 for all groups with positive infection probability."` and `"the IFR remains unchanged because the scaling factor cancels out in equation (10)."` (`muse_1009317`).

## Deterministic Forensic Verification

- Check `chk-1` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): `repro_table1.py` evaluates Eq. (10) in exact rational arithmetic (`fractions.Fraction`) for `p_young(1) = 0.002`, `p_old(1) = 0.006`, younger (`alpha_young = 0.75`) vs. older (`alpha_young = 0.50`) populations, and young-skewing (`q = 0.40, 0.10`) vs. old-skewing (`q = 0.10, 0.40`) infection patterns. The exact values are `3/1300 = 0.230769%` (`0.231%`), `3/700 = 0.428571%` (`0.429%`), `7/2500 = 0.280000%` (`0.280%`), and `13/2500 = 0.520000%` (`0.520%`), matching Table 1 with zero rounding discrepancy.
- Check `chk-2` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): `repro_table2.py` evaluates Eqs. (7), (8), and (10) under `alpha_young = 0.75, alpha_old = 0.25` and `p(0) = 0`. Virus A yields `IFR = 1/400 = 0.250000%` (`0.250%`) and excess deaths `1/2000 = 0.050000%` (`0.050%`); Virus B yields `IFR = 9/4000 = 0.225000%` (`0.225%`) and excess deaths `9/10000 = 0.090000%` (`0.090%`); vaccinated Virus B yields `IFR = 7/3000 = 0.233333%` (`0.233%`) and excess deaths `21/160000 = 0.013125%` (`0.013%`), matching all six Table 2 entries cleanly.
- Check `chk-3` (`reexecution_sandbox`, `REPRODUCED_CLEAN`): `repro_identities.py` checks Equations (6)–(14) across 50 randomized multi-group configurations (`G = 2..10`), confirming zero algebraic residual (`max_algebraic_residual < 1e-12`) for `ATT * P(D = 1) = sum((p_g(1) - p_g(0)) * q_g * alpha_g)`, `ATT = IFR` when `p_g(0) = 0`, and uniform scaling invariance under `q'_g = c * q_g`.
- Citation integrity checks: all four reference DOIs (`10.1111/j.0006-341X.2002.00021.x`, `10.15585/mmwr.mm7014e2`, `10.1162/003465304323023651`, and `10.1257/jel.47.1.5`) resolved via Crossref with matching titles, years, and page ranges, and both World Health Organization URLs returned HTTP 200.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No mathematical discrepancy exists to explain via a counterfactual defect mechanism. The numerical paradoxes in Tables 1 and 2 follow directly from Eq. (10), which expresses the IFR as a ratio of infection-weighted mortality probabilities `p_g(1) * q_g * alpha_g` normalized by `sum(q_g * alpha_g)`. Shifting relative infection weights `q_g` toward older groups with higher `p_g(1)` raises the aggregate IFR even when within-group conditional lethality falls (as in the Virus B vaccination row, where IFR rises from `0.225%` to `0.233%` while excess deaths drop from `0.090%` to `0.013%`).

## Falsification Checks & Alternative Explanations

Beyond algebraic checks, line-by-line reading identified minor production and prose items that do not alter any theorem or table entry:
1. Reference year typo on p. 370: the WHO (2020a) entry prints `"Published August 4, 2000"` instead of August 4, 2020 (the linked WHO page confirms 2020).
2. Unmatched delimiter in Appendix A (p. 371, Eq. 12, lines 4–5): both numerators open an extra `(` after the summation sign (`sum (P(Y_i(j)=1|X_i=x_g) P(D_i=1|X_i=x_g) P(X_i=x_g)`).
3. Reference formatting slips on p. 370: Rubin (1974) lists starting page `688` rather than `688-701`, and Sekhon (2009) prints unformatted numeric month `"9 2009"`.
4. Implicit monotonicity in Eq. (8) (p. 365): describing `ATT * P(D_i = 1)` as `"individuals who die after becoming infected but would not have died otherwise"` requires no infection-prevented deaths (`Y_i(1) >= Y_i(0)`), otherwise Eq. (8) represents net excess mortality.

## Limitations & Scope of Verdict

This is a theoretical paper with no empirical dataset, and full article text is not mirrored locally under the repository's redistribution rules. All verification relies on deterministic algebraic re-execution and cross-checking of published equations, synthetic tables, and external DOI/URL metadata.
