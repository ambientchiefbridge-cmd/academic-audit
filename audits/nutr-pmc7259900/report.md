# Audit Report: Mortality and pulmonary complications in patients undergoing surgery with perioperative SARS-CoV-2 infection: an international cohort study

- Work ID: `nutr-pmc7259900`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31182-x`
- PMCID: `PMC7259900`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the COVIDSurg Collaborative international cohort study published in The Lancet (DOI `10.1016/s0140-6736(20)31182-x`, PMCID `PMC7259900`), reporting 30-day mortality and pulmonary complications among 1128 surgical patients with perioperative SARS-CoV-2 infection across 235 hospitals in 24 countries. The canonical anchor is the PubMed Central JATS full-text XML (`pmc_pmc7259900`), recorded with its SHA-256 hash in `source_snapshot.json`. Because this is an observational cohort study registered locally as a clinical audit (`CARMS-15986`) without a ClinicalTrials.gov trial entry, no registry record is linked.

The full text contains four tables and five figures. No figure image was digitized, so all audited quantities come directly from the JATS XML tables and Results prose. The Lancet formats decimals with middle dots (`0·83`) and separates rows by outcome availability (`n=1113` for 30-day mortality and `n=1103` for pulmonary complications in Tables 1 to 3).

## Audited Claims & Verbatim Quotes

Five claims were extracted and verified against the JATS XML:

1. Table 1 (`tbl1`) qSOFA score `≥2` pulmonary complications row: `9 (14·8%)` without pulmonary complications and `52 (82·2%)` with pulmonary complications (`Missing: 62` and `37`).
2. Table 3 (`tbl3`) Urology specialty pulmonary complications row: `15 (42·3%)` without pulmonary complications and `20 (57·1%)` with pulmonary complications.
3. Table 3 (`tbl3`) Grade of surgery 30-day mortality row: `Minor 209 (83·6%) 41 (16·4%)`, `Major 607 (72·9%) 226 (27·1%)`, `p=0·00055`.
4. Adjusted 30-day mortality odds ratio for male sex (`sec[@id='cesec90']`): `male sex (OR 1·75 [95% CI 1·28-2·40], p<0·0001)`.
5. Adjusted 30-day mortality odds ratio for emergency surgery (`sec[@id='cesec90']`): `emergency versus elective surgery (1·67 [1·06-2·63], p=0·026)`.

## Deterministic Forensic Verification

Five deterministic checks were executed using the repository kernel:

1. `chk-t1-qsofa-pulm` (`contingency`): Verifies the four qSOFA score rows (`0`, `1`, `≥2`, and `Missing`) against the printed column totals `526` and `577` (`N=1103`). The column counts (`382+73+9+62=526` and `362+126+52+37=577`) reproduce the column totals exactly, establishing that the non-missing integer counts for `qSOFA ≥2` are `9` and `52` (row total `61`). While `9/61 = 14.75%` rounds to `14.8%`, `52/61 = 85.25%` rounds to `85.2%`, not the printed `82.2%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-urology-pulm` (`contingency`): Verifies the Urology pulmonary complications row (`15` and `20`, row total `35`). Across Table 3's Specialty block, all column counts sum to `526` and `577`, confirming the integer counts `15` and `20`. While `20/35 = 57.14%` rounds to `57.1%`, `15/35 = 42.86%` rounds to `42.9%`, not the printed `42.3%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t3-grade-mort` (`contingency`): Verifies Minor (`209`, `41`, total `250`) and Major (`607`, `226`, total `833`) 30-day mortality counts, percentages (`83.6%`, `16.4%`, `72.9%`, `27.1%`), and uncorrected Pearson chi-square p-value (`0.0005553` computed vs `0.00055` printed). Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-male-1-75` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `1.28` and `2.40` as `1.753`, matching the printed `1.75`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-or-emergency-1-67` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): Recomputes the geometric midpoint of `1.06` and `2.63` as `1.670`, matching the printed `1.67`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In both flagged cells, the Table 1 and Table 3 footnotes state that percentages are calculated across rows using non-missing counts within each category. In `chk-t1-qsofa-pulm`, the printed percentages `14.8%` and `82.2%` sum to `97.0%`, leaving a `3.0` percentage-point shortfall. Exhaustive integer-denominator search confirms that no positive integer denominator reproduces `82.2%` for numerator `52` (`52/63 = 82.54%`, `52/64 = 81.25%`). The printed `82.2%` is consistent with a single-digit typographical transposition or misprint from `85.2%` (`52/61`).

In `chk-t3-urology-pulm`, the printed percentages `42.3%` and `57.1%` sum to `99.4%`, leaving a `0.6` percentage-point shortfall. Exhaustive integer-denominator search confirms that no integer denominator reproduces `42.3%` for numerator `15` (`15/35 = 42.86%`, `15/36 = 41.67%`). The printed `42.3%` is consistent with a single-digit typographical misprint from `42.9%` (`15/35`).

## Falsification Checks & Alternative Explanations

Alternative denominators were tested across Tables 1 and 3. For `qSOFA ≥2`, adding missing patients could not yield `63` or `64` without breaking the column totals (`526` and `577`) and would simultaneously make `9/63 = 14.3%` inconsistent with the printed `14.8%`. For `Urology`, the Table 3 Specialty block already includes an explicit `Missing` row (`22` and `6`) that closes both column sums (`526` and `577`), ruling out hidden denominators.

Separately, a minor non-counted text-to-table discrepancy was noted: Results paragraph 1 states `605 (53·6%) of 1128 patients were men and 523 (46·4%) were women` (`605+523=1128`), whereas Table 1 lists `2` patients with ambiguous sex and `4` with missing sex among the `1113` with mortality data, and Results paragraph 12 cites `517` women (`605+517=1122`). Also, the Table 1 footnote prints a stray percent sign in `(n=1113%)`. These notes do not affect the regression models or overall cohort outcomes.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the two verified Table 1 and Table 3 percentage errors (`82.2%` vs `85.2%` for `52/61`, and `42.3%` vs `42.9%` for `15/35`). It does not invalidate the cohort's primary 30-day mortality rate (`23.8%`), overall pulmonary complication rate (`51.2%`), or multilevel logistic regression models. Online appendix tables and figures were outside the JATS XML source snapshot and were not audited.
