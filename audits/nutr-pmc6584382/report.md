# Audit Report: Risk of HIV transmission through condomless sex in serodifferent gay couples with the HIV-positive partner taking suppressive antiretroviral therapy (PARTNER): final results of a multicentre, prospective, observational study

- Work ID: `nutr-pmc6584382`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30418-0`
- PMCID: `PMC6584382`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper reports final results of the PARTNER2 prospective multicentre observational study across 75 clinical sites in 14 European countries (`972` gay serodifferent couples enrolled; `782` couples contributing `1593` eligible couple-years of follow-up [CYFU] and `76 088` condomless anal sex acts). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6584382`, SHA-256 recorded in `source_snapshot.json`). As an observational cohort study, it carries no clinical trial registration identifier. All verified values come from Tables 1 and 2, Methods, Results, and Discussion; no values were extracted from Figure 1-3 images.

## Audited Claims & Verbatim Quotes

Four sets of printed claims were anchored verbatim from `pmc_pmc6584382`:

1. Table 1 baseline ethnicity distribution across HIV-positive (`n=765` respondents) and HIV-negative (`n=767` respondents) partners: `"White 674/765 (88%) 686/767 (89%) Black 10/765 (1%) 9/767 (1%) Asian 14/765 (2%) 14/767 (2%) Other 67/765 (9%) 58/767 (8%)"`.
2. Table 1 baseline education distribution (`n=762` and `n=760` respondents): `"High school or less 143/762 (19%) 144/760 (19%) Vocational education 191/762 (25%) 176/760 (23%) College or university 428/762 (56%) 440/760 (58%)"`.
3. Table 2 follow-up non-prescription drug injection (`n=779` and `n=775` respondents): `"Injected non-prescription drugs Yes 42/779 (5%) 28/775 (4%) No 737/779 (95%) 747/775 (96%)"`.
4. Discussion expected transmissions without antiretroviral therapy: `"approximately 472 transmissions (95% CI 83-714) would have been expected"`.

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-ethnicity` (`contingency`): Counts sum exactly to `765` and `767`, and all eight printed percentages (`88%`, `1%`, `2%`, `9%`, `89%`, `1%`, `2%`, `8%`) reproduce at zero decimals.
2. `chk-t1-education` (`contingency`): Counts sum exactly to `762` and `760`, and all six printed percentages (`19%`, `25%`, `56%`, `19%`, `23%`, `58%`) reproduce at zero decimals.
3. `chk-t2-injected-drugs` (`contingency`): Counts sum exactly to `779` and `775`, and all four printed percentages (`5%`, `95%`, `4%`, `96%`) reproduce at zero decimals.
4. `chk-disc-expected-transmissions` (`regression_consistency`): Point expectation `472` lies inside `[83, 714]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also independently verified the exact Poisson upper `95%` confidence limits across the study's zero-transmission endpoints using `-ln(0.025) / CYFU * 100`: for PARTNER2 overall (`1593` eligible CYFU), `-ln(0.025)/15.93 = 0.2316`, matching printed `0.23` per `100` CYFU (`100/0.23 = 434.8`, printed `435` years); for PARTNER1 gay couples (`439` CYFU), `0.8403` matches `0.84`; for PARTNER1 heterosexual couples (`799` CYFU), `0.4617` matches `0.46`; for Opposites Attract (`232` CYFU), `1.5900` matches `1.59`; and for STI episodes in HIV-negative partners (`116` CYFU), `3.180` compares closely with `3.17` (consistent with unrounded CYFU near `116.4`). All remaining integer participant rows across Tables 1 and 2 (`17` variables total) summed exactly to their denominators with zero percentage mismatches.

## Falsification Checks & Alternative Explanations

In Table 2, the categorical `CYFU with reported frequency of condomless sex per month` rows sum to `1592` (HIV-positive) and `1594` (HIV-negative) against the `1593` denominator. Table 2 Footnote `§` explicitly discloses this: `"Note numerators and percentages do not add up to 1593 and 100%, respectively, because of rounding."` Because CYFU sums across intervals are continuous person-years rounded to integers, a `+-1` CYFU sum difference is expected and properly disclosed.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1 and Table 2 respondent counts and percentages, the Discussion expected-transmission interval, and the exact Poisson upper 95% confidence bounds for zero-transmission rates. Individual longitudinal visit records, sexual-act diaries, and phylogenetic `pol`/`env` sequence alignments were not re-executed.
