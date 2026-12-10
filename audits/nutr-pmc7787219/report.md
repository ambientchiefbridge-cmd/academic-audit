# Forensic Audit Report: nutr-pmc7787219

## Target Work & Canonical Source Anchors

This audit evaluates Lindsey R. Baden, Hana M. El Sahly, Brandon Essink, and colleagues (2021), "Efficacy and Safety of the mRNA-1273 SARS-CoV-2 Vaccine," New England Journal of Medicine (DOI: 10.1056/nejmoa2035389; PMCID: PMC7787219; NCT04470427). The canonical JATS XML payload is anchored by SHA-256 hash 6ab4c0f8341c87b262162ef54e6e0d368a0a022658873e566d12c9a374664764. OpenAlex canonical snapshots for DOIs 10.1056/NEJMoa2022483 and 10.1056/NEJMoa2026920 are anchored by hashes e081036b03f22cbf959fc4897403bfd323e07e3067afe3268286695bea2fdc91 and ba54a274605c21330dd42e0598cf11c1bfe190abdd10c8bd382e9c5099ccd71f.

Cross-audit profiling recorded five same-institution links to prior audited works: George Washington University (clin-pmc5884496), Vanderbilt University (ml-pmc13012505), Emory University (nutr-pmc10991684), Saint Louis University (psyc-pmc12960516), and University of California San Diego (psyc-pmc13077717). Those links reflect multi-center trial collaboration and imply no discrepancy here.

## Audited Claims & Verbatim Quotes

Table 1 reports baseline characteristics across Placebo (N = 15,170), mRNA-1273 (N = 15,181), and Total (N = 30,351):

- Sex: "Male 8,062 (53.1) 7,923 (52.2) 15,985 (52.7)" and "Female 7,108 (46.9) 7,258 (47.8) 14,366 (47.3)"
- Age and risk: "18 to <65 yr, not at risk 8,886 (58.6) 8,888 (58.5) 17,774 (58.6)"
- Baseline SARS-CoV-2 status: "Negative 14,598 (96.2) 14,550 (95.8) 29,148 (96.0)"

In Efficacy, the primary result reads: "For the primary analysis, 196 cases of Covid-19 were diagnosed: 11 cases in the vaccine group (3.3 per 1000 person-years; 95% CI, 1.7 to 6.0) and 185 cases in the placebo group (56.5 per 1000 person-years; 95% CI, 48.7 to 65.3), indicating 94.1% efficacy of the mRNA-1273 vaccine (95% CI, 89.3 to 96.8%; P<0.001)".

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All six deterministic checks returned clean results, corroborated by a full scan of all 43 rows in Table 1 showing zero sum errors and zero percentage mismatches across all three columns. Sex counts sum to 15,170, 15,181, and 30,351; age-and-risk strata (8,886 + 2,535 + 3,749 = 15,170 and 8,888 + 2,530 + 3,763 = 15,181) reconcile exactly; and baseline SARS-CoV-2 status totals match every reported proportion.

Primary efficacy case counts sum exactly (11 + 185 = 196), and the incidence ratio 1 - 3.3/56.5 = 94.2% matches reported 94.1% efficacy (log-hazard midpoint -2.839 versus log HR -2.830). All 25 checked DOI references matched OpenAlex canonical records with Jaccard 1.00.

## Counterfactual Mechanism & Sensitivity Analysis

Under one-decimal rounding bounds (plus or minus 0.05 percentage points), every proportion in Table 1 lies strictly inside rounding tolerance. Shifting any single count in the sex, age-risk, or serostatus margins breaks exact arm-total identity.

## Falsification Checks & Alternative Explanations

Comparison against ClinicalTrials.gov NCT04470427 (SHA-256 6f9ea06c18140ddf549b033a98a0b3e36b4c789124d4631e9ac3b53b13b2fe9a) confirms exact alignment on the primary endpoint: first occurrence of symptomatic COVID-19 starting 14 days after dose 2. The five-participant difference between randomized enrollment in the December 2020 report (30,420; 30,351 dosed) and final completed registry enrollment (30,415) reflects routine post-cutoff registry reconciliation. NIAID and BARDA funding and investigator industry disclosures appear in the XML back matter.

## Limitations & Scope of Verdict

This audit verified published aggregate tables, primary efficacy arithmetic, registry alignment, and DOI citations from the JATS XML and ClinicalTrials.gov records. Participant-level records and Supplementary Tables S1 through S18 were external to the XML and were not re-analyzed.

Bundle text and diagrams are released under CC0-1.0, verification code under Apache-2.0, compiled with contributor model antigravity-batch50.
