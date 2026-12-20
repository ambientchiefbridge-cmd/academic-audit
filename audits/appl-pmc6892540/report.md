# Audit Report: Inferring the mammal tree: Species-level sets of phylogenies for questions in ecology, evolution, and conservation.

- Work ID: `appl-pmc6892540`
- Track: `applied-econ`
- DOI: `10.1371/journal.pbio.3000494`
- PMCID: `PMC6892540`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

The target is a 2019 PLoS Biology paper by Upham, Esselstyn and Jetz that assembles species-level sets of mammal phylogenies. The canonical source is the PMC full-text JATS XML, source id `pmc_pmc6892540` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6892540&retmode=xml` with SHA-256 `58e514bf831adabdf9756409a3e11a55170558acc9145051c7ff3bf9ab0efa11`. The paper prints four tables. This audit used Table 1 (species totals, extinct and living counts, DNA-sampled counts with percentages), Table 2 (gene-level site totals) and Table 4 (patch-clade sample and percent columns). Every value was read from the JATS table text. No figure image was read. The 23 supplementary files, including the tree and patch files, were not available as text, so no number from them is used. Table 3 holds model parameters with no printed total, and it was not recomputed. Precheck recorded zero retracted references and zero trial identifiers, and printed no prior-scrutiny notice. The cached editorial metadata gives received 2019-07-23, accepted 2019-10-24 and published 2019-12-04.

## Audited Claims & Verbatim Quotes

Table 1 reports, for each set of previous phylogenies and for this study, a total species count, a split into extinct and living species, and in two columns a DNA-sampled count with a printed percentage. The row block used for both substantive checks was extracted with `desk.py quote` from `table-wrap` `pbio.3000494.t001`:

> Total 4,510 5,020 5,020 5,747 5,364 5,911 DNA sampled N/A N/A N/A 3,383 (59%) N/A 4,098 (69%) Extinct 9 11 11 342 19 107 Living 4,501 5,009 5,009 5,405 5,343 5,804 Genera 1,110 1,188 1,188 1,371 1,119 1,283

The column headings in the same table are Bininda-Emonds 2007, Fritz 2009, Kuhn 2011, Faurby and Svenning 2015 (IUCN plus late quaternary extinct), Hedges and colleagues 2015 (NCBI taxonomy) and This study (Modified IUCN plus new species). The table footnote states: "Extinct in the last 130,000 years, versus last approximately 500 years for the other studies." The methods text states that the master taxonomy has "5,911 species total, TopoCons", which matches the This study total in Table 1.

## Deterministic Forensic Verification

Rows run: 40. Rows sealed as substantive checks: 2. Rows released: 0. The breakdown is six Table 1 count-sum columns, two Table 1 DNA-sampled percentage cells, two Table 2 site-total columns, 28 Table 4 percent rows, and the Table 4 sample and total column sums.

Substantive check chk-1 (`claim_consistency`, mode `flow`) tests the Faurby and Svenning 2015 column. Extinct 342 plus living 5,405 equals 5,747, the printed total. Result: pass. The printed DNA-sampled cell is 3,383 (59%). Derived: 3,383 / 5,747 = 58.87%, which rounds to 59%, so the printed percentage reproduces.

Substantive check chk-2 (`claim_consistency`, mode `flow`) tests the This study column. Extinct 107 plus living 5,804 equals 5,911, the printed total. Result: pass. The printed DNA-sampled cell is 4,098 (69%). Derived: 4,098 / 5,911 = 69.33%, which rounds to 69%, so the printed percentage reproduces.

The flow mode of the kernel accepts only the units people, pairs, observations, person-time, clusters and events. Species are recorded in this table as one row per species, so I entered the unit as `observations`. This choice of label does not change the arithmetic, and it is stated here so the reader can weigh it.

Rounding bounds (derived, not asserted): a printed 59% of 5,747 implies a DNA-sampled count between 3,362 and 3,419, and the printed 3,383 lies inside that range. A printed 69% of 5,911 implies a count between 4,050 and 4,108, and the printed 4,098 lies inside it. Using the other column's total would not reproduce either share: 4,098 / 5,747 is 71.31% and 3,383 / 5,911 is 57.23%.

Sibling columns of Table 1, run because the same check was applied to every column: Bininda-Emonds 2007 (9 plus 4,501 equals 4,510) passes; Fritz 2009 and Kuhn 2011 (11 plus 5,009 equals 5,020) pass. These three columns print no DNA-sampled percentage, so they are not counted. The Hedges and colleagues 2015 column (NCBI taxonomy) does not reproduce: 19 plus 5,343 equals 5,362, while the printed total is 5,364, a difference of 2 in the total cell only. This is listed here and was not counted (see the next section).

Table 4 (not sealed, reported only). The Percent column reproduces as round(Sample / Total) in 27 of 28 rows. The exception is Dipodidae (row 8), which prints 16 where 33 / 51 gives 64.71, a difference of 48.71 points. The Sample column sums to 4,097, one below the 4,098 printed in Table 1 and in the Table 2 total row. The Total column sums to 5,911, which matches the This study total in Table 1.

Table 2 (not sealed, reported only). The This study gene-level site counts sum to 39,099, which matches the printed total. The Meredith and colleagues 2011 gene-level site counts sum to 35,578, while the printed total is 35,603, a difference of 25 confined to the total cell. No printed percentage is attached to either total, so these are not substantive checks.

Values are classified as follows. Printed values are every count and percentage taken from the JATS table text. Derived values are the sums, ratios, percentage roundings and rounding bounds listed above, all computed with a script in my scratch folder. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual values below are computed from the printed inputs. None is asserted as the true value of the paper. For the Hedges and colleagues 2015 column, the total cell that reproduces its own parts is 5,362, not 5,364. For the Dipodidae row, the printed percentage that reproduces 33 / 51 is 65, not 16. For the Table 4 sample column, the value that reproduces the Table 1 DNA-sampled total is 4,098, while the patch rows sum to 4,097. The Table 2 note marks the concatenated taxon count as "4,098 (A)", where (A) denotes the Anolis outgroup, which would account for one taxon if the outgroup is not among the Table 4 patch rows. The paper does not state this explicitly in the Table 4 text.

Sensitivity. The flow check is an exact integer sum, so the kernel applies no tolerance to chk-1 or chk-2. For printed integer percentages the half-unit is 0.5 points, so the tolerance is 2 x 0.5 = 1 point. Under that tolerance the Dipodidae difference of 48.71 points and the Hedges difference of 2 species would each flag as a row. Both are kept out of the checks because they are single total or percent cells that their own rows or columns contradict, which the brief lists as non-findings. The Table 2 difference of 25 sites is treated the same way. Reporting them here keeps them visible.

## Falsification Checks & Alternative Explanations

Benign explanation for the Faurby and Svenning column. The table footnote states that the extinct count for this column covers the last 130,000 years, while the other studies cover about 500 years. That changes which species are counted as extinct. It does not change whether the printed extinct and living counts add to the printed total, so chk-1 remains a pass under this explanation.

Denominator alternatives for the percentages. A different denominator does not reproduce the printed shares. Using 5,747 for the This study sample gives 71.31%, and using 5,911 for the Faurby and Svenning sample gives 57.23%. The printed pairing of count and total is therefore the one that reproduces.

Whole-column duplication. The Fritz 2009 and Kuhn 2011 columns are identical in every row (Species total 5,020, extinct 11, living 5,009, genera 1,188, families 151, orders 27). The column header states that the Kuhn column is taken from Fritz and colleagues, 2009, which is a stated source for identical counts. The duplicated values are consistent with that stated source, so they are not treated as a copy-paste finding.

Table 1 Hedges column. The total of 5,364 is 2 above its own parts. Three readings are compatible with the printed text and table: a single total-cell typo, a species added after the total was computed, or an extinct or living cell that differs from the printed value. The paper does not resolve which. The discrepancy is reported and not counted.

Table 4 Dipodidae row. The printed 16 is contradicted by the row's own Sample (33) and Total (51) cells, which give 65. The discrepancy is reported and not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers two checks only: the Table 1 species-total reconciliations for the Faurby and Svenning 2015 column and for this study's column, together with the DNA-sampled percentages in those same columns. Both checks pass. The verdict does not assess the phylogenies, the tree-building method, the Bayesian or maximum-likelihood estimation, or any supplementary tree or patch file, none of which was available as text. Table 3 has no printed total or percentage and was not recomputed. The Hedges column total, the Table 4 Dipodidae percentage, the Table 4 sample sum and the Table 2 Meredith total were all run, reported and left uncounted under the brief's non-finding rules; a reader who disagrees with that classification can recompute them from the values listed above. The unit label `observations` for species rows is a mapping required by the kernel and is not a claim about the paper's wording. Nothing in this report alleges intent or character.
