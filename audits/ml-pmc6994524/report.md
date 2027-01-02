# Audit Report: Global meta-analysis shows pervasive phosphorus limitation of aboveground plant production in natural terrestrial ecosystems.

- Work ID: `ml-pmc6994524`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-020-14492-w`
- PMCID: `PMC6994524`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS full text of Hou et al. (2020), a global meta-analysis of 652 phosphorus (P) addition field experiments drawn from 285 papers. Of these, 436 are natural terrestrial ecosystem experiments and 216 are cropland experiments. The canonical source is `pmc_pmc6994524` (`jats_xml`), with the SHA-256 digest recorded in `source_snapshot.json`. The full text contains one table (Table 1, effect sizes with 95% confidence intervals for natural ecosystems and croplands under five weighting methods, plus the comparison with three earlier syntheses), four figures, and Methods describing a random-effects meta-analysis weighted by inverse variance on the natural log response ratio.

The supplementary tables and figures cited in the text (Supplementary Tables 1 to 6, Supplementary Figures 1 to 13) were not retrieved, so every check below uses only the main text, Table 1, and figure captions. The figure images were not read. Figure values, including the percentages printed in the bracketed labels of Figure 2b and the regional effect sizes in Figure 3, are therefore outside this audit.

## Audited Claims & Verbatim Quotes

The claims tested against the printed values are the effect sizes and intervals in Table 1. For example, the Results state: "P additions increased aboveground plant production over controls by an average of 34.9%, with a 95% confidence interval of 30.0%-40.1% ( N = 436; Table 1 )". The same table prints 13.9 [11.1, 16.8] for croplands under inverse-variance weighting, 16.3 [13.0, 19.7] under uniform weighting, 24.7 [11.2, 39.8] and 25.9 [12.0, 41.6] under weighting by P amount and by experimental duration, and 36.3 [31.0, 41.9], 40.5 [27.5, 54.8], and 48.4 [33.5, 64.9] for the corresponding natural-ecosystem rows.

The Results also state that "301 of the 652 experiments (46.2% of all experiments; 45.0% of experiments in natural terrestrial ecosystems; and 48.6% of experiments in croplands)" showed significant P limitation. The Methods give the sample breakdown: "beside aboveground plant biomass production ( N = 85), we also accepted marketable yield (131)" for croplands, and "beside aboveground biomass production ( N = 72), we also included height increase (5), leaf area index (3), the production of whole plants (3), and chamber based gross primary production (2)" for wetlands. Figure 2 gives the wetland meta-regression sample as "wetlands (meta-regression, R 2 = 0.35, P < 0.05, N = 85)".

## Deterministic Forensic Verification

Ten checks were sealed. Eight are `table_ratio_and_subgroup` checks in the `log_ratio_ci_midpoint` mode, one for each natural-ecosystem or cropland row of Table 1 that uses the inverse-variance, uniform, P-amount, or duration weighting, with the printed percentage p converted to the ratio 1 + p/100 and the printed limits converted the same way. Decimals were set to 3, which is the precision of a printed percentage with one decimal. Two are `supplement_conservation` denominator checks: croplands (216 = 85 + 131) and wetlands (85 = 72 + 5 + 3 + 3 + 2). Every count and interval in these checks is printed in the source; none was taken from outside the paper.

Values printed in the source: the estimates and limits in Table 1, the sample sizes 436, 216, 85, 72, 5, 3, and 2, and the 46.2%, 45.0%, and 48.6% figures. Values derived by calculation: geometric midpoints of the printed limits, sums of the sub-sample counts, and the check ratios. Read off a figure image: none.

Geometric midpoints of the printed limits, with rounding bounds computed by moving each printed value by its half unit (0.05 percentage points). For the natural inverse-variance row the midpoint is 34.956% and the bound range is 34.906% to 35.006%, which overlaps the printed 34.9 (34.85 to 34.95). For the natural uniform row the midpoint is 36.341% (bounds 36.291% to 36.391%) against printed 36.3. For the natural P-amount row it is 40.488% (40.438% to 40.539%) against printed 40.5. For the natural duration row it is 48.372% (48.321% to 48.422%) against printed 48.4. For the cropland inverse-variance row it is 13.914% (13.864% to 13.964%) against printed 13.9. For the cropland uniform row it is 16.302% (16.252% to 16.352%) against printed 16.3. For the cropland P-amount row it is 24.683% (24.632% to 24.733%) against printed 24.7. For the cropland duration row it is 25.933% (25.883% to 25.984%) against printed 25.9. All eight pass within rounding.

Sample-size sums: 85 + 131 = 216, equal to the printed cropland total, and 72 + 5 + 3 + 3 + 2 = 85, equal to the printed wetland meta-regression N. Both pass with zero declared missing or excluded experiments.

Derived arithmetic that the text states (not sealed, reported for transparency): 301 / 652 = 46.17%, printed 46.2%. 105 / 216 = 48.61%, printed 48.6%. 196 / 436 = 44.95%, printed 45.0%, where 196 is the natural count implied by 301 minus 105. These three values agree with the printed percentages.

Rows not sealed. The two `RR weighted by the inverse variance` rows (natural 47.6 [34.5, 60.8] and croplands 15.4 [7.0, 23.7]) were not checked on the log scale, because the Methods do not state the scale of their intervals. Their printed midpoints match the arithmetic midpoint of the printed limits (47.65% and 15.35%, both within rounding of the printed values). On a log scale the midpoints would be 47.06% (bounds 47.01% to 47.11%) and 15.05% (bounds 15.00% to 15.10%). Because the paper does not say which scale its intervals use, the result depends on an unstated method and is listed here as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the relation between a printed ratio and its printed confidence limits. A symmetric interval on the log scale places the ratio at the geometric mean of the limits, and the paper's stated random-effects inverse-variance method produces such intervals. Under that model, the natural inverse-variance estimate would have to be 34.956% for its printed limits, and the printed 34.9% is reproduced once the half-unit bounds are used (34.906% to 35.006% overlaps 34.85% to 34.95%). Changing the printed estimate to 35.0% would also be consistent with the limits, so the estimate itself sits at the edge of the rounding band. Across the full rounding box, each of the eight log-scale rows still overlaps its printed value.

For the two linear-scale rows, the counterfactual differs. Using a log midpoint would have required 47.06% and 15.05%, against printed 47.6% and 15.4%. The arithmetic midpoint of the printed limits reproduces the printed values. The sensitivity result is therefore that the printed values are consistent with a linear-scale interval and not with a log-scale one, so those two rows are not counted as either a pass or a failure.

## Falsification Checks & Alternative Explanations

The methods quote required for each check states that the estimates were weighted by the inverse variance under a random-effect model. Under that model the interval is symmetric on the log scale, as the log-midpoint check assumes. The checks were therefore run on the rows that the Methods describe in log-scale terms.

Alternative explanation one: the printed percentage could be read as a ratio minus one on a different base. The conversion used here, ratio equal to 1 plus the printed percentage over 100, is the one that puts the printed estimate and both printed limits on the same scale, so it is the reading that the check tests. Under it, all eight log-scale rows overlap their printed values within rounding.

Alternative explanation two: the sample sizes in the Methods (85 and 131, and 72, 5, 3, 3, and 2) may not be mutually exclusive. The Methods state that each is an experiment type accepted beside biomass, and the sums equal the printed totals exactly. A double-counting explanation would need the totals to differ, and they do not.

Alternative explanation three for the text: the sentence "3.8-8.8 times greater" compares the 436 natural experiments with the previous syntheses' N of 50 to 117. The printed N values give 436 / 117 = 3.73 and 436 / 50 = 8.72, which round to 3.7 and 8.7, not 3.8 and 8.8. The text does not state a denominator other than the printed N values, and no check type in the audit tests a ratio of printed counts. The difference is reported and not sealed.

Alternative explanation four for the abstract: "7.0-15.9% higher than previously suggested". Using the printed values, 36.3 - 29.3 = 7.0 and 47.6 - 31.7 = 15.9, but both differences compare two weighting variants, not the headline 34.9% estimate. Against the same earlier values, 34.9 gives 5.6 (Elser et al.), 3.2 (Li et al. with RR weighting), 11.5 (Augusto et al.), and 17.2 (the 17.7% meta-analysis). Because the headline quantity is not the one compared, no claim-consistency check applies, and the sentence is not sealed.

The threshold paragraph reports 128 significant and 162 non-significant natural experiments (290 in total), against the 436 natural experiments in the database. The text does not state why 146 experiments were excluded from the threshold calibration. The calibration cannot be recomputed from the printed numbers, so it is not tested.

Forest and tundra sub-counts (33 biomass experiments plus 1, 34, 25, 25, and 16 proxy experiments in forests; 10 plus 4, 1, and 1 in tundras) have no printed totals in the main text, so no conservation check was possible.

## Limitations & Scope of Verdict

The verdict covers the ten checks listed above, which test Table 1 estimates against their printed limits and two printed sample-size partitions in the Methods. It does not cover the supplementary tables, the supplementary figures, the figure images, or the Figshare source data, none of which were retrieved. The trim-and-fill value of 4.1% and the publication-bias and sensitivity analyses are reported only in the supplement and are not tested.

Two rows, the natural and cropland RR-weighted estimates, and the three derived statements (the 3.8-8.8 multiplier, the 7.0-15.9 abstract comparison, and the threshold subset of 290 experiments) are not counted. The verdict of REPRODUCED_CLEAN is therefore limited to the checked rows, and it makes no statement about the global magnitude of phosphorus limitation, which the audit does not test.
