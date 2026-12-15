# Audit Report: NCD Countdown 2030: efficient pathways and strategic investments to accelerate progress towards the Sustainable Development Goal target 3.4 in low-income and middle-income countries

- Work ID: `nutr-pmc8947779`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02347-3`
- PMCID: `PMC8947779`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2022 NCD Countdown 2030 Health Policy report in The Lancet (DOI 10.1016/s0140-6736(21)02347-3, PMCID PMC8947779). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc8947779`), hashed in `source_snapshot.json`.

The study models 21 NCD interventions (15 clinical interventions across four delivery platforms and six intersectoral policies) across 123 low-income and middle-income countries (LMICs) grouped into seven world regions over 2023–30, estimating mortality reductions towards Sustainable Development Goal target 3.4 alongside Disease Control Priorities Cost Model estimates in 2020 US dollars.

## Audited Claims & Verbatim Quotes

We audited four deterministic quantities anchored verbatim to the JATS XML in `proof.json`: (1) the 21-intervention package split ("21 interventions... including 15 clinical interventions and six intersectoral policies") matching Table 1; (2) the cost-effectiveness threshold counts across the 15 clinical interventions ("14 of 15 interventions were below the upper threshold... 2·3 times GDP per capita... and ten interventions were below the health opportunity cost threshold... 0·5 times GDP per capita"); (3) conservation of the 123-LMIC cohort across the Introduction, Figure 1, and Table 2 pathway analysis; and (4) full-text screening for unedited AI prompt artifacts.

## Deterministic Forensic Verification

All four kernel checks reproduced cleanly:

1. `chk-interventions-21` (contingency): The 15 clinical interventions (1 community, 6 health centre, 4 first-level hospital, and 4 referral/specialised hospital interventions in Table 1) plus the 6 intersectoral policies sum to 21.
2. `chk-cost-effectiveness-15` (contingency): Both threshold partitions for the 15 clinical interventions (`14 + 1 = 15` below/above 2·3x GDP per capita; `10 + 5 = 15` below/above 0·5x GDP per capita) conserve the 15-intervention denominator.
3. `chk-lmic-count-123` (economics_forensics, cross_table_sample_conservation): The 123 LMIC sample is preserved across the policy scope definition, Figure 1, and Table 2 pathway analysis.
4. `chk-llm-residue-8947779` (llm_and_reference_forensics, llm_prompt_residue): Zero conversational AI prompt or refusal artifacts were found in the full text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also verified the arithmetic structure of Table 3 (costs and deaths averted over 2023–30) and Panel 2 (Malawi case study). Table 3 explicitly rounds its monetary figures to two significant figures, noting in its footnote: "Numbers might not add up exactly due to rounding." Under two-significant-figure rounding, the regional incremental costs ($35B + $12B + $7·0B + $9·3B + $21B + $57B + $0·56B = $141·86B) reconcile to the printed $140 billion total; regional deaths averted (3600 + 1900 + 2400 + 3400 + 14 000 + 14 000 + 80 = 39 380 thousand) reconcile to the printed 39 000 thousand (39 million); and cost per death averted ($140B / 39M = $3590 -> $3600; Oceania $0·56B / 80k = $7000; South Asia $21B / 14M = $1500) matches across every row. In Panel 2, Malawi's $4·5 million incremental cost over 8 years yields $562 500 per year ($560 000 printed), $1500 per death averted ($4·5M / 3000), and $83·33 per DALY averted ($4·5M / 54 000 -> $83 printed).

## Falsification Checks & Alternative Explanations

A naive subtraction of two-significant-figure rounded totals in Table 3 (for example, $1100 billion minus $1000 billion in East and southeast Asia vs the printed $57 billion incremental cost, or $2000 billion minus $1900 billion overall vs $140 billion) would appear discrepant if unrounded underlying totals were ignored. Because the Table 3 footnote explicitly discloses rounding and because the unrounded 8-year averages ($253B/year vs $235B/year = $18B/year incremental) match the unrounded totals ($2·024T minus $1·880T = $144B -> $140B), this apparent gap is explained entirely by two-significant-figure display rounding.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict verifies the intervention counts, cost-effectiveness threshold partitions, 123-country scope conservation, Table 3 rounding consistency, and text screening in the published JATS XML. It does not independently re-run the underlying Disease Control Priorities Cost Model or WHO Global Health Estimates projection scripts, nor does it audit the external appendix PDF.
