# Audit Report: Cost-effectiveness of results-based financing, Zambia: a cluster randomized trial.

- Work ID: `appl-pmc6239017`
- Track: `applied-econ`
- DOI: `10.2471/blt.17.207100`
- PMCID: `PMC6239017`
- Journal: Bulletin of the World Health Organization

## Target Work & Canonical Source Anchors

- `pmc_pmc6239017` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6239017&retmode=xml` (SHA-256: `c2fc1165c8d6cc1536f68fb092d5845002ef547e840b83dbfdcbf91cfdc7f48d`)

The article reports a cluster randomized trial of 30 districts in Zambia, April 2012 to June 2014. Districts were allocated to results-based financing, input-based financing, or control, serving 1.33, 1.26 and 1.40 million people. The analysis combines consumables costs (Table 1 and Table 2), coverage and quality indicators from household and facility surveys (Table 3), lives saved and quality-adjusted life years (Tables 4 and 5), and incremental cost-effectiveness ratios (Table 6).

The canonical source is the PMC JATS XML listed above, parsed from the cached copy. The supplementary material and the underlying cost data sets were not retrieved, so nothing here depends on them. The automated screen found six tables and four figures, no retraction or expression-of-concern notices, and no statistical test statistics or p values printed in the table cells; significance is shown only as stars in Table 3.

## Audited Claims & Verbatim Quotes

The abstract gives the vaccination coverage range in one sentence:

> difference in differences for coverage were 12.8% for institutional deliveries, 8.2% postnatal care, 19.5% injectable contraceptives, 3.0% intermittent preventive treatment in pregnancy and 6.1% to 29.4% vaccinations.

The Results text gives a different vaccination range for the same contrast:

> Compared with the control group, the provision of services increased in the results-based financing group by 12.8% for institutional deliveries, 8.2% for postnatal care, 19.5% for injectable contraceptives and from 3.0% to 20.4% for vaccinations.

Table 3 prints the vaccination rows for the three contrasts. For results-based financing versus control, the rows read BCG +7.0, diphtheria, pertussis and tetanus +6.1, and Haemophilus influenza type B +20.4, each with stars. The abstract's lower end (6.1) matches the smallest of these; its upper end (29.4) does not match any printed value in Table 3.

The Results also report lives saved: 11 and 214 more lives without quality adjustment (results-based financing versus input-based financing), and 279 more lives after quality adjustment. These match the Table 4 subtotals and totals.

## Deterministic Forensic Verification

Twelve checks were sealed: eleven matched text-against-table comparisons and one column sum. Two comparisons failed and nine passed. The two failed comparisons are the vaccination range ends described above: the abstract's upper end 29.4 against the largest vaccination value of 20.4, a gap of 9.0 points, and the Results text's lower end 3.0 against the smallest vaccination value of 6.1, a gap of 3.1 points. Both gaps are far outside the tolerance of 0.1 for one-decimal values. The nine passing comparisons cover the abstract coverage differences (12.8, 8.2, 19.5, 3.0, 17.5 and 13.2 percentage points) and the three Results lives figures (11, 214 and 279). Each passes with a gap of zero.

Recomputations from printed values were also run. Table 4 subtotals, year sums and lives-saved differences reproduce exactly, and the point totals equal child plus maternal subtotals (225, 519, 294, 279, 641 and 362). Table 5 children plus pregnant women reproduce the All row within one QALY in 17 of its 18 values.

The exception is sealed as the third finding. For results-based versus input-based financing, quality-adjusted, the upper bounds are 7,323 for children and 345 for pregnant women. They sum to 7,668, and the All row prints 7,688, a gap of 20. Table 6 agrees with 7,668: the implied incremental cost of 31,336 x 279 divided by 7,668 is 1,140 (derived), against the printed lower bound of 1,141, while 7,688 would give 1,137.

For Table 6, each ratio times its lives or QALYs should return the same incremental cost within a comparison. This holds except in one cell. For input-based financing versus control, 12,040 x 294, 508 x 6,966 and 413 x 8,576 all give about US$ 3.54 million (derived). The quality-adjusted cost per life saved, 9,999, times 362 gives US$ 3.62 million. The other cells imply about 9,779, and the printed bounds for the same cell (8,232 x 430 and 12,081 x 293) also give US$ 3.54 million. The abstract's 413 per QALY is therefore consistent, and 9,999 is the outlying value. No kernel mode tests this identity, so the cell is reported here and not sealed.

Table 2 differences reproduce from Table 1 within rounding. The input versus control entry is 0.05 from Table 1 against the printed 0.04, which is inside the bound of 0.02 for four two-decimal values. The nine-quarter values equal nine times the per-quarter values within rounding.

Table 1 per-capita values reproduce for the results-based financing and control rows within rounding. For the input-based financing row they do not reproduce with the printed population and quarter counts: 3,097,135 / (5 x 1.26 million) = 0.49 (derived) against the printed 0.50, and 8,489,457 / (9 x 1.26 million) = 0.75 (derived) against the printed 0.77. The population used for each period is not printed, so these values are reported and not sealed.

Table 3 is estimated with linear probability models with district controls (note a). Raw before and after differences do not reproduce several printed values, for example institutional deliveries input versus control (raw 18.0, printed 17.5) and postnatal care results-based financing versus input-based financing (raw -3.2, printed -5.1). These are adjusted estimates, so they are not recomputed. The stars cannot be checked because no standard errors are printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison used for each sealed check. A value in the abstract or the Results text is matched to one printed cell of Table 3 or Table 4 on the same endpoint, contrast, time, population and unit. The check passes when the two printed values differ by no more than two half-units of their printed precision.

For the vaccination upper end, the abstract would have matched if it had printed 20.4 instead of 29.4, or if it had printed any value from 20.3 to 20.5 (tolerance 0.1). The printed gap is 9.0 points. For the vaccination lower end, the Results text would have matched if it had printed 6.0 to 6.2 instead of 3.0. The printed gap is 3.1 points. The two mismatches show that the abstract and the Results disagree with each other as well as with Table 3: the abstract's lower end matches Table 3 and its upper end does not, while the Results' upper end matches Table 3 and its lower end does not.

Neither vaccination mismatch touches the cost-effectiveness ratios, which are computed from the lives and QALY tables. The Table 5 bound does feed a ratio bound, but the printed Table 6 value is consistent with 7,668, not with the printed 7,688. The headline conclusion about cost-effectiveness therefore does not rest on any of the three values. All three findings are recorded at tier 2 (table arithmetic) with no effect on the headline.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the abstract mismatch is a different contrast or a different set of vaccination rows. The abstract names the same contrast, results-based financing versus control, and the same before and after design as Table 3. Its lower end matches the DTP row, so it is describing the same three vaccination rows. No vaccination row in any contrast reaches 29.4; the largest printed value across the nine vaccination entries is 20.4.

For the Results mismatch, the value 3.0 is printed in Table 3 in two other places: as the intermittent preventive treatment coverage difference (+3.0**) and as a quality-index value for postnatal care (+3.0). Neither is a vaccination coverage row. A reading in which the sentence counts intermittent preventive treatment as a vaccination would conflict with the abstract's lower end of 6.1, so the two pieces of text cannot both be correct under one definition. The article does not define its vaccination group, and this is recorded as an unstated definition.

A third alternative is that the abstract and Results use adjusted estimates that differ from the printed table cells. Table 3 note a describes linear probability models, and the abstract calls the values difference in differences. The matched checks treat the abstract's values as the same quantity as the Table 3 cells, which is the reading the text itself supports. Because the adjustment is the same for both sides, a different adjustment would not explain a difference of 9.0 points.

For the Table 5 bound, the table notes state no rule under which bounds would not add, and the other eleven bounds in the All row equal the sums of their parts within one QALY. Rounding allows a gap of at most 1.5, not 20.

The 2.2 percent gap in the 9,999 cell is the only unsealed disagreement found in Table 6. Rounding cannot explain it, because each printed integer carries a half-unit bound of 0.5. The supplementary material, which was not retrieved, could settle the question.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on three sealed mismatches: two in the vaccination coverage range and one Table 5 upper bound. The nine passing matches and the recomputations of Tables 2, 4 and 5 support the remainder of the tables, but they check internal arithmetic and printed agreement, not the underlying costs or survey data.

Several items remain unsealed because no kernel mode can test them. These are the input-based quality-adjusted cost per life saved (9,999 against a derived 9,779), the Table 1 per-period per-capita values for the input-based group (0.50 and 0.77 against derived 0.49 and 0.75, with the population used per period not printed), and the Results sentence that the lives saved after quality adjustment doubled. The printed totals give a ratio of 1.24 (641 / 519 and 279 / 225, derived), so the word doubled is not supported by Table 4. Table 3 coverage differences are model-based and are not recomputed from raw means.

The scope is the printed text and tables in the cached JATS XML. Figures were not digitized, and no value read from a figure is used. The supplementary material and cost data sets were not retrieved. The verdict does not evaluate the modelling assumptions in the cost-effectiveness analysis, the bounds, or the quality-adjustment method.
