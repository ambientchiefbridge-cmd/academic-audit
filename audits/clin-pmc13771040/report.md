# Audit Report: Front-of-package ultraprocessed warning labels: a randomized controlled trial with Chilean parents.

- Work ID: `clin-pmc13771040`
- Track: `clinical-trials`
- DOI: `10.3389/fnut.2026.1973978`
- PMCID: `PMC13771040`
- Journal: Frontiers in nutrition

## Target Work & Canonical Source Anchors

- `pmc_pmc13771040` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13771040&retmode=xml` (SHA-256: `e9f104e542748577cfa7638d06ba4b71713a16e2e70b7ac9cb8605bc53bc8b63`)
- `ctgov_nct06842680` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06842680` (SHA-256: `37c1165cc188bbce43ccf8e441e085d41d5b14fef95e55949b8e8103e0377cac`)

The target is an online randomized experiment with Chilean parents, in which a product carried either Chile's nutrient warning labels alone (control) or those labels plus an added "ULTRAPROCESSED" label. The paper reports analysed N = 3,519 and states that 126 participants were excluded (Figure 2). The ClinicalTrials.gov record NCT06842680 lists an ACTUAL enrollment of 3645, a randomized parallel design with masking listed as NONE, a study start of 2025-07-14 and a primary completion of 2025-08-31. The derived value 3645 - 126 = 3519 equals the analysed N printed in the paper. Both the paper and the registry record were used as canonical sources.

## Audited Claims & Verbatim Quotes

Table 2 reports the UPF-identification effect for Product 1 as "Product 1 (not high in nutrients) 0.12 * 0.01 0.10, 0.14 < 0.001". The perceived healthfulness effect for Product 3 is reported as "Product 3 (high in two nutrients) -0.11 * 0.03 -0.16, -0.05 < 0.001". Table 3 reports the healthfulness contrast between Product 3 and Product 1 as "Product 3 (high in two nutrients) vs. Product 1 (not high in nutrients) 0.23 * 0.02 0.18, 0.27 < 0.001". The methods state that "we used a logistic regression model with cluster-robust standard errors to account for the repeated measures within participants" for UPF identification, and that "we used linear mixed-effects regression models with random intercepts to account for repeated measures within participants" for the other two outcomes. The registration sentence reads "This study's design, measures, hypotheses, and analytic plan were registered before data collection on ClinicalTrials.gov ( NCT06842680 )."

## Deterministic Forensic Verification

Check chk-1 (Table 2, UPF identification, Product 1). The printed effect is 0.12 with SE 0.01 and interval 0.10 to 0.14. The derived centre of the interval is 0.120. The SE implied by the interval half-width (divided by 1.96) is 0.0102. Allowing for the two-decimal rounding of the printed values, the feasible range for the implied SE is 0.0077 to 0.0128, which contains the printed 0.01. The derived z-statistic is 12.0, consistent with the printed p below 0.001.

Check chk-2 (Table 2, perceived healthfulness, Product 3). The printed effect is -0.11 with SE 0.03 and interval -0.16 to -0.05. The derived centre is -0.105, and the rounding range of the printed centre (-0.11) overlaps it. The implied SE is 0.0281, with a feasible range of 0.0255 to 0.0306 that contains the printed 0.03. The derived z-statistic is -3.67, giving a two-sided p of 0.00025, consistent with the printed p below 0.001.

Check chk-3 (Table 3, healthfulness contrast, Product 3 versus Product 1). The printed contrast is 0.23 with SE 0.02 and interval 0.18 to 0.27. The derived centre is 0.225. The implied SE is 0.0230, with a rounding-feasible range of 0.0204 to 0.0255 that overlaps the printed rounding interval for 0.02. The derived z-statistic is 11.5, consistent with the printed p below 0.001.

Check chk-4 (registry comparison, NCT06842680). The registry lists two primary outcomes, "Purchase intentions, mean score" and a dichotomous "Correct identification of products as ultraprocessed", and one secondary outcome, "Perceived product healthfulness, mean score". The paper names the same two co-primary outcomes and the same secondary outcome. The registry enrollment of 3645 minus 126 exclusions gives 3519, matching the analysed N (derived). The registry first-submit date (2025-02-18) and start date (2025-07-14) precede the July and August 2025 collection period that the paper describes. The paper discloses two departures from the registered plan: post hoc exclusion of participants with reCAPTCHA scores below 0.5, and use of logistic regression with cluster-robust errors in place of the registered mixed-effects model for UPF identification.

Values printed in the paper were used directly for chk-1 to chk-3. Values derived by the audit are the centres, implied SEs, z-statistics and p-values described above, and the sample arithmetic 3645 - 126 = 3519. No value was read from a figure image.

Spot checks not counted as checks. The Table 1 percentages were recomputed from their printed counts and match to the printed rounding for gender (1,048 of 3,519 is 29.8 percent, printed 30 percent), perceived weight (n = 3,500), frequency of front-of-package label use (n = 3,432) and perceived income adequacy (n = 3,433). The UPF-identification Product 3 row (0.01, SE 0.01, interval -0.003 to 0.03, p = 0.10) is feasible only if the unrounded effect lies between roughly 0.0134 and 0.0143, which is consistent with the printed 0.01 but leaves little margin, so it was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three routes from printed effect sizes to derived intervals and the one route from the registry record to the analysed sample. The sensitivity of each regression check to rounding is set by the two-decimal printed values. For chk-1 and chk-2 the feasible SE ranges contain the printed SEs, so no counterfactual value changes the verdict. For chk-3 the feasible SE range (0.0204 to 0.0255) overlaps the printed 0.02 rounding interval of 0.015 to 0.025 over 0.0204 to 0.025, so the printed SE is consistent, though the margin is narrow. For the sample, the UPF-identification rows are reported with n = 3,518 because the methods state that one participant was dropped from that outcome by complete-case analysis, so the 3,518 and 3,519 counts are both consistent with the registry-derived 3519 for the full analysed sample. No counterfactual was adopted as a finding.

## Falsification Checks & Alternative Explanations

For chk-1 the methods statement names a logistic regression with cluster-robust standard errors. A cluster-robust variance could widen the interval relative to a naive model, but the printed SE is consistent with the printed interval, so no alternative explanation was needed. For chk-2 and chk-3 the stated mixed-effects model with random intercepts applies, and the printed SE and interval agree with each other. For chk-4 the registry-derived sample arithmetic and the outcome names agree with the paper. The paper states its analytic departures, so no undisclosed departure was found. The registry record was last updated on 2025-09-05, after the 2025-08-31 primary completion date. Because no earlier registry version was retrieved, any change to outcome wording between registration and completion cannot be ruled out from the material available here. That limitation is recorded, and it is not treated as a divergence.

## Limitations & Scope of Verdict

The audit covers three regression-consistency checks on printed effect sizes and one registry comparison. It does not recompute the trial effects from respondent-level data, which are not in the canonical source, and it does not verify the cluster-robust or mixed-effects models themselves. The registry comparison used the current ClinicalTrials.gov record; a pre-completion snapshot was not retrieved, so the registry comparison covers the registered wording as currently posted. The verdict is REPRODUCED_CLEAN for the checked values only. It makes no statement about the trial's policy conclusions, about the choice of comparator, or about whether the UPF label effect generalizes beyond the online sample of Chilean parents.
