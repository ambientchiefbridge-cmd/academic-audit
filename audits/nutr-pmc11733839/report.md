# Audit Report: Associations between the incidence of Fuchs' endothelial corneal dystrophy and menopausal hormone therapy use and exposure to endogenous estrogen.

- Work ID: `nutr-pmc11733839`
- Track: `nutrition-epi`
- DOI: `10.1016/j.maturitas.2024.108132`
- PMCID: `PMC11733839`
- Journal: Maturitas

## Target Work & Canonical Source Anchors

The target is a prospective cohort analysis in the Women's Health Initiative Observational Study (WHI OS), published in Maturitas in 2025. It analyses 22,980 postmenopausal women without prevalent Fuchs' endothelial corneal dystrophy (FECD) at baseline, with 1,382 incident cases identified from Medicare claims through 2019. Serum estradiol was measured in a subset that the Methods describe as 2,174 women. The canonical source is the PMC full-text JATS XML, `pmc_pmc11733839` (`jats_xml`), with its digest recorded in the source snapshot. Supplemental Tables 1 and 2 are cited in the Results but are not in the cached full text. They were not retrieved, and no check depends on them.

## Audited Claims & Verbatim Quotes

Three claims were audited against the printed tables and text.

1. Headline ratio (Abstract, Results, Table 3): current estrogen with or without progesterone versus never use, Model 1 hazard ratio 0.89 with 95 % CI 0.79 to 0.997. Table 3 prints "Current 8073 475 0.88 (0.78–0.99) 0.89 (0.79–0.997)". Check `chk-t3-ept-current-model1-ci` reproduces.
2. Table 3, estrogen without progesterone, current versus never, Model 1: hazard ratio 0.88 with 95 % CI 0.76 to 1.10. Table 3 prints "Current 4799 276 0.89 (0.77–1.03) 0.88 (0.76–1.10)". Check `chk-t3-enop-current-model1-ci` is a discrepancy (see below).
3. Table 4 caption and Methods: the caption reads "by serum estradiol levels (n = 2171)", and the Methods state "Measures of total serum estradiol (pg/mL) were available among 2174 women". The five printed quintile totals are 407, 437, 463, 432 and 435. Check `chk-t4-estradiol-n-flow` is a discrepancy (see below).

## Deterministic Forensic Verification

Sealed checks: 10. Two are FINDING_CONFIRMED, both tier 2 table arithmetic and neither affecting the headline. One is a passing ratio check. Seven are contingency checks that reproduce the printed percentages of Table 2.

Findings:

- `chk-t3-enop-current-model1-ci` (table_ratio_and_subgroup, log_ratio_ci_midpoint). The printed limits 0.76 and 1.10 have a log-scale midpoint of 0.9143 (derived), and the hazard ratios consistent with those limits under rounding lie between 0.9092 and 0.9194 (derived). The printed 0.88 lies outside that range. Under half-unit rounding, a printed hazard ratio of 0.88 implies an upper limit between 1.0008 and 1.0374 (derived), not 1.10.
- `chk-t4-estradiol-n-flow` (claim_consistency, flow). The five quintile totals sum to 2174 (derived), matching the Methods sentence and not the caption's 2171. The difference is 3 women, and the caption value differs from 2174 by one changed digit.

Rows run and outcome:

- Table 1 hazard-ratio cells: 31 run, all pass the log-scale midpoint test within the half-unit tolerance. The tolerance is taken on the log scale as 0.005/HR plus half of (0.005/lower + 0.005/upper). Four cells sit at or above 70 percent of their tolerance: Table 1 overweight (0.82 of tolerance), Table 1 obesity III (0.73), Table 3 more than 10 years age-adjusted (0.75) and Table 4 quintile 4 age-adjusted (0.79). All four pass.
- Table 3 hazard-ratio cells: 24 run; 23 pass; 1 discrepancy, sealed above.
- Table 4 hazard-ratio cells: 16 run, all pass.
- Table 2 percentages: nine categorical blocks were run. Seven were sealed, one check per block with all passing cells in the check: ethnicity (9 cells), race (15), education (18), smoking (9), pack-years (15), BMI (18) and diabetes (6), 90 cells in total. Each cell reproduces its count divided by the printed group total at one decimal. The physical-activity and diet-quintile blocks (30 cells) were recomputed by script with the non-missing denominator, and all reproduce. They were not sealed, because that denominator is a sum of five printed cells with no printed total, and a binding takes two operands.
- Table 2 race block: the AI/AN and NHPI rows are printed as suppressed ("c"). The printed rows sum to 10833, 4032 and 8053 against group totals of 10863, 4044 and 8073, a gap of 30, 12 and 20 (62 in total). That gap equals the printed Table 1 AI/AN and NHPI totals (52 + 10), so it is not a finding.
- Count sums: the ten Table 1 blocks each sum to 22,980, and the incident rows of six blocks sum to 1382. Table 2 group totals sum to 22,980. Table 3 totals and case counts sum as printed, with the exception below. Count-only sums are not substantive and do not count toward the verdict.
- Table 3 time-varying block: the cases total 1383 (566 + 458 + 359), against 1382 cases in the baseline rows. Both blocks carry the label "Follow-up through 2019", but the paper does not state how a time-varying case is defined. The one-case gap is not a rounding effect, since both are whole counts. It is reported here without a sealed check because the case definition for the time-varying records is not stated.
- Chi-square p values in Table 2 are printed as "<0.001". Recomputed by script from the printed counts (uncorrected Pearson): ethnicity p = 0.0002, race p = 8.3e-50, education p = 1.1e-28, smoking p = 2.2e-11, pack-years p = 3.3e-09, BMI p = 9.6e-73, diabetes p = 1.5e-12. The age ANOVA from printed means and SDs gives F = 168.3 (derived), p < 0.001. These p values are not bound to a kernel input and are not sealed. The race comparison uses Fisher's exact test per the footnote and was not recomputed.
- Text claims checked against the tables: the abstract's 1382 cases and AIR 5.0 (4.8–5.3), the hazard ratios 1.02 (0.88–1.18) and 0.89 (0.79–0.997), the duration hazard ratios 0.90 and 0.95 with p-trend 0.36, and the tertile hazard ratio 1.01 (0.88–1.15) with p-trend 0.87 all match Table 3. The time-varying 0.84 (0.72–0.99) matches its printed row.
- Average follow-up of 12.0 years is consistent with the printed rate and case count. Derived person-time is 1382 / 0.00505 to 1382 / 0.00495, about 273,663 to 279,192 person-years, which gives 11.9 to 12.1 years per woman on average (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the estrogen-without-progesterone Model 1 cell, two versions of the printed values agree with the rounding rules. If the printed hazard ratio 0.88 is correct, the upper limit that matches the printed lower limit 0.76 lies between 1.0008 and 1.0374 (derived). If the printed interval is correct, the hazard ratio that matches it lies between 0.9092 and 0.9194 (derived). The paper does not say which value was transcribed incorrectly. Under either version the interval includes 1, so the reported non-significance for that row does not change.

For the Table 4 total, the caption value 2171 would be correct only if three women were excluded from the partition without any statement. The quintile totals and the Methods both give 2174. No estradiol-level hazard ratio or trend p value depends on the caption total, and the headline result from Table 3 does not use this subset.

## Falsification Checks & Alternative Explanations

Each finding was rerun under the benign alternatives that the paper does not rule out.

- Asymmetric confidence interval. The Methods state proportional hazards models with 95 % CIs, run in SAS 9.4, and name no asymmetric or profile-likelihood method. Under a symmetric log-scale interval, an HR of 0.88 cannot come with an upper limit of 1.10. An asymmetric interval would need to be disclosed, and it is not.
- Subgroup missingness. The Methods disclose removal of women with missing covariate or estrogen-exposure data. The analysed N for each Model 1 column is not printed. Missingness changes the sample but not the interval geometry, so it does not account for the mismatch.
- Other denominators for the estradiol total. A different definition of a usable serum estradiol measure could in principle give 2171, but no definition or exclusion is printed, and the printed rows sum to 2174.
- Other ratios. The other 23 Table 3 cells pass, as do all 31 Table 1 cells and all 16 Table 4 cells, so the mismatch is confined to one printed row.

Neither finding changes the abstract's hazard ratios for current hormone therapy use (0.89, 0.79 to 0.997), which reproduce from Table 3. Both are classified as not affecting the headline.

## Limitations & Scope of Verdict

This audit covers only printed values in the cached full text: Tables 1 to 4, the Methods, and the Results text. Supplemental Tables 1 and 2 were not retrieved. Person-time is not printed, so the annualized incidence rates and their confidence intervals cannot be recomputed. The outcome is ascertained from Medicare claims, and the paper prints no individual-level data, so no check reruns the Cox models. The verdict concerns the arithmetic consistency of the printed numbers. It makes no statement about causal interpretation, the biological explanations the paper discusses, or the cohort definition.
