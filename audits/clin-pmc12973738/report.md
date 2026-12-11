# Audit Report: Non-technical skill performance during remote, international, augmented-reality neonatal resuscitation protocol simulations: a feasibility study

- Work ID: `clin-pmc12973738`
- Track: `clinical-trials`
- DOI: `10.1186/s12909-026-08611-2`
- PMCID: `PMC12973738`
- Journal: BMC Medical Education

## Target Work & Canonical Source Anchors

- `pmc_pmc12973738` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12973738&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)
- `ctgov_nct05906173` (`clinicaltrials_json`): the record linked in the article, `NCT05906173`

The target is a prospective, single-arm, non-randomized feasibility study. Residents at the University of Chile were led by remote instructors at Stanford through a scripted neonatal resuscitation scenario delivered with an augmented-reality simulator. The article reports 34 residents who completed the session (36 enrolled, 2 excluded for language requirements), with non-technical skills scored by the Anaesthetists' Non-Technical Skills tool (ANTS) and the Behaviorally Anchored Rating Scale (BARS). The article was published in 2026.

The audit used the cached PMC JATS full text. Figure 1 and Figure 2 (SUS item distributions) were not used, and no value in this report was read from a figure image. Each number is labelled as printed (taken directly from the article), derived (computed in this audit from printed values), or reported but not counted (a discrepancy described for the reviewer, not treated as a defect in the verdict).

## Audited Claims & Verbatim Quotes

1. Sample composition, Table 1: the female count is printed as "27 (79.4%)", and the text states "Of these, 7 were men and 27 were women". The residency-year counts are printed as "12 (35.3%)", "15 (44.1%)" and "7 (20.6%)". The prior in-person simulation counts are printed as "14 (41.2%)", "11 (32.4%)", "3 (8.8%)", "4 (11.8%)" and "2 (5.9%)". All percentages are stated against a total of 34.
2. Participant flow, Abstract and Results: "Thirty-four residents completed all sessions".
3. Primary outcome ranges, Results and Table 2: ANTS element means are printed in the range 2.5 to 2.9 on a 1 to 4 scale. Secondary outcome ranges, Results and Table 3: BARS domain means are printed in the range 5.2 to 5.4 on a 1 to 9 scale.
4. Usability, Results: the text gives percentages for the SUS items, including "easy to use (91.1%)" and "suitable for repeated use (91.1%)", and "well-integrated (82.4%)" and "technical support ... (44.1%)". The ergonomic item "eye fatigue (91.1%)" is also printed.
5. Sample size: "the required sample was 32 participants", based on a prior resident mean of 2.2 (SD 0.7) and a 30 percent improvement to 2.9, with alpha of 0.05 and 80 percent power.
6. Statistical methods: "Descriptive statistics were used to summarize participant demographics and outcome measures."

## Deterministic Forensic Verification

Three contingency checks were run on the Table 1 percentages, using the printed counts and the printed total of 34.

- chk-1 (sex). The printed count of 27 female participants gives 27/34 = 79.41%, which rounds to the printed 79.4%. The contingency check with the male count of 7 (from the text) reproduces the printed percentage and the total of 34. Verdict: REPRODUCED_CLEAN.
- chk-2 (year in residency). Counts of 12, 15 and 7 sum to 34. Their percentages, 35.29%, 44.12% and 20.59%, round to the printed 35.3%, 44.1% and 20.6%. Verdict: REPRODUCED_CLEAN.
- chk-3 (prior in-person simulations). Counts of 14, 11, 3, 4 and 2 sum to 34. Their percentages, 41.18%, 32.35%, 8.82%, 11.76% and 5.88%, round to the printed values of 41.2%, 32.4%, 8.8%, 11.8% and 5.9%. Verdict: REPRODUCED_CLEAN.

Two further computations were made but could not be run through the check kernel, because the counts behind the printed percentages are not printed. For the SUS item percentages, no integer count out of 34 rounds to 91.1% or to 67.7% at one decimal place (derived). The value 91.1% is reached by truncating 31/34 (91.18%), while the same count is printed elsewhere as 91.2%. The value 67.7% is reached by 21/31 (67.74%) but not by any count out of 34, where 23/34 gives 67.65% and rounds to 67.6%. These values were reported and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets out the denominators behind the Table 1 percentages and the two usability values that do not match a denominator of 34. The sensitivity analysis below is computed in this audit.

Rounding sensitivity. For each Table 1 cell, the percentage was checked against all integer counts out of 34. Each printed value corresponds to a single count in the range tested (for example 27 gives 79.4%, and 12 gives 35.3%). The item-level SUS values were checked in the same way and two of them, 91.1% and 67.7%, correspond to no count out of 34 under standard rounding. Under 33 responses, neither percentage corresponds to a count either. Under 31 responses, 67.7% corresponds to 21 responses, while 91.1% still corresponds to none.

Sample-size sensitivity. The article's stated figure of 32 participants is reproduced by a normal-approximation two-group calculation. With a difference of 0.7 (2.2 to 2.9), a standard deviation of 0.7, two-sided alpha of 0.05 and 80 percent power, the calculation gives 15.7 per group, rounded to 16, which totals 32. A one-group comparison of the same size gives 7.8, rounded to 8. The article does not state a two-group design, and the study is single-arm. This is derived and was not counted as a defect.

## Falsification Checks & Alternative Explanations

Rounding alternative. The 91.1% values could come from truncation of 31/34 rather than rounding. This explanation accounts for those two items, but it is inconsistent with the 91.2% printed for the first SUS item, which has the same count under rounding. The article does not state a rounding convention. This is reported and not counted.

Missing item responses. The article reports 34 completed surveys, but item-level denominators are not printed. If some items had fewer responses, the percentages would reproduce at a smaller denominator. The 67.7% value fits 31 responses, and the 91.1% value fits no count below 34 under standard rounding. This explanation is untested because the item-level counts are not printed. Reported and not counted.

Multiple answers in race. The race rows in Table 1 sum to 35, not 34, which the table footnote explains with the phrase "Multiple answers allowed". The race percentages were checked individually against 34 (for example 23 gives 67.6%, 1 gives 2.9%, and 5 gives 14.7%) and agree. No discrepancy is counted.

Sample size design. The stated sample size of 32 corresponds to a two-group calculation, while the study is a single-arm comparison with a historical mean. The historical comparison would require a different calculation, which gives 8 under the same assumptions. The article describes its design as non-randomized and single-arm, so this is a description mismatch and was not counted.

Score aggregation. ANTS and BARS scores were the mean of two raters for each participant. The article does not state the granularity of the element scores, so a GRIM or GRIMMER test of the Table 2 and Table 3 means was not run. The printed ranges (2.5 to 2.9 for ANTS, 5.2 to 5.4 for BARS) agree with the table entries.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers three arithmetic checks of the Table 1 percentages against the total of 34. It does not verify the ANTS, BARS, SUS or ergonomic means or their standard deviations, because the item-level data are not printed. It does not verify the statistical methods, since the article reports no inferential tests. It does not establish that the feasibility conclusions are supported, and it does not address the single-arm design, the absence of a baseline measure, or the rater arrangement described in the article.

Not verified: Figure 1 and Figure 2, the SUS distributions shown as figures, and the supplementary materials, which were not used. The ISO 9241 percentages were checked only where printed in the text, and the Table 2 and Table 3 means were not recomputed. The two SUS and ergonomic percentages (91.1% and 67.7%) that cannot be produced from 34 responses are reported as discrepancies and were not counted as defects in this verdict. The reviewer should decide whether they warrant separate handling.
