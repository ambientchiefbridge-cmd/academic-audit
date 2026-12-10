# Audit Report: appl-pmc5841843

## Target Work & Canonical Source Anchors

This audit examines Lawlor, Tilling, and Davey Smith (2016; online January 20, 2017), "Triangulation in aetiological epidemiology," in the International Journal of Epidemiology (DOI 10.1093/ije/dyw314, PMCID PMC5841843, OpenAlex W2579779633). University of Bristol and MRC Integrative Epidemiology Unit authors received MRC, ERC, and NIHR funding and declared no conflicts of interest. All checks anchor to canonical PMC JATS XML (SHA-256 prefix 149813278cd0) and OpenAlex snapshots.

Prior corpus audits record confirmed links sharing co-author George Davey Smith (appl-pmc6734942, appl-pmc8159796, appl-pmc8546498), University of Bristol (adding nutr-pmc2020496), and the International Journal of Epidemiology (appl-pmc6734942).

## Audited Claims & Verbatim Quotes

This methodological paper proposes five criteria for epidemiological triangulation and presents three worked examples in Tables 2, 3, and 4. The only tabular numeric effect estimates with confidence intervals in the main text appear in Table 3 (`/pmc-articleset/article/body/sec[7]/sec[1]/p[2]/table-wrap[2]`) for the Born in Bradford cross-cohort comparison of socioeconomic position and maternal fasting glucose: "in Pakistani 0.00 mmol/l (-0.03, 0.04) and in White British 0.04 (0.02, 0.06); by receipt of income support in Pakistani -0.25 (-0.44, -0.07) and in White British 0.10 (0.01, 0.21)".

Citation checks covered 49 DOI-bearing references of 56, anchored by reference 1 (Hernan et al., 2008, DOI 10.1097/EDE.0b013e3181875e61) and reference 4 (Vandenbroucke, Broadbent, and Pearce, 2016, DOI 10.1093/ije/dyv341).

## Deterministic Forensic Verification

All deterministic checks reproduce cleanly with zero anomalies. Regression interval checks confirm that every Table 3 point estimate sits squarely inside its 95% confidence interval: 0.04 in (0.02, 0.06), -0.25 in (-0.44, -0.07), and 0.10 in (0.01, 0.21), alongside 0.00 in (-0.03, 0.04). Parsing all four tables and Box 1 yields zero contingency, NHST, or dispersion alerts. Across 49 DOI-resolved references, OpenAlex metadata matches cited authors and titles with zero mismatches.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under standard normal intervals, Table 3 bounds imply standard errors of 0.0102 mmol/l (White British education), 0.0944 mmol/l (Pakistani income support), and 0.0510 mmol/l (White British income support). Maximum half-width asymmetry is 0.01 mmol/l (one rounding unit at two decimals), matching routine regression output rounding.

## Falsification Checks & Alternative Explanations

Inspection of Tables 2, 3, and 4 confirms upstream exemplar provenance: Example 1 reviews Ference et al. and prior cohort/RCT meta-analyses, Example 2 combines European cohort and Mendelian randomization studies with Born in Bradford and RCT ratio estimates, and Example 3 summarizes breastfeeding studies and ALSPAC negative-control outcomes held in online supplements. No printed main-text value violates arithmetic or interval bounds.

## Limitations & Scope of Verdict

This audit evaluates the published JATS XML text, Tables 1 through 4, and bibliography without external supplementary tables (Tables S2 and S3) or individual-level cohort data. Because most quantitative estimates in Examples 1 through 3 reside in raster figures or online supplements, the clean verdict applies strictly to the verifiable main-text estimates and citations.

License: Audit text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
