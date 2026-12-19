# Audit Report: Promoting Partner Testing and Couples Testing through Secondary Distribution of HIV Self-Tests: A Randomized Clinical Trial.

- Work ID: `clin-pmc5100966`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1002166`
- PMCID: `PMC5100966`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The canonical sources are the PMC JATS XML for PMC5100966 (`pmc_pmc5100966`, SHA-256 `9bdaa2e97e0e214ecbc2b2df405e6d60941fe3fcbe8456fda1a82f5074577898`) and the ClinicalTrials.gov record NCT02386215 (`ctgov_nct02386215`, SHA-256 `1847c8ca006265af45a7ad40ea2b99c40c94c7ecbb1976c31969c3ec2bee3d9a`). The article reports a randomized trial in Kisumu County, Kenya, in which women attending antenatal or postnatal clinics were assigned to HIV self-test kits for distribution to a partner, or to a standard clinic invitation card. Figure 1 reports 600 women enrolled, with follow-up completed for 570 (286 comparison and 284 self-testing). The primary outcome is partner HIV testing within 3 months.

The JATS body contains four printed tables: Table 1 (baseline characteristics), Table 2 (sexual behavior and HIV testing history), Table 3 (effects within 3 months, unadjusted modified Poisson regression) and Table 4 (subgroup effects). Table 3 prints counts, percentages, a marginal difference with a 95% interval, a risk ratio with a 95% interval and p values. The precheck listed three supplements and five figure blobs. The precheck found no retraction or expression of concern for the target DOI. The reference-level retraction scan returned HTTP 429 and checked no references.

## Audited Claims & Verbatim Quotes

Follow-up, from the flow text: "Of the 600 participants who were enrolled, follow-up was completed for 570 (95%), 286 (94.4%) in the comparison group and 284 (95.6%) in the HIVST group."

Table 1, ethnic group, comparison: Luo 221 (77), Luhya 33 (12), Other 32 (11). Self-testing: Luo 219 (77), Luhya 43 (15), Other 22 (8). Total: Luo 440 (77), Luhya 76 (13), Other 54 (9).

Table 1, education, comparison: some or completed primary 138 (48), some secondary 133 (47), completed secondary or greater 15 (5). Self-testing: 143 (50), 120 (42), 21 (7).

Table 1, occupation, comparison: non-manual 74 (26), manual 19 (7), housewife/unemployed 193 (67). Self-testing: 83 (29), 28 (10), 173 (61).

Table 4, study site: Urban health clinic 80/120 (66.7) and 117/129 (90.7); Hospital 47/122 (38.5) and 97/105 (92.4); Peri-urban health clinic 21/44 (47.7) and 44/50 (88.0).

Table 4, partner tested in 12 months: "Do not know if tested 30/73 (38.5) 79/93 (84.9) 46.5 (33.5 to 59.5)".

Primary outcome, from Table 3: comparison 148 (51.7) of 286; self-testing 258 (90.8) of 284; absolute difference 39.1 (32.4 to 45.8); risk ratio 1.76 (1.56 to 1.98).

## Deterministic Forensic Verification

Printed values are the counts, percentages and denominators in the JATS tables and text. Derived values were computed in Python from the printed counts. The group sizes 286 and 284 are printed in the Table 1 header and the follow-up sentence.

Denominator conservation (mode `denominator_conservation`), eight substantive checks sealed. Each check sums the printed subgroup counts of one partition and compares the sum with the printed group size. Each printed percentage was also recomputed and rounded to the printed value:

- chk-1 and chk-2, Table 1 ethnic group. Comparison 221 + 33 + 32 = 286; computed percentages 77.27, 11.54 and 11.19, printed 77, 12 and 11. Self-testing 219 + 43 + 22 = 284; computed 77.11, 15.14 and 7.75, printed 77, 15 and 8. Both reproduce.
- chk-3 and chk-4, Table 1 education. Comparison 138 + 133 + 15 = 286; computed 48.25, 46.50 and 5.24, printed 48, 47 and 5. The 46.50 value sits on the rounding boundary and rounds up to the printed 47. Self-testing 143 + 120 + 21 = 284; computed 50.35, 42.25 and 7.39, printed 50, 42 and 7. Both reproduce.
- chk-5 and chk-6, Table 1 occupation. Comparison 74 + 19 + 193 = 286; computed 25.87, 6.64 and 67.48, printed 26, 7 and 67. Self-testing 83 + 28 + 173 = 284; computed 29.23, 9.86 and 60.92, printed 29, 10 and 61. Both reproduce.
- chk-7 and chk-8, Table 4 study site. Comparison 120 + 122 + 44 = 286; self-testing 129 + 105 + 50 = 284. Both sums equal the group sizes, and the subgroup percentages (66.7, 38.5, 47.7 and 90.7, 92.4, 88.0) reproduce from the printed counts.

Regression consistency: none sealed. Table 3 prints no standard errors or t statistics, so no regression check was run.

Primary outcome, recomputed by hand and not sealed: 258/284 = 90.85% and 148/286 = 51.75%, difference 39.10 points, risk ratio 1.755 (printed 1.76). The derived values match the printed values. The printed interval comes from an unadjusted modified Poisson fit, which the tables do not supply, so the interval was not tested.

Rows run and sealed. Denominator conservation: Table 1 has three partitions per group (ethnic group, education, occupation), each run for both groups; six are sealed as chk-1 to chk-6. Table 4 study site has two groups, run and sealed as chk-7 and chk-8. The Table 4 intimate partner violence split (comparison 210 + 76 = 286; self-testing 206 + 78 = 284) and the Table 2 partner partitions were run by hand and pass; only the Table 4 partner-tested comparison split fails (below). Denominator rows run: 16 (Table 1, six rows: three partitions for each group; Table 4 study site, two rows; Table 4 partner-tested, two rows; Table 4 intimate partner violence, two rows; Table 2 partner-ever-tested and partner-tested-in-12-months partitions, four rows). Rows sealed: 8.

Failures among sibling splits: the Table 4 partner-tested split fails for the comparison group. Its three counts sum to 173 + 35 + 73 = 281 against 286, and the row 30/73 (38.5) is the failing cell (see below). The self-testing group sums correctly: 149 + 42 + 93 = 284. Because a sibling split in the same table fails, the Table 4 site checks were run alongside it and are listed here for completeness; the site checks themselves pass.

Rows that miss or sit near a threshold: Table 2, self-reported HIV-positive, total column, printed 4.1, computed 23/570 = 4.04, a miss of 0.06 points, under the 0.2-point tolerance (not counted). Table 4, Do not know if tested, comparison: printed 38.5, computed 30/73 = 41.10, a miss of 2.6 points. The printed 38.5 equals 30/78 (38.46). Table 2 prints 78 for the comparison group's don't-know partner status, and the Table 4 effect 46.5 equals 84.95 minus 38.46 (46.48). The printed percentage, the printed effect and Table 2 therefore all point to 78, not 73. This is a single printed count and is reported here, not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the shared denominator. The comparison-group denominator for the Table 4 partner-tested split should be 286 because Table 2 and the trial's group size agree on 286. Under that denominator the partner-tested split sums to 173 + 35 + 78 = 286. Replacing 73 with 78 makes the printed 38.5% reproduce exactly (30/78 = 38.46%) and makes the printed 46.5 effect reproduce (84.95 minus 38.46 = 46.48). No other single cell in the table changes under this substitution.

Sensitivity to alternative denominators: using 73 gives 41.10%, which is outside the printed rounding window of 38.45 to 38.55. Using 78 gives 38.46%, inside it. No denominator other than 78 reproduces 38.5% for the count of 30 and also reproduces the printed effect. The count that the printed percentage points to and the Table 2 total is therefore 78.

The primary outcome is not sensitive to this cell, because the primary outcome row in Table 3 uses the Table 3 denominators (286 and 284), which reproduce. The HIV-positive cell (23/570) is within tolerance and does not change any conclusion.

## Falsification Checks & Alternative Explanations

Each sealed partition check was tested against the paper's footnotes. The Table 1 and Table 4 footnotes state that frequencies are presented with percentages and do not state any exclusion or blank category for these partitions, so the declared missing count was set to zero. The partition sums equal the group sizes exactly, so no blank count is needed.

Alternative explanation for the Table 4 cell: a benign alternative denominator is the 78 partner-status respondents from Table 2 rather than 73. The paper does not disclose any exclusion of five comparison participants from the subgroup analysis, so this alternative is the one that matches the printed values. It is reported here and not sealed as a finding.

Alternative explanation for the partner-tested split: an unlisted category, such as a participant who did not answer, could account for the difference between 281 and 286. The Table 2 footnote says frequencies are presented for all variables, and no missing category is printed for the Table 4 split. Table 2 prints 78 for the same comparison category, so the Table 2 partition sums to 286 and supports 78 directly.

The methods quote for all eight checks is the printed follow-up sentence, which states the 286 and 284 denominators.

The primary outcome interval was not tested because the printed interval depends on an unadjusted modified Poisson model that the tables do not specify beyond the footnote. No Wald calculation was used as a substitute.

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages and group sizes in Tables 1 and 4 and the follow-up sentence. Regression consistency was not tested because the tables print no standard errors or t statistics for the primary outcome, and the interval and p values depend on a modified Poisson model that the paper does not specify beyond its footnote. The three supplements and the figure images were not analyzed. The ClinicalTrials.gov record was read, but no registry comparison was sealed. The reference-level retraction scan returned HTTP 429 and checked no references.

The REPRODUCED_CLEAN verdict means that the eight sealed partition checks reproduce within rounding and that the Table 4 partner-tested discrepancy was reported without being counted. It does not assess the trial's randomization, the validity of the self-report measures or the causal interpretation of the effect.
