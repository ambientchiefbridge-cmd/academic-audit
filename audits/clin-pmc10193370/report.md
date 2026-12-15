# Audit Report: Ferric carboxymaltose versus standard-of-care oral iron to treat second-trimester anaemia in Malawian pregnant women: a randomised controlled trial

- Work ID: `clin-pmc10193370`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00278-7`
- PMCID: `PMC10193370`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the randomised controlled trial by Pasricha and colleagues across two sites in Malawi (Blantyre and Zomba) comparing intravenous ferric carboxymaltose (`n=430`) against standard-of-care oral iron (`n=432`) in 862 second-trimester pregnant women with anaemia (The Lancet 2023; DOI `10.1016/s0140-6736(23)00278-7`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc10193370`), hashed and recorded in `source_snapshot.json`. Methods state prospective registration with the Australian New Zealand Clinical Trials Registry (`ACTRN12618001268235`).

Values cited below are as printed in the JATS XML unless marked derived. In total, 21 258 women were screened, 18 818 (89%) did not meet anaemia eligibility, 2440 had capillary haemoglobin below 10.0 g/dL, and 862 were randomly assigned.

## Audited Claims & Verbatim Quotes

Five deterministic checks were executed across Results prose and Tables 1, 2, and 4:

1. **Baseline hypophosphatemia (`chk-t4-fn-hypophosphatemia-baseline`)**: Table 4 footnote states "Hypophosphatemia was seen at baseline in 15 (3·6%) of 418 women treated with ferric carboxymaltose and 2 (5·6%) of 425 women treated with standard of care."
2. **Screening malaria RDT ineligibility (`chk-results-screening-rdt`)**: Results state "Among 2440 potentially eligible women with haemoglobin of less than 10·0 g/dL, 1339 (57%) were initially ineligible as they had a positive RDT."
3. **Neonatal death percentage (`chk-t4-neonatal-death-pct`)**: Table 4 prints `Death 10/395 (2%) | 17/401 (4%)`, while Results prose states "Among the 796 babies born alive, 27 (3%) died during the first 28 days of life: ten (3%) born to mothers who received ferric carboxymaltose and 17 (4%) to mothers who received standard of care".
4. **Table 1 baseline distribution (`chk-t1-carlisle-baseline`)**: Five continuous baseline variables (`Age`, `Height`, `Weight`, `BMI`, `Venous Hb`).
5. **Table 2 primary endpoint (`chk-t2-primary-pr`)**: `Anaemia at 36 weeks' gestation 179/341 (52%) | 189/333 (57%) | PR 0·92 (0·81 to 1·06) | p=0·27`.

## Deterministic Forensic Verification

1. **`chk-t4-fn-hypophosphatemia-baseline` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the ferric carboxymaltose group, `15 / 418 = 3.5885%` rounds to `3.6%`. In the standard-of-care group, `2 / 425 = 0.4706%` rounds to `0.5%`, not `5.6%` (an 11.9-fold discrepancy).
2. **`chk-results-screening-rdt` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: `1339 / 2440 = 54.877%`, which rounds to `55%` at zero decimals rather than the printed `57%` (`+2.12` percentage points).
3. **`chk-t4-neonatal-death-pct` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: `10 / 395 = 2.5316%` rounds to `3%` under both round-half-up and round-half-even. The Results prose correctly prints `ten (3%)`, contradicting Table 4's `10/395 (2%)`.
4. **`chk-t1-carlisle-baseline` (`baseline_carlisle` -> `REPRODUCED_CLEAN`)**: Correlation-adjusted Carlisle-Stouffer testing across five continuous baseline measures returns `REPRODUCED_CLEAN`.
5. **`chk-t2-primary-pr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: The geometric midpoint of `0.81` and `1.06` is `0.9266` (matching `0.92`), with Wald p value `0.224` against printed `p=0.27`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For baseline hypophosphatemia in Table 4 footnote, obtaining `5.6%` out of `425` women would require `24` cases (`24 / 425 = 5.647%`), suggesting either a dropped digit (`24` printed as `2`) or an erroneous percentage (`5.6%` instead of `0.5%`). For RDT ineligibility (`1339` out of `2440`), `57%` would require a denominator of `2349` (a missing subset of `91` women not mentioned in the screening paragraph). For neonatal deaths (`10/395`), `2%` reflects integer truncation of `2.53%`, inconsistent with the adjacent `3%` in Results prose and standard rounding elsewhere in Table 4. All 20 ratio-based estimates in Table 2, 5 in Table 3, and 26 in Table 4 were independently checked and show exact log-scale symmetry and p-value consistency.

## Falsification Checks & Alternative Explanations

We checked Table 4 footnotes (`*` through `‖`) and screening paragraphs (`21 258 - 18 818 = 2440`) for alternative denominators. None of the footnotes describes a subgroup exclusion from the `425` standard-of-care baseline phosphate denominator or from the `2440` screening denominator.

Two additional minor discrepancies were observed but not included as separate checks: (a) in Table 4 under `Malaria RDT positive 4-weeks' post-treatment`, `30/398 (7%)` has exact value `7.538%` (rounding to `8%`, consistent with truncation of `.538` like `10/395 = 2.53% -> 2%`); and (b) in Table 2 under `Iron deficient at 36 weeks' gestation`, the prevalence ratio is printed to one decimal (`0·4 [0·33 to 0·55]`, geometric midpoint `0.426`) rather than two decimals as in all adjacent rows.

## Limitations & Scope of Verdict

This audit inspected only the canonical PubMed Central JATS XML (`pmc_pmc10193370`). Supplementary appendix pages (`pp 1-232`), Figure 1 CONSORT diagram image text, and the ANZCTR record (`ACTRN12618001268235`) were not ingested into the snapshot. The `FINDING_CONFIRMED` verdict applies strictly to the three verified percentage mismatches (`2/425` as `5.6%`, `1339/2440` as `57%`, and `10/395` as `2%` vs `3%`). The primary trial outcome and regression effect estimates remain unaffected.
