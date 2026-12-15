# Audit Report: The psychological impact of quarantine and how to reduce it: rapid review of the evidence

- Work ID: `nutr-pmc7158942`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30460-8`
- PMCID: `PMC7158942`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a rapid evidence review of the psychological impact of quarantine published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)30460-8`, PMCID `PMC7158942`). The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc7158942`), whose SHA-256 digest is recorded in `source_snapshot.json`. The review screened 3,166 records from Medline, PsycINFO, and Web of Science and included 24 studies across ten countries (summarized across 25 table rows, with two related publications from Wu et al. 2008 and 2009 listed on one row). No trial registry identifier is associated with this literature review.

## Audited Claims & Verbatim Quotes

Four sets of quantitative claims reported in the section "The psychological impact of quarantine" (`.//sec[@id='cesec30']`) were extracted and verified against the JATS XML:

1. From the summary of Wu et al. (2008): `"for quarantine: unadjusted mean ratio 0·45; 95% CI 1·02-2·65"`.
2. From the summary of Reynolds et al. (2008): `"54% (524 of 1057) of people who had been quarantined avoided people who were coughing or sneezing, 26% (255) avoided crowded enclosed places, and 21% (204) avoided all public spaces"`.
3. From the summary of Sprang and Silman (2013): `"28% (27 of 98) of parents quarantined in this study reported sufficient symptoms to warrant a diagnosis of a trauma-related mental health disorder, compared with 6% (17 of 299) of parents who were not quarantined"`.
4. From the summary of Liu et al. (2012): `"nearly 60% (29 of 48) had been quarantined but only 15% (63 of 424) of the group with low depressive symptoms had been quarantined"`.

## Deterministic Forensic Verification

Four deterministic kernel checks were executed against these claims:

1. `chk-ratio-wu-quarantine` (`table_ratio_and_subgroup`, `mode=log_ratio_ci_midpoint`): Testing `ratio = 0.45`, `ci_low = 1.02`, `ci_high = 2.65` at 2 decimals confirms `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`. The point estimate `0.45` falls strictly below the lower bound `1.02` (`point_outside_ci`), and the log-scale midpoint of `[1.02, 2.65]` is `1.644` (`asymmetry_z = 5.3197`).
2. `chk-pct-reynolds-avoidance` (`contingency`): Testing counts `524`, `255`, and `204` against the printed denominator `1057` confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY`. Exact percentages are `49.57%` (`50%`), `24.12%` (`24%`), and `19.30%` (`19%`), rather than the printed `54%`, `26%`, and `21%`.
3. `chk-pct-sprang-ptsd` (`contingency`): Testing `27/98` and `17/299` reproduces the printed `28%` (`27.55%`) and `6%` (`5.69%`) cleanly (`REPRODUCED_CLEAN`, Fisher exact two-sided `p = 2.6e-8`).
4. `chk-pct-liu-depression` (`contingency`): Testing `29/48` (`60.42%`) and `63/424` (`14.86%`) reproduces the printed `60%` and `15%` cleanly (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-ratio-wu-quarantine`, any valid ratio estimate bounded by `95% CI [1.02, 2.65]` under standard log-linear symmetry must lie near `exp((ln(1.02) + ln(2.65)) / 2) = 1.644`, and under any interval definition must satisfy `1.02 <= ratio <= 2.65`. Because `ln(1.57) = 0.45`, printing `0.45` as an "unadjusted mean ratio" is consistent either with reporting a log-scale regression coefficient alongside exponentiated CI bounds or with a digit-transcription error. For `chk-pct-reynolds-avoidance`, `524 / 0.54 = 970.4`, `255 / 0.26 = 980.8`, and `204 / 0.21 = 971.4`, indicating that the percentages likely came from an item-level respondent subset near `N = 970` while the review printed the full study sample size `1057` as the denominator without noting missing item responses.

## Falsification Checks & Alternative Explanations

Before confirming the two anomalies, Table 1, the Search strategy section, and all adjacent sentences were inspected for missing-data footnotes or asymmetric-CI disclosures; none was present. For the `0.45 (95% CI 1.02-2.65)` ratio, neither rounding tolerance (`+/- 0.005`) nor asymmetric interval methods can place `0.45` inside `[1.02, 2.65]`. For the avoidance percentages, `524/1057` equals `49.57%`, which lies more than 4 percentage points from `54%` and cannot arise from rounding. Also observed but not counted as separate kernel checks: `7% (126 of 1656)` for Jeong et al. (2016) computes to `7.61%` (which rounds to `8%`), and the introduction's disease breakdown sums to 23 (`11 + 5 + 3 + 2 + 1 + 1`) while citing 24 included studies across 25 rows in Table 1.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic consistency within the JATS full text of `PMC7158942`; primary source manuscripts (Wu et al. 2008; Reynolds et al. 2008) were not fetched into the source snapshot. Because both confirmed defects occur in secondary narrative summaries of single studies while the broader 24-study qualitative synthesis and other cited proportions reproduce cleanly, `headline_finding_impact` is classified as `does_not_affect_headline`.
