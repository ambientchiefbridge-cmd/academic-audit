# Audit Report: Upadacitinib for psoriatic arthritis refractory to biologics: SELECT-PsA 2.

- Work ID: `clin-pmc7892371`
- Track: `clinical-trials`
- DOI: `10.1136/annrheumdis-2020-218870`
- PMCID: `PMC7892371`
- Journal: Annals of the rheumatic diseases

## Target Work & Canonical Source Anchors

The target is SELECT-PsA 2, a 24-week randomised, double-blind, placebo-controlled phase 3 trial of once-daily upadacitinib (15 mg and 30 mg) in adults with active psoriatic arthritis and an inadequate response or intolerance to at least one biologic DMARD. The paper reports that 642 patients were randomised and that 641 received at least one dose, with 212 on placebo, 211 on upadacitinib 15 mg and 218 on upadacitinib 30 mg.

Canonical sources used: the PMC JATS full text (`pmc_pmc7892371`), and the ClinicalTrials.gov record for NCT03104374, which the paper names as the funded trial. The paper also cites NCT03104400 as a parallel trial for radiographic progression; that record was retrieved but not compared, because the audited paper reports only the 24-week placebo-controlled trial. Registered enrollment on NCT03104374 is 642 (ACTUAL), and its primary outcome is the percentage of participants with an ACR20 response at week 12, which matches the paper.

Printed values are taken from the JATS tables and text. Derived values are computed in this audit from those printed values. No value was read off a figure image; the paper's figures were not used in any check.

## Audited Claims & Verbatim Quotes

The population statement was verified with `desk.py quote`: "Of the 642 patients randomised, 641 received at least one dose of trial drug (placebo, n=212; upadacitinib 15 mg, n=211; upadacitinib 30 mg, n=218". The text attributing about 31 percent of patients to failure of two or more biologic DMARDs was also verified: "approximately 31% of the patients had failed ≥2 biologic DMARDs". The safety sentence on grade 3 neutrophil decreases was verified: "Grade 3 decreases in neutrophils were reported in one patient on placebo (0.5%), two patients on upadacitinib 15 mg (1.0%)".

The audited claims fall into three groups. The first is the Table 1 baseline counts (sex, race, prior biologic DMARD failures, sIGA score, and the other categorical rows). The second is the efficacy tables (Table 2 primary and multiplicity-controlled endpoints, Table 3 secondary and exploratory endpoints). The third is the safety table (Table 4) and the text statements derived from it.

## Deterministic Forensic Verification

Four rows were run and sealed as checks. Three are Table 1 count-sum reconciliations, one per categorical block, each run across the three arms (nine arm-rows in total). The fourth is a registry comparison of NCT03104374 against the paper's primary outcome and analysed count.

Race (`chk-t1-race-by-arm`): the counts in each arm sum to the printed arm size (212, 211, 218). All 14 printed race percentages reproduce at one decimal. Prior biologic DMARD failures (`chk-t1-prior-dmard-by-arm`): each arm sums to its printed size, and all 12 printed percentages reproduce at one decimal. sIGA score (`chk-t1-siga-by-arm`): each arm sums to its printed size, and all 15 printed percentages reproduce at one decimal. Per the sibling rule, every categorical block in Table 1 that has a printed total was run; none failed. The binary Table 1 rows (for example steroid use, NSAID use, enthesitis, dactylitis) each have one printed count against the arm size, so they were not run as count-sum checks. The monotherapy and non-biologic DMARD rows have no printed total, so exhaustiveness cannot be tested, and they were not run as count-sum checks.

Cross-table consistency: the sIGA categories 2 to 4 sum to 163 (placebo), 171 (15 mg) and 164 (30 mg). These equal the Table 2 denominators for the sIGA 0 or 1 endpoint. This re-expresses the sIGA counts already in `chk-t1-siga-by-arm`, so it is not counted separately.

Registry (`chk-registry-nct03104374`): the registered primary outcome matches. The registered count of 642 differs from the 641 analysed by one, and the paper discloses the randomised-to-treated difference in its population statement.

Recomputed efficacy values, not counted as substantive checks. Each printed percentage in Tables 2 and 3 reproduces from its numerator and denominator at one decimal. The mean differences reproduce from the printed rounded percentages within their rounding bounds. The ACR20 differences of 32.8 and 39.7 points reproduce (bounds 32.7 to 32.9 and 39.6 to 39.8). The normal-approximation 95 percent confidence intervals for those differences were recomputed from the counts as 24.00 to 41.63 and 31.11 to 48.30, which match the printed 24.0 to 41.6 and 31.1 to 48.3. These are interval checks and are not counted. The least-squares mean differences in Table 2 were derived from the printed least-squares means and their rounding bounds. HAQ-DI (15 mg minus placebo) gives -0.20 (bounds -0.21 to -0.19), with the printed -0.21 at the lower edge. HAQ-DI (30 mg minus placebo) gives -0.31 (bounds -0.32 to -0.30). FACIT-F gives 3.7 and 4.8. SF-36 PCS gives 3.6 (bounds 3.5 to 3.7), with the printed 3.5 at the lower edge, and 5.5 (bounds 5.4 to 5.6), with the printed 5.4 at the lower edge. SAPS gives -22.9 and -28.2.

Text-derived values. Table 1 gives 199 patients with two or more prior biologic DMARD failures (35 plus 24, 35 plus 34, and 46 plus 25), which is 31.0 percent of 641 and 31.0 percent of 642. This matches the text's approximately 31 percent. The text figure of 543 (84.6 percent) completing week 24 uses the 642 randomised denominator; 543 divided by 641 gives 84.7 percent. The serious adverse event counts in the text (4, 12 and 18) match Table 4 and reproduce from their denominators.

Rows that miss or sit near a threshold. None of the sealed Table 1 rows failed. Near the bound: HAQ-DI 15 mg minus placebo (printed -0.21, lower bound -0.21), SF-36 PCS 15 mg (printed 3.5, lower bound 3.5), SF-36 PCS 30 mg (printed 5.4, lower bound 5.4), and ACR50 15 mg (printed 27.0, lower bound 27.0). Each printed value lies within its bounds. Rows run: 9 arm-rows across the three Table 1 blocks, plus 1 registry row. Rows sealed: 4 checks.

Discrepancies seen but not counted. The text reports that two patients on upadacitinib 15 mg had grade 3 neutrophil decreases, shown as 1.0 percent. Two divided by 211 is 0.948 percent, which rounds to 0.9 at one decimal. The printed value misses the rounding interval by 0.05 percentage points, which is under the 0.2-point threshold, so it is not counted as a finding.

Table 4 carries a Lymphoma row (one event in the 15 mg arm) inside the malignancy block. The footnote states that the event was a treatment-emergent lymphocyte morphology abnormality with no diagnosis made. The malignancy total of three in each active arm equals the non-melanoma skin cancer count plus the other-malignancy count, and the text lists three malignancies per active arm. This is a labelling question only and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a printed percentage with one decimal, the kernel rounding half-unit is 0.05 points. Under the kernel tolerance used here, a row flags only when the derived and printed values differ by more than two half-units, which is 0.10 points. A one-count change at the placebo denominator of 212 moves that count's percentage by 100 divided by 212, which is 0.47 points. Such a change would exceed the 0.10-point tolerance and would be flagged. For the 15 mg and 30 mg arms, a one-count change moves a percentage by 0.47 and 0.46 points respectively, which is also above the tolerance. For the race block, the printed percentages reproduce at the printed arm sizes and at no denominator from ten below to ten above each arm size (checked for the non-zero cells). The sealed rows therefore test the printed counts against the printed denominators.

Value that would reproduce a printed row. For the Table 1 blocks, the printed value is reproduced exactly by the printed count and the printed arm size. No different count is needed.

## Falsification Checks & Alternative Explanations

The first alternative explanation is a different denominator. The 642 randomised figure could have been used for the Table 1 percentages, but for the race block the printed percentages reproduce only at the treated arm sizes (212, 211 and 218), and no denominator within ten of each arm size reproduces them. The second is the randomised versus treated population: the paper discloses 642 randomised and 641 treated, and the registry records 642, so the difference of one is disclosed and explained. The third is the Table 4 lymphoma label, which the footnote explains as a morphology finding rather than a diagnosis; this is a labelling matter and does not change any count sum.

The rounding explanation accounts for the near-threshold rows listed above. Each of those printed values lies inside its derived bounds, and none is treated as a finding. The grade 3 neutrophil discrepancy is also explained by rounding of a small count: a difference of 0.05 points is under the 0.2-point threshold for rounding-only discrepancies.

The denominator of the 84.6 percent completing week 24 is the randomised count. This is a stated denominator choice and is not treated as a finding. No p-value in the paper was recomputed, because the paper prints only inequality p-values and no test statistic; the nominal Cochran-Mantel-Haenszel and mixed-model p-values cannot be reproduced from the printed tables.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the PMC full text, the ClinicalTrials.gov record for NCT03104374, and derived values computed from them. The online supplement (including supplementary tables S3 to S5 and the figures cited as online supplemental) was not available in the cache and was not audited. Patient-level data were not available, so the mixed-model repeated-measures and Cochran-Mantel-Haenszel p-values, and the stratified analyses, cannot be recomputed. The verdict of REPRODUCED_CLEAN rests on the three Table 1 count-sum checks; the registry comparison is supporting evidence.

The verdict does not address the design, the choice of endpoints, the adequacy of the sample size, or the clinical interpretation of the results. Printed values, derived values and the interval recomputations are identified as such above. No figure values were used.
