# Audit Report: Neighborhood-Level Racial and Ethnic Residential Segregation and Incidence of Atrial Fibrillation: The Multi-Ethnic Study of Atherosclerosis.

- Work ID: `nutr-pmc13477282`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.045942`
- PMCID: `PMC13477282`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc13477282` (`jats_xml`), fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13477282&retmode=xml` with SHA-256 `c1f57aa5500ebad3602f41d0a2ee4227865902a72ab3b9fc8df977111d8a0c6c`. The study is a longitudinal analysis of Multi-Ethnic Study of Atherosclerosis (MESA) participants with baseline examinations in 2000 to 2002. Of 6,814 MESA participants, 5,375 (78.9%) were analyzed. The Methods report exclusions of 75 participants missing the AF outcome or follow-up time, 639 missing segregation variables, and 725 Chinese participants. Those printed counts reconcile exactly (6,814 minus 75, 639 and 725 equals 5,375; derived). The Results report a median follow-up of 16.6 years and 1,035 incident AF diagnoses (19.3%). The paper contains three tables and one figure. Table 1 gives cohort characteristics by race and ethnicity, Table 2 gives characteristics by race and ethnicity and AF status, and Table 3 gives AF events, incidence rates, and Cox hazard ratios by neighborhood segregation level. The supplement was not retrieved, so the audit covers the main-text tables only.

## Audited Claims & Verbatim Quotes

The Results section states the group-level incidence claim: "AF incidence per 1000 person‐years was lowest in Hispanic/Latino (2.97), followed by Black (3.74) and White (7.13) individuals" (source locator in `proof.json`, section `sec-0016`). The Methods section states the model type: "Racial‐ and ethnic‐stratified Cox proportional hazard models were used to estimate hazard ratios comparing across segregation levels." The Results section also states the cohort-level counts: "During a median follow‐up of 16.6 years, 1035 participants (19.3%) were diagnosed with AF." Table 3 prints, for each race, the AF count and the group-level rate, then for each segregation level (Low, Medium, High) the AF count, the stratum rate, and four HR (95% CI) columns. The audited claims are the group-level rates and the Table 3 hazard ratios; the stratum rates and counts are the printed table cells.

## Deterministic Forensic Verification

Ten checks were run with the `contingency` kernel and the `table_ratio_and_subgroup` log-ratio midpoint kernel. Each check is substantive: it tests printed counts or a printed interval, not containment alone.

- chk-1 (contingency, Table 1): the segregation-by-race table (rows High, Medium, Low; columns Black, Hispanic, White) sums to column totals 1,671, 1,325 and 2,379, which total 5,375. All nine printed column percentages reproduce to one decimal (derived).
- chk-2, chk-3, chk-4 (contingency, Table 2, one check per race): the AF-by-segregation counts sum to 280 and 1,391 (Black), 222 and 1,103 (Hispanic/Latino), and 533 and 1,846 (White). Their column sums equal the Table 1 segregation counts for each race (for example, Black High 179 + 800 = 979). All printed percentages in the AF and no-AF rows reproduce to one decimal.
- chk-5 to chk-10 (log-ratio midpoint, Table 3, Model 4): for each non-reference stratum, the geometric midpoint of the printed CI reproduces the printed hazard ratio at two decimals. Derived midpoints: Black medium 1.0695 (printed 1.07), Black high 1.0394 (1.04), Hispanic/Latino medium 0.7625 (0.76), Hispanic/Latino high 0.7524 (0.75), White medium 1.309 (1.31), White high 0.9895 (0.99). No asymmetry anomaly was flagged.

Counted result: 10 of 10 checks reproduced. No check was counted as a defect. The group-level incidence rates in Table 3 and in the Results text were not counted, for the reason given in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 3 prints a group-level rate and three stratum rates for each race. A group-level rate computed from the same cases and person-years must lie between the smallest and largest stratum rates, because it is a weighted average of them. The printed group-level rates are below the smallest stratum rate in every race. Black: printed 3.74, stratum range 10.12 to 13.66. Hispanic/Latino: printed 2.97, stratum range 11.41 to 15.51. White: printed 7.13, stratum range 13.78 to 17.79. The gaps are 6.38, 8.44 and 6.65 per 1,000 person-years (derived).

The stratum person-years are not printed. Each was derived as cases divided by the printed rate. Black: 4,249 (low), 5,692 (medium), 13,104 (high), total 23,045. Hispanic/Latino: 3,490, 3,095, 11,744, total 18,329. White: 15,022, 14,165, 4,241, total 33,428. Dividing each total by the participant counts in Table 1 gives 13.8, 13.8 and 14.1 years per participant, which is plausible against the printed median follow-up of 16.6 years. The pooled rates computed from these stratum values are 12.15 (range 12.15 to 12.16 with rounding bounds), 12.11 (12.11 to 12.12) and 15.94 (15.94 to 15.95) per 1,000 person-years (all derived).

Each printed group-level rate reproduces within rounding if the three races' AF counts are divided by one common denominator. The denominator that fits all three is between 74,766 and 74,807 person-years (derived). The nine stratum person-years sum to 74,802 (derived), which is inside that range. This pattern is consistent with the group-level rates having been computed with the all-race person-year total as the denominator, although the paper does not state its denominator. Under that reading the rates are not race-specific incidence rates.

Sensitivity to rounding: the printed rates have two decimals, so the rounding half-unit is 0.005. A discrepancy of 6.38 or more per 1,000 person-years is about 1,276 times the 0.005 half-unit, far outside rounding. The derived pooled rates have rounding ranges of about 0.01 per 1,000 person-years, so the gaps of 8.41, 9.14 and 8.81 between pooled and printed values (derived) are far outside that range as well.

The discrepancy was not counted. The runbook excludes mismatches that disappear under another plausible denominator, and the all-race denominator reproduces the printed values exactly. This report records the discrepancy here and does not treat it as a defect check. Whether the discrepancy should be counted, and how the verdict would change if it were, is left to the reviewer.

## Falsification Checks & Alternative Explanations

Several alternative explanations were considered for the group-level rate discrepancy. A rounding explanation fails because the gaps are more than 1,000 times the 0.005 rounding half-unit. A transcription or single-cell typo fails because the same pattern appears in all three races and in the Results text. An exclusion explanation fails because a race-specific denominator would need about 74,800 person-years for each race, while the printed participant counts (1,671, 1,325 and 2,379) multiplied by the median follow-up of 16.6 years give about 27,700 (Black), 22,000 (Hispanic/Latino) and 39,500 (White) person-years (derived). Each is well below the roughly 74,800 that a race-specific denominator would need. A different outcome definition is not described in the paper. The all-race denominator explanation fits all three values exactly, and it is the explanation recorded in the counterfactual section.

The Table 1 and Table 2 reconciliations were also tested for the opposite error. If a count in Table 2 had been mis-entered, it would break the column sum to Table 1. None did. The HR midpoint checks test whether each printed interval is consistent with its printed ratio; none of the six was flagged.

## Limitations & Scope of Verdict

The verdict covers only the ten counted checks, which test the printed Table 1 and Table 2 counts and percentages and the log-scale symmetry of six Model 4 hazard ratios. It does not test the Cox estimates themselves, because the data and person-level follow-up times are not available. It does not test Models 1 to 3, the reference rows, or any p-value, since Table 3 prints none. The Results and Discussion text was used only for the quoted claims. Figure 1 was not read from its image. The supplement was not retrieved, and the audit does not cover it.

The stratum person-years, the pooled rates and the common-denominator range are derived values from printed numbers, not printed values. They depend on the printed rates being exact to two decimals, which the rounding bounds above address. The group-level rate discrepancy is reported in full, and the verdict of REPRODUCED_CLEAN applies to the counted checks only. The discrepancy is not a finding under the runbook rule, and the reviewer should weigh it when reading the verdict.
