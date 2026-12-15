# Audit Report: Acute respiratory distress syndrome

- Work ID: `nutr-pmc7138018`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)00578-x`
- PMCID: `PMC7138018`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is *The Lancet* Seminar on acute respiratory distress syndrome by Sweeney and McAuley (2016; DOI `10.1016/s0140-6736(16)00578-x`), classified in the catalog under `nutrition-epi`. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc7138018`), recorded with its SHA-256 digest in `source_snapshot.json`.

As a clinical review article (`review-article`), the paper presents one qualitative diagnostic-criteria table (comparing Murray, AECC, Ferguson, and Berlin ARDS definitions) and summarizes quantitative results from published randomized trials and observational cohorts rather than analyzing an original patient-level dataset.

## Audited Claims & Verbatim Quotes

Four reported relative effect sizes with 95% confidence intervals and p-values were audited from the review text via verbatim locators stored in `proof.json`:

1. Risk factors (IMPROVE trial): `relative risk [RR] 0·40, 95% CI 0·24 to 0·68; p=0·001`.
2. Diagnosis and monitoring (Nuckton et al.): `odds ratio 1·45, 95 % CI 1·15–1·83; p=0·002`.
3. Conventional mechanical ventilation (Amato et al. driving pressure): `RR 1·41, 95% CI 1·31–1·51; p<0·001`.
4. Prone positioning (PROSEVA trial): `p<0·001; HR 0·44, 95% CI 0·29–0·67`.

## Deterministic Forensic Verification

Four deterministic `table_ratio_and_subgroup` (`log_ratio_ci_midpoint`) checks were run through the verification kernel.

1. `chk-improve-major-comp-rr`: For `RR 0.40 (95% CI 0.24–0.68; p=0.001)`, the geometric midpoint is `0.4040`, within rounding bounds of `0.40`, and implied Wald `p=0.0007` agrees with `p=0.001`. Verdict: clean.
2. `chk-dead-space-or`: For `OR 1.45 (95% CI 1.15–1.83; p=0.002)`, the geometric midpoint is `1.4507`, matching `1.45`, and implied Wald `p=0.0018` agrees with `p=0.002`. Verdict: clean.
3. `chk-driving-pressure-rr`: For `RR 1.41 (95% CI 1.31–1.51; p<0.001)`, the geometric midpoint is `1.4064`, matching `1.41`, and implied Wald `p<0.001`. Verdict: clean.
4. `chk-proseva-prone-hr`: For `HR 0.44 (95% CI 0.29–0.67; p<0.001)`, the geometric midpoint is `0.4408`, matching `0.44`, and implied Wald `p<0.001`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Across the four audited clinical trial effect sizes, the log-scale midpoints lie within `0.0008` to `0.0040` of the printed 2-decimal point estimates (`0.4040` vs `0.40`, `1.4507` vs `1.45`, `1.4064` vs `1.41`, `0.4408` vs `0.44`), and all four p-values agree with the 95% confidence intervals under standard Wald inference. Additional quoted ratios in the review, including `RR 0·29 (0·14–0·61)` and BALTI-2 `RR 1·47 (1·03–2·08)`, likewise show consistent log-scale midpoints (`0.2922` and `1.4637`).

## Falsification Checks & Alternative Explanations

In the Extracorporeal life support section, the review quotes the 2009 CESAR trial (Peek et al., ref 114) as `(63% vs 47%; RR 0·69, 95% CI 0·05–0·97; p=0·03)`. The geometric midpoint of `(0.05, 0.97)` is `0.2202`, which is inconsistent with `0.69`. However, inspection of the cited primary publication (Peek et al., *The Lancet* 2009) confirms that the primary report itself printed `0·69; 95% CI 0·05–0·97, p=0·03` (an apparent typographical error in the 2009 source for `0.49–0.97`, whose geometric midpoint is `0.6894`). Because Sweeney and McAuley quoted their cited source verbatim rather than introducing a calculation error, this item is recorded as an uncounted primary-source propagation rather than a defect in the review.

## Limitations & Scope of Verdict

This clean verdict is limited to the four audited effect-size and confidence-interval quotes in the review text. As a narrative Seminar without original raw datasets or quantitative tables, primary-source accuracy across all 152 cited references was not audited individually.
