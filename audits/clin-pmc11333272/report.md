# Audit Report: IL-6 inhibition with clazakizumab in patients receiving maintenance dialysis: a randomized phase 2b trial.

- Work ID: `clin-pmc11333272`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03043-1`
- PMCID: `PMC11333272`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11333272` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11333272&retmode=xml` (SHA-256: `be902930dcacd1203f47981be6aaa15ad226dd4db316652718141b10e335b07c`)
- `ctgov_nct05485961` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05485961` (SHA-256: `f53936032724e3c6b312419ba5a56a76b0fa78d5829c2e55db47be914c831196`)

The target is the phase 2b component of the POSIBIL6ESKD trial, a parallel-group, double-blind, randomized, placebo-controlled dose-finding study of clazakizumab, a monoclonal antibody against the IL-6 ligand, in adults receiving maintenance dialysis with hs-CRP of at least 2 mg/l and cardiovascular disease and/or diabetes. The trial ran at 56 sites in five countries between 26 October 2022 and 17 August 2023. Of 298 patients who gave consent, 127 were randomized, 32 each to 2.5, 5 or 10 mg clazakizumab and 31 to placebo, with dosing every 4 weeks. The primary endpoint is the week-12 change in hs-CRP expressed as a geometric mean ratio (GMR). The per-protocol (PP) set has 123 patients, and the modified intention-to-treat (mITT) set has all 127 randomized patients, of whom 107 had week-12 data.

The canonical source is the PMC JATS XML for PMC11333272, anchored above. The ClinicalTrials.gov record is listed in the anchors but was not used for any value in this audit. The main text and Table 1 and Table 2 are the printed sources for the checks. The Supplementary Information, the Extended Data tables and the Extended Data figures are not in the cached XML. Figure 2 and the other figures are images, and no value was read from them. The sample-size paragraph states its own assumptions, and those were used for one derived calculation described below.

## Audited Claims & Verbatim Quotes

The audited claim is that the three dialysis-access categories in Table 1 (fistula, graft and catheter) are mutually exclusive and together account for every patient in each arm. The table row values were extracted with the desk quote tool, and the same verbatim span is the source for all four checks:

"(%) 26 (81.3) 24 (75.0) 21 (65.6) 22 (71.0) Graft, n (%) 1 (3.1) 7 (21.9) 4 (12.5) 4 (12.9) Catheter, n (%) 5 (15.6) 1 (3.1) 7 (21.9) 5 (16.1)"

The methods sentence used as the falsification field reads: "The mITT analysis set consists of all patients who were randomized and received any treatment."

Other printed statements examined but not used as checks, all with verbatim quotes from the cached XML:

- Discussion: "We obtained week 12 data on 107 (80%) participants and collected longer-term data on a sizeable fraction of patients."
- Methods, sample size: "a sample size of 30 participants per group (120 in total) would provide >97% power to detect an 80% reduction"
- Results: "The per protocol (PP) analysis set consisted of 123 patients who did not have an intercurrent event before week 12; 101 of those patients had data at week 12."
- Table 2, hematology row: "Neutropenia: CTCAE grade 3 or 4 0 2 (6.5) 0 0"
- Table 1, units row: "Baseline hs-CRP (mg ml -1 ) median (25-75%)"

## Deterministic Forensic Verification

Four `supplement_conservation` checks were run in `denominator_conservation` mode. Each sums the three printed access counts for one arm and compares the sum with that arm's sample size, with no declared missing or excluded patients. The arm sizes are 32, 32, 32 and 31, as printed in the Table 1 column headers.

| Arm | Fistula + graft + catheter | Sum | Arm n | Result |
|---|---|---|---|---|
| 2.5 mg | 26 + 1 + 5 | 32 | 32 | REPRODUCED_CLEAN |
| 5 mg | 24 + 7 + 1 | 32 | 32 | REPRODUCED_CLEAN |
| 10 mg | 21 + 4 + 7 | 32 | 32 | REPRODUCED_CLEAN |
| Placebo | 22 + 4 + 5 | 31 | 31 | REPRODUCED_CLEAN |

The printed percentages in these same rows were also recomputed from the counts and the arm sizes. All twelve reproduce at one decimal place. One of them sits exactly on a rounding boundary (26 of 32 is 81.25 percent, printed 81.3), so that value matches only under the round-half-up convention.

Derived consistency checks that are not counted as checks, because they combine printed values from different parts of the paper. The male counts in Table 1 sum to 85, and the text reports 42 women, giving 127, which matches the randomized total. The non-White count of 58 in the text plus the White row total of 69 in Table 1 also gives 127. The Latino row sums to 36, which the text prints as 36 (28 percent), and 36 divided by 127 is 28.3 percent. The diabetic kidney disease row sums to 90, which the text prints as 90 (71 percent), and 90 divided by 127 is 70.9 percent. The week-0 counts in the Figure 2 legend (30, 31, 31 and 31) sum to 123, the printed PP set size, and the week-12 counts (26, 24, 26 and 25) sum to 101, the printed PP week-12 count.

The sample-size statement was recomputed from its own inputs under an assumed two-sample t test: 30 per arm, a log-scale difference of ln(0.2), an SD of 1.4 on the log scale, and a one-sided alpha of 0.025 divided by 3. The effect size is 1.150, and the resulting power is 0.974, which supports the printed "more than 97 percent" only at the margin. The paper does not name the test used for this calculation, so this value depends on that assumption.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The access sums have no rounding component because the counts are integers, so the denominator check does not depend on rounding bounds. For the printed percentages, a value reproduces if its exact fraction lies within half a unit of the printed decimal. Three discrepancies fall outside that rule and are described below, with the counterfactual value that would reproduce each printed figure. The first two are single table cells, and the third is a percentage in the Discussion text.

For the 2.5 mg parenteral iron cell printed as 23 (78.1), the exact percentage for 23 of 32 is 71.9 (71.875). The printed 78.1 corresponds to 25 of 32, which is 78.125. A count of 25 would reproduce the printed percentage; the printed count of 23 does not.

For the 5 mg neutropenia cell printed as 2 (6.5), the exact percentage for 2 of 32 is 6.25, which rounds to 6.3, so the printed value misses the one-decimal bound by 0.20 point. The printed 6.5 is reproduced exactly by 2 of 31 (6.45), which is the placebo denominator. The other 5 mg cells in Table 2 use the denominator 32, so the 5 mg column does not reproduce this one value.

For the Discussion statement of 107 (80 percent) with week-12 data, the exact share of the 127 randomized patients is 84.3 percent (84.25). The printed 80 percent would require a denominator of about 133 or 134 (107 divided by 0.805 is 132.9, and 107 divided by 0.795 is 134.6). Neither value appears as a denominator in the text, so the source of the 80 percent is not identified.

Sensitivity to the arm sizes was not tested separately, because the arm sizes are printed in the Table 1 header and match the access sums exactly.

## Falsification Checks & Alternative Explanations

The methods sentence confirms that the mITT denominator is all randomized patients, which is 127 and matches the printed total. The access sums match each arm's size exactly in all four arms, which supports the reading that the three categories are exclusive and exhaustive. An overlap between categories combined with a missing access value could also produce a sum equal to the arm size, so the matching sums support exclusivity but do not prove it. The check does not verify the underlying patient records.

Discrepancies seen but not counted, per the audit rules:

1. Table 1, parenteral iron, 2.5 mg arm, printed as 23 (78.1). The printed percentage corresponds to 25 of 32 and the count gives 71.9. The other three arms in that row reproduce. This is a single-cell count or percentage mismatch and is not counted.
2. Table 2, neutropenia grade 3 or 4, 5 mg arm, printed as 2 (6.5). The exact value is 6.25 and the printed value misses the one-decimal bound by 0.20 point, which is at the edge of the 0.2-point exemption. The other 5 mg cells in Table 2 use denominator 32, while 2 of 31 would give 6.5. This is treated as a single-cell discrepancy and is not counted.
3. Discussion, week-12 data, "107 (80%)". The share of 127 is 84.3 percent. This is a text percentage with no matching checker mode, and it misses by 4.3 points. It is not counted and is flagged for the reviewer.
4. Table 1, units label, "Baseline hs-CRP (mg ml -1)" against the text unit mg l-1. This is a label typo and is not counted.
5. Abstract "P < 0.0001" against the results "all P < 0.001". The abstract threshold is stricter and both statements are consistent, so this is not a discrepancy.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four denominator checks on the dialysis-access rows of Table 1, with each arm's sum compared with its printed size. It does not verify the primary hs-CRP geometric mean ratios or their P values, because the text prints only P less than 0.001 and no test statistics or confidence intervals, and the confidence intervals are shown only in Figure 2b. It does not verify the adverse-event analyses beyond the percentage arithmetic in Table 2. The Supplementary Information, the Extended Data tables and the Extended Data figures are outside the cached XML, and the precheck reports five supplements. The mITT and PP analysis sets are consistent with the printed counts, but the per-visit analyses were not recomputed. The sample-size power value depends on a test that the paper does not name. The audit describes printed values and the deterministic recomputations above and makes no statement about the trial's clinical conclusions or about anyone's intent.
