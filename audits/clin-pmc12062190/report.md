# Audit Report: Negative pressure wound therapy versus usual care in patients with surgical wound healing by secondary intention in the UK (SWHSI-2)

- Work ID: `clin-pmc12062190`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(25)00143-6`
- PMCID: `PMC12062190`
- Journal: The Lancet (2025)

## Target Work & Canonical Source Anchors

The target is the SWHSI-2 pragmatic, open-label, multicentre, parallel-group, randomised controlled trial comparing negative pressure wound therapy (NPWT) with usual care across 29 UK National Health Service Trusts, published in The Lancet (DOI `10.1016/s0140-6736(25)00143-6`, PMCID `PMC12062190`, OpenAlex cited-by count 55). Between May 15, 2019, and Jan 13, 2023, 686 participants were randomly assigned to NPWT (n=349) or usual care (n=337) and included in the intention-to-treat analysis. The canonical anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc12062190`), verified by SHA-256. The trial was registered with ISRCTN (`ISRCTN26277546`), so no ClinicalTrials.gov JSON record is present. Three tables and two figure captions appear in the XML; no values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Four claims in Table 1 (`tbl1`) and Table 2 (`tbl2`) were verified against the JATS XML:

1. Table 1 routine alcohol consumption (`tbl1`): `"Routine alcohol consumption * Yes 125 (35·8%) 128 (38·0%) No 219 (62·8%) 205 (60·8%) Missing 6 (1·7%) 9 (2·7%)"`.
2. Table 1 comorbidities block (`tbl1`): `"Cardiovascular disease (hypertension, myocardial infarction, angina, or heart failure) Yes 218 (66·3%) 228 (71·9%) No 111 (31·8%) 89 (26·4%) Missing 20 (5·7%) 20 (5·9%) Peripheral vascular disease Yes 181 (55·0%) 168 (53·0%) No 148 (42·4%) 149 (44·2%) Missing 21 (6·0%) 20 (5·9%)"`.
3. Table 1 gender distribution (`tbl1`): `"Gender Male 267 (76·5%) 246 (73·0%) Female 79 (22·6%) 91 (27·0%) Missing 3 (0·9%) 0"`.
4. Table 2 primary time-to-healing outcome (`tbl2`): `"Primary analysis population n=349; median time to healing 187 days (95% CI 169 to 226) n=337; median time to healing 195 days (95% CI 158 to 213) HR 1·08 (0·88 to 1·32) 0·47"`.

## Deterministic Forensic Verification

Two checks on Table 1 baseline variables confirmed row-sum and mixed-denominator violations, while the Table 1 Gender check and Table 2 primary HR check reproduced cleanly:

1. `chk-t1-alcohol` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): For Routine alcohol consumption (Yes, No, Missing), NPWT counts sum to 125 + 219 + 6 = 350 against header n=349 (+1), and usual care counts sum to 128 + 205 + 9 = 342 against header n=337 (+5). The combined table total is 692 against the 686-participant intention-to-treat cohort.
2. `chk-t1-pvd-comorbidities` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): For Peripheral vascular disease, NPWT counts sum to 181 + 148 + 21 = 350 against header n=349 (+1; combined 687 vs 686). In addition, testing printed percentages against arm totals (349 and 337) flags the `Yes` percentages (`55.0%` vs `181/349 = 51.86%`; `53.0%` vs `168/337 = 49.85%`).
3. `chk-t1-gender` (`contingency`, `REPRODUCED_CLEAN`): Gender counts sum exactly to 349 (267 + 79 + 3) and 337 (246 + 91 + 0), total 686, and all printed 1-decimal percentages reproduce identically.
4. `chk-t2-primary-hr` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): Primary time-to-healing HR 1.08 (95% CI 0.88–1.32; p=0.47) matches its geometric midpoint (1.0778, asymmetry z=0.020) and implied Wald p (0.466).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Inspecting all three Comorbidities rows in Table 1 clarifies the percentage anomaly. In Cardiovascular disease (`218, 111, 20` and `228, 89, 20`), Peripheral vascular disease (`181, 148, 21` and `168, 149, 20`), and Diabetes (`281, 48, 20` and `268, 49, 20`), the `Yes` percentages were calculated using non-missing denominators (`329` for NPWT and `317` for usual care: `218/329 = 66.26%`, `181/329 = 55.02%`, `281/329 = 85.41%`; `228/317 = 71.92%`, `168/317 = 53.00%`, `268/317 = 84.54%`), whereas `No` and `Missing` in the exact same rows were divided by total arm sizes (`349` and `337`), causing column percentages to sum to 103.1%–104.9% without footnote disclosure. By contrast, for Routine alcohol consumption, the printed percentages use `349` and `337` (`125/349 = 35.8%`, `219/349 = 62.8%`, `6/349 = 1.7%`; `128/337 = 38.0%`, `205/337 = 60.8%`, `9/337 = 2.7%`), so the count totals themselves (350 and 342) cannot reconcile to 349 and 337.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes and Figure 1 for possible multi-entry explanations. Figure 1 notes six system randomisation errors where the same participant was randomised twice, stating `"These were removed from any analysis, leaving 686 participants."` Every other categorical block in Table 1 (Gender, Ethnicity, Smoking status, Surgery type, Urgency, Contamination level, Wound location, and Number of SWHSIs) sums cleanly to 349 and 337, ruling out inclusion of those six duplicate entries across Table 1. One additional prose discrepancy was observed and not counted: Abstract Findings and Results text state `"14 were serious (nine participants in the NPWT group and five participants in the usual care group)"`, whereas Table 3 records `9 (2.6%)` participants in NPWT and `4 (1.2%)` participants in usual care experiencing five SAE events.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies specifically to the Routine alcohol consumption and Peripheral vascular disease / Comorbidities count and denominator anomalies in Table 1. It does not assess the supplementary appendix (pp 1–70), individual participant case report forms, or the within-trial health economic regressions. As detailed in `what_still_stands`, the primary ITT healing HR (`1.08, 95% CI 0.88–1.32, p=0.47`), masked healing HR (`1.13, p=0.36`), and all clinical secondary outcomes in Table 2 remain unaffected.
