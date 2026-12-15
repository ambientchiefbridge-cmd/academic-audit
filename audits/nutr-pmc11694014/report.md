# Audit Report: The burden of diseases, injuries, and risk factors by state in the USA, 1990–2021: a systematic analysis for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11694014`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01446-6`
- PMCID: `PMC11694014`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2021 assessment of disease, injury, and risk-factor burden across all 50 US states and Washington, DC from 1990 to 2021, published in The Lancet (DOI `10.1016/s0140-6736(24)01446-6`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc11694014`), recorded with its SHA-256 digest in `source_snapshot.json`.

All numerical figures cited in this report are printed values from the JATS XML unless labelled as derived. The JATS file includes one table (`tbl1`, state-level life expectancy and healthy life expectancy in 1990, 2010, 2019, and 2021) and seven figure entries. No figure image was digitized, and no supplementary appendix file was audited. All Bayesian uncertainty intervals (95% UIs derived from 500 posterior draws) are treated as disclosed GBD model intervals rather than symmetric Wald confidence intervals.

## Audited Claims & Verbatim Quotes

Three integer conservation claims from the Results section (`.//sec[@id='cesec90']`) were anchored verbatim in `proof.json`. First, for adolescents and young adults aged 10–24 years in 2021, the paper enumerates leading causes of death across all 51 US jurisdictions: "In this age group, drug use disorders were the leading cause of death in Connecticut, New Jersey, Massachusetts, New York, Ohio, Rhode Island, and Pennsylvania. Interpersonal violence was the leading cause of death in Louisiana, Illinois, Maryland, and Washington, DC. COVID-19 was the leading cause of death in Georgia, Texas, Arizona, Nevada, and West Virginia. Road injuries were the leading cause of death in Alabama, Arkansas, California, Delaware, Florida, Kentucky, Mississippi, Nebraska, North Carolina, South Carolina, Tennessee, and Wyoming. Self-harm was the leading cause of death in the remaining 23 states." Second, for females in 2021, the leading Level 3 causes of DALYs are enumerated: "For females, drug use disorders were the leading cause of DALYs in 22 states, COVID-19 in 18 states, depressive disorders in six states, low back pain in three states, and musculoskeletal disorders in two states ( appendix 1 p 9 )." Third, 2021 national COVID-19 death counts are reported overall and by sex: "COVID-19 accounted for 426 000 deaths (411 000–442 000) in the USA in 2020 (see online tools) and 484 000 (474 000–495 000) in 2021... For example, in 2021, there were 272 000 deaths (267 000–278 000) among males compared with 212 000 deaths (208 000–217 000) in females."

## Deterministic Forensic Verification

Three checks were executed with the repository's deterministic forensic kernel.

1. `chk-jurisdictions-ages10-24` (`contingency`). Counting the named jurisdictions (`7` drug use disorders, `4` interpersonal violence, `5` COVID-19, `12` road injuries, `23` self-harm) yields `7 + 4 + 5 + 12 + 23 = 51`, matching the 50 US states plus Washington, DC. Verdict: `REPRODUCED_CLEAN`.
2. `chk-jurisdictions-female-dalys` (`contingency`). The five leading Level 3 DALY categories for females (`22 + 18 + 6 + 3 + 2`) sum to `51`, matching all 51 US jurisdictions. Verdict: `REPRODUCED_CLEAN`.
3. `chk-covid-deaths-2021-sex` (`contingency`). Male (`272 000`) and female (`212 000`) COVID-19 deaths in 2021 sum exactly to the printed national total of `484 000`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each verified check tests exact additive conservation of discrete integers reported in the Results prose against their stated national total (`51` subnational jurisdictions or `484 000` rounded COVID-19 deaths). Cross-checking Table 1 (`tbl1`) independently confirms that `14` states experienced lower life expectancy in 2021 than in 1990 (matching the printed "14 US states lost life expectancy"), with West Virginia decreasing by `2.7` years (`74.7` to `72.0`) and Washington, DC increasing by `9.7` years (`67.3` to `77.0`).

## Falsification Checks & Alternative Explanations

Three printing or wording discrepancies were observed outside the deterministic kernel's check types and are recorded here as uncounted observations:

1. Abstract versus Results tobacco mortality decline: The Abstract states that age-standardised mortality rates decreased "for tobacco use by 5·1% (48·3%–54·1%)", placing the point estimate `5.1%` well outside its printed 95% UI (`48.3%–54.1%`). The Results section prints the consistent figure: "and for tobacco by 51·1% (48·3 to 54·1)", indicating a dropped digit in the Abstract.
2. West Virginia drug-use-disorder DALY increase: Results state that age-standardised DALY rates for drug use disorders increased by "1105·1% (95% UI 935·0–133·8) in West Virginia", where the upper UI bound `133.8` is lower than both the point estimate (`1105.1`) and the lower bound (`935.0`), consistent with a dropped digit near `1338`.
3. Subnational risk-factor jurisdiction phrasing: In Results, all-sex leading Level 2 risk factors for DALYs list `20` named states for high BMI, `1` state (`Arkansas`) for tobacco use, and "the remaining 30 states plus Washington, DC" for drug use (`20 + 1 + 30 + 1 = 52`); similarly, male leading risk factors list `10` states for tobacco, `10` states for high BMI, and "the remaining 31 states plus Washington, DC" for drug use (`10 + 10 + 31 + 1 = 52`). Because there are `51` total jurisdictions (`50` states plus DC), the phrased remainders (`30` and `31`) equal `51 - 21` and `51 - 20` inclusive of Washington, DC rather than states alone.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the three additive conservation checks verified in `proof.json`. It does not audit GBD 2021 posterior-draw model outputs, burden-of-proof risk functions, or values stored only in online GBD Compare tools and appendix 1. The three text printing anomalies listed above fall outside the built-in kernel check types and are reported neutrally as uncounted observations.
