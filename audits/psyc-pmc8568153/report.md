# Audit Report: Diversity of the physician workforce: Specialty choice decisions during medical school

- Work ID: `psyc-pmc8568153`
- Track: `psychology`
- DOI: `10.1371/journal.pone.0259434`
- PMCID: `PMC8568153`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The target is a 2021 secondary-data study in PLoS ONE. It fits binary logistic regressions to ERAS applicants' planned medical specialty (internal medicine, pediatrics, OB/GYN, and general surgery with surgical specialties) at medical school entry (Table 2, 41,047 observations) and at graduation (Table 3, 6,906 observations). The analysis tests gender and underrepresented-in-medicine (URiM) status, with academic metrics and attitudes as controls. The Results paragraphs cite Table 2 and Table 3 for their odds ratios.

Canonical source anchor:

- `pmc_pmc8568153` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8568153&retmode=xml` (SHA-256: `76f6426c1ec19af4ded4d6c85a85efa78cfd86c22ee44bb7f503885e221d76c8`)

The article's data are held by the AAMC and the NBME under a data use agreement and were not retrieved. Precheck found no supplementary files. Figures 1 and 2 are forest-type plots of the same odds ratios; their values were not read as inputs.

## Audited Claims & Verbatim Quotes

The Results state, at matriculation, that women had lower odds of planning internal medicine, "(OR 0.94 95% CI 0.88–0.96)", higher odds in pediatrics, "(OR 2.40 95% CI 2.26–2.54)", and that URiM students had higher odds of a surgical field, "(OR 1.34 95% CI 1.25–1.43)". At graduation, women had higher odds in pediatrics, "(OR 2.79 95% CI 2.33–3.32)", and in OB/GYN, "(OR 5.52 95% CI 4.25–7.18)". Each sentence cites Table 2 or Table 3 for the estimate.

The corresponding table rows read, for Table 2, Female, "0.94* 0.883–0.996" for internal medicine and "2.40*** 2.263–2.549" for pediatrics, and, for URiM, "1.25*** 1.166–1.339" for general surgery and its specialties. For Table 3, Female reads "2.79*** 2.331–3.329" for pediatrics and "5.52*** 4.245–7.167" for OB/GYN. The seven claims sealed here are each a single printed value compared with the single table value it should equal.

## Deterministic Forensic Verification

Sealed checks: 7, all CLAIM_CONSISTENCY_MISMATCH, each with mode matched. Each compares one value in the Results text with the same quantity in Tables 2 or 3, at its own printed decimals, and fails when the gap exceeds the two half-units added together.

Table 2 upper limit, female internal medicine: text 0.96, table 0.996. Gap 0.036 (derived). Table 3 upper limit, female pediatrics: text 3.32, table 3.329, gap 0.009 (derived). Table 3 upper limit, female OB/GYN: text 7.18, table 7.167, gap 0.013 (derived). Table 2 upper limit, female pediatrics: text 2.54, table 2.549, gap 0.009 (derived). URiM surgical row of Table 2: text point estimate 1.34 against table 1.25 (gap 0.09, derived), text lower limit 1.25 against table 1.166 (gap 0.084, derived), text upper limit 1.43 against table 1.339 (gap 0.091, derived).

Internal arithmetic of the tables was checked on every printed row. Across 132 rows (124 predictors and 8 intercepts), each odds ratio lies at the log midpoint of its 95% interval within rounding, and each printed robust SE matches the interval-implied SE on the log scale within rounding (both derived by hand, not from the kernel's midpoint mode). Significance stars reproduce on all rows where the rounding permits a decision. Rows where the odds ratio is printed as 1.00 or 1.01 do not settle the star within rounding; for example Table 2 GPA, pediatrics, prints a single star that the rounding range cannot confirm or exclude.

Text values compared: 39 in total (12 odds ratios and 24 confidence limits in the Results, plus the three URiM surgical values). Seven disagree with the tables (listed above), and 32 agree at printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison used for each sealed check. A Results value is matched to its table cell in the same model, with the same endpoint, population and contrast, and the two printed values are compared with their own rounding tolerance.

Sensitivity to rounding convention: the two limits that differ by 0.009 (2.54 against 2.549, and 3.32 against 3.329) would reproduce under truncation rather than rounding. Truncation is not a convention the paper states, and the runbook does not treat truncation as a rounding difference, so those two checks stay sealed. The limits 0.96 and 7.18 and the URiM values do not reproduce under truncation either.

Sensitivity to model choice: the Methods state that a basic model with 22,555 subjects was fitted alongside the full model and that both are illustrated in Figure 1. The URiM surgical value of 1.34 and the limit 7.18 are not printed in Table 2 or Table 3. The value 0.96 appears in Table 2 only as the point estimate for a different row (Chose Medicine to Limit Stress, internal medicine), not as the female upper limit. Figure 1 was not read. If the text values came from the basic model, the paper would be citing Table 2 for numbers that Table 2 does not print. This alternative does not clear the finding, because the sentences cite the table directly.

Sensitivity to direction and significance: in every sealed case the odds ratio or interval remains on the same side of 1 as the table value, so the reported direction and significance do not change.

## Falsification Checks & Alternative Explanations

Each sealed check was compared with the alternatives the paper does not rule out. The matched context is the same odds ratio in the same model and the same contrast. The alternatives considered were truncation (explains the two 0.009 gaps only), a different model (not printed, so it would be a mis-citation of the table), and a transcription error (the 0.96, 7.18 and URiM gaps are too large to be rounding and no convention reproduces them). None of these is a genuine non-finding under the runbook's list, so all seven checks remain sealed.

Items checked and not sealed:
1. Significance stars for rows printed as 1.00 or 1.01 (Table 2, GPA, pediatrics; Table 2, MCAT, pediatrics; Table 3, GPA rows; Table 3, USMLE Step 1 rows for internal medicine and OB/GYN): stars cannot be settled within rounding of the odds ratio, and the printed stars are inside the feasible range. Reported as inconclusive in the inventory.
2. Constant (intercept) rows: interval midpoint and SE agree within rounding; the intercepts are not tested for significance because their stars depend on the reference coding, which the paper does not state.
3. Marginal-effect sentences (for example "women being 3% less probable") are derived statements with no printed quantity; not tested.
4. The Abstract prints no numeric estimates, so there is no abstract claim to test.
5. Open leads from the text-to-table scan, checked one by one: the eight estimate-versus-interval leads for the Observations row (41,047 in Tables 2 and 3 is read as 41 and 047; 6,906 is read as 6 and 906) are artifacts of the thousands separator. Each is a single count, not a confidence interval, and the count is the same in every column of its table, so nothing is tested. The three CITED TABLE leads are resolved: 0.42 (0.40 to 0.44) reproduces the Table 2 surgical row at printed precision, and 2.40 (2.26 to 2.54) reproduces Table 2 except for the upper limit, which is sealed above. The TEXT vs TABLE lead for female internal medicine is the sealed upper-limit check.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on seven text-to-table mismatches in the Results. Each is an arithmetic discrepancy in a reported number, not a change in a conclusion. None affects the direction or significance of any reported odds ratio, and each is recorded with headline_finding_impact does_not_affect_headline.

The verdict does not evaluate the study's sampling, the ERAS-to-AAMC matching, the covariate choice, the use of odds ratios for a rare outcome, or the causal interpretation of gender and URiM effects. The underlying data were not retrieved, so the regression coefficients were checked only for internal consistency within each printed table, not reproduced from source records. Figure 1 and Figure 2 values were not machine-read. The marginal-effect percentages in the Results are not printed in any table and are not tested.
