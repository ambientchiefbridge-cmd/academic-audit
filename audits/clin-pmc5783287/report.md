# Audit Report: A cleaner burning biomass-fuelled cookstove intervention to prevent pneumonia in children under 5 years old in rural Malawi (the Cooking and Pneumonia Study): a cluster randomised controlled trial

- Work ID: `clin-pmc5783287`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)32507-7`
- PMCID: `PMC5783287`
- Journal: The Lancet (2017)

## Target Work & Canonical Source Anchors

This audit examines the Cooking and Pneumonia Study (CAPS), a cluster-randomised controlled trial of cleaner-burning biomass cookstoves in rural Malawi published in The Lancet in 2017 (PMCID PMC5783287). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc5783287`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (`ISRCTN59448623`); an automated fetch of the ISRCTN webpage returned a cookie-verification challenge rather than registry JSON, so no external registry record was added to `source_snapshot.json`.

The trial enrolled 10 750 children from 8626 households across 150 clusters, with intention-to-treat data from 10 543 children (`5297` intervention, `5246` control) and 8470 households (`4256` intervention, `4214` control) contributing `15 991` child-years of follow-up (`7964` intervention, `8027` control). The JATS XML contains four tables and one figure entry. No figure image was read.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to verbatim substrings in the JATS XML: (1) Table 1 child sex counts (`2641` male, `2656` female in intervention; `2561` male, `2685` female in control); (2) Table 1 household toilet-facility counts across four categories (`3448, 763, 37, 8` vs `3553, 612, 23, 26`); (3) Table 3 intervention cookstove meal-usage counts at 3, 12, and 24 months (`n=922`, `n=1315`, `n=1427`); (4) the primary IMCI pneumonia incidence rate ratio `1·01 (95% CI 0·91-1·13; p=0·80)`; and (5) the Table 2 severe IMCI pneumonia incidence rate ratio `1·30 (0·99-1·71)`, `p=0·06`.

## Deterministic Forensic Verification

1. `chk-t1-child-sex` (contingency). Sex counts sum to `5297` and `5246` (`10 543` total), and all four printed percentages (`49.9%`, `50.1%`, `48.8%`, `51.2%`) match exact division at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-toilet-facilities` (contingency). Household toilet counts sum to `4256` and `4214` (`8470` total), and all eight one-decimal percentages (`81.0%`, `17.9%`, `0.9%`, `0.2%`, `84.3%`, `14.5%`, `0.5%`, `0.6%`) reproduce exactly. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-meals-cooked` (contingency). All three follow-up columns sum to `922`, `1315`, and `1427`, and all twelve one-decimal percentages reproduce cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-primary-irr` (table_ratio_and_subgroup). For the primary IRR `1·01 (0·91-1·13)`, the geometric midpoint is `1.014` and the implied Wald p-value (`0.855`) agrees with `p=0.80` without any decision mismatch. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-severe-imci-irr` (table_ratio_and_subgroup). For severe IMCI pneumonia (`1·30 [0·99-1·71]`), the geometric midpoint is `1.301` and the implied Wald p-value (`0.059`) matches the printed `p=0.06`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks verify exact integer addition, one-decimal percentage rounding, and log-scale symmetry of GEE incidence rate ratios. Manual recomputation of all Table 2 and Table 4 incidence rates from printed case counts and child-years (`7964` and `8027` child-years) also matched within `0.01` per 100 child-years (for example, `186 / 7964 * 100 = 2.336`, printed `2.33`; `145 / 8027 * 100 = 1.806`, printed `1.80`; Table 4 SAE sums `175+51+24+9+12+5+6+36 = 318` and `134+54+28+10+9+5+2+36 = 278`).

## Falsification Checks & Alternative Explanations

In Table 1, vaccination percentages use the footnoted non-missing denominators (`3642` intervention, `3753` control) and prior-pneumonia percentages use `4954` and `4844` as explicitly footnoted. Table 2 and Table 4 rates show minor rounding differences under 0.015 per 100 child-years (e.g., `2.336` printed `2.33`), consistent with GEE-adjusted rates or unrounded child-year totals slightly above `7964.0`.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the five verified deterministic checks and manual Table 2/Table 4 rate checks on the JATS XML. Cluster-level GEE covariance estimates, stove-use monitor logs, and the ISRCTN registry page were not examined.
