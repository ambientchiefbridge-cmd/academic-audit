# Audit Report: 5th ESO-ESMO international consensus guidelines for advanced breast cancer (ABC 5).

- Work ID: `psyc-pmc7510449`
- Track: `psych-behavior`
- DOI: `10.1016/j.annonc.2020.09.010`
- PMCID: `PMC7510449`
- Journal: Annals of oncology : official journal of the European Society for Medical Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc7510449` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7510449&retmode=xml` (SHA-256: `5ebc749f741ae3871c6a0bc2a1d70441d1ec8f972adfc530cb45976c64168810`)

The target is a consensus guideline, not a primary study. The 5th International Consensus Conference for Advanced Breast Cancer was held in Lisbon in November 2019. The text states that preliminary statements were circulated to 44 panel members and voted on during the consensus session, and that members with a potential conflict of interest or lack of expertise were instructed to vote "abstain". The paper has 13 tables (Sections I to XIII). Each row is a guideline statement with a level of evidence, a grade of recommendation, and a consensus figure described in the table footnote as the percentage of panel members in agreement. No per-statement vote counts are printed. The analysis used only the cached JATS full-text record. The publisher PDF and the primary trial publications were not retrieved, so the trial figures quoted in the text were checked only for internal arithmetic.

## Audited Claims & Verbatim Quotes

The audited claims are the hazard ratios (HR) with 95% confidence intervals and p-values that the text quotes from randomised trials. Eleven such rows appear in the text. Ten were sealed as checks in `proof.json`. One row is listed as unsealed in the verification section below. Each row below is quoted from the cached record.

- Tucatinib, PFS: "HR 0.54; 95% CI 0.42-0.71, P < 0.001" (Section V text).
- Tucatinib, OS: "HR 0.66; 95% CI 0.50-0.88; P = 0.005" (same sentence).
- Margetuximab, PFS: "HR 0.76; 95% CI 0.59-0.98, P = 0.033".
- Olaparib, OS subgroup: "HR 0.51; 95% CI 0.29-0.90, P = 0.02".
- Talazoparib, PFS: "HR 0.54; 95% CI 0.41-0.71, P < 0.0001".
- Atezolizumab, OS: "HR 0.84; 95% CI 0.69-1.02, P = 0.08".
- SOLAR-1, PFS in the PIK3CA-mutated cohort: "HR for progression or death: 0.65; 95% confidence interval (CI) 0.50-0.85, P < 0.001".
- Trial with "HR 0.71; 95% CI 0.57-0.88, P = 0.002".
- Trial with "HR of 0.8 (95% CI 0.69-0.92, P = 0.002)" (printed to one decimal).
- Atezolizumab, PD-L1-positive PFS: "HR of 0.62 (95% CI 0.49-0.78, P < 0.001)".
- Pembrolizumab, PFS: "HR 0.65; CI 0.49-0.86, P = 0.0012" (unsealed, see below).

The text also gives a neratinib result as "a small reduction in the risk of disease progression of 24% (95% CI 0.63-0.93; P = 0.006)". No hazard ratio is printed there. The figure 0.76 used below is derived by this audit as one minus 0.24, so it is not a printed value.

The consensus percentages in the 13 tables are printed values. There are 207 of them in 185 rows, and each is a percentage of panel agreement.

## Deterministic Forensic Verification

Rows run: 11 hazard-ratio rows in the text, each tested with the `log_ratio_ci_midpoint` mode. Rows sealed as passing: 10. Rows unsealed: 1 (pembrolizumab, PFS). Each sealed row also had its printed p-value compared with the Wald p-value implied by the printed interval, using half-unit rounding bounds on the printed ratio and both interval limits. For every sealed row the printed p-value lies inside the range the bounds allow, or the printed "<" bound is above the lowest value the bounds allow. The computed values are listed here.

- Tucatinib PFS: geometric midpoint of the interval 0.5461 (printed 0.54). Wald p over bounds 1.3e-6 to 1.2e-5 (printed P < 0.001).
- Tucatinib OS: geometric midpoint 0.6633 (printed 0.66). Wald p over bounds 0.0026 to 0.0059 (printed 0.005).
- Margetuximab: geometric midpoint 0.7604 (printed 0.76). Wald p over bounds 0.026 to 0.044 (printed 0.033).
- Olaparib OS: geometric midpoint 0.5109 (printed 0.51). Wald p over bounds 0.016 to 0.024 (printed 0.02).
- Talazoparib PFS: geometric midpoint 0.5395 (printed 0.54). Wald p over bounds 3.7e-6 to 2.8e-5 (printed P < 0.0001).
- Atezolizumab OS: geometric midpoint 0.8389 (printed 0.84). Wald p over bounds 0.062 to 0.101 (printed 0.08).
- SOLAR-1: geometric midpoint 0.6519 (printed 0.65). Wald p over bounds 0.00084 to 0.0024 (printed P < 0.001).
- HR 0.71 trial: geometric midpoint 0.7082 (printed 0.71). Wald p over bounds 0.0011 to 0.0034 (printed 0.002).
- HR 0.8 trial, decimals 1: geometric midpoint 0.7967 (printed 0.8). Wald p over bounds 3e-12 to 0.126 (printed 0.002).
- Atezolizumab PD-L1-positive PFS: geometric midpoint 0.6182 (printed 0.62). Wald p over bounds 2.1e-5 to 1.3e-4 (printed P < 0.001).

Unsealed row: pembrolizumab PFS, HR 0.65 with CI 0.49-0.86 and P = 0.0012. The geometric midpoint is 0.6492, which agrees with the printed 0.65, so the midpoint test passes. The Wald p-value implied by the printed interval over the rounding bounds is between 0.0017 and 0.0042, and the printed p-value of 0.0012 lies outside that range. The text does not name the test behind this p-value, and the quoted trial may have used a stratified log-rank test, for which a Wald p-value from the interval is not an exact recomputation. A one-sided test also explains the value: half of the two-sided Wald range is 0.0008 to 0.0021, which contains 0.0012. The sidedness is not stated either. Because the result depends on an unstated test, this row is listed as unsealed with both values rather than sealed as a finding.

The neratinib sentence prints a 24% reduction and the interval 0.63-0.93 with P = 0.006. Using the derived ratio 0.76, the geometric midpoint is 0.7654 and the Wald p-value is 0.0057, which rounds to the printed 0.006. This row is derived, not printed, so it was checked by hand and not sealed.

Consensus percentages: the text gives 44 panel members, so each printed percentage was compared with the values k/44 at the printed rounding. Of 207 printed consensus values, 81 cannot be reached as an exact count out of 44 at their printed rounding. Examples are 97% (42 of 44 gives 95.5%, 43 of 44 gives 97.7%) and 42% in the bevacizumab row. Every one of the 207 values can be reached with some denominator of 44 or fewer. Because the text states that members could vote abstain, the per-statement denominator is not stated, and the 81 values were not sealed. The bevacizumab row prints "Yes: 42%" and "No: 53%", which sum to 95%, and the remaining 5% is consistent with abstention but is not proof of it.

One sentence gives a response count from a sacituzumab govitecan study of 108 patients, with response rate 33.3%, 55.6% maintaining response for six months or more, and 16.7% for twelve months or more. If the response group is 36 patients, these percentages are exact to one decimal. This is consistent, and the check was not sealed because the response-group size is derived rather than printed.

Single-rate confidence intervals (for example the trastuzumab deruxtecan response rate 60.6%, 95% CI 53.4-68.0) have no kernel mode and were not tested.

Substantive checks sealed: 10 (all `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Each row is a recomputation from printed values, not a text-against-table match.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism tested is whether each printed hazard ratio is consistent with its printed 95% interval on the log scale, and whether the printed p-value is consistent with the same interval. For a symmetric log-scale interval the geometric midpoint equals the point estimate. Under half-unit rounding of the ratio and both limits, the ten sealed rows each reproduce their printed ratio, so no value of the ratio would have been needed to reproduce a different printed figure. For the pembrolizumab row, the counterfactual is the p-value that the interval would imply: a Wald p-value between 0.0017 and 0.0042 over the bounds, against the printed 0.0012. No single ratio within the rounding bounds changes that result. The diagram summarises the three steps.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the printed intervals were computed on a different scale or from an asymmetric method. The kernel tests asymmetry with a tolerance, and no sealed row produced an asymmetry anomaly. Alternative explanation two: the printed p-values come from a different test than the interval, for example a log-rank test. That can explain the pembrolizumab row, which is why it was unsealed. Alternative explanation three: the text quotes figures that a later publication corrected. This audit did not retrieve the trial publications, so it cannot exclude correction, and it reports only arithmetic consistency within the quoted text.

The kernel's decision test (a confidence interval that excludes 1 paired with a non-significant p-value, or the reverse) passed for the ten sealed rows, including the atezolizumab row whose interval includes 1 and whose p-value is 0.08. The pembrolizumab row was not sealed, so its decision test is not part of the sealed result.

Methods statement used for the methods quote: "following the ESMO guidelines methodology". The paper prints no confidence-interval method for the trial hazard ratios, which are quoted from the original trials. The check therefore tests arithmetic consistency only.

## Limitations & Scope of Verdict

This audit covers the cached full-text record of PMC7510449 and the numbers printed in its text and tables. It recomputed the confidence-interval midpoints and implied p-values of ten hazard ratios and compared the pembrolizumab row with its printed p-value, which was not reproduced and is left unsealed. It did not test the consensus percentages against an exact panel denominator, because abstention is permitted and the per-statement number of voters is not printed. Trial results quoted from other publications were not retrieved, so the audit makes no statement about whether those trials reported the figures correctly. The verdict REPRODUCED_CLEAN refers only to the ten sealed rows, which are internally consistent under rounding. It is not a statement that the guideline's recommendations are correct.
