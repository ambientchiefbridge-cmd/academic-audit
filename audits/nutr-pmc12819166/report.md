# Audit Report: Midlife and late-life population attributable fractions of risk factors for dementia in the United States: The Dementia Risk Prediction Project.

- Work ID: `nutr-pmc12819166`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71065`
- PMCID: `PMC12819166`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

- `pmc_pmc12819166` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12819166&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The target is a 2026 cohort analysis from the Dementia Risk Prediction Project (DRPP), pooling six US longitudinal cohorts with 37,931 participants and 5,610 incident dementia cases. Risk factors were measured in midlife (ages 45 to 64) and in late life (65 and older). Hazard ratios from cohort-specific Cox models were pooled by random-effects meta-analysis and converted to population attributable fractions (PAFs) and potential impact fractions (PIFs) using prevalences from NHANES 2013 to 2020. The analysed samples are 26,336 participants in midlife and 29,398 in late life. The canonical source is the PMC JATS record above. Supporting Information (Tables S1 to S8, Figures S1 and S2) is listed by the publisher and was not retrieved.

## Audited Claims & Verbatim Quotes

The audit compared the Abstract, Results, Discussion and Interpretation with Table 1 (sample characteristics) and Table 2 (hazard ratios, PAFs, PIFs). It also recomputed PAFs from the printed prevalences and hazard ratios.

- Table 2, late-life physical inactivity, potential impact fraction: "0.6 (0.9, 2.3)".
- Results, late-life physical inactivity: "15% reductions in physical inactivity (82,052, 1.6%)".
- Depression cut-offs: Methods "≥ 10 for the 10‐item assessment, or ≥ 9 for the 11‐item assessment"; Table 1 footnote "≥ 10 for the 11‐item assessment, or ≥ 9 for the 10‐item assessment".
- Table 1, midlife and late-life dementia columns: "Female 2524.0 (60.5%)", "11,974.0 (54.0%)", "2630.0 (56.1%)", "11,839.0 (47.9%)", "Male 1647.0 (39.5%)", "10,193.0 (46.0%)", "2060.0 (43.9%)", "12,869.0 (52.1%)".
- Results, midlife sample: "(from 26,336 participants, 56.9% female" and Results, late-life sample: "(from 29,398 participants, 49.2% female".
- Methods, descriptive statistics: "We described the baseline characteristics of our sample using frequencies (percent) and means (standard deviation [SD])."
- Methods, intervals: "We used 1000 Monte Carlo simulations to combine the uncertainty across prevalence and PAF estimates to calculate 95% confidence intervals (CIs) for PAFs."
- Methods, missing data: "To account for missing data, we used the R package jomo to impute missing variables and covariates".

## Deterministic Forensic Verification

Eight checks are in `proof.json`. Three are discrepancies and five reproduce.

1. `regression_consistency`, Table 2 late-life physical inactivity PIF: point estimate 0.6, 95% interval 0.9 to 2.3. The point estimate lies 0.3 below the lower limit. Result: REGRESSION_CI_STAT_IMPOSSIBILITY. The interval midpoint is 1.6.
2. `contingency`, midlife sample total: Table 1 midlife column counts 4171 (dementia) and 22167 (no dementia) sum to 26,338. The Results text gives 26,336 for the same sample. Result: CONTINGENCY_MARGIN_IMPOSSIBILITY, a two-participant difference, one digit changed.
3. to 6. `contingency`, Table 1 sex percentages by column, reproduced on the column N: midlife dementia 60.5 and 39.5; midlife no dementia 54.0 and 46.0; late-life dementia 56.1 and 43.9; late-life no dementia 47.9 and 52.1. Result: REPRODUCED_CLEAN in each of the four checks, eight cells in all.
7. `contingency`, late-life count total: Table 1 late-life columns 4690 and 24708 sum to the text total of 29,398. Result: REPRODUCED_CLEAN.

8. `claim_consistency`, matched mode, late-life physical inactivity PIF: the Results text, citing Table 2, gives 1.6% for a 15% reduction; Table 2 prints 0.6. The gap of 1.0 is ten times the combined rounding tolerance of 0.1. Result: CLAIM_CONSISTENCY_MISMATCH. The printed PAF of 10.38 times 0.15 is 1.56, which supports the text.

Counts for this bundle after review: eight checks run, eight sealed. Three failed and five passed. Other rows were verified by hand and are not sealed. All sixteen PAFs in Table 2 reproduce from the printed prevalence and hazard ratio with Levin's formula, within the rounding bounds of the prevalence (half unit at one decimal) and the hazard ratio (half unit at two decimals). Each PAF interval contains its point estimate, and each hazard ratio lies within its interval. The Table 1 race and ethnicity blocks sum to their column Ns, and every count with a percentage in Table 1 reproduces on its column N. The hazard ratios and PAFs quoted in the Results agree with Table 2 after rounding, as do the other late-life and midlife PIFs, except midlife depression (0.1% in the text, 0.2 in Table 2), whose gap equals the combined rounding tolerance.

Not sealed, with reasons. (a) The Results give the midlife female share as 56.9% of 26,336. The midlife Table 1 female counts (2524 and 11974) give 14498 of 26,338, or 55.05%. The female count is not printed as a single number, and the automated sum binding cannot read the thousands separator in 11,974.0, so this comparison was recomputed by hand and left unsealed. The gap is 1.85 percentage points, far beyond rounding, and the two-participant difference in N does not affect it. The same calculation for late life gives 49.2%, as printed. (b) The combined PAFs, 22.7% for midlife and 16.5% for late life, are described as communality-weighted, but no combining formula is given. A literal weighted sum of PAF times communality gives 43.6% and 19.6%, and a weighted mean gives 8.4% and 4.3%. Neither reproduces the printed values, so the comparison is not deterministic. (c) The Interpretation gives the midlife combined PAF as 22.6%, against 22.7% in the Results and Abstract. The difference of 0.1 percentage point equals the combined half-unit tolerance at one decimal, so it is within rounding. (d) The Discussion gives the midlife mean age as 52.4 years. The Table 1 column means weight to 52.5, with rounding bounds from 52.45 to 52.55. The value is at the edge of that range and the analysed sample may differ by two participants, so it is not sealed. (e) The Methods set the depression cut-off at 10 for the 10-item scale and 9 for the 11-item scale, while the footnotes of Tables 1 and 2 give the reverse. The kernel allows a gap of 1 between two whole numbers as rounding, so it does not flag 10 against 9, and the paper does not show which rule was applied.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the PIF row, the printed point estimate of 0.6 sits 0.3 below the printed lower limit of 0.9. The interval midpoint is 1.6. A transcription of the point estimate as 0.6 in place of 1.6 would make the row internally consistent. A percentile interval from a simulation can exclude the point estimate only when the simulated distribution is strongly skewed. The paper describes Monte Carlo intervals for PAFs and does not describe the skew for the PIFs. The Results text prints this PIF as 1.6%, which confirms that reading. The Abstract does not cite it, so no headline figure depends on this row.

For the midlife sample total, the Table 1 counts sum to 26,338 and the text gives 26,336. A change of one digit (8 to 6) closes the gap. The paper does not explain the two-participant difference. The Table 1 counts and the text both give 4171 midlife dementia cases, so one of the two printed totals is misprinted or a two-participant exclusion is unstated. No percentage in the text depends on the difference.

The combined midlife and late-life PAFs are the largest figures in the Abstract. They could not be reproduced from the printed per-factor PAFs under any combining formula tested (a weighted sum, a weighted mean and a product form), so their construction cannot be checked from the printed values.

## Falsification Checks & Alternative Explanations

For the PIF row, the alternatives considered were a transcription error in the point estimate, a skewed simulation distribution, and an interval from a different method. The paper gives no separate interval method for PIFs. The footnote to Table 2 gives only the adjustment set and the abbreviations. The transcription explanation is supported by the 1.6% in the Results text and by the PAF times 0.15.

For the depression cut-off, both passages define the same CESD variable for the same analysis, and no footnote states a different rule for the tables. The audit does not establish which version was used in the analysis.

For the midlife total, the alternatives considered were a survey-weighting difference, an exclusion applied after Table 1, and a two-participant imputation effect. The Methods describe imputation of missing covariates rather than case deletion, which argues against an exclusion that would explain the gap. The survey-weighting explanation does not apply because the counts are unweighted. The Supporting Information cohort tables (Table S5) were not retrieved and could show a different midlife count.

For the sex percentages, the sums of each column across its categories match the column N. The column percentages reproduce, so no alternative denominator explains them.

The midlife female share of 56.9% is not sealed. If the text refers to a subset that Table 1 does not show, the gap would be explained. The Supporting Information tables were not retrieved to check that.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached JATS record and the checks in `proof.json`. It does not assess the cohort design, the harmonisation of risk-factor definitions across cohorts, the random-effects meta-analysis, the choice of the Levin formula (which the paper notes uses adjusted rather than causal relative risks), or the causal interpretation of the PAFs.

Supporting Information Tables S1 to S8 and Figures S1 and S2 were not retrieved. The midlife female share and the cohort-level numbers could not be checked against them. The NHANES prevalences and their standard errors were taken as printed. The Monte Carlo intervals for PAFs and PIFs cannot be reproduced without the simulation inputs.

The three sealed discrepancies concern one point estimate in Table 2 (two checks) and a two-participant count. None changes a reported headline percentage. The verdict does not state which printed value is correct, only that the printed values cannot all be correct as printed.
