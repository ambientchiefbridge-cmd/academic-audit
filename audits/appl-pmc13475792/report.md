# Audit Report: appl-pmc13475792

Verdict: REPRODUCED_CLEAN

## 1. Target Work & Canonical Source Anchors

This audit examines Azoulay, Heggeness, and Kao (2025), "Medical research and health care finance: Evidence from Academic Medical Centers," published in Research Policy (March 2025; epub December 4, 2024; DOI 10.1016/j.respol.2024.105163, PMCID PMC13475792, PMID 42603013, OpenAlex W4405088189, NIHMS2129172). The paper uses a difference-in-differences design across 780 teaching hospitals from 1992 to 2007 (12,480 hospital-year observations) to estimate how Medicare inpatient payment cuts under the Balanced Budget Act of 1997 (BBA) affected NIH grant applications, grants funded, publication counts, impact, composition, and 30-day risk-adjusted survival rates for a matched subset of 700 hospitals.

The canonical text source is the Europe PMC / NCBI Entrez JATS XML for PMC13475792 (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13475792&retmode=xml`), retrieved 2026-12-26T10:29:29-06:00 (2026-12-26T16:29:29Z), 269,616 bytes, SHA-256 `2348d0d765409b7cff5784ae95829ec2240703e8b22bcdafccf7add9c6eed059`. The XML lists three authors (`contrib-type="author"`): Pierre Azoulay (MIT Sloan and NBER, ORCID 0000-0001-6511-4824 from OpenAlex), Misty Heggeness (University of Kansas, ORCID 0000-0003-4113-7698 from OpenAlex), and Jennifer Kao (UCLA Anderson, corresponding author, ORCID 0000-0001-6712-2449). The XML contains zero handling-editor entries and no received or accepted dates, so `editors` is recorded as empty and `turnaround_days` as null. No ClinicalTrials.gov NCT registration applies. Europe PMC and OpenAlex metadata list no erratum, correction, or retraction as of 2026-12-26.

The queue priority profile (`priority_profile.json`, score 26.33) linked this article by `same_funder` to four prior confirmed audits: `clin-pmc13157340` and `clin-pmc7808620` (NIA NIH HHS), and `ml-pmc8219731` and `ml-pmc9249733` (NIGMS NIH HHS). Because `ml-pmc8219731` carried an `UNDISCLOSED_FUNDING_OR_COI` finding and `ml-pmc9249733` carried a `DECISION_P_MISMATCH` finding, this audit explicitly tested both industry competing-interest omissions and every published regression coefficient, standard error, and significance threshold across Tables 2 through 6. Neither discrepancy class recurs in this work.

## 2. Audited Claims & Verbatim Quotes

Five deterministic checks anchor directly to verbatim strings in the canonical JATS XML:

1. Table 6 Column 1 confidence interval (body paragraph): "we cannot rule out increases in patient survival rates following a heart attack by 0.4 or 44 percent relative to the mean when a hospital’s BBA Bite increases from 0 to 1. At the same time, it is possible that the BBA could have caused survival rates to decline by 1.26 (or 140 percent) for each unit change in BBA Bite."
2. Table 2 specification note: "Estimates are from OLS regressions, and each coefficient is from a separate regression. Robust standard errors (clustered at the hospital level) are in parentheses."
3. Table 3 specification note: "Robust standard errors (clustered at the hospital level) are in parentheses."
4. Table 5 elasticity note: "The elasticity of −0.017 implies that a 1 percentage increase in BBA Bite is associated on average with a 0.017 percent yearly decrease in publications following the BBA’s enactment."
5. Back-matter competing-interest statement: "The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper."

The Acknowledgements section states: "This project was supported by the National Institute on Aging under Award Number R24AG048059 to the National Bureau of Economic Research." The Data availability statement reports: "The authors do not have permission to share data."

## 3. Deterministic Forensic Verification

All five kernel checks executed through `tools/verify_audit.py` return `REPRODUCED_CLEAN`:

1. `chk_t6_pneumonia_nhst` (`nhst`): For Table 6 Column 4 (Pneumonia 30-day risk-adjusted survival, `Ln(Discharges in 1995)`, `beta = 0.0046`, robust `se = 0.0019`, `z = 2.421053`), the recomputed two-sided p-value is `0.01548` (`0.01573` under `t(697)`), matching the printed `**` (`p < 0.05`) threshold. (Outside the formal kernel check, Table 6 Column 1 heart-attack survival `beta = -0.4286`, `se = 0.4227`, `N = 700` yields a `t(697)` 95% confidence interval of `[-1.2585, 0.4013]`, or `-139.84%` to `+44.59%` relative to the `0.90` mean, matching the prose bounds of `-1.26` / `-140%` and `+0.4` / `+44%` within `0.0015`.)
2. `chk_t2_app_ri_nhst` (`nhst`): For Table 2 Column 2 (Grant applications with RI control, `beta = 9.338`, `se = 4.497`, `z = 2.076495`), the recomputed two-sided p-value is `0.03785` (`0.03818` under `t(779)`), matching the printed `**` (`p < 0.05`) threshold.
3. `chk_t3_md_boundary_nhst` (`nhst`): For Table 3 Column 8 (MD principal investigator grant applications, `beta = 8.686`, `se = 4.424`, `z = 1.963382`), the recomputed two-sided p-value is `0.04960` (`0.04996` under `t(779)`), confirming the printed `**` (`p < 0.05`) threshold right at the significance boundary.
4. `chk_t5_clinical_trials_nhst` (`nhst`): For Table 5 Column 5 (Clinical trials publications, `beta = 24.496`, `se = 4.650`, `z = 5.267957`), the recomputed two-sided p-value is `1.38e-7` (`1.78e-7` under `t(779)`), matching the printed `***` (`p < 0.001`) threshold.
5. `chk_coi_intra_xml` (`funding_coi`, mode `intra_xml_industry_funder_omission`): The JATS XML contains no `<funding-group>` element and no FundRef identifier linked to an industry parent. The competing-interest statement is anchored and uncontradicted by intra-XML metadata.

Outside the five formal kernel entries, all remaining parameter-SE-star pairs in Table 2 (9 pairs), Table 3 (10 pairs), Table 5 (6 pairs), and Table 6 (8 pairs) were checked under `t(779)` (or `t(697)` for Table 6) and normal approximations; zero threshold mismatches occur. Table 1 summary statistics pass all 21 Bhatia-Davis standard-deviation bounds, and `New + Renewal` sums equal `Total` exactly (`7.15 + 1.67 = 8.82`; `1.82 + 0.73 = 2.55`). Citation-percentile bins sum to `45.41` versus total `45.40` (rounding), and patent-cited plus non-cited sums to `45.41` versus `45.40` (rounding).

![Verification summary diagram](diagrams/mechanism.svg)

## 4. Counterfactual Mechanism & Sensitivity Analysis

As shown in `diagrams/mechanism.svg`, Panel A compares the kernel `t(697)` 95% confidence interval against the body-text bounds for heart-attack survival, showing agreement within `0.0015`. Panel B illustrates the structural typesetting defect detected in Table 4 of the NIHMS2129172 JATS XML. In Table 4 row 1 (`BBA Bite x Post BBA`), the XML places `9.271*` in Column 1 (`Total`) and leaves Column 11 (`Disruptive research`) empty, giving 10 populated coefficient cells against 11 populated standard-error cells. Read literally without shifting, 5 of 10 rows appear to violate their printed significance stars.

Restoring Column 1 (`Total`) from Table 2 Column 6 (`1.510`, which shares identical `Elasticity = 0.004`, `Adjusted R2 = 0.030`, and `Mean of Outcome = 1.991`) and shifting the remaining 10 coefficients right by one column aligns every coefficient with its standard error cell. After alignment, all 10 star markers match their recomputed `t(779)` p-values with zero mismatches: for example, Column 6 (`96-99`) gives `13.623 / 4.081 = 3.338` (`p = 0.00088 < 0.001`, `***`), Column 7 (`>99`) gives `11.630 / 2.883 = 4.034` (`p = 0.00006 < 0.001`, `***`), and Column 11 (`Disruptive`) gives `9.737 / 4.409 = 2.208` (`p = 0.02750 < 0.05`, `**`).

On sensitivity, Table 3 Column 8 (MD PI grant applications) sits close to the `alpha = 0.05` boundary (`t = 1.9634`, `p = 0.04960` normal, `p = 0.04996` `t(779)`). Small rounding perturbations in unprinted digits of either `beta = 8.686` or `se = 4.424` could shift that single estimate slightly above `0.05`.

## 5. Falsification Checks & Alternative Explanations

Every apparent anomaly outside the passing kernel checks was tested against benign technical explanations:

1. Table 4 column shift: Treated as an XML conversion artifact rather than a statistical error because every star marker, elasticity, adjusted R2, mean of outcome, and prose statement aligns once Column 1 is restored.
2. Table 1 Panel D survival maxima above `1.00` (Heart failure `1.01`, Pneumonia `1.04`, Hip/knee `1.04`): Expected under CMS-style risk-adjusted mortality formulas (`1 - risk-adjusted mortality`), which can yield survival slightly above `1.00` when observed mortality is lower than predicted relative to the national baseline.
3. Table 1 and Table 4 footnote labels on disruptiveness: Both footnotes state `"Disruptive"` means `d <= 95th percentile` and `"Consolidating"` means `d > 95th percentile` (and Table 4's footnote references Columns 8-9 rather than Columns 10-11). The data and body text show the opposite assignment (`1.69 / 42.41 = 3.98%` disruptive, described in the text as "top ventile"). These are editorial footnote errors, not arithmetic failures in the estimates.
4. Elasticity-to-coefficient ratios in Tables 2 through 5 cluster near `0.0028` (for example, `0.026 / 9.338 = 0.00278`), matching `mean(BBA Bite x Post BBA) = 0.0045 x (10 / 16) = 0.0028125` over the 10 post-BBA years (1998-2007) within the 16-year panel (1992-2007).
5. Body-text cross-reference typos: Prose citing grants funded (`Elasticity = 0.021`) refers to "Table 2, Column 2" instead of Column 4, and prose citing total publications refers to "Table 2, Column 3" instead of Columns 5-6.
6. Table 1 footnote versus body text on clinical-outcome three-year bins: The footnote lists `1996, 2002, 2005, and 2008`, whereas the Data section specifies `1996` (1994-1996) and `2000 through 2005`.
7. Public grant metadata discrepancy: Europe PMC `grantsList` indexes NIGMS award `P20 GM152280` alongside NIA award `R24 AG048059`. The XML acknowledgements disclose `R24AG048059` only. Because `P20 GM152280` is a public federal NIH award (not an industry funder) and the XML contains no `<funding-group>`, this does not trigger the `UNDISCLOSED_FUNDING_OR_COI` rule.

## 6. Limitations & Scope of Verdict

This verdict verifies internal algebraic, distributional, and disclosure consistency of the published tables and JATS XML statements. It does not re-estimate the underlying difference-in-differences or seemingly unrelated regressions because the authors cannot redistribute restricted hospital, NIH IMPAC II, Web of Science, or Chandra et al. (2016) administrative datasets. The online supplementary PDF (`NIHMS2129172-supplement-supplementary_materials.pdf`, Appendices A through G) returned an HTML landing page or HTTP 403 rather than a direct binary PDF and was not inspected. Same-ORCID comparator full-text XML fetches for prior Azoulay and Heggeness articles timed out or returned HTTP 500 during the audit window, so cross-paper COI comparison relies on Europe PMC core metadata and OpenAlex records rather than downloaded comparator XMLs. Table 4's column alignment note reflects the NIHMS2129172 JATS XML representation; the typeset publisher PDF was not accessed.

## 7. License & AI-Assistance Disclosure

Audit records, structured proof JSON, Markdown prose, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any verification and reproduction scripts in this repository are licensed under Apache-2.0.

AI-assistance disclosure: This audit was drafted, checked against repository forensic kernels, and formatted with the automated `antigravity-hourly` agent pipeline running against the cached canonical XML and live API metadata on 2026-12-26 (Central Time, America/Chicago). All quoted strings, SHA-256 digests, and test statistics are anchored to the canonical record and verified deterministically by `tools/verify_audit.py`.
