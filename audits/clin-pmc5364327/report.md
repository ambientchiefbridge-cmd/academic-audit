# Audit Report: Educating religious leaders to promote uptake of male circumcision in Tanzania: a cluster randomised trial

- Work ID: `clin-pmc5364327`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)32055-4`
- PMCID: `PMC5364327`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the cluster-randomised controlled trial by Downs and colleagues published in The Lancet in March 2017 (`10.1016/s0140-6736(16)32055-4`, `PMC5364327`). The study paired 16 rural villages in northwest Tanzania (eight pairs) and randomly assigned one village per pair to an educational seminar for Christian church leaders alongside standard Tanzanian Ministry of Health voluntary medical male circumcision outreach, versus standard outreach alone. The canonical sources anchored in `source_snapshot.json` are the PMC JATS full-text XML (`pmc_pmc5364327`) and the ClinicalTrials.gov APIv2 JSON record for `NCT02167776` (`ctgov_nct02167776`).

Across the 16 villages, the 2012 Tanzanian census enumerated 58 536 male residents in intervention villages and 86 492 male residents in control villages (145 028 total). During the campaign, 30 889 men and boys were circumcised in intervention villages and 25 484 in control villages. No figures were digitized; all checks evaluate printed counts, percentages, odds ratios, and registry fields.

## Audited Claims & Verbatim Quotes

Four sets of claims were anchored and tested against deterministic kernels:

1. **Table 2 and Abstract uptake counts and percentages**: The Summary reports "52·8% (30 889 of 58 536) of men were circumcised compared with 29·5% (25 484 of 86 492) of men in the eight control villages", and Table 2 details all eight pairs including pair 1 ("Mwamashimba 4601 1777 (38·6%) Ngudu 13 471 1001 (7·4%)").
2. **Table 3 secondary motivation counts and percentages**: Table 3 compares 30 889 circumcised men in intervention villages against 19 984 in control villages (noting that demographic data from one control village were lost), including "Heard about it in church 9527 (30·8%) 132 (0·7%) <0·0001" and "Heard about it from a friend 5937 (19·2%) 2971 (14·9%) 0·49".
3. **Primary mixed-effects odds ratio**: Results report "OR 3·2 [95% CI 1·4–7·3], p=0·006".
4. **Trial registration alignment**: Methods state "This trial was registered with ClinicalTrials.gov, number NCT 02167776."

## Deterministic Forensic Verification

All four deterministic checks returned clean verdicts:

1. `chk-t2-uptake-totals` (`contingency`): Summing the eight intervention-village columns in Table 2 gives 58 536 total male residents and 30 889 circumcisions (derived 52.769%, matching printed 52.8%). Summing the eight control-village columns gives 86 492 male residents and 25 484 circumcisions (derived 29.464%, matching printed 29.5%). Individual pair percentages (such as 1777/4601 = 38.622%, printed 38.6%; 1001/13 471 = 7.431%, printed 7.4%) reproduce at 1 decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t3-motivation-church` (`contingency`): Table 3 excludes Uyovu (5500 circumcised men in Table 2), leaving 25 484 minus 5500 = 19 984 control records, matching the printed Table 3 header (n=19 984). Checked percentages for church motivation (9527/30 889 = 30.843%, printed 30.8%; 132/19 984 = 0.661%, printed 0.7%) and friend motivation (5937/30 889 = 19.220%, printed 19.2%; 2971/19 984 = 14.867%, printed 14.9%) match at 1 decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-or-primary-3-2` (`table_ratio_and_subgroup`): For OR 3.2 (95% CI 1.4-7.3, p=0.006), the geometric midpoint of 1.4 and 7.3 is 3.197 (derived), which rounds to 3.2 and satisfies log-scale symmetry and CI/p-value consistency. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct02167776` (`registry_diff`): `NCT02167776` specifies primary outcome "rate of uptake of male circumcision", study start 2014-06, and first submission 2014-06-17 (two days after June 15 randomization start, not retrospective). Registry enrollment of 43 (ACTUAL) corresponds to the 43 consented focus-group church leaders while the detailed description documents the 16-village cluster trial. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In cluster-randomised trials with variable cluster sizes (ranging from 3532 to 20 567 male residents per village), raw 2x2 chi-square statistics on pooled individual counts do not match mixed-effects logistic regression p-values that adjust for village-pair fixed effects and village random effects. Accordingly, Table 3 percentages and Table 2 totals were evaluated for exact count and percentage conservation, while the primary OR (3.2, 95% CI 1.4-7.3) and sensitivity ORs (1.8 [1.2-2.9] excluding pair 4; 2.73 [1.23-6.04] after 20% baseline adjustment) were evaluated via log-scale CI midpoint bounds. Under bound-rounding tolerance ([1.35, 7.25] to [1.45, 7.35]), the feasible geometric midpoint spans 3.129 to 3.264, bracketing 3.2.

## Falsification Checks & Alternative Explanations

Two potential anomalies were examined and resolved against the printed record. First, in Table 3, the ">25 years" row in control villages prints 1341 (6.8%), whereas 1341/19 984 is 6.710% (derived); however, Table 3 marital status (19 931 of 19 984) and religion (19 956 of 19 984) show item-level missingness, so 6.8% is consistent with ~260 missing age records (1341/19 720 = 6.80%) rather than a count error. Second, `NCT02167776` lists ACTUAL enrollment as 43 while the trial covers 145 028 men across 16 villages; the registry detailed description explicitly separates the 16-village routine-count cluster trial from the consented enrollment of church leaders into post-campaign focus groups, matching the paper's 43 focus-group participants.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the checked Table 2 village-pair totals, Table 3 demographic/motivation percentages, primary mixed-effects OR symmetry, and ClinicalTrials.gov `NCT02167776` alignment. It does not independently verify raw clinic tally sheets, 2012 Tanzanian census tables, the mixed-effects Stata regression code, or qualitative NVivo transcripts.
