# Audit Report: Global, regional, and national comparative risk assessment of 79 behavioural, environmental and occupational, and metabolic risks or clusters of risks, 1990-2015: a systematic analysis for the Global Burden of Disease Study 2015

- Work ID: `nutr-pmc5388856`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)31679-8`
- PMCID: `PMC5388856`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GBD 2015 Risk Factors Collaborators systematic analysis (The Lancet, 2016; DOI `10.1016/s0140-6736(16)31679-8`), which quantifies exposure trends and attributable mortality and DALYs across 195 countries for 79 risks from 1990 to 2015. The canonical source anchor in `source_snapshot.json` is the PubMed Central JATS XML (`pmc_pmc5388856`), verified by SHA-256 digest.

The JATS XML contains four tables (`tbl1`–`tbl4`) and seven figure entries. All audited quantities are printed directly in Table 3 (`tbl3`, Global age-standardised summary exposure values for 1990, 2005, and 2015) and the Estimation process section (`cesec70`).

## Audited Claims & Verbatim Quotes

Methods (`cesec70`) states: `Where percentage change is reported (with 95% UIs), we computed it on the basis of the point estimates being compared.` Table 3 (`tbl3`) reports 61 risk-factor rows by sex across 1990, 2005, and 2015 together with percentage changes for `1990–2005`, `2005–15`, and `1990–2015`.

Four `2005–15` percentage-change entries and two comparator entries in `tbl3` were anchored to exact verbatim rows:

1. `Unsafe sanitation` (men, 2005–15): `−26·5 (−23·5 to −18·5)*`, with 2005 SEV `42·6` and 2015 SEV `33·7`.
2. `Childhood underweight` (men, 2005–15): `−30·0 (−26·5 to −20·1)*`, with 2005 SEV `11·3` and 2015 SEV `8·7`.
3. `Occupational exposure to benzene` (women, 2005–15): `22·7 (28·2 to 30·8)*`, with 2005 SEV `0·9` and 2015 SEV `1·2`.
4. `Occupational exposure to diesel engine exhaust` (women, 2005–15): `24·7 (30·9 to 35·3)*`, with 2005 SEV `2·7` and 2015 SEV `3·5`.
5. Comparator `Unsafe sanitation` (men, 1990–2005): `−22·6 (−24·0 to −20·9)*`.
6. Comparator `Unsafe sanitation` (men, 1990–2015): `−38·8 (−41·0 to −36·6)*`.

## Deterministic Forensic Verification

Six deterministic `regression_consistency` containment checks were run on Table 3:

1. `chk-t3-unsafe-sanitation-men-05-15`: Point estimate `-26.5` falls outside `[-23.5, -18.5]` by 3.0 percentage points. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.
2. `chk-t3-childhood-underweight-men-05-15`: Point estimate `-30.0` falls outside `[-26.5, -20.1]` by 3.5 percentage points. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.
3. `chk-t3-benzene-women-05-15`: Point estimate `22.7` falls outside `[28.2, 30.8]` by 5.5 percentage points. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.
4. `chk-t3-diesel-women-05-15`: Point estimate `24.7` falls outside `[30.9, 35.3]` by 6.2 percentage points. Verdict: REGRESSION_CI_STAT_IMPOSSIBILITY.
5. `chk-t3-unsafe-sanitation-men-90-05`: Point estimate `-22.6` lies inside `[-24.0, -20.9]`. Verdict: REPRODUCED_CLEAN.
6. `chk-t3-unsafe-sanitation-men-90-15`: Point estimate `-38.8` lies inside `[-41.0, -36.6]`. Verdict: REPRODUCED_CLEAN.

Across the full Table 3 scan (360 percentage-change cells), 21 cells in the `2005–15` column place the point estimate strictly outside its own 95% UI, while 0 cells in `1990–2005` or `1990–2015` do so.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputing both formulas from the printed 2005 and 2015 SEV columns reveals the exact computational mechanism. For every checked row in `2005–15`, the standard baseline percentage change `(SEV_2015 - SEV_2005) / SEV_2005` lies inside the printed 95% UI (for example, `(33.7 - 42.6) / 42.6 = -20.9%` inside `[-23.5, -18.5]`, and `(8.7 - 11.3) / 11.3 = -23.0%` inside `[-26.5, -20.1]`). By contrast, dividing by the 2015 endpoint `(SEV_2015 - SEV_2005) / SEV_2015` yields `-26.4%` for unsafe sanitation and `-29.9%` for childhood underweight, matching the printed `-26.5` and `-30.0`. For positive trends (`benzene` women `22.7%`, `diesel` women `24.7%`), inverting `r_rev = r_true / (1 + r_true)` recovers `29.4%` (inside `28.2–30.8`) and `32.8%` (inside `30.9–35.3`). Even in `Vitamin A deficiency` (men), where both 1990 and 2005 SEVs equal `32.4%` and 2015 equals `28.4%`, `1990–2015` prints `-12.4%` (`(28.4-32.4)/32.4`) while `2005–15` prints `-13.8%` (`(28.4-32.4)/28.4`).

## Falsification Checks & Alternative Explanations

We tested whether asymmetric Bayesian posterior distributions could place a mean estimate outside its 2.5th–97.5th percentile interval. That explanation is falsified because `cesec70` explicitly specifies that percentage-change point estimates are computed from the ratio of the point estimates being compared, and because `(SEV_2015 - SEV_2005) / SEV_2015` algebraically reproduces the printed `2005–15` column across both negative declines (making percentages more negative than the UI lower bound) and positive increases (shrinking percentages below the UI lower bound), while `1990–2005` and `1990–2015` match baseline division. We also scanned all 3,398 point-and-UI cells in Table 4; zero fell outside their 95% UI.

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict applies specifically to the `2005–15` SEV percentage-change point estimates in Table 3 (`tbl3`). As noted in `what_still_stands`, all Table 4 attributable mortality and DALY estimates, all 1990–2005 and 1990–2015 Table 3 trends, and the headline 2015 GBD risk rankings are unaffected. External supplementary appendices (`mmc1.pdf`, `mmc2.pdf`) were not audited.
