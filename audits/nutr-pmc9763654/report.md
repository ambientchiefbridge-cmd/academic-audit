# Audit Report: Global mortality associated with 33 bacterial pathogens in 2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc9763654`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)02185-7`
- PMCID: `PMC9763654`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the GBD 2019 bacterial pathogens systematic analysis published in The Lancet (DOI 10.1016/s0140-6736(22)02185-7; PMCID PMC9763654; 2780 citations in OpenAlex). Using 343 million individual records or isolates across 11 361 study-location-years, the study estimates all-age deaths and age-standardised mortality rates associated with 33 bacterial genera or species across 11 infectious syndromes and 204 countries and territories in 2019. The canonical source anchor is the NCBI PMC JATS full text (`pmc_pmc9763654`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registry record applies to this observational disease-burden analysis.

The JATS XML contains one large table (`tbl1`, death counts and age-standardised mortality rates for all 33 pathogens across all 11 syndromes and each syndrome column) and five figures. No figure image was read, and all audited quantities are printed in the JATS XML text and Table 1.

## Audited Claims & Verbatim Quotes

Two sets of Table 1 (`tbl1`) and Results (`cesec110`) quantities were audited. First, Table 1 reports all-age death counts for *Staphylococcus aureus* (`532 000` in lower respiratory infections [LRI]; `299 000` in bloodstream infections) and *Escherichia coli* (`181 000` in LRI; `242 000` in bloodstream infections), while Results state "13·7 million (95% UI 10·9–17·1) infection-related deaths globally, with 7·7 million (5·7–10·2) deaths associated with the 33 bacterial pathogens" and "56·2% (52·1–60·1) of all infection-related deaths for that year." Second, Table 1 reports death counts for *Streptococcus pneumoniae* (`653 000` in LRI; `125 000` in bloodstream infections) and *Klebsiella pneumoniae* (`276 000` in LRI; `265 000` in bloodstream infections), while Results state that the five leading pathogens (*S aureus*, *E coli*, *S pneumoniae*, *K pneumoniae*, and *Pseudomonas aeruginosa*) "were associated with 30·9% (28·6–33·1) of all infection-related deaths".

## Deterministic Forensic Verification

Two `contingency` checks were run against the JATS XML:

1. `chk-t1-sa-ec-and-global-share` (`REPRODUCED_CLEAN`). Counts `[[532000, 299000], [181000, 242000]]` conserve row margins (`831 000` and `423 000`) and column margins (`713 000` and `541 000`), and `7.7 million / 13.7 million` equals `56.204%`, matching the printed `56.2%` at one decimal place.
2. `chk-t1-sp-kp-and-top5-share` (`REPRODUCED_CLEAN`). Counts `[[653000, 125000], [276000, 265000]]` conserve row margins (`778 000` and `541 000`) and column margins (`929 000` and `390 000`). Summing the `All 11 infectious syndromes` column of Table 1 for the top five pathogens (`1 105 000 + 950 000 + 829 000 + 790 000 + 559 000`) yields `4 233 000`, which divided by `13 700 000` equals `30.898%`, matching the printed `30.9%` at one decimal place.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the two counted checks, all 33 pathogen rows in Table 1 were summed externally across the 11 syndrome columns and across all 33 pathogens. Every single pathogen row's 11-syndrome sum agrees with its printed `All 11 infectious syndromes` total within less than 5% (with minor differences attributable to 3-significant-digit rounding and suppressed small cells marked `..`). Summing the `All 11 infectious syndromes` column across all 33 pathogens yields `7 701 700`, matching the printed `7.7 million` global total.

## Falsification Checks & Alternative Explanations

Sensitivity to 3-significant-digit rounding explains minor one-tenth-percent differences in secondary shares computed from printed rounded integers: for instance, `4 233 000 / 7 701 700 = 54.96%` versus the printed draw-based share `54.9%` (`52.9–56.9`), and `653 000 / 829 000 = 78.77%` versus `78.9%` (`73.3–83.3`). Because GBD uncertainty bounds are Bayesian posterior `95% UI`s computed at the draw level (Methods note `95% UI`; one Results sentence prints `95% CI` for `S pneumoniae` `653 000 [553 000–777 000]`), symmetric Wald CI midpoint checks were not applied. Leading-pathogen country counts (`111 + 69 + 20 = 200` of `204` countries) also satisfy the 204-country ceiling.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic and count-percentage consistency across Table 1 and Results in the JATS XML. It does not inspect the underlying 343 million surveillance records or re-estimate the three-stage GBD pathogen attribution models or appendix tables. Within that scope, all audited counts and global shares reproduce cleanly under `REPRODUCED_CLEAN`.
