# Audit Report: Seroprevalence and humoral immune durability of anti-SARS-CoV-2 antibodies in Wuhan, China: a longitudinal, population-level, cross-sectional study

- Work ID: `nutr-pmc7972311`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00238-5`
- PMCID: `PMC7972311`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the longitudinal population-level seroprevalence study of 9,542 residents from 3,556 households across 13 districts in Wuhan, China, published in The Lancet (DOI 10.1016/s0140-6736(21)00238-5). The canonical source anchor is the PubMed Central JATS full text (`pmc_pmc7972311`), recorded with its SHA-256 hash in `source_snapshot.json`. No clinical trial registration applies to this observational population survey.

The JATS XML includes three tables (Table 1, Table 2, and Table 3) and four figure entries. No figure image or supplementary PDF (`appendix 2`) was parsed for numeric extraction; every verification check rests strictly on the printed JATS tables and text.

## Audited Claims & Verbatim Quotes

Four contingency tables from Tables 1, 2, and 3 were audited deterministically: the Table 1 baseline family-size stratification (`n = 9,542`), the Table 2 baseline IgM breakdown (`n = 532`), the Table 2 second follow-up IgA breakdown (`n = 454`), and the Table 3 longitudinal neutralising-antibody seroconversion row (`n = 335`).

In Table 1, the overall baseline row reads "Overall 9542 (100%) 532/9542 (5·6%)", while the family-size rows read "1 816 (8·6%) 64/816 (7·8%)", "2-3 4839 (50·7%) 288/4839 (6·0%)", and "≥4 3887 (40·7%) 128/3887 (3·3%)".

In Table 2, the baseline rows read "Baseline (n=532) 532 (100%) 84 (15·8%) 69 (13·0%) 212 (39·8%)" followed by confirmed (`n = 30`, IgM `2 [6·7%]`), symptomatic (`n = 65`, IgM `3 [4·6%]`), and asymptomatic (`n = 437`, IgM `63 [14·4%]`) with `p = 0·051`. At second follow-up (`n = 454`), the IgA column reads "16 (3·5%)" overall alongside confirmed (`n = 29`, `0`), symptomatic (`n = 63`, `0`), and asymptomatic (`n = 362`, `18 [5·0%]`) with `p = 0·092`. In Table 3, the total row reads "Total (n=335) 141 (42·1%) 143 (42·7%) 154 (46·0%) 0·55".

## Deterministic Forensic Verification

1. `chk-t1-family-size-margins` (contingency). The three family-size strata sum to `816 + 4839 + 3887 = 9542` participants (`100%` of the analysable population), yet the pan-immunoglobulin-positive counts sum to `64 + 288 + 128 = 480`, missing `52` of the `532` positive individuals (`532 - 480 = 52`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t2-baseline-igm-margins` (contingency). The baseline symptom subgroups sum to `30 + 65 + 437 = 532`, and the printed IgM counts `[2, 3, 63]` yield Pearson χ² `p = 0.05125` (`0.051`), but sum to `68` (`12.8%`) rather than the printed `69 (13.0%)`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t2-fu2-iga-margins` (contingency). The second follow-up subgroups sum to `29 + 63 + 362 = 454`, and the printed IgA counts `[0, 0, 18]` yield Pearson χ² `p = 0.09239` (`0.092`), but sum to `18` (`4.0%`), exceeding the printed total `16 (3.5%)`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
4. `chk-t3-neut-longitudinal` (contingency). Across the three consecutive visits (`n = 335` per visit), `141` (`42.1%`), `143` (`42.7%`), and `154` (`46.0%`) match exact counts, percentages, and Pearson χ² `p = 0.5516` (`0.55`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All three margin discrepancies are exact integer mismatches with zero rounding ambiguity. In Table 1, every other baseline variable (sex, age, occupation, underlying disease, symptom status, hospital visit, COVID-19 contact, respiratory contact) sums to `532` positives across `9,542` participants; only family size drops `52` positives (`480` vs `532`). If all `52` missing positives belonged to `≥4`-member households, that stratum would hold `180/3,887` (`4.63%`) rather than `128/3,887` (`3.29%`), which aligns more closely with the stratum's printed adjusted seroprevalence (`6.53%`, nearly double `3.3%`). In Table 2, recomputing χ² tests reveals which count drove the printed p-values: `[2, 3, 63]` gives `p = 0.05125` (`0.051`), and `[0, 0, 18]` gives `p = 0.09239` (`0.092`) whereas `[0, 0, 16]` would give `p = 0.12155`. Thus the subgroup counts in Table 2 drove the reported χ² tests, while the summary totals (`69` and `16`) disagree by `1` and `2` participants respectively.

## Falsification Checks & Alternative Explanations

Before confirming these discrepancies, table footnotes and other rows were inspected for missing-data exclusions. In Table 1, no footnote indicates missing family-size data, and `816 + 4839 + 3887 = 9542` confirms `0` excluded subjects. Two minor additional discrepancies were observed and recorded outside the three counted findings: (a) in Table 1, `Known contact with an individual with COVID-19` `No` prints `9289` in column 1 and `474/9287 (5.1%)` in column 2 (`2`-person denominator difference, both `5.1%`); and (b) in Table 2, second follow-up neutralising antibodies (`17/29`, `38/63`, `132/362`) yield Pearson χ² `p = 0.00026` whereas `0.0026` was printed (a 10-fold decimal-shift typo, without flipping significance at `α = 0.05`).

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the three integer margin mismatches in Table 1 (family size) and Table 2 (baseline IgM and second follow-up IgA). As summarized in `what_still_stands`, the headline `6.92%` (`532/9542`) baseline adjusted seroprevalence, `82.1%` (`437/532`) asymptomatic share, baseline IgG positivity (`532/532`), and Table 3 longitudinal neutralising-antibody durability (`n = 335`) reproduce cleanly. Individual-level survey weights and ELISA/microneutralisation raw titres were not re-executed.
