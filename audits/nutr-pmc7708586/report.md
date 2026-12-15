# Audit Report: Corneal Epithelial Findings in Patients with Multiple Myeloma Treated with Antibody–Drug Conjugate Belantamab Mafodotin in the Pivotal, Randomized, DREAMM-2 Study

- Work ID: `nutr-pmc7708586`
- Track: `nutrition-epi` (as scaffolded; the article is an ophthalmology case series)
- DOI: `10.1007/s40123-020-00280-8`
- PMCID: `PMC7708586`
- Journal: Ophthalmology and Therapy (2020)

## Target Work & Canonical Source Anchors

The target is a 2020 descriptive report in Ophthalmology and Therapy on corneal epithelial changes seen in patients receiving single-agent belantamab mafodotin (belamaf, 2.5 mg/kg) in the DREAMM-2 study (NCT03525678). The report describes microcyst-like epithelial changes (MECs) on slit-lamp examination, in vivo confocal microscopy findings, a representative case, and a literature review of corneal events with other antibody-drug conjugates. The quantitative content is a set of count tables over 95 treated patients (Table 2 and Table 3), with figure legends and text that restate some of those counts.

The canonical source is the PMC JATS full text (`pmc_pmc7708586`, SHA-256 `af59009b5554cb20bd9214cf6aec2f3eefa5856b5f82bbc4ea17e4a282589867`), recorded in `source_snapshot.json`. The trial's ClinicalTrials.gov identifier is printed in the article, but no registry record is anchored for this audit. The cached PMC record also carries correction metadata. This audit did not compare the article against any correction notice or earlier version.

Every number checked below is printed in a table, in the Results text, or in a figure legend. No value was read from a figure image. The Figure 2 time-to-recovery curve was not used, and the 80% recovery estimate it supports was not checked.

## Audited Claims & Verbatim Quotes

Two groups of printed counts were audited. The first is the distribution of maximum grade for each outcome in Table 2 and Table 3. The printed rows include, for example, "Any grade, n (%) a 68 (72) 51 (54) 68 (72) 24 (25) 14 (15)" and "Grade 3 43 (45) 28 (29) 45 (47) 4 (4) 1 (1)". The second group is the recovery counts, printed as n/N with a percentage, such as "Recovered 46/60 (77)" for first-event MECs and "Not recovered 31/60 (52)" for MECs as of last follow-up. Table 3 prints "BCVA of 20/50 or worse ... 17 (18)" and "Recovered 14/17 (82)". The Figure 2 legend prints "Twenty-one percent (8/39) of patients died before recovery".

The text restates several of these values. For example, it says "Blurred vision (25%) and subjective dry eye (15%)", and that "77% (46/60) of patients had recovered from their first occurrence of grade ≥ 2 MECs".

## Deterministic Forensic Verification

Twenty-three checks were run and all reproduce at whole-number precision.

Five `supplement_conservation` checks confirm that the grade breakdown of each outcome sums to its printed total. The any-grade MEC row is 68, and its grades are 8 + 16 + 43 + 1 = 68. The any-grade BCVA row is 51, with grades 7 + 15 + 28 + 1 = 51. The MEC plus BCVA row is 68, with grades 7 + 14 + 45 + 2 = 68. Blurred vision is 24, with grades 11 + 9 + 4 + 0 = 24. Dry eye is 14, with grades 9 + 4 + 1 + 0 = 14.

Five `contingency` checks recompute each printed grade percentage as count divided by 95. The MEC grades 8, 16, 43 and 1 give 8.4, 16.8, 45.3 and 1.05, printed 8, 17, 45 and 1. The BCVA grades 7, 15, 28 and 1 give 7.4, 15.8, 29.5 and 1.05, printed 7, 16, 29 and 1. The MEC plus BCVA grades 7, 14, 45 and 2 give 7.4, 14.7, 47.4 and 2.1, printed 7, 15, 47 and 2. Blurred vision grades 11, 9, 4 and 0 give 11.6, 9.5 and 4.2, printed 12, 9 and 4. Dry eye grades 9, 4, 1 and 0 give 9.5, 4.2 and 1.05, printed 9, 4 and 1.

Ten `contingency` checks recompute the first-event and last-follow-up recovery percentages from their n/N counts. The first-event MEC recovery is 46/60 = 76.7, printed 77, and non-recovery is 14/60 = 23.3, printed 23. The BCVA first-event counts are 34/44 = 77.3 (printed 77) and 10/44 = 22.7 (printed 23). The MEC plus BCVA counts are 45/61 = 73.8 (printed 74) and 16/61 = 26.2 (printed 26). Blurred vision is 16/24 = 66.7 (printed 67) and 8/24 = 33.3 (printed 33). Dry eye is 12/14 = 85.7 (printed 86) and 2/14 = 14.3 (printed 14). As of last follow-up, MEC is 29/60 = 48.3 (printed 48) and 31/60 = 51.7 (printed 52). BCVA is 26/44 = 59.1 (printed 59) and 18/44 = 40.9 (printed 41). MEC plus BCVA is 30/61 = 49.2 (printed 49) and 31/61 = 50.8 (printed 51). Blurred vision is 15/24 = 62.5 (printed 63) and 9/24 = 37.5 (printed 38). Dry eye is 11/14 = 78.6 (printed 79) and 3/14 = 21.4 (printed 21).

Two of these printed values sit exactly on a half-unit. The blurred-vision figures 62.5 and 37.5 are printed as 63 and 38, which is round-half-up. Under round-half-even they would print as 62 and 38. The printed convention is therefore round-half-up, and both values are counted as reproduced under that convention.

Three further checks cover Table 3 and the Figure 2 legend. BCVA of 20/50 or worse is 17/95 = 17.9, printed 18. Recovery from it is 14/17 = 82.4, printed 82, and non-recovery is 3/17 = 17.6, printed 18. The Figure 2 legend gives 8/39 = 20.5 (exactly 20.51), printed 21.

Printed values are the counts, the denominators (95, 60, 44, 61, 24, 14, 17 and 39) and the percentages listed above. Derived values are the grade-level percentages computed as count over 95, the exact percentages and the half-unit checks. The text figures of 72%, 25%, 15% and 77% restate table values and were not counted separately.

Rounding bounds: a percentage printed to whole numbers accepts exact values from half a unit below to just under half a unit above the printed integer. For 45, the band is [44.5, 45.5), and 43/95 = 45.26 lies inside it, 0.76 above the lower edge and 0.24 below the upper edge. For 63, the band is [62.5, 63.5), and 15/24 = 62.50 lies on its lower edge, which is why the round-half-up convention was checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the reconciliation for the any-grade MEC row. The 95 treated patients give 68 with any-grade MECs, and those 68 partition into grades 1 to 4 as 8, 16, 43 and 1. The percentages printed beside each grade follow from dividing by 95.

Sensitivity to the tolerance rule: for whole-number percentages the half-unit is 0.5, so a row flags only when the derived and printed values differ by more than 1.0 point. Every printed percentage in the 23 checks lies within 0.5 point of its exact value, and the two exact-half cases (62.5 printed as 63, and 37.5 printed as 38) sit at exactly 0.5 point. None crosses the threshold.

Other values that would reproduce the printed figures: over the 95 treated patients, the only integer numerator that prints as 72% is 68 (68/95 = 71.6), since 67/95 = 70.5 prints as 71 and 69/95 = 72.6 prints as 73. For the blurred-vision row, 24/95 = 25.3 reproduces the printed 25%.

Two further printed values were recomputed but not counted as checks. The first is the 28% BCVA doubling figure. The text states "28% (25/88)", and 25/88 = 28.4 prints as 28, which reproduces. The denominator 88 differs from the 95 used elsewhere, and the text does not state why. The second is the cumulative dose. The text gives "one dose at 2.5 mg/kg and seven doses at 1.9 mg/kg; total cumulative dose 15.94 mg/kg". The components sum to 2.5 + 7 x 1.9 = 15.80, which differs from 15.94 by 0.14 mg/kg. Each component is printed to one decimal and could lie within half a unit of the printed value, so each 1.9 could be as high as 1.95 and each 2.5 as high as 2.55. Under those bounds the total ranges from 15.40 to 16.20, and 15.94 lies inside that range. The value is therefore within rounding bounds, and it is not counted as a discrepancy.

## Falsification Checks & Alternative Explanations

The grade and percentage checks cite the Methods sentence that defines how MECs and BCVA changes were combined and graded on the keratopathy and visual acuity scale. The symptom checks cite the sentence on CTCAE version 4.03 grading of patient-reported symptoms. The recovery checks cite the Methods definition of recovery as clinical stability, and the Figure 2 check cites the competing-risk rule for death before recovery.

Alternative explanations considered. First, whole-row duplication: no table row repeats another, and the grade distributions for the five outcomes differ from one another, so no cloned-tuple finding is made. Second, a denominator change: the 88 used for the BCVA doubling figure differs from 95, and the text does not state whether it is a count of patients with evaluable worst-case BCVA. This is recorded as an undisclosed denominator, not as an arithmetic error, because 25/88 reproduces its printed percentage. Third, a definitional difference: the text reports "2 (2%)" patients with severe vision loss (logMAR change of 0.6 or more), while Table 3 reports 1 (1%) patient at 20/200 or worse. These are different definitions, so the difference is not a discrepancy. Fourth, round-half-up: two blurred-vision percentages (62.5 and 37.5) are printed as 63 and 38, which matches round-half-up and not round-half-even. This is recorded and not counted.

## Limitations & Scope of Verdict

The verdict covers the grade partitions and percentages in Table 2 and Table 3, the first-event and last-follow-up recovery counts, the BCVA counts in Table 3, and the Figure 2 legend count. Twenty-three checks reproduce, which meets the threshold for REPRODUCED_CLEAN.

The verdict does not cover the logistic regression for dry-eye history (p = 0.02), the time-to-recovery estimate (80% of the 39 patients), the median durations, the median onset times, the 72% of patients with MECs who reported symptoms or a BCVA decline, the 19% with prior dry eye, the literature review counts (145 identified and 28 relevant), or the case-report values other than the cumulative dose. None of these has printed counts sufficient to recompute it deterministically from the article. The supplementary figures and Figure 6 were not used. The article's correction metadata was not compared against the original.

The verdict concerns only the internal arithmetic and rounding of the printed numbers. It does not assess the mechanism proposed for the corneal changes, the clinical management recommendations, or the causal interpretation of the events.
