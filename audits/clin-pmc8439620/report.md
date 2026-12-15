# Audit Report: A cluster randomised trial of the impact of a policy of daily testing for contacts of COVID-19 cases on attendance and COVID-19 transmission in English secondary schools and colleges

- Work ID: `clin-pmc8439620`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01908-5`
- PMCID: `PMC8439620`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the cluster-randomised controlled trial by Young and colleagues evaluating daily lateral flow device (LFD) contact testing versus 10-day home self-isolation across 201 English secondary schools and further education colleges (The Lancet 2021; DOI `10.1016/s0140-6736(21)01908-5`). The canonical source anchor is the full-text JATS XML retrieved from PubMed Central (`pmc_pmc8439620`), hashed and recorded in `source_snapshot.json`. The Abstract reports prospective registration with the ISRCTN registry (`ISRCTN18100261`); no ClinicalTrials.gov JSON record exists because the trial registered in ISRCTN.

Values cited below are as printed in the JATS XML unless marked derived. Across 201 randomly assigned schools (99 control, 102 intervention), student demographic data covered 102 859 control students and 111 693 intervention students, and staff demographic data covered 11 798 control staff and 12 229 intervention staff. In the intervention arm, Table 3 analyses daily contact testing participation among 5763 school-based contacts (`n=3331` did not participate; `n=2432` participated).

## Audited Claims & Verbatim Quotes

Four deterministic checks were run across the Abstract, Results, Table 2, Table 3, and Table 4:

1. **Intervention contact participation percentage (`chk-participation-pct-42-4`)**: The Abstract reads "2432 (42·4%) of 5763 intervention group contacts participated in daily contact testing." Results read "2432 (42·4%) of 5763 contacts participated, with differing rates by school (figure 2C)." Table 3 prints `Did not participate (n=3331)` and `Participated (n=2432)`, and the Discussion repeats `42·4%`.
2. **Table 2 student sex distribution (`chk-t2-student-sex`)**: Female `49 502 (48·1%)` and `58 148 (52·1%)`, Male `53 356 (51·9%)` and `53 545 (47·9%)`, Missing data `1 (<0·1%)` and `0`.
3. **Table 4 coprimary symptomatic PCR-confirmed infection (`chk-t4-symptomatic-pcr-airr`)**: Intention-to-treat aIRR `0·96` (`95% CI 0·75–1·22`, `p=0·72`).
4. **Table 4 coprimary COVID-19-related absence (`chk-t4-covid-absence-airr`)**: Intention-to-treat aIRR `0·80` (`95% CI 0·54–1·19`, `p=0·27`).

## Deterministic Forensic Verification

1. **`chk-participation-pct-42-4` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: The row counts `2432` (participated) and `3331` (did not participate) sum exactly to `5763`, matching the Table 3 title and column totals. However, `2432 / 5763 = 0.4220024` (`42.2%` to one decimal place), not `42.4%`. Both round-half-up and round-half-even produce `42.2%`, leaving a `0.20` percentage-point discrepancy repeated across the Abstract, Results, and Discussion.
2. **`chk-t2-student-sex` (`contingency` -> `REPRODUCED_CLEAN`)**: Student sex counts sum to `102 859` (control) and `111 693` (intervention), and all four printed 1-decimal percentages (`48.1%`, `51.9%`, `52.1%`, `47.9%`) reproduce exactly.
3. **`chk-t4-symptomatic-pcr-airr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.75` and `1.22` is `0.9566`, whose bound-rounding interval overlaps `0.96`, and the implied Wald p value is `0.742` (consistent with `p=0.72` given quasi-Poisson dispersion).
4. **`chk-t4-covid-absence-airr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.54` and `1.19` is `0.8016` (rounding to `0.80`), and the implied Wald p value is `0.268` (matching `p=0.27`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To obtain `42.4%` with numerator `2432` at one decimal place, the denominator would need to fall between `5730` and `5742` (for example, `2432 / 5736 = 42.399%`, matching a digit transposition between `5763` and `5736`), or with denominator `5763` the numerator would need to lie between `2441` and `2446`. Neither `5736` nor `2443` appears anywhere in the text or Table 3, where `3331 + 2432 = 5763` holds across every demographic breakdown. Independent checks of all 19 Poisson regression rate ratios and p values in Table 3 and all 7 endpoint ratios in Table 4 confirm exact log-scale symmetry and p-value consistency.

## Falsification Checks & Alternative Explanations

We inspected Table 3 footnotes and Methods for any weighting, imputation, or exclusion of contacts from the `42.4%` figure. Table 3 footnotes explain that week 10 participation was lower because testing could extend beyond study end and that participant age was omitted from the multivariable model for collinearity with participant type; no subset exclusion from `5763` is described. The school-level unweighted median participation rate is reported separately as `63% (IQR 40-79)` across 59 schools, confirming `42.4%` refers to the pooled contact proportion `2432 / 5763`.

Two minor non-defect observations were noted but not flagged: (a) in Results, LFD specificity is printed as `3164 (99·93%) of 3166`, where `3164/3166 = 99.9368%` is consistent with truncation rather than rounding to `99.94%`, and (b) in Table 3, week 4 univariable 95% CI lower bound is printed without a middle dot as `060–1·02`.

## Limitations & Scope of Verdict

This audit inspected only the canonical PubMed Central JATS XML (`pmc_pmc8439620`); supplementary appendix pages (`pp 1-102`) and individual-level trial datasets were not examined. The `FINDING_CONFIRMED` verdict applies strictly to the repeated arithmetic mismatch `2432 (42·4%) of 5763` (exact `42.2%`). All audited Table 1-2 counts, Table 3 regression estimates, and Table 4 coprimary and secondary endpoints reproduce cleanly, leaving the trial's non-inferiority conclusion unaffected.
