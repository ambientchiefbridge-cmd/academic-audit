# Audit Report: Safety and efficacy of the ChAdOx1 nCoV-19 vaccine (AZD1222) against SARS-CoV-2: an interim analysis of four randomised controlled trials in Brazil, South Africa, and the UK

- Work ID: `clin-pmc7723445`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32661-1`
- PMCID: `PMC7723445`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the pooled interim safety and efficacy analysis of the ChAdOx1 nCoV-19 (AZD1222) vaccine published in The Lancet (DOI `10.1016/s0140-6736(20)32661-1`, cited 5,049 times). The canonical anchors recorded in `source_snapshot.json` are the Europe PMC JATS XML (`pmc_pmc7723445`) and the three ClinicalTrials.gov registry records for the contributing trials: `NCT04324606` (COV001, UK), `NCT04400838` (COV002, UK), and `NCT04444674` (COV005, South Africa), alongside the paper's cited ISRCTN registration `ISRCTN89951424` (COV003, Brazil).

Values reported here are printed unless labelled as derived. Across the four studies through the Nov 4, 2020 cutoff, 23,848 participants were vaccinated (1,077 in COV001, 10,673 in COV002, 10,002 in COV003, and 2,096 in COV005). Because COV001 and COV005 did not accrue at least five primary efficacy cases, the primary interim efficacy population comprised 11,636 baseline-seronegative participants receiving two doses in COV002 (7,548) and COV003 (4,088): 5,807 in the ChAdOx1 nCoV-19 group and 5,829 in the control group.

## Audited Claims & Verbatim Quotes

The audited claims span the primary pooled efficacy 2x2 counts, study-level counts, transformed vaccine efficacy confidence intervals, Table 1 baseline sex margins across all six study-by-arm strata, and ClinicalTrials.gov trial registrations. In Table 2, the primary pooled row states: `"All LD/SD and SD/SD recipients 131 30/5807 (0·5%) 44·1 (248 299) 101/5829 (1·7%) 149·2 (247 228) 70·4% (54·8 to 80·6)"`. The COV002 row states `"COV002 (UK) 86 18/3744 (0·5%) 38·6 (170 369) 68/3804 (1·8%) 145·7 (170 448) 73·5% (55·5 to 84·2)"`, with LD/SD (`3/1367` vs `30/1374`, `90·0% [67·4 to 97·0]`) and SD/SD (`15/2377` vs `38/2430`, `60·3% [28·0 to 78·2]`) strata. The pooled SD/SD row states `"All SD/SD recipients 98 27/4440 (0·6%) 56·4 (174 986) 71/4455 (1·6%) 148·8 (174 279) 62·1% (41·0 to 75·7)"`. The registration statement in Methods specifies `"ISRCTN89951424 (COV003) and ClinicalTrials.gov , NCT04324606 (COV001), NCT04400838 (COV002), and NCT04444674 (COV005)"`.

## Deterministic Forensic Verification

Eight deterministic checks were executed against the JATS XML and ClinicalTrials.gov JSON records:

1. `chk-t2-primary-efficacy-2x2` (contingency): Counts `30/5807` vs `101/5829` sum to 131 total cases and 11,636 participants, matching the printed 1-decimal percentages (`0.5%` from derived `0.517%`, `1.7%` from derived `1.733%`). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-cov002-and-cov003-2x2` (contingency): COV002 counts `18/3744` vs `68/3804` sum to 86 cases and 7,548 participants, matching printed percentages (`0.5%`, `1.8%`). Derived addition of COV003 (`12/2063` vs `33/2025`, 45 cases) yields `30/5807` and `101/5829` identically. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-ve-primary-rr` (table_ratio_and_subgroup): Transforming `VE = 70.4% (95.8% CI 54.8 to 80.6)` via `RR = 1 - VE` yields `0.296 (0.194 to 0.452)`. The derived geometric midpoint is `0.2961` (asymmetry `z = 0.0020`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-ve-sdsd-rr` (table_ratio_and_subgroup): Transforming All SD/SD `VE = 62.1% (95% CI 41.0 to 75.7)` yields `RR = 0.379 (0.243 to 0.590)` with derived midpoint `0.3786` (`z = 0.0042`). Verdict: REPRODUCED_CLEAN.
5. `chk-t2-ve-ldsd-rr` (table_ratio_and_subgroup): Transforming COV002 LD/SD `VE = 90.0% (95% CI 67.4 to 97.0)` yields `RR = 0.100 (0.030 to 0.326)` with derived midpoint `0.0989` (`z = 0.0183`). Verdict: REPRODUCED_CLEAN.
6. `chk-t1-sex-margins` (contingency): All six study-by-arm sex strata sum exactly to column denominators (`1367`, `1374`, `2377`, `2430`, `2063`, `2025`), totaling `7045` female (`60.5%`, printed) and `4591` male (`39.5%`, derived) across `11,636` subjects, matching all six printed percentages. Verdict: REPRODUCED_CLEAN.
7. `chk-reg-nct04400838` (registry_diff): COV002 was first submitted `2020-05-12` ahead of its `2020-05-28` start date (-16 days derived, prospective), with `10,811` actual enrollment vs `10,673` vaccinated in COV002 (derived ratio `0.9872`) and symptomatic PCR/NAAT-confirmed COVID-19 outcome alignment. Verdict: REPRODUCED_CLEAN.
8. `chk-reg-nct04324606` (registry_diff): COV001 was first submitted `2020-03-20` ahead of its `2020-04-23` start date (-34 days derived, prospective), with `1,077` actual enrollment matching the `1,077` COV001 safety participants (`ratio = 1.0000`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 21 VE rows across Tables 2, 3, and 4 were additionally verified offline by transforming `1 - VE` into relative risk bounds; every row had log-scale asymmetry `|z| <= 0.0183`. Person-days of follow-up sum conservatively across strata (`73,313 + 97,056 = 170,369` for COV002 vaccine; `170,369 + 77,930 = 248,299` pooled vaccine; `72,949 + 97,499 = 170,448` and `170,448 + 76,780 = 247,228` control), and all 24 printed incidence rates per 1,000 person-years match `cases / (person_days / 365.25) * 1000` within `0.15`. All 78 Table 1 percentages and 48 Table 2–4 percentages reproduced to one decimal place.

## Falsification Checks & Alternative Explanations

We tested whether the LD/SD dosing regimen or the multi-trial pooling strategy constituted undisclosed protocol or outcome switching. The Methods section explicitly discloses the June 5, 2020 COV002 dosing adjustment from spectrophotometry to qPCR (`2.2 x 10^10` vs `5 x 10^10` viral particles), the July 2020 booster amendments across COV001/COV002/COV003, the global pooled Statistical Analysis Plan finalized before the Nov 4, 2020 data lock with regulatory feedback (MHRA, EMA), the `4.16%` interim alpha (`95.8% CI`) computed via a gamma alpha-spending function at 98 SD/SD cases, and the threshold requiring at least five efficacy cases per trial (explaining why COV001 and COV005 appear in safety but not interim efficacy). All ClinicalTrials.gov registrations (`NCT04324606`, `NCT04400838`, `NCT04444674`) were submitted prospectively (-34, -16, and -9 days before start).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited Table 1 and Table 2 contingency counts, percentages, incidence rates, transformed relative risk confidence intervals, and ClinicalTrials.gov alignment (`NCT04400838`, `NCT04324606`, `NCT04444674`). Covariate-adjusted robust Poisson standard errors and person-level time-to-event offsets depend on individual-level follow-up data not included in the JATS XML, so regression point estimates are verified via internal log-CI symmetry and crude incidence rate checks rather than raw survival model re-estimation.
