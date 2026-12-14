# Audit Report: The comparative effectiveness and safety of fluticasone-salmeterol via metered-dose versus dry powder inhalers for COPD: A new user cohort study.

- Work ID: `clin-pmc12077913`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004596`
- PMCID: `PMC12077913`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12077913` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12077913&retmode=xml` (SHA-256: `53a6ebbf25f022d61b6951e3fb620bcfaf6ef6c590e533969bb6bdf23c42fe6d`)

The target is a retrospective new-user cohort study using commercial claims data (Optum Clinformatics DataMart, January 2007 to November 2023). It compares fluticasone-salmeterol delivered by a metered-dose inhaler (Advair HFA, exposure) with the same drug delivered by a dry powder inhaler (Advair Diskus, referent) in adults with COPD. The Results section reports a cohort of 202,052 patients, of whom 177,992 received the dry powder inhaler and 24,060 received the metered-dose inhaler. The primary effectiveness outcome is time to first moderate or severe COPD exacerbation, and the primary safety outcome is first pneumonia hospitalization over 365 days.

The analysed source is the PMC JATS XML record for PMC12077913, as cached locally and recorded in the source snapshot with the SHA-256 value above. The XML contains two tables (Table 1, baseline covariates; Table 2, outcome event rates and hazard ratios) and five figures. No figure image was read for this audit, and the supplementary files listed by the precheck (13) were not opened. The data deposit cited in the metadata (osf.io/8ubfe) was not retrieved.

## Audited Claims & Verbatim Quotes

Four claims were audited, all taken from the main text and the two printed tables.

1. Cohort composition. Quoted from the Results: "177,992 patients received fluticasone-salmeterol dry-powder inhalers (referent) and 24,060 received fluticasone-salmeterol metered-dose inhalers (exposure)". The total of 202,052 is stated in the same section.
2. Estimation method. Quoted from the Methods: "We estimated hazard ratios (HRs) and 95% confidence intervals (CIs) using an IPTW-adjusted Cox proportional hazards regression model and robust standard errors".
3. Table 2, first outcome row. Quoted from the table: "Moderate or severe COPD exacerbation 419.7 449.2 1.06 (1.02-1.093) 1.03 (0.99-1.08)". The unadjusted hazard ratio is 1.06 with interval 1.02 to 1.093, and the adjusted hazard ratio is 1.03 with interval 0.99 to 1.08.
4. Text against table. The Results text reports "HR, 1.03; 95% CI, 0.99 to 1.08" for the same outcome, which matches the adjusted cell.

Claims 1 and 2 were used as the methods anchor and cohort anchor. Claims 3 and 4 were checked against each other and against the printed Table 1 arm sizes.

## Deterministic Forensic Verification

Four checks were run. Each returned REPRODUCED_CLEAN.

- chk-1 (contingency, Table 1 sex). Rows Female, Male and Unreported or missing; columns the two arms. Printed counts sum to 177,992 (dry powder) and 24,060 (metered-dose). Derived unrounded percentages are 57.89, 42.08 and 0.03 for the dry powder arm and 61.23, 38.74 and 0.02 for the metered-dose arm. All six printed percentages reproduce to one decimal.
- chk-2 (contingency, Table 1 race/ethnicity). Five categories including unreported or missing. Column sums are 177,992 and 24,060. All ten printed percentages reproduce to one decimal.
- chk-3 (contingency, Table 1 year of cohort entry). Seventeen annual rows from 2007 to 2023. Column sums are 177,992 and 24,060. All 34 printed percentages reproduce to one decimal.
- chk-4 (table_ratio_and_subgroup, log-scale interval midpoint). Unadjusted hazard ratio 1.06 with printed bounds 1.02 and 1.093, at 95% confidence. The geometric midpoint of the printed bounds is 1.0559. Allowing for the rounding of each printed bound (lower bound in [1.015, 1.025), upper bound in [1.0925, 1.0935)), the midpoint lies in [1.0530, 1.0587]. The printed point estimate 1.06 covers [1.055, 1.065). The two ranges overlap on [1.0550, 1.0587], so no arithmetic impossibility was found.

Values are classified as follows. Printed values are the cell counts, printed percentages, hazard ratios and interval bounds taken from the XML. Derived values are the column sums, the recomputed percentages, the geometric midpoint and the rounding bounds. The text figures 202,052, 30,581 (15.1%) and 9,328 (4.6%) were also checked: 30,581 divided by 202,052 is 15.14%, and 9,328 divided by 202,052 is 4.62%, both consistent with the printed one-decimal values. The cohort total 202,052 equals the sum of the two arms. No value was read off a figure image.

No whole-row duplication was found in either table. Across the 106 numeric rows of Table 1, all tuples of printed values are distinct.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow used by the paper: the cohort is split into the two arms, the arms are reweighted by stabilized inverse probability of treatment weights, and a single weighted Cox model yields the hazard ratio. The checks in this audit do not re-estimate the weights or the Cox model, because patient-level data were not available. The arithmetic that was re-derived is the baseline denominator structure and the interval-midpoint consistency of the printed hazard ratio.

For chk-4, the set of point estimates compatible with both the printed value and the printed bounds, after rounding, is the interval [1.0550, 1.0587]. A point estimate outside that range would have produced either a printed value other than 1.06 or a midpoint outside the bounds. This is a rounding-scope statement only.

Two crude comparisons were computed from Table 2 for context. The crude event-rate ratio for moderate or severe exacerbation is 449.2 divided by 419.7, which equals 1.0703. The crude rate ratio for moderate exacerbation is 390.2 divided by 351.5, which equals 1.1101. These differ from the printed hazard ratio of 1.06 and from the text rate ratio of 1.07 for moderate exacerbations. The differences are expected because the crude rates are unweighted and the printed estimates are weighted Cox hazard ratios or weighted negative binomial rate ratios. They are not counted as discrepancies.

## Falsification Checks & Alternative Explanations

Each check records the Methods sentence on hazard ratio estimation as its methods_quote falsification field.

The precheck flagged a baseline_carlisle lead on the 16 continuous rows of Table 1, with z-scores up to 5.9978 (values as printed in the precheck output; not recomputed here). That test assumes baseline values arise from randomized allocation. This study assigns exposure by prescription choice and then adjusts with inverse probability of treatment weights, so baseline imbalance before weighting is the expected condition. The lead is therefore not counted, and no Carlisle check was run. The standardized mean differences in Table 1 are not treated as a finding either.

The Results text reports a Schoenfeld test p value of 0.029 for the pneumonia analysis and states that the proportional hazards assumption may not hold. The paper discloses this, so it is not counted as a discrepancy.

No subgroup or sensitivity-analysis estimate was checked, because their tables are presented as figures that were not read.

The alternative explanation that the Table 1 percentages were rounded from different denominators was tested directly. Every printed percentage reproduces from the column sum, so no alternative denominator was needed.

## Limitations & Scope of Verdict

The verdict covers internal arithmetic only: the denominators and percentages of Table 1, the interval-midpoint consistency of one Table 2 hazard ratio, and the agreement of the cohort and hazard ratio text with the tables. It does not assess the design, the confounding control, the propensity model, or the validity of the outcome definitions. It does not verify the inverse probability weights, the Cox estimates for the other outcomes, or the sensitivity and subgroup analyses shown only in figures. The supplementary files, the OSF data deposit and the protocol registration were not examined. Rounding bounds are derived from the printed decimals and are not measurements of the underlying data. Where a printed value could not be recomputed from the printed inputs, this report says so and does not assert a value. The verdict is limited to the four checks listed above.
