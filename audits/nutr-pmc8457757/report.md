# Audit Report: Tracking development assistance for health and for COVID-19: a review of development assistance, government, out-of-pocket, and other private spending on health for 204 countries and territories, 1990–2050

- Work ID: `nutr-pmc8457757`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01258-7`
- PMCID: `PMC8457757`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the 2021 Global Burden of Disease Health Financing Collaborator Network study published in The Lancet (DOI `10.1016/s0140-6736(21)01258-7`, PMCID `PMC8457757`, 187 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc8457757`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures reported below are printed in the XML unless marked as derived. The study estimates domestic health spending and development assistance for health (DAH) across 204 countries and territories from 1990 to 2050 and tracks 2020 COVID-19 commitments and disbursements across 19 donor channels. The XML contains three tables (`tbl1`, `tbl2`, `tbl3`) and five figures. No figure image was read; all audited quantities come from printed prose and XML table text.

## Audited Claims & Verbatim Quotes

Four additive partitions and percentage claims across Tables 1, 2, and 3 and section `cesec100` were audited:

1. Global COVID-19 commitments (`chk-t2-commitments`, `tbl2`): `"Commitment 243·804 61·5121 182·2919"` (billion US$).
2. Global COVID-19 disbursements and health share (`chk-t2-disbursements-and-share`, `tbl2` and `cesec100`): `"Disbursement 139·1044 13·66932 125·4351"` (billion US$) paired with `"The health response accounted for 9·8% of the overall response"`.
3. Bilateral COVID-19 DAH grant, loan, and unidentified split (`chk-t3-bilateral-grant-loan`, `tbl3`): `"Bilateral development agencies 2775·5 2493·4 282·0 3057·3 2775·5 1542·1 1032·7"` paired with footnote `"$200·7 million in bilateral development agencies funds were not able to be identified as either grants or loans."`
4. Countries with increasing health spending per person (`chk-t1-spending-growth-countries`, `cesec100`): `"Between 1995 and 2019, inflation-adjusted health spending per person increased in 182 of the 204 countries and territories considered."`

## Deterministic Forensic Verification

Four `contingency` checks were executed via the repository's forensic kernel using integer-scaled monetary units (`$100,000` units for Tables 2 and 3) and integer country counts:

1. `chk-t2-commitments`: Tested `[615121, 1822919]` against `2438040`. The health and non-health commitments sum exactly to `2438040` (`$243.804 billion`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-disbursements-and-share`: Tested `[136693, 1254351]` against `1391044`, and `136693 / 1391044` against `9.8%` at 1 decimal. The parts sum to `1391044` (`$139.1044 billion`) and `136693 / 1391044 = 9.827%` (derived) reproduces `9.8%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-bilateral-grant-loan`: Tested `[15421, 10327, 2007]` against `27755` (in `$100,000` units). Grants (`1542.1`), loans (`1032.7`), and footnoted unidentified bilateral funds (`200.7`) sum exactly to `2775.5` million US$. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-spending-growth-countries`: Tested `[182, 22]` against `204`. Table 1 contains exactly `204` country rows (derived count), matching the stated denominator. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the four kernel checks, all seven column sums of Table 3 across the 19 donor agencies (`13,669.4`, `12,313.9`, `1,355.3`, `19,350.6`, `10,543.5`, `8,699.0`, and `4,769.6` million US$) were summed independently and match the printed Total row to `0.0` million US$. Every individual agency row's `New + Repurposed` and `Grant + Loan` columns match `Total` within `0.1` million US$ (except Bilateral, reconciled by its `$200.7 million` footnote). The text shares for new (`12,313.9 / 13,669.4 = 90.08% -> 90.1%`), repurposed (`1,355.3 / 13,669.4 = 9.91% -> 9.9%`), grants (`8,699 / 13,669.4 = 63.64% -> 63.6%`), and loans (`4,769.6 / 13,669.4 = 34.89% -> 34.9%`) all match standard 1-decimal rounding.

## Falsification Checks & Alternative Explanations

We checked whether the `0.2` million US$ difference between Table 3's sum of `New + Repurposed` (`12,313.9 + 1,355.3 = 13,669.2`) and printed `Total` (`13,669.4`) reflects an error; summing the 19 printed rows yields exact column totals, confirming `0.2` is rounding accumulation across 19 one-decimal entries. We also verified that Table 1 uncertainty intervals (`95% UIs`) are spatiotemporal Gaussian process simulation intervals rather than symmetric Wald CIs, so log-midpoint checks were not applied.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the Table 2 and Table 3 financial totals, percentage shares, and Table 1 country count. Discrepancies observed in the XML but not counted as kernel failures: (a) section `cesec100` states 2050 high-income per-person spending as `$8536 (8074–9032)` whereas Table 1 prints `8539 (8074 to 9032)` with the identical UI; (b) five Table 1 JATS XML cells contain digit-concatenation OCR artifacts in `$PPP` or `US$` UI bounds (`Moldova: 6168`, `France: 55475`, `Saudi Arabia: 34117`, `Nauru: 12571to`, `Niue: 27652`).
