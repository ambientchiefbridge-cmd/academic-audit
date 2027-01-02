# Audit Report: Evaluation of leukopenia during sepsis as a marker of sepsis-defining organ dysfunction. 2021 PloS one

- Work ID: `nutr-pmc8224900`
- Track: `nutrition-epi`; observational retrospective cohort analysis
- PMCID: `PMC8224900`
- Journal: PLoS ONE (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc8224900` (`jats_xml`): the cached full-text JATS XML for PMC8224900, read for all tables, text and Table 2 and Table 3 values.

The target is a retrospective cohort of 5,909 ICU admissions with suspected infection drawn from a public critical-care database (2008 to 2012). Leukopenia (WBC below 4000/μL) is compared with leukocytosis (above 10,000/μL) for in-hospital mortality, using nested logistic regression models (Table 2) and a comparison of beta estimates before and after adjustment for SOFA components (Table 3). The registry and the supplementary S1 and S2 tables were not retrieved. The figures were not read as image data.

## Audited Claims & Verbatim Quotes

Table 1 prints the cohort as N = 5,909 and gives counts with percentages for race, gender, WBC category, in-hospital mortality by WBC category, and infection type. The Results text states that "We identified 5,909 ICU patients with suspected infection; 250 (4.2%) had leukopenia" and that "1,081 (18.3%) patients died in the hospital. Mortality was 27.2% for patients with leukopenia, 20.4% for patients with leukocytosis and 15.0% for patients with normal WBC." The text also gives the neutrophil and lymphocyte categories among 5,310 patients with complete differentials, including "275 (5.1%) patients had a lymphocytosis >1700 /μL".

Table 2 prints odds ratios with 95% confidence intervals and p-values for four models. The abstract states the unadjusted OR as 1.5 (95% CI 1.1–1.9), the adjusted OR as 1.6 (95% CI 1.2–2.2), and the SOFA-adjusted OR as 1.1.

## Deterministic Forensic Verification

Thirteen checks were sealed in the contingency kernel. Eight reproduce (REPRODUCED_CLEAN): race rows other than Other/Unknown (chk-1), the WBC category counts (chk-3), mortality for Normal WBC and Leukopenia (chk-5), the neutrophil categories (chk-8), the lymphopenia and normal lymphocyte counts (chk-10), the leukopenia subgroup counts over N (chk-11), the gender row (chk-12) and entire-cohort mortality (chk-13). Five fail and are sealed as discrepancies: Other/Unknown race 658 (11.2%) (chk-2), infection type N/A 5 (0.01%) (chk-4), leukocytosis mortality 316 (20.4%) (chk-6), the three mortality counts against the total of 1081 (chk-7), and lymphocytosis 275 (5.1%) (chk-9). Checks chk-6 and chk-7 are one defect: both test the printed count of 316, and a count of 619 satisfies both. The five failing checks therefore concern four printed values.

The 15 infection-type rows were also recomputed against N = 5,909 to one decimal: all 15 reproduce, and they are not a partition, so they were not sealed as a set. Only the rows listed above were sealed.

Table 2: the p-value for each model was compared with the range implied by the rounding of its OR and CI at one decimal. All four p-values lie inside the implied ranges. For model 1 the point estimate gives p = 0.0036 against the printed 0.01, but the rounding range is 0.0003 to 0.0186, so the printed value is not a discrepancy.

Table 3: the six percentage changes in beta estimates (-92, -24, -38, -19, -14, +5) were recomputed by hand from the printed betas and each reproduces. No kernel check applies to these values, so they are not sealed.

The text also states the unadjusted comparison. Using the printed 27.2 and 20.4 per cent and the printed group sizes, the crude odds ratio is 1.453 with 619 leukocytosis deaths (which the printed totals imply) and 3.205 with the printed count of 316. The crude 95% CI on 619 deaths is 1.09 to 1.95 and p is 0.012 (derived), which match the printed 1.1 to 1.9 and 0.01. The printed OR of 1.5 matches the percentage, not the count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the leukocytosis mortality row, the printed percentage is reproduced only by 616 to 619 deaths (of 3027). The printed cohort total of 1081 less the Normal (394) and Leukopenia (68) deaths implies 619, and 619 of 3027 is 20.45 per cent, which rounds to 20.4. The printed count of 316 gives 10.44 per cent and would close the total only if 303 deaths were missing from the table. The three category counts therefore sum to 778 against 1081. Two of the three mortality percentages (15.0 and 27.2) reproduce from their own denominators.

For the race row, the Other/Unknown count of 658 gives 11.14 per cent of 5,909, which rounds to 11.1, not the printed 11.2. Counts of 659 to 664 would reproduce 11.2, but changing the count breaks the race partition: the other four race rows sum to 5,251, so only 658 gives the printed N of 5,909. A one-digit change to the printed percentage (11.1 to 11.2) reproduces the exact value.

For the infection-type row, 5 of 5,909 is 0.08 per cent. No whole count on N = 5,909 rounds to 0.01 per cent. The printed value would reproduce with one digit changed (0.08 to 0.01). The text states the same five patients without ICD-9 codes, so the count of five is confirmed. This row is a per-row percentage of N, not a partition, and it is tested only against N.

For the lymphocytosis row, 275 of 5,310 is 5.18 per cent, which rounds to 5.2. The counts that reproduce 5.1 per cent on 5,310 are 269 to 273, and 275 lies outside that range. The printed value would reproduce with one digit changed (5.2 to 5.1).

Unsealed items: the leukocytosis IQR printed as 1280–1940 /μL (Table 1, median 15.2) does not bracket the median under the units printed in that row, and the neutrophil text gives a median of 9000 /μL with an IQR of 6000–1310, whose upper limit is below the median. No kernel check tests medians or IQRs, so these are reported here and not sealed.

## Falsification Checks & Alternative Explanations

Missing data and exclusions were considered. The Methods exclude patients with chronic leukopenia causes, patients whose suspected infection began more than 24 hours after admission, and patients with a minimum WBC below 1000/μL. The text states that five patients without ICD-9 codes were excluded only in a sensitivity analysis (n = 5904). None of these exclusions is printed against the mortality rows or the race row, and the categories of the WBC and mortality tables partition N = 5,909 (3,027 + 2,632 + 250 = 5,909). So a smaller denominator is not stated and was not accepted for any sealed row.

Rounding was considered. Truncation rather than rounding was tested. It does not reproduce the race value (11.136 becomes 11.1). It does give the lymphocytosis value (5.179 becomes 5.1), but the same sentence prints 49.8 for 2642 of 5,310 (49.755), which is rounded and not truncated, so truncation is a possible slip in one cell and not the rule in use. The half-unit tolerance was applied to every sealed percentage, and each failure lies beyond it.

Alternative denominators were considered. For the leukocytosis row, the only count range that reproduces 20.4 per cent is 616 to 619 on 3,027. For the lymphocytosis row the only counts that reproduce 5.1 per cent on 5,310 are 269 to 273. No other printed base is stated for these rows.

Weighting and adjustment were considered. The Methods describe the regression models for the odds ratios, and no weighted or adjusted count or percentage is described for Table 1 or the text percentages.

The Table 2 p-values were tested as described above. The Table 3 beta before adjustment (0.37) matches the crude log odds ratio of 0.374 from 68 of 250 against 619 of 3,027 deaths (derived). It rests on the implied count of 619, so it is listed here and not sealed.

The text states that, in the differential-based analysis, leukopenia "remained associated with increased risk of mortality compared with leukocytosis (OR 2.3, 95% CI 1.6–3.2)" with the reference to S1 Table. That table was not retrieved, so the OR 2.3 is not tested.

## Limitations & Scope of Verdict

The verdict covers the printed text, Table 1, Table 2 and Table 3 as cached. The supplementary tables S1 and S2 and the figures were not retrieved or read. The adjusted odds ratios cannot be recomputed from the printed summaries, because the patient-level data are not part of this bundle. The five failing checks concern four printed counts and percentages; none is a regression estimate. The crude comparison is consistent with the percentage reading (619 deaths) and not with the printed count (316), and the printed crude OR, its interval, its p-value and the Table 3 beta all fit 619. The impact is therefore recorded as not affecting the headline. The adjusted models were not recomputed.
