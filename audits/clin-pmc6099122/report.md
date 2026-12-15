# Audit Report: Oral steroids for resolution of otitis media with effusion in children (OSTRICH): a double-blinded, placebo-controlled randomised trial

- Work ID: `clin-pmc6099122`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31490-9`
- PMCID: `PMC6099122`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the OSTRICH double-blinded, placebo-controlled randomised trial of oral prednisolone for children with otitis media with effusion published in The Lancet (DOI 10.1016/s0140-6736(18)31490-9), registered at ISRCTN (ISRCTN49798431). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc6099122`), recorded with its SHA-256 hash in `source_snapshot.json`.

A total of 389 children were randomly assigned, and 380 were included in the analyses (`187` placebo, `193` oral steroid). Primary 5-week audiometry was assessed in 180 placebo and 183 oral steroid participants. No figures or supplementary appendix files were examined.

## Audited Claims & Verbatim Quotes

Six deterministic checks target Table 2 baseline sex counts (`109 [57%]` boys and `84 [43%]` girls of `193`), Table 2 symptom duration (`22 [12%]` of `192`), Table 4 otoscopic middle ear effusion proportions (`90/154 [59%]` and `152/168 [91%]`), Table 3 primary 5-week acceptable hearing (`73/183 [40%]` vs `59/180 [33%]`; `aOR 1.36 [0.88 to 2.11]; p=0.16`), and Table 2 continuous baseline balance across four variables. Verbatim locators are stored in `proof.json`.

## Deterministic Forensic Verification

1. `chk-t2-sex-by-arm` (`contingency`): In the oral steroid group (`n=193`), `109` boys and `84` girls sum to `193` with no missing data. Exact percentages are `109/193 = 56.48%` (rounds to `56%`, printed `57%`) and `84/193 = 43.52%` (rounds to `44%`, printed `43%`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-duration-oral-steroid` (`contingency`): With `1` missing response (`193 - 1 = 192`; `19 + 22 + 20 + 131 = 192`), the 6 to <9 month category prints `22 (12%)`, whereas `22/192 = 11.46%` (rounds to `11%`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t4-effusion-proportions` (`contingency`): Table 4 prints `90/154 (59%)` at 6 months in the oral steroid group and `152/168 (91%)` at 5 weeks in the placebo group. Exact proportions are `90/154 = 58.44%` (rounds to `58%`) and `152/168 = 90.48%` (rounds to `90%`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t3-primary-hearing` (`contingency`): Primary 5-week acceptable hearing counts (`59/180 [33%]` vs `73/183 [40%]`) reproduce cleanly at zero decimals. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-primary-aor` (`table_ratio_and_subgroup`): Primary `aOR 1.36` (`0.88 to 2.11`) yields geometric midpoint `1.363` and implied Wald p `0.167` (printed `0.16`). Verdict: REPRODUCED_CLEAN.
6. `chk-t2-carlisle` (`baseline_carlisle`): Across age, height, weight, and overall baseline dB HL, correlation-adjusted Stouffer Z is `1.594` (`p=0.111`), consistent with random allocation. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four Table 2 and Table 4 percentage discrepancies lie within `0.02` to `0.06` percentage points below the `0.5%` rounding threshold (`56.48%`, `11.46%`, `58.44%`, `90.48%`) or above it (`43.52%`). For sex (`56.48%` and `43.52%`) and duration (`10% + 11% + 10% + 68% = 99%`), forcing category percentages to sum to `100%` explains a 1-point shift, but the two binary middle ear effusion rows in Table 4 (`90/154 [59%]` and `152/168 [91%]`) have no complementary category printed in the table and still exceed exact nearest-integer rounding.

## Falsification Checks & Alternative Explanations

Could unprinted missingness alter the denominators for Table 2 sex or Table 4 middle ear effusion? For Table 2 sex, `109 + 84 = 193`, which equals the full group size, and Table 2 explicitly includes `Data missing` rows on items with missing observations. For Table 4 middle ear effusion, the fractions `90/154` and `152/168` print their exact denominators directly inside the cells. Two additional typographical issues were noted in Table 4 without being counted: the footnote swaps 6-month (`166` vs `174`) and 12-month (`162` vs `170`) arm sizes relative to the `Audiometry resolution` denominators, and `Psychological functioning` (`0.71 [0.26 to 2.00]`) carries footnote `††` (squared transformation) rather than `‡‡` (adjusted odds ratio).

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests on the three integer-percentage rounding mismatches in Tables 2 and 4. The primary 5-week hearing analysis, Table 3 relative risk (`RR 1.21 [0.92-1.60]`), Table 5 adverse event counts (`24` and `27` total events), Table 6 health-care costs, and baseline Carlisle balance all remain intact.
