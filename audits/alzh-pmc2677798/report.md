# Audit Report: Serial PIB and MRI in normal, mild cognitive impairment and Alzheimer's disease: implications for sequence of pathological events in Alzheimer's disease

- Work ID: `alzh-pmc2677798`
- Track: `alzheimers-neuro`
- DOI: `10.1093/brain/awp062`
- PMCID: `PMC2677798`
- Journal: Brain

## Target Work & Canonical Source Anchors

The audited article (Brain, 2009) reports serial 11C Pittsburgh compound B PET and ventricular boundary-shift MRI in 61 subjects at two time points about one year apart: 21 cognitively normal, 32 amnestic mild cognitive impairment, and 8 Alzheimer's disease subjects, drawn from Mayo Clinic registries (23 subjects: 10, 9 and 4) and the Alzheimer's Disease Neuroimaging Initiative (38 subjects: 11, 23 and 4). The canonical source is the PMC JATS full-text record in the source snapshot (`pmc_pmc2677798`, `jats_xml`, SHA-256 `19be7387e4f84902fe63c9b3e009b9425c9beed580c7863597d0f2e62edfa48c`).

Precheck reported `tables=3`, `figures=3`, and one supplement. The supplementary tables (E1 and E2) were not inspected, and no figure image was used for any value. Printed values are the values in the article text or the JATS tables. Derived values are computed in this audit from printed counts, and where a denominator is not printed it is taken from the Table 1 footnote about missing data.

## Audited Claims & Verbatim Quotes

Table 1 reports group sizes by source. The printed row is:

> "Number of subjects 11 10 23 9 4 4"

The text gives the same totals in the Methods, which state "Twenty-three subjects were studied at Mayo" and "Thirty-eight subjects were drawn from ADNI", and in the abstract. Table 1 also reports the diagnosis at the second PIB exam:

> "Cognitively normal 10 (100) 9 (90) 1 (5) 1 (11) 0 0 MCI 0 1 (10) 14 (70) 5 (56) 0 0 Alzheimer's disease 0 0 5 (25) 3 (33) 4 (100) 4 (100)"

The footnote gives the missing-data counts that set the denominators: "one ADNI CN and three ADNI amnestic MCI subjects missing diagnosis at second PIB exam" and "three Mayo amnestic MCI and three Mayo AD subjects missing APOE e4 status". Table 1 also prints the gender row "Gender, no. (%) male 8 (73) 7 (70) 14 (61) 5 (56) 3 (75) 1 (25)" and the APOE row "2 (18) 3 (30) 14 (61) 2 (33) 1 (25) 1 (100)".

The Results state the PIB positivity counts and the progression proportion: "6/21 (29%) cognitively normal subjects were PIB positive", "Out of 32, 19 (59%) amnestic MCI subjects were PIB positive", and "Twenty-eight percent of amnestic MCI subjects progressed to a diagnosis of Alzheimer's disease and two amnestic MCI subjects reverted to a diagnosis of cognitively normal." The PIB positivity cutoff is quoted as "Taking a global PIB cortical to cerebellar ratio value of 1.5 as a cutoff denoting PIB".

## Deterministic Forensic Verification

The contingency kernel in `tools/forensics/stat_consistency.py` was applied to the printed cells and percentages. Seven checks are recorded in `proof.json`, all with verdict REPRODUCED_CLEAN.

1. `chk-t1-male-percentages`: six male percentages in Table 1 (for example 8 of 11 is 73 percent, and 14 of 23 is 61 percent) reproduce under half-up or half-even rounding.
2. `chk-t1-apoe-e4-percentages`: six APOE e4 percentages reproduce when the Mayo amnestic MCI denominator is 6 and the Mayo AD denominator is 1, which are the group sizes less the footnote's three missing values in each group.
3. `chk-t1-group-by-source-totals`: the 3 by 2 table of group by source counts sums to row totals 21, 32 and 8, and column totals 38 (ADNI) and 23 (Mayo). All of these totals are printed in the abstract or the Methods.
4. `chk-t1-second-diagnosis-cells-and-percentages`: the 3 by 6 diagnosis-by-group-and-source table, with column totals 10, 10, 20, 9, 4 and 4 (derived from group sizes less the footnote's missing counts), and ten printed percentages reproduce. The column totals sum to 57, which equals 61 less the four missing diagnoses (derived).
5. `chk-text-cn-pib-positive-6-of-21`: 6 of 21 is 28.57 percent, which rounds to the printed 29.
6. `chk-text-amci-pib-positive-19-of-32`: 19 of 32 is 59.38 percent, which rounds to the printed 59.
7. `chk-text-amci-to-ad-8-of-29-28pct`: 8 of 29 is 27.59 percent, which rounds to the printed 28. The count 8 is the sum of the printed ADNI (5) and Mayo (3) progression counts in Table 1, and 29 is the sum of the non-missing denominators 20 and 9 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed counts, denominators, and footnote adjustments combine to produce the printed percentages. The rounding half-width for whole-number percentages is 0.5 percentage points (derived). Each recomputed value lies inside its rounding window: 28.57 inside 28.5 to 29.5, 59.38 inside 58.5 to 59.5, 27.59 inside 27.5 to 28.5, and 33.33 inside 32.5 to 33.5 (all derived).

The printed progression proportion of 28 percent depends on the denominator. Using all 32 amnestic MCI subjects as the denominator gives 8 of 32, which is 25.00 percent (derived), outside the printed value. The 28 percent figure is reproduced only when the three ADNI amnestic MCI subjects with missing diagnoses are excluded from the denominator (32 less 3 gives 29, derived), as the Table 1 footnote states. The APOE figure of 33 percent for Mayo amnestic MCI is reproduced only with a denominator of 6, which requires the footnote's three missing APOE values to be excluded.

## Falsification Checks & Alternative Explanations

Each check was tested against an alternative denominator. Using full group sizes instead of footnote-adjusted denominators produces a mismatch for the 28 percent and 33 percent figures, so the footnote adjustment is required for those values. The 6 of 21 and 19 of 32 PIB-positivity counts are printed only in the text and in no table, so they cannot be cross-checked against Table 1; they were tested for arithmetic against their own printed denominators.

The reconciliation of the second-diagnosis margins across the six columns and the three rows depends on the footnote, and no printed column total is available to test it independently. The clean result therefore shows internal consistency of the printed cells with the footnote, not an independent count of subjects.

Other discrepancies were observed and are not counted as checks. First, the Results state that "On average, ventricle/total intra-cranial volume values were ordered, cognitively normal > amnestic MCI >Alzheimer's disease", and the Discussion repeats the ordering. Table 2 prints medians of 2.9 (CN), 3.2 (aMCI), and 3.6 (AD) percent of intracranial volume, which run in the opposite order. The text uses "on average", and the means are not printed, so the audit cannot determine whether the statement refers to a different summary statistic. This item is referred for review because it concerns a printed comparison, not an arithmetic relation.

Second, the Results state that the PIB and MRI inter-scan intervals were "on average 3 months greater for Mayo compared to ADNI cognitively normal and amnestic MCI subjects." Table 1 medians differ by 2 months for PIB intervals in both groups, and by 3 months (CN) and 2 months (aMCI) for MRI intervals. Means are not printed.

Third, the Methods state "With six exceptions" and the Results give 38 ADNI subjects. The text does not say whether 38 is the count before or after the six exclusions (one CN and five cases with PIB declines greater than 7 percent). The Table 1 counts are consistent with 38 being the post-exclusion count, but the text does not state it.

Fourth, the correlations in the Results use Spearman coefficients, and the number of subjects in each correlation is not printed. An approximate t-based p value at n = 61 gives 0.088 for r = −0.22, consistent with the printed 0.09, and 0.939 for r = −0.01, which is within the rounding window of r for the printed 0.97 (derived approximations, not counted).

## Limitations & Scope of Verdict

The audit covers the printed cell counts, percentages, and text counts in the JATS record and the arithmetic that follows from them. The medians, quartiles, Kruskal-Wallis and Wilcoxon p values, intra-class correlations, and the Table 3 p values cannot be recomputed from the printed summaries, and no subject-level data or supplementary tables were available to the audit. The verdict REPRODUCED_CLEAN applies only to the seven recomputed checks. It does not validate the group comparisons, the longitudinal rate estimates, or the correlation inferences, and it does not establish which summary statistic the ordering statement refers to. The two unresolved items above are recorded for the reviewer.
