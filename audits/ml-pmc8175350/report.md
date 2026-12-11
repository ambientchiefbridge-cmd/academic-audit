# Audit Report: Drug repurposing screens identify chemical entities for the development of COVID-19 interventions.

- Work ID: `ml-pmc8175350`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-23328-0`
- Journal: Nature communications (2021)

## Target Work & Canonical Source Anchors

The audited article reports a cell-based screen of the ReFRAME repurposing library for compounds that reduce SARS-CoV-2 infection in HeLa-ACE2 and Calu-3 cells. Table 1 reports 11,861 compounds screened, at 1.9 and 9.6 micromolar in HeLa-ACE2 and 2.5 micromolar in Calu-3. The Results describe a 12,000-compound library. The article was received 4 March 2021, accepted 19 April 2021 and published 3 June 2021 (JATS editorial metadata).

Canonical source anchor: `pmc_pmc8175350` (`jats_xml`), `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8175350&retmode=xml` (SHA-256: `6836ddb113a41e49e074509c01ebbb0705259c60cb2239d6a4bc01ca99768847`). Precheck recorded 2 tables, 4 figures (read for no numbers), 6 supplement files on S3 (not parsed), and 2 GitHub repositories linked from the data-availability statement (`sahoo00/BoNE`, `sahoo00/Hegemon`), which were not cloned or executed. The Crossref record lists one preprint relation (`10.1101/2020.06.16.153403`); no version drift was assessed.

## Audited Claims & Verbatim Quotes

- Claim A (Results text): "identifying 61 primary hits at 1.9 µM and 266 primary hits at 9.6 µM screening concentrations (hit rates of 0.51 and 2.24%, respectively), with a total of 311 hits."
- Claim B (Table 1, Hit rate row): "Hit rate (%) 0.51 2.24 2.75 1.98", columns HeLa-ACE2 1.9 µM, HeLa-ACE2 9.6 µM, Total, Calu-3.
- Claim C (Table 1, footnote b): "Non-overlapping hits from 1.9 and 9.6 μM HeLa-ACE2 screens."
- Claim D (Table 1, reconfirmation and potency rows): "Reconfirmation rate (%) 71.7 74.3 72.6 65.9", "Potent and selective primary hits (%) 25.0 20.0 18.7 29.0", "Potent and selective reconfirmed hits (%) - - 65.3 46.6".
- Claim E (Results text): "Of these, 225 (72.6%) demonstrated activity with EC 50 < 9.6 µM against SARS-CoV-2."

Hit selection is described in the Results: "Hits were selected based on demonstration of > 50% reduction in the number of infected cells per well".

## Deterministic Forensic Verification

All checks used the `contingency` kernel. Its percentage rule computes count divided by denominator and accepts the printed value when it equals one of the rounding variants of the exact percentage. The table input for each check is the one-row count of the relevant category against its printed denominator, taken from Table 1.

Eight percentages reproduced at their printed rounding (checks 1 to 8):

- Check 1, HeLa-ACE2 1.9 µM hit rate: 61 of 11,861 is 0.5143 percent, printed 0.51.
- Check 2, HeLa-ACE2 1.9 µM reconfirmation: 43 of 60 is 71.67 percent, printed 71.7.
- Check 3, HeLa-ACE2 9.6 µM reconfirmation: 197 of 265 is 74.34 percent, printed 74.3.
- Check 4, Total reconfirmation: 225 of 310 is 72.58 percent, printed 72.6.
- Check 5, Calu-3 reconfirmation: 145 of 220 is 65.91 percent, printed 65.9.
- Check 6, HeLa-ACE2 1.9 µM potent and selective: 15 of 60 is 25.00 percent, printed 25.0.
- Check 7, Total potent and selective reconfirmed: 49 of 75 is 65.33 percent, printed 65.3.
- Check 8, Calu-3 potent and selective reconfirmed: 41 of 88 is 46.59 percent, printed 46.6.

Discrepancy seen and not counted: the Total hit rate. Using the printed Total of 311 hits over 11,861 compounds gives 2.6222 percent (computed), while the printed value is 2.75 percent. The table footnote b defines the Total column as non-overlapping hits. The printed 2.75 equals the sum of the two printed per-concentration hit rates, 0.51 plus 2.24 (derived), so the most direct reading is that the Total rate was formed by adding the column rates, which counts the 16 overlapping compounds twice. Because that construction explains the printed value exactly, the mismatch is treated as a presentation inconsistency in the Total column and is not counted as a defect. An earlier draft of this bundle counted it as a defect check; on review it was removed from the verdict.

Printed values are all counts, denominators, and percentages in Table 1. Derived values are the exact percentages, the 327 sum of the two concentration-specific hit counts (61 + 266), and the 16-compound overlap (327 minus 311) implied by footnote b. Values read off a figure image: none.

Table 1 cross-checks that were computed and are not counted as checks: the Total hit count of 311 equals 61 + 266 minus 16 overlapping compounds, consistent with footnote b. Fresh-powder counts 75 equal 58 ReFRAME hits plus 17 pilot hits, consistent with footnote c. The text values 73 reconfirmed and 49 potent and selective match the Total column. The RZ′ values 0.8695 and 0.7241 round to the text's 0.87 and 0.72.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counterfactual for the uncounted Total hit-rate discrepancy: adding the printed column rates (0.51 + 2.24) reproduces 2.75 exactly. Separately, a hit count of 326 over 11,861 compounds gives 2.7485 percent, which rounds to the printed 2.75. The printed Total would therefore be reproduced by 326 hits, one fewer than the 327 sum and fifteen more than the 311 non-overlapping hits. Alternatively, holding 311 hits fixed, the denominator would have to lie between 11,289 and 11,330 for the printed 2.75 to result (computed from the rounding interval of 2.745 to 2.755 percent). Neither value is printed elsewhere in the article, so neither is asserted as the correct one.

Sensitivity to rounding: for check 1, the exact percentage 0.5143 remains within the 0.505 to 0.515 band. For check 2 the exact 71.67 remains within 71.65 to 71.75. The exact value 2.6222 rounds to 2.62, whose rounding interval is 2.615 to 2.625; that interval does not reach the printed 2.75, so no rounding of the printed counts closes the gap.

Denominator sensitivity: the Calu-3 column of the potent-and-selective primary row prints 29.0. That value equals 42 of 145 (EC50 below 10 micromolar, 28.97 percent) but not 42 of 220 (tested, 19.09 percent). The HeLa-ACE2 and Total columns of the same row use the tested denominator (15 of 60 and 58 of 310). The footnotes do not define the row denominator. The audit did not run a defect check on the Calu-3 cell because the row's denominator is undefined, so the kernel result would depend on an assumption.

## Falsification Checks & Alternative Explanations

For REPRODUCED_CLEAN checks the falsification field is the Results sentence that defines hit selection, "Hits were selected based on demonstration of". Alternative explanations for the Total hit-rate mismatch: (1) the Total rate was formed by adding the two column rates, 0.51 + 2.24 = 2.75, which reproduces the printed value exactly; (2) the Total rate was computed from a hit set that differs from footnote b, for example a count of 326; (3) a typographical error in the printed rate. The first explanation needs no unprinted number, so the mismatch is not counted as a defect. Rounding alone does not close the gap: the printed 2.75 lies outside the rounding variants of 2.6222 and of the 327-sum value 2.7569 (which rounds to 2.76).

## Limitations & Scope of Verdict

The verdict covers Table 1 of the article and the text values that repeat Table 1 counts. It does not recompute the dose-response curves, the Table 2 synergy scores (delta values), or any screen-quality or selectivity values that were not printed as counts. The two GitHub repositories were not cloned, so the code that produced the Table 1 counts was not compared with the paper. The six supplement files were not parsed. Three discrepancies are reported and not counted toward the verdict: the Total hit rate of 2.75 percent, which matches summed column rates rather than the 311 non-overlapping hits; the Calu-3 denominator ambiguity described above, and the potency threshold, which the Results state as 9.6 micromolar while the Table 1 row label reads 10 micromolar. The Results also describe the library as "12,000-compound", while Table 1 reports 11,861 compounds screened; this difference was not counted either.
