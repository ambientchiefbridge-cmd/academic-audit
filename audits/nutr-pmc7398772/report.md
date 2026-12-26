# Audit Report: Long-term dietary flavonoid intake and risk of Alzheimer disease and related dementias in the Framingham Offspring Cohort.

- Work ID: `nutr-pmc7398772`
- Track: `nutrition-epi`
- DOI: `10.1093/ajcn/nqaa079`
- PMCID: `PMC7398772`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc7398772` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7398772&retmode=xml` (SHA-256: `262cf5cc83cb34ca7f38100de3226bf8b4bbc81a4762ba768fed0e4d010a8003`)

The target is a prospective cohort analysis of 6 flavonoid classes and total flavonoid intake in the Framingham Heart Study Offspring Cohort, exams 5 through 9. The analytic sample is 2801 participants for ADRD (193 events, 187 in Model 3) and 2800 for AD (158 events, 153 in Model 3), with mean follow-up of 19.7 years. Exposure is a cumulative average of food-frequency intake, grouped into percentile categories (<=15th, >15th to 30th, >30th to 60th, >60th). The audited material is the JATS full text, Tables 1 to 4 and the results and abstract text. The supplementary figure and Supplemental Tables 1 and 2 are not downloaded and are not retrieved in this audit.

## Audited Claims & Verbatim Quotes

The abstract and results text give three hazard ratios for ADRD in the highest category (>60th) against the lowest (<=15th), after multivariable and dietary adjustment: flavonols 0.54 (0.32, 0.90; P = 0.003), anthocyanins 0.24 (0.15, 0.39; P < 0.001) and flavonoid polymers 0.58 (0.35, 0.94; P = 0.03). The results text ties these to Table 3, Model 3. Each printed value matches the Table 3 Model 3 cell exactly, which is recorded as three matched claim checks.

The abstract and results text also state 2801 participants, 193 ADRD events, 158 AD events, 187 ADRD events and 153 AD events in Model 3. These agree with the table footnotes. The Table 2 values quoted in the text (mean baseline age 59.1 years, 95% CI 58.9 to 59.4; 52.0% female; 60.4% with at least a college degree) match the printed Table 2 entries. Table 2 values are age- and sex-adjusted, so they are not raw means.

The discussion states that the highest polymer intake was associated with a 36% lower AD risk. Table 4 Model 3 prints 0.64 for that cell, so 1 minus 0.64 gives 36%. The statement is derived from the printed hazard ratio and is not a separately printed value.

## Deterministic Forensic Verification

Rows run: all 126 non-reference hazard ratio cells in Tables 3 and 4 (7 exposures, 3 models, 3 non-reference categories, 2 outcomes). Each cell was tested with the log-scale CI midpoint check (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`), using the coarsest decimal count printed in that cell (1 or 2). Sealed: 126 checks, all passing. The largest deviation divided by its rounding bound is 0.80 (Table 4, flavones, Model 3, category 2, 0.67 (0.36, 1.28)). The rounding bound combines a half unit at the printed decimals for the point estimate and for both interval limits, propagated to the log scale. Derived values are these bounds and the deviations, computed in code. Printed values are the hazard ratios and interval limits.

Matched claims: three `claim_consistency` checks compare the results-text values 0.54, 0.24 and 0.58 with the Table 3 Model 3 cells. Each matches exactly at two decimals.

Count arithmetic (not sealed, because count-only sums are not substantive): for each of the seven exposures, the Table 3 category counts sum to 2801 participants and 193 events, and the Table 4 counts sum to 2800 participants and 158 events. All 14 sums are exact. The participant flow reconciles: 3127 minus 146 without a valid FFQ minus 8 with prevalent ADRD gives 2973, and 2973 minus 172 exclusions gives 2801. For AD, 3127 minus 146 minus 7 gives 2974, and 2974 minus 174 exclusions gives 2800. The baseline exam counts sum to 2801 (ADRD) and 2800 (AD).

Not testable: no per-cell P value is printed, so no `nhst` check was run. The P-trend values depend on a regression on category medians whose inputs are not printed, so they cannot be reproduced from the printed values. Model 2 and Model 3 category counts are not printed, so their totals were checked only as printed.

Duplicate-phrase cells: four cells (Table 3, flavones Model 1 category 3; flavan-3-ols Model 3 category 3; polymers Model 1 category 4; polymers Model 3 category 3) match their printed text more than once in Table 3. The check cites the first table match. The numbers in every match are identical.

Checks in this bundle: 129 sealed (126 log-scale midpoint checks, 3 matched claims).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three headline Model 3 cells, the deviations and rounding bounds on the log scale are: flavonols 0.54 (0.32, 0.90), deviation 0.0062 against a bound of 0.0198; anthocyanins 0.24 (0.15, 0.39), deviation 0.0078 against 0.0439; polymers 0.58 (0.35, 0.94), deviation 0.0111 against 0.0184. All three lie inside their bounds. For the flavonols cell, the geometric midpoint of the interval limits is 0.5367, and the printed point estimate 0.54 lies within rounding of it. No printed value would have to change to reproduce any cell within its bound.

The percentages stated in the discussion are derived from the printed hazard ratios. Polymers in AD, highest category, 0.64 gives 36% lower risk. Flavan-3-ols in ADRD, 0.69 gives 31% lower risk. Total flavonoids in ADRD, 0.73 gives 27% lower risk, and in AD, 0.71 gives 29% lower risk. The discussion describes total flavonoids and flavan-3-ols together as about 30%, which approximates these values. The lag sensitivity analysis states that the change in lag excluded about 30% of ADRD cases. The printed count is 55 of 193, which is 28.5%.

## Falsification Checks & Alternative Explanations

The methods quote used for every check is "We used Cox proportional hazards regression models to estimate the HRs." The log-scale midpoint check tests whether the printed interval is symmetric on the log scale around the printed estimate. It does not test the variance method. The paper does not state whether the intervals are Wald or profile-likelihood intervals, so the check does not depend on that choice.

Table 2 and Table 3 print different counts for the two lowest total flavonoid categories (421 and 419 in Table 2, 419 and 421 in Table 3). This is not a contradiction. Table 2 is titled as baseline characteristics, and its category ranges (up to 93.2, 93.3 to 140.9, 141.0 to 260.7, from 260.8 mg/d) and overall median (212.7) differ from the Table 1 cumulative-average cutoffs (122.6, 174.6, 296.8) and median (251.7). Table 2 therefore groups people on a different intake measure from the cumulative average that defines the Table 3 categories, so the two sets of counts need not agree.

The Table 2 footnote gives exam cycles 5 through 8, while Table 1 and the Methods give 5 through 9. This is also consistent, because the Methods report baselines only at exams 5, 6, 7 and 8 (2525, 180, 67 and 29 participants), while the cumulative averages extend to exam 9.

Non-findings within rounding: the deviations for all 126 cells are inside their half-unit rounding bounds. The three matched text values agree exactly with Table 3.

Not retrieved: the supplementary items, including the total flavonoid sensitivity estimate 0.58 (0.32, 1.08) with P-trend 0.05, the "about 40%" statement, and the 10-year lag results. The 0.58 (0.32, 1.08) interval is printed in the main text but is not among the sealed checks.

## Limitations & Scope of Verdict

This verdict covers internal consistency of the printed hazard ratios, interval limits, counts and text values. It does not test the associations, causal interpretation, the covariate choices, or the P-trend values, which depend on unpublished regression inputs. Individual participant data are not available to the audit, and the paper states that the data cannot be distributed. The supplement is not retrieved, so statements that rest only on supplemental tables are not audited. Derived percentages are computed from printed values and carry the rounding of those values. The overall verdict is REPRODUCED_CLEAN because the printed hazard ratios and their intervals pass every deterministic check in this bundle.
