# Audit Report: Persecution Perpetuated: The Medieval Origins of Anti-Semitic Violence in Nazi Germany*

- Work ID: `huma-voigtlander-2012-300e4f`
- Track: `humanities`
- DOI: `10.1093/qje/qjs019`
- PMCID: ``
- Journal: The Quarterly Journal of Economics

## Target Work & Canonical Source Anchors

The audited source is one open-access PDF, `pdf_huma-voigtlander-2012-300e4f`, retrieved from `https://econ-papers.upf.edu/papers/1269.pdf` (SHA-256 `faacddf49d033b7cd0c0fa07017b8aeb72fd944d0775556c287c7cec29913e6c`). Precheck counted 54 pages and about 17,713 words. The PDF header reads "Version 1.5 / April 2011", which marks a working-paper version. The DOI in the metadata (10.1093/qje/qjs019) refers to the Quarterly Journal of Economics article. This audit covers the working-paper text only and makes no claim about the published article.

The paper asks whether cities that saw pogroms during the Black Death (1348-50) also show more anti-Semitic violence and more votes for radical right parties in the Weimar Republic and the Nazi era. Table 3 cross-tabulates Black Death pogroms against pogroms in the 1920s, for all 1,244 cities in Panel A and for the 293 cities with medieval Jewish communities in Panel B. Table 11 cross-tabulates Black Death pogroms against damage to synagogues in 1938, for the 971 cities with synagogues in Panel A and the 244 cities with both a medieval Jewish community and a synagogue in Panel B. Precheck found 34 quoted spans, no statistics flagged by the NHST scan, and no linked code repositories.

## Audited Claims & Verbatim Quotes

The text states the Table 3 Panel B counts: "In 73% of these localities (214 out 293), the Black Death coincided with pogroms." The recomputed share is 214 / 293 = 73.0%, which matches the printed figure. The same passage reports the pogrom totals for the restricted sample: "19 pogroms were reported for the 293 cities, and out of these, 18 occurred in cities that also saw Black Death pogroms." The Table 3 Panel B cells give 19 pogroms in total (1 + 18), which matches.

The Table 11 text states the synagogue counts. The printed sentence reads "Table 11 shows that in our samp le, there were 971 cities with sy nagogues in 1938. Of these, 244 had Jewish communities in the Middle Ages." The footnote on page 22 states "we find that 95% of cities with pogroms in 1349 damaged or destroyed their synagogue, as compared to 82% for cities without Black Death Pogroms." The recomputed Table 11 Panel B shares are 178 / 188 = 94.7% for cities with a Black Death pogrom and 46 / 56 = 82.1% for cities without one. Both the 95% and 82% figures in the footnote are rounded versions of these shares.

The audited claims are therefore three count reconciliations (Table 3 Panel B, Table 11 Panel A, Table 11 Panel B) and the regression coefficients of Tables 4 and 12, which are checked for consistency with the counts.

## Deterministic Forensic Verification

Four contingency row-sets were recomputed: Table 3 Panels A and B, and Table 11 Panels A and B. Three were sealed as substantive checks: chk-1 (Table 3 Panel B), chk-2 (Table 11 Panel A), and chk-3 (Table 11 Panel B). In each sealed check every printed count total reconciles with its cells, and every printed percentage reproduces from its count and denominator to one decimal place. Table 3 Panel A was not sealed, as explained below.

Table 3 Panel A (all cities): the cell totals reconcile (1,015 + 15 = 1,030; 196 + 18 = 214; 1,211 + 33 = 1,244). Four of its six printed percentages reproduce exactly. The computed value for 1,211 / 1,244 is 97.35% (printed 97.4%) and for 33 / 1,244 is 2.65% (printed 2.6%). Both miss the printed rounding bound by 0.003 points. The brief threshold treats a miss under 0.2 points as a discrepancy to list and not to count, so these are listed here and left out of the checks. The derived and printed values differ by 0.053 points in each case, below the kernel flag threshold of two half-units (0.10 points at one decimal).

Table 2 correlation: the phi coefficient of the two pogrom indicators from the Table 3 Panel A counts is computed as 0.1633, which matches the printed .1633. This was not counted because no correlation check was sealed.

Regression rows (not counted). Tables 4 and 12 print coefficients, standard errors and significance stars, but no t-statistics or confidence intervals. The coefficient on the pogrom indicator is the difference in shares, and each recomputes to the printed value: Table 4 column 1 gives 0.06955 (printed .0695); Table 4 column 3 gives 0.07145 (printed .0715); Table 12 column 1 gives 0.14860 (printed .149); Table 12 column 3 gives 0.12538 (printed .125). Robust standard errors (HC0) recompute to 0.01934 for Table 4 column 1 (printed .0194), 0.02276 for Table 4 column 3 (printed .0228), 0.02176 for Table 12 column 1 (printed .0218), and 0.05373 for Table 12 column 3 (printed .0540). Under the HC1 small-sample correction, Table 12 column 3 gives 0.05395, which rounds to the printed .0540. Implied t-statistics are 3.13 (p = 0.002) for Table 4 column 3, 6.82 for Table 12 column 1, and 2.32 (p = 0.020) for Table 12 column 3. These are consistent with the printed stars. Because no t-statistic or interval is printed, these regression rows are not substantive under the brief rules.

Sibling check. Panel A and Panel B of each table were run under the same procedure, and every failure is listed above. Table 1 also reports a 1920s pogrom mean of .0265. The count 33 / 1,244 = 0.0265 reproduces that mean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed cell counts to the recomputed shares and the verdict. No counterfactual value was needed, because no sealed check failed. For the two borderline Table 3 Panel A values, the sensitivity question is which count would give exactly the printed share. A printed 2.6% requires a share in [2.55%, 2.65%), which the recorded count of 33 does not reach at the stated denominator of 1,244, but a denominator between about 1,246 and 1,294 would. The paper does not state a different denominator, so this is recorded as a rounding discrepancy and not as a finding.

Printed values, derived values and figure readings. All values in this report are either printed in the PDF (the cell counts, totals, percentages, coefficients and standard errors) or derived by the audit (the shares, phi coefficient, robust standard errors, implied t-statistics and implied counts). No value was read off a figure image.

Would-be flags. Under the kernel tolerance a contingency row flags only when the derived and printed values differ by more than two half-units. At one decimal, that is 0.10 points. The two Table 3 Panel A values sit 0.053 points from their printed figures and would not flag.

## Falsification Checks & Alternative Explanations

Benign alternatives for the regression standard errors were tested. The working paper does not state which standard-error formula it uses for Tables 3 through 12, so both HC0 and HC1 were computed. The Table 12 column 3 standard error reproduces only under HC1, and the Table 4 column 1 standard error sits on the rounding boundary. Neither is counted, so the choice does not change any verdict.

Whole-row duplication was checked for Table 3 and Table 11. No row in either panel repeats another row's values, so no cloned-tuple concern arises.

Sample differences were considered for Table 1. The printed mean of .235 for medieval Jewish settlement implies 298 cities out of 1,268 (rounding range 297.3 to 298.6), while Table 3 Panel B has 293 cities. The printed mean of .171 for Black Death pogroms implies about 217 cities, while Table 3 Panel A has 214. Table 1 describes the full sample, and Table 3 uses the subset with 1920s data. This explanation is plausible but was not tested, so it is recorded here and not as a finding.

Table 5 was not checked. Its layout does not survive text extraction from this PDF, so its values could not be bound to cells without reconstructing the layout. Table 5 is therefore left out of scope.

Alternative explanations for the Table 3 and Table 11 counts were not tested against any source beyond the PDF, since no replication files or microdata were available. The reconciliations test internal consistency of the printed tables only.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three sealed contingency checks. These are internal consistency checks of printed counts against printed percentages. They do not establish that the counts are correct, that the data are complete, or that the regression specifications are appropriate.

The audited text is a 2011 working-paper version. The DOI refers to a 2012 journal article, and the published tables may differ. The verdict applies only to the PDF audited here.

Regression rows were checked for internal consistency of the coefficient and standard error only. The tables print no t-statistics or confidence intervals, so these rows were not counted, and the audit does not test the regression models, their controls, or their clustering.

Table 5 could not be reconstructed from the extracted text and was not checked. Table 3 Panel A was not sealed because of the two borderline percentages listed above. No supplementary material, replication archive or microdata was available to the audit.
