# Audit Report: Effects of intermediate and long-term exposure to ambient air pollution and temperature on hospital admissions with second cardiovascular events among medicare beneficiaries.

- Work ID: `nutr-pmc12810584`
- Track: `nutrition-epi`
- DOI: `10.1016/j.envint.2025.109617`
- PMCID: `PMC12810584`
- Journal: Environment international

## Target Work & Canonical Source Anchors

The audited article is a 2025 cohort study of Medicare fee-for-service beneficiaries from 2000 to 2016. It examines repeat myocardial infarction (MI) and ischemic stroke admissions in relation to monthly PM2.5, NO2, O3 and temperature exposure averaged over one to twelve months. The source is the JATS XML for PMC12810584, recorded as `pmc_pmc12810584` (`jats_xml`). Its cached source hash is listed in `source_snapshot.json`. Supplementary tables (S1 to S5), supplementary figures (S1 and S2) and the subgroup and low-concentration figures (Figures 1 to 7) were not retrieved as numeric sources, so they are not used as inputs.

The article prints three tables. Table 1 gives demographic counts and percentages for the MI and stroke cohorts. Table 2 gives exposure percentiles. Table 3 gives hazard ratios with 95% CIs for each pollutant and exposure window.

## Audited Claims & Verbatim Quotes

The main claims checked are the abstract and Results statements that each microgram per cubic metre increase in one-year PM2.5 raised the hazard of a second MI admission by "1.1% (95% CI: 1.0%−1.2%)" and of a second stroke admission by "0.9% (95% CI: 0.8%−1.1%)". Table 3 prints the corresponding hazard ratios as 1.011 (1.010, 1.012) for MI and 1.009 (1.008, 1.011) for stroke at 12 months.

The Results also state that "Of the 2,894,100 individuals who had an MI, 14.1 % eventually developed a second MI" and that "Of the 2,549,839 individuals who had a stroke, 13.2 % eventually had a second stroke." Table 1 prints 408,164 second MI admissions and 337,382 second stroke admissions.

Table 1 gives the demographic counts for both cohorts. For example, the sex row reads "Sex: Female | 1,401,978 (48.4) | 1,478,879 (58.0)", and the Medicaid row reads "Medicaid-Eligible: Yes | 21,108,281 (15.2) | 22,192,529 (20.6)". The methods state that "Our data was formatted in a long format with each observation representing a person-month of data."

## Deterministic Forensic Verification

Substantive checks: four Table 1 blocks were run as contingency checks, each with both cohorts as rows and the printed totals as row denominators. Sex, race and Medicaid-eligibility were checked against individual totals or person-month totals as printed. Age was checked against person-month totals. Two further checks tested the Results percentages (14.1% and 13.2%) against the second-admission counts in Table 1. All six checks pass. Together they cover 22 printed percentages: 4 in the sex block, 6 in the race block, 4 in the Medicaid block, 6 in the age block, and the 2 Results percentages.

Counts of rows run, passed and sealed, taken from the verifier after the final seal: contingency checks, 6 run, 6 pass, 6 sealed, covering 20 Table 1 percentage cells plus 2 Results percentages. Table 1 count reconciliations, 4 blocks run, 4 sum exactly to the printed totals. Table 2 percentile ordering, 20 rows run, 20 pass. Table 3 containment, 40 hazard ratios run (20 MI, 20 stroke), 40 pass. Each printed percentage reproduces at one decimal from its count and denominator, and each block sums to its printed total.

Table 3 hazard ratios have CIs of width at most 0.003. Under the log-midpoint rule, intervals this narrow can only flag ratios at their edges, so those checks are containment-only and are not counted as substantive. The results are consistent with the printed intervals, but they are not a recomputation of the Cox models.

The Results text values 1.1% (1.0%–1.2%) and 0.9% (0.8%–1.1%) are derived by converting the printed hazard ratios to percentage increases. The conversions match at one decimal: 1.011 gives 1.1%, 1.010 gives 1.0%, and 1.012 gives 1.2%; 1.009 gives 0.9%, 1.008 gives 0.8%, and 1.011 gives 1.1%. These are derived values, not printed ones.

Mechanism diagram: see `diagrams/mechanism.svg`.

![Table 1 reconciliation and Results cross-check](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The verdict does not depend on a sensitivity analysis, because no printed percentage failed under any reading. The only choice the paper leaves open for Table 1 is the denominator. Sex and race rows use the individual totals, and Medicaid and age rows use the person-month totals, as the row labels state. Using the other total for any row would not reproduce the printed percentage, so the labelled denominator is the one the printed values use.

For the Results percentages, the denominator is the cohort total in the same sentence. Using the stroke total for the MI percentage would give 408,164 / 2,549,839 = 16.0%, which does not match the printed 14.1%. The labelled denominator is therefore the only one that reproduces the printed value.

For the hazard ratios, a counterfactual check would need the underlying model output, which is not printed. The direction of each effect (PM2.5 and NO2 above 1, O3 below 1) is consistent across windows, and it matches the Results text. No effect size is re-estimated here.

## Falsification Checks & Alternative Explanations

Each of the 22 printed percentages was also tested against the other cohort's total, and against the other totals in its table. None of these alternatives reproduces the printed value, so the labelled denominator is the only one tested that does. The required falsification field methods_quote is filled for each check from the article's methods.

Near-threshold rows: the MI White race percentage is 2,559,841 / 2,894,100 = 88.4503% (derived), which rounds to the printed 88.5 only because it lies 0.0003 points above the 88.45 rounding edge. It reproduces, so it is not sealed as a finding. The MI age 45.6 (exact 45.5566), the stroke age 28.5 (exact 28.5434) and the MI sex 48.4 (exact 48.4426) also reproduce, each within 0.007 points of an edge.

Unsealed items and their reasons. Table 3 hazard ratios are containment-only because their CIs are narrow. Table 2 percentiles carry no counts and cannot be reconciled. Supplementary Tables S1 to S5 were not retrieved, so the median time between events (17 to 18 months) and the sensitivity analyses are not tested. Low-concentration and subgroup results are in figure images and are not read as numeric inputs. The external comparison with Tran et al. (2023) is outside the article and is not tested.

## Limitations & Scope of Verdict

The verdict covers the printed article and its JATS text. Its scope is the internal consistency of Table 1, the two Results percentages, and the containment and direction of the Table 3 hazard ratios. It does not cover the Cox model fits, the exposure models, or the supplementary results, none of which are printed in a form that allows recomputation here. The source data are restricted under a data use agreement and were not retrieved, so no individual-level reproduction was attempted.
