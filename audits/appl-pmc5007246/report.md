# Audit Report: Wait and consult times for primary healthcare services in central Mozambique: a time-motion study.

- Work ID: `appl-pmc5007246`
- Track: `applied-econ`
- DOI: `10.3402/gha.v9.31980`
- PMCID: `PMC5007246`
- Journal: Global health action (2016)

## Target Work & Canonical Source Anchors

- `pmc_pmc5007246` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5007246&retmode=xml` (SHA-256: `564ac8eb2ee9dae11e6b2ea673fab4ba509428aa3083d866bc6d14266e03ffc8`)

The target is a 2016 time-motion study of 8,102 patient arrivals and departures observed between January and April 2011 at 12 public-sector clinics in Sofala and Manica provinces. The source record contains six tables and one figure (a flow map). No supplement is linked, and the figure image was not retrieved, so no value in this audit was read from the figure. Precheck recorded no registered trial numbers, no retracted references and no prior scrutiny notice. The analysis uses bivariate negative binomial models with generalized estimating equations and robust standard errors, clustered by facility.

## Audited Claims & Verbatim Quotes

The Results state: "In total, 8,102 patients were observed." The Table 2 rows read "Rural clinic location 8 (66.7) 4,407 (54.4)" and "Provincial/central hospital 2 (16.7) 2,105 (26.0)", with "Rural hospital 2 (16.7) 1,338 (16.5)", "Rural health center - Type 2 2 (16.7) 430 (5.3)" and "Rural health center - Type 1 4 (33.3) 2,639 (32.6)" in the remaining rows.

Table 4, 5 and 6 rate ratios are quoted in the text: "institutional births in 2010 (1,000 births change) had significantly longer wait times for general reception (RR: 1.4; 95% confidence interval [CI]: 1.1, 1.8)"; "first antenatal visits (RR: 1.4; CI: 1.1, 1.9)"; "had significantly shorter wait times for first antenatal visits (RR: 0.55, CI: 0.30, 1.0)"; "well-child visits (RR: 1.9; CI: 1.2, 3.0)"; "2.4 times (CI: 1.4, 4.1)"; "(RR: 0.38; CI: 0.15, 0.98)"; "Type 2 rural health centers (RR: 2.3; CI: 1.6, 3.4)"; "tertiary- and quartenary-level facilities (RR: 1.4; CI: 1.2, 1.7)"; "(RR: 0.56; CI: 0.44, 0.72)"; and "(RR: 1.7; CI: 1.2, 2.5)". The quotation rendering in the XML verification step shows en dashes as hyphens.

The Results also state that 884 of 1,248 patients (over 70%) arrived at general reception before 10:30 am, and that 25 patients (0.3%) were lost to follow-up and excluded from all analyses.

## Deterministic Forensic Verification

Twelve kernel checks were sealed and all twelve passed. Two are supplement_conservation checks on Table 2: the facility-type counts sum to the 8,102 patients observed (2,105 + 1,590 + 1,338 + 430 + 2,639), and the rural subtotal of 4,407 equals the rural hospital, Type 2 and Type 1 rows (1,338 + 430 + 2,639). Ten are table_ratio_and_subgroup checks in log-midpoint mode, each on a rate ratio printed with a 95% interval that is wider than 0.05 on the log scale: Table 4 (births, reception and antenatal, Type 2 antenatal), Table 5 (births well-child, rural hospital laboratory, rural clinic well-child) and Table 6 (Type 2 consult, provincial consult, Type A well-child, rural clinic well-child). For each check the geometric midpoint of the printed interval was compared with the printed ratio at the printed decimal precision, and the kernel accepted each one.

Hand-computed checks (not sealed as kernel checks). Table 2 percentages reproduce: 2,105/8,102 = 26.0%, 1,590 = 19.6%, 1,338 = 16.5%, 430 = 5.3%, 2,639 = 32.6%, and 4,407 = 54.4%. Arrival bins in the general reception paragraph (261, 336, 287, 212, 99 and 53) sum to 1,248, and each printed percentage reproduces (20.9, 26.9, 23.0, 17.0, 7.9, 4.2). The 884 patients before 10:30 am equal 70.8% of 1,248, consistent with "over 70%". The 25 patients lost to follow-up are 0.31% of 8,102. Midpoints of the Table 3 means' 95% intervals fall within rounding of the printed means (for example, 26.05 against 26.1 and 16.25 against 16.2).

Rows run: 12 kernel checks (2 supplement_conservation, 10 table_ratio_and_subgroup); 12 passed; 0 failed. Counted from the final proof.json.

Rows not sealed. In Table 5, the laboratory rate ratios for Provincial/central hospital (1.0, 0.59-1.7), Urban Type A (1.5, 0.85-2.5) and rural hospital (2.4, 1.4-4.1) are identical to the pharmacy ratios and intervals for the same facility types, while the printed laboratory means (10.6, 17.1 and 26.6 against a reference of 12.3) give ratios of 0.86, 1.39 and 2.16, and the printed pharmacy means (6.1, 8.9 and 14.4 against 6.0) give 1.02, 1.48 and 2.40. The Methods do not state the working correlation or how facility clusters are weighted, so the fitted ratios cannot be tied to the printed means. Listed for source review; not sealed. In Table 4, the general reception ratios (3.4, 2.0 and 3.1 against the Type 1 mean of 7.9) differ from the ratios of the printed means (4.9, 2.6 and 4.4) for the same reason. The Table 2 facility count of 8,102 includes the 25 patients later excluded from analysis; the source does not print a separate analysed total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks are conservation tests with no free parameters, so their outcome does not depend on a modelling choice. Table 2 is described as patients observed and its facility counts sum to the printed 8,102; the 25 patients excluded from analysis are not separated in any printed table, so no analysed total is available to substitute. For the rate ratios, the sensitivity to rounding was tested directly: each printed interval bound can move by half a unit at its printed precision, and the admissible range of the midpoint was compared with the printed ratio. Where that range overlaps the printed value the check passes. The closest sealed cases are the Type 2 antenatal ratio (midpoint 0.548 against a printed 0.55), the rural clinic well-child ratio (midpoint 0.383 against 0.38) and the Type A well-child ratio (midpoint 0.563 against 0.56); each passes within the printed rounding.

Counterfactual for the unsealed laboratory rows: if the laboratory ratios were the ratios of the printed means, the three identical pairs would differ by 0.14, 0.11 and 0.24 against the printed values. The study does not say which is correct, so the counterfactual is stated, not resolved.

## Falsification Checks & Alternative Explanations

Alternative 1: the twelve checks are each consistent with a conservation or log-midpoint rule that holds under the printed model. A passing check does not show that the numbers are correct, only that they are internally consistent at printed precision.

Alternative 2: the rate ratio midpoints differ from the printed value because the model is not symmetric on the log scale (for example, a profile-likelihood interval). The Methods name robust standard errors and generalized estimating equations, which yield symmetric Wald intervals on the log scale, so the midpoint test applies. All ten passed, so no asymmetry was needed to explain them.

Alternative 3: the laboratory identities arise from a copy error in the table, or from the weighting of facilities in the fitted model. Both are possible; the source does not settle which. The check was not sealed because the weighting is not stated.

Alternative 4: the 25 excluded patients explain the difference between the observed total and the analysed totals. Table 2 is described as patients observed, and the excluded patients are reported in the text; no analysed total is printed, so the conservation checks use the observed total.

Falsification fields for every sealed check: the methods quote is the sentence "bivariate negative binomial regression models controlling for facility clustering using generalized estimating equations and robust standard errors". No check depends on a footnote or a supplement.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on twelve sealed checks that passed. It rests on internal consistency: the sums in Table 2 and the rate ratios with their printed intervals. It does not verify the raw time-motion observations, the facility-level interviews or the 2010 service volumes, none of which are in the source.

Scope: the audit used the cached JATS XML text and the six tables. The flow map and its figure image were not retrieved. The reference list was not checked for retractions. The laboratory and general reception rows listed above are not sealed and are open for source review. A claim in the Discussion that rural hospitals have "almost twice" the consult time of Type 1 centres corresponds to a printed ratio of 1.7 (1.4 to 2.0); the wording is interpretive and was not tested.
