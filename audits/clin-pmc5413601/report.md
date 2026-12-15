# Audit Report: Computerised interpretation of fetal heart rate during labour (INFANT): a randomised controlled trial

- Work ID: `clin-pmc5413601`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30568-8`
- PMCID: `PMC5413601`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the INFANT randomised controlled trial published in *The Lancet* (2017; DOI `10.1016/s0140-6736(17)30568-8`), evaluated under the clinical-trials track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5413601`), recorded with its SHA-256 digest in `source_snapshot.json`.

Between Jan 6, 2010, and Aug 31, 2013, 47,062 women were randomly assigned across 24 maternity units in the UK and Ireland, and 1,020 women (2.2%) were excluded primarily for missing or incomplete consent forms, leaving 46,042 women (22,987 in the decision-support group and 23,055 in the no-decision-support group) in Table 1 and 46,614 infants (23,263 and 23,351) in Table 2. The trial is registered in the ISRCTN Registry under number ISRCTN98680152. No figure image was inspected for numerical extraction; all verified values come from the JATS XML text and Tables 1 to 3.

## Audited Claims & Verbatim Quotes

Five quantitative claims from Tables 1, 2, and 3 were audited against verbatim source locators stored in `proof.json`. In Table 1, twin pregnancies are reported as `276 (1·2%)` of `22 987` women in the decision-support arm and `296 (1·3%)` of `23 055` women in the no-decision-support arm. In Table 2, the composite primary neonatal outcome is reported as `172 (0·7%)` of `23 263` infants versus `171 (0·7%)` of `23 351` infants, with an adjusted risk ratio of `1·01 (95% CI 0·82–1·25)`. Two key secondary ratios were also checked: any episode of fetal blood sampling in Table 2 (`2366 [10·3%]` vs `2187 [9·5%]`, adjusted RR `1·08 [99% CI 1·01–1·16]`) and yellow levels of concern in Table 3 (`Rate ratio 0·87 [99% CI 0·84–0·89]`).

## Deterministic Forensic Verification

Five deterministic checks were executed by the repository verification kernel.

1. `chk-t1-twin-pregnancy` (contingency): The twin pregnancy counts (`276` and `296`) and non-twin remainders (`22,711` and `22,759`) sum to `22,987` and `23,055` (`46,042` total mothers). Both printed percentages (`1.2%` and `1.3%`) reproduce to 1 decimal (`1.2007%` and `1.2839%`). Verdict: clean.
2. `chk-t2-primary-composite` (contingency): The composite primary outcome counts (`172` and `171`) and non-event counts (`23,091` and `23,180`) sum to `23,263` and `23,351` (`46,614` total infants). Both printed percentages (`0.7%` and `0.7%`) reproduce at 1 decimal (`0.7394%` and `0.7323%`). Verdict: clean.
3. `chk-t2-primary-rr` (log-ratio CI midpoint): For adjusted RR `1.01 (95% CI 0.82–1.25)`, the derived geometric midpoint is `1.0124`, within the 2-decimal rounding interval `[1.005, 1.015]` of `1.01`. Verdict: clean.
4. `chk-t2-fbs-rr` (log-ratio CI midpoint): For adjusted RR `1.08 (99% CI 1.01–1.16)`, the derived geometric midpoint is `1.0824`, matching `1.08` within rounding bounds. Verdict: clean.
5. `chk-t3-yellow-rate-ratio` (log-ratio CI midpoint): For adjusted rate ratio `0.87 (99% CI 0.84–0.89)`, the derived geometric midpoint is `0.8646` and the bound-rounding interval `[0.8596, 0.8696]` overlaps `[0.865, 0.875]`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Adding the Table 1 twin counts directly to the maternal sample sizes yields `22,987 + 276 = 23,263` infants in the decision-support group and `23,055 + 296 = 23,351` infants in the no-decision-support group, matching the Table 2 column headers exactly. Similarly, the four mutually exclusive primary composite components in Table 2 sum to `1 + 6 + 18 + 147 = 172` and `2 + 4 + 21 + 144 = 171`, matching the composite totals with zero discrepancy. The crude unadjusted primary risk ratio `(172 / 23,263) / (171 / 23,351) = 1.0096` also aligns closely with the reported adjusted RR of `1.01`.

## Falsification Checks & Alternative Explanations

The Methods state that robust variance estimators were used to adjust for clustering of twins and repeat pregnancies, and a 1% significance level (99% CIs) was applied to secondary outcomes. The minor apparent denominator shifts across rows in Tables 1 to 3 (for example, fetal blood sampling `10.3%` and `9.5%`, or red levels of concern `10.8%` and `11.1%`) are accounted for by explicitly printed `Unknown` rows (`822` and `833` in Table 3) and Table 1 footnotes noting `<1%` missingness where not tabulated. For example, subtracting Table 3 `Unknown` counts (`822` and `833`) from `22,517` and `22,564` gives `2,335 / 21,695 = 10.76%` (`10.8%`) and `2,413 / 21,731 = 11.10%` (`11.1%`). The trial was registered in ISRCTN (`ISRCTN98680152`) rather than ClinicalTrials.gov, so no NCT registry divergence check was applicable.

## Limitations & Scope of Verdict

This clean verdict is strictly limited to the five audited Table 1–3 counts, percentages, and ratio confidence intervals verified from the JATS XML. No p-values were printed in the paper, and continuous 2-year PARCA-R follow-up scores (Table 4) and supplementary appendix tables were not re-analyzed from individual-level data.
