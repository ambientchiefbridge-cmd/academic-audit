# Audit Report: Effectiveness and cost-effectiveness of reactive, targeted indoor residual spraying for malaria control in low-transmission settings: a cluster-randomised, non-inferiority trial in South Africa

- Work ID: `clin-pmc7910276`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00251-8`
- PMCID: `PMC7910276`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a cluster-randomised, open-label, non-inferiority trial comparing reactive targeted indoor residual spraying (IRS) against standard annual mass IRS across 62 clusters (total population 393 387) in northeastern South Africa (DOI `10.1016/s0140-6736(21)00251-8`). Canonical source anchors are the JATS XML full text (`pmc_pmc7910276`) and ClinicalTrials.gov record NCT02556242 (`ctgov_nct02556242`), both hashed in `source_snapshot.json`.

All numerical figures in this report are taken verbatim from the XML text and Tables 1 and 2 unless labelled as derived. The precheck reference lookup returned HTTP 429, so reference-level checks were not run, and figure images were not read.

## Audited Claims & Verbatim Quotes

Four deterministic checks cover Table 1 cluster counts by province, Table 2 locally acquired malaria case counts by year and study arm, all five Table 1 cluster-level continuous baseline characteristics, and ClinicalTrials.gov record NCT02556242. Table 1 (`tbl1`) reports `Number of clusters 31 31`, `Mpumalanga 24 25`, `Limpopo 7 6`, and five baseline means and SDs across the 31 clusters per arm. Table 2 (`tbl2`) reports `Study population 189 150` and `204 237` (total `393 387`), Year 1 local cases `7` and `13` (total `20`), Year 2 local cases `304` and `381` (total `685`), and 2-year totals `311` and `394` (`705` total).

## Deterministic Forensic Verification

1. `chk-t1-clusters-by-province` (`contingency`). The 2x2 matrix `[[24, 7], [25, 6]]` sums to row totals `31` and `31` (`62` clusters total) and column totals `49` (Mpumalanga) and `13` (Limpopo). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-cases-by-year` (`contingency`). The 2x2 matrix `[[7, 304], [13, 381]]` sums to row totals `311` and `394`, column totals `20` and `685`, and grand total `705`. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-baseline-carlisle` (`baseline_carlisle`). The correlation-adjusted Carlisle-Stouffer baseline check across all five continuous cluster variables (`n1=31`, `n2=31`) returns `p=0.4962` (derived), consistent with restricted randomisation. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct02556242` (`registry_diff`). Registered enrollment (`393 387`, ACTUAL) matches Table 2 (`189 150 + 204 237 = 393 387`, ratio `1.00`). Registration submission (`2015-09-07`) preceded the registry start date (`2015-10`, `-24` days derived; and was within 37 days of the paper's `Aug 1, 2015` study start). Registered primary outcome (`Malaria incidence, by routine passive case detection`) matches the published primary outcome. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent arithmetic verification confirms that the crude 2-year incidence rates per 1000 person-years in Table 2 (`311 / [189 150 * 2] * 1000 = 0.822` vs printed `0.82`; `394 / [204 237 * 2] * 1000 = 0.965` vs printed `0.96`; `705 / [393 387 * 2] * 1000 = 0.896` vs printed `0.90`) and the overall case-fatality rate (`21/705 = 2.98%` vs printed `3.0%`) match within rounding. For the primary non-inferiority test (`rate difference 0.10`, 95% CI `-0.38 to 0.59` against margin `1.0`), the implied SE from the printed CI width is `0.2475` (derived), yielding one-sided `p = 0.00014` (`<0.0001` within rounding of CI bounds).

## Falsification Checks & Alternative Explanations

In the Methods, the authors explicitly disclose that two secondary outcomes registered on NCT02556242 (proportion of targeted structures left unsprayed and reasons why) were not consistently collected and therefore omitted from reporting. Because this omission is transparently disclosed and pertains to secondary operational outcomes rather than the primary endpoint, it is not counted as an undisclosed divergence.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the four deterministic checks on Table 1, Table 2, and NCT02556242. It does not re-simulate the 10 000-iteration Monte Carlo probabilistic sensitivity analysis or verify the provincial cost accounts from Mpumalanga used to derive the US$7845 per DALY ICER.
