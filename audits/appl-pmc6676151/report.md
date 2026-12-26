# Audit Report: A Long-Term Lens: Cumulative Impacts of Free-Roaming Cat Management Strategy and Intensity on Preventable Cat Mortalities.

- Work ID: `appl-pmc6676151`
- Track: `applied-econ`
- DOI: `10.3389/fvets.2019.00238`
- PMCID: `PMC6676151`
- Journal: Frontiers in veterinary science

## Target Work & Canonical Source Anchors

- `pmc_pmc6676151` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6676151&retmode=xml` (SHA-256: `48d89c80ea5dbb6ec4f6383e9842f134ae53981c39bf335e4700e2f6bc8f8ac4`)

The target is a simulation study published in 2019 by Boone and colleagues. It uses an individual-based stochastic model of free-roaming cat populations, run for a 10-year horizon (20 six-month time steps). The focal population starts at 50 cats and is surrounded by a 200-cat neighborhood population. Seven management scenarios are compared: no action, remove-low, remove-high, cull-low, cull-high, sterilize-low and sterilize-high. Each scenario uses 1,000 model iterations. Cumulative outcomes are averages over a random subset of 100 iterations per time step and scenario, summed over time steps, as the Methods state.

The canonical source is the JATS XML of the article. Two tables are printed. Table 1 lists model input values and contains no counts or statistics that can be recomputed. Table 2 lists scenario outcomes as means, standard deviations, minima and maxima, which are the basis of the checks below. Supplementary material was not retrieved. The four figures are not in the cached source and were not read; no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The abstract states that cumulative preventable deaths over 10 years are "estimated at 1,000 deaths" for the no-action scenario and "estimated at 32 deaths, a 31-fold difference" for high-intensity TNR. Table 2 prints 1000.89 (no action) and 32.13 (sterilize-high) for the same cumulative endpoint, which the Methods define as deaths of kittens before adulthood plus deaths of cats by lethal management actions.

The Methods define the preventable-death endpoints and the removal scenarios. The table footnote states that "Sections labeled as cumulative" were totaled over the 10-year simulation after averaging across 100 iterations. The Methods state that the output metrics were averaged "across a random subset of 100 iterations for each time step and each scenario."

Table 2 rows used in the checks: cumulative adults ever in the focal population; adults born in the focal population; adults born outside the focal population; cumulative preventable deaths (kittens plus adults); preventable deaths (kittens only); kittens born; kittens surviving to 6 months; cats removed or sterilized; living adults at the 10-year mark, by birth location; and final population size.

## Deterministic Forensic Verification

Two checks are sealed as failing kernel checks. The overall verdict is FINDING_CONFIRMED.

1. Sterilize-low adults ever in the focal population. Printed total 146.51; printed parts 93.74 (born in focal population) and 52.19 (born outside). The parts sum to 145.93 (derived), a gap of 0.58. Checked with the flow mode of claim_consistency, unit observations.
2. Cull-low cumulative deaths. Printed total 858.43 (kittens plus adults); printed parts 745.97 (kittens only) and 109.90 (cats removed or sterilized). The parts sum to 855.87 (derived), a gap of 2.56. Checked with the flow mode.

Rows run and sealed. Kitten identity (born minus surviving equals kittens-only deaths): 7 columns run, all reproduce to the printed precision, not sealed because count-only identities that pass are not substantive. Adults-ever identity: 7 columns run, 6 reproduce, Sterilize-low sealed. Removal identity (total deaths minus kittens-only deaths compared with removals): 4 lethal columns run, Cull-low sealed, Remove-low, Remove-high and Cull-high not sealed (see the unsealed list). Sterilization columns have no lethal removals, so the total equals the kittens-only row exactly (290.32 and 32.13), which reproduces. Abstract and text claims: 3 run (1,000 is a rounded restatement of 1000.89; 32 versus 32.13 reproduces within tolerance; 31-fold versus 1000.89 / 32.13 = 31.15 reproduces). Sealed checks: 2.

Other printed text claims that reproduce: "more than 90%" of living adults in the sterilize-high scenario were born outside the focal population (derived: 23.86 / (1.73 + 23.86) = 93.24%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two sealed gaps are small relative to the scenario differences the paper reports. The largest gap is 2.56 deaths in the cull-low column, where the scenario means are 858.43 and 737.98 for cull-low and cull-high. The sterilize-low adults gap is 0.58 cats, against an adults-ever mean of 146.51.

Rounding bounds. Each Table 2 mean is printed to two decimals, so each printed value carries a half-unit of 0.005. The flow checks combine three printed values, so their combined half-unit is 0.015 (derived). Both sealed gaps exceed this bound by a wide margin.

Counterfactual values. For the adults-ever check, a parts sum of 146.51 would require the printed parts to total 0.58 more; no single printed value would need a change of one digit to produce it (derived). For the cull-low check, the printed total would need to be 855.87 to close the gap, or the cumulative removals would need to be 112.46 rather than 109.90 (derived).

What the gaps do not change. The no-action deaths (about 1,000) remain the highest of the seven scenarios, the sterilize-high value (about 32) remains the lowest, and their ratio stays near 31 (derived: 31.15 with the printed table value, 31.12 with the abstract value). The ordering of the scenarios is unchanged by any gap in the table.

Derived quantities used in this report: sums and differences of printed means, the ratio of two printed means, and percentages computed from printed means. The paper prints the scenario means directly, so no value here depends on a figure image.

## Falsification Checks & Alternative Explanations

Each sealed flow check was rerun under the alternative readings that the paper leaves open. For the cull-low removal identity, two readings were tested: removals that include culled kittens, and kitten-death rows that exclude culled kittens. Under the first reading the printed removal total still has to be at least the implied adult deaths of 112.46, which the printed 109.90 does not meet. Under the second reading the printed total must equal the kittens-only row plus all removals, which gives 855.87, not 858.43. Neither reading closes the gap.

For the removal identity in the remove-low, remove-high and cull-high columns, the two readings give different results. Under the reading where removals include culled kittens, the printed totals are at most the sum of their printed parts, and the check passes. Under the reading where kitten deaths exclude culled kittens, the check fails by 0.18, 0.54 and 3.25 deaths respectively. The Methods do not say which reading applies, so these three columns are not sealed.

For the adults-ever identity, the sampling alternative was considered. The Methods describe random subsets of 100 iterations per time step and scenario. The sibling identities reproduce to the printed precision in six of seven scenarios, which is consistent with a shared subset within a scenario. The Sterilize-low gap therefore is not explained by sampling alone, and the check is sealed.

For the abstract claim, the wording is "estimated at 1,000 deaths". Table 2 prints 1000.89, which rounds to 1,000 at the nearest ten or hundred. The abstract value is a rounded restatement, so it agrees with the table.

For the cull-low removal identity, sampling was also considered. The removal row prints no standard deviation, minimum or maximum. A separate random subset for that row could produce a gap, but the Methods describe one subset per time step and scenario and state no separate draw.

Printed and derived values are kept separate. Printed values are the Table 2 entries and the abstract sentences quoted above. Derived values are the sums, differences, ratios and percentages stated as derived.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic of Table 2 and the abstract statements that restate those printed values. It does not test the simulation model. The model code, parameter files and the prior model reference (Miller et al.) were not retrieved, so no simulation was rerun.

Unsealed items, with the reason each is not sealed:

- Living adults versus final population size. The Methods define final population size as the average number of living cats at the end of the simulation, and the table prints living adults by birth location. The mean of living adults exceeds the mean of final population in the remove-low column by 0.18 (26.55 versus 26.37, derived) and in the sterilize-low column by 0.05 (38.79 versus 38.74, derived). These are deterministic in direction, but no kernel mode tests an inequality between two printed means, so this is reported as not testable by a kernel check.
- Remove-low, remove-high and cull-high removal identity. The gaps are 0.18, 0.54 and 3.25 deaths under one reading and zero under the other (see the falsification section). The Methods do not settle which reading applies.
- Text claim of 30% for no-action outside-born living adults. The derived value from printed means is 29.39% (14.52 / (34.88 + 14.52)). The text value is a rounded figure, the printed table does not give a percentage, and Figure 5 was not read, so the claim is not sealed.
- Text claim that sterilize scenarios "reduced by about one-half" the cumulative number of adults ever in the focal population. The derived reductions are 39.3% for sterilize-low and 55.7% for sterilize-high (derived from 146.51 and 107.10 against 241.54). The phrase is approximate, so it is not sealed.
- Results text range of "13 to 16%" for kitten survival outside the lethal scenarios. Ratios of the printed means are 12.7%, 13.8% and 15.0% (derived). A mean of per-iteration proportions can differ from a ratio of means, and the paper does not say which was used, so the range is not sealed.
- Figures 3 to 6 were not read, and no claim that depends on a figure is checked.
- Table 1 lists model inputs and contains no counts that can be recomputed.

Rows run: 7 kitten identities, 7 adults-ever identities, 4 removal identities, 3 abstract or text comparisons, and 1 percentage claim. Rows sealed: 2, as listed above. The verdict applies only to the printed values in the cached source.
