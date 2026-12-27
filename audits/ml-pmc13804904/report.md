# Audit Report: Evaluating MaxEnt Modeling Strategies for Mapping the Climatic Suitability of Five Pest Insects in the Contiguous United States Under Climate Change Scenarios.

- Work ID: `ml-pmc13804904`
- Track: `ml-compbio`
- DOI: `10.3390/insects17111204`
- PMCID: `PMC13804904`
- Journal: Insects

## Target Work & Canonical Source Anchors

The target is a modeling study that applies MaxEnt species distribution models to five insect pests in the contiguous United States. It reports test scores, projected changes in suitable area under four emission pathways and two future periods, threshold and climate-model sensitivity, and permutation-importance rankings. The analysis uses the full text of the article as retrieved from the open-access source below.

- `pmc_pmc13804904` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13804904&retmode=xml` (SHA-256: `018d88dec3a9254ecd64e9ed1585ab76781317a2e2d67eeb204285dd0dcbd2a3`)

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four numerical values printed in different tables were compared under the same endpoint, period, arm, population, scale and unit. Each comparison carries verbatim quotes from the two table rows.

- Table 8 (BMSB, P10 change) against Table 7 (BMSB, SSP2-4.5, 2041–2060): both print −26 percent.
- Table 10 (SL, SSP2-4.5, ACCESS-CM2) against Table 7 (SL, SSP2-4.5, 2041–2060): both print −57 percent.
- Table 6 (SM, reference setting, ΔArea) against Table 7 (SM, SSP2-4.5, 2041–2060): −18.2 against −18 percent, which agree at the precision of the less precise value.
- Table 5 (BMSB, m = 0.25, 160 km kernel) against Table 3 (BMSB, m = 0.25, CBI): both print 0.985.

The quotes are taken from the table rows of the source document as indexed. They carry the printed numbers without modification.

## Deterministic Forensic Verification

Each comparison was run through the matched-claim kernel, which requires identical endpoint, arm, time, population, adjustment, scale and unit before comparing values. The tolerance is the sum of half a unit at the printed decimals of the two values. All four comparisons fall within tolerance and were sealed as reproduced-clean checks.

Additional arithmetic was checked by reading and is listed in the examination inventory without a sealed check. The train and test record counts in Table 2 sum to the records with climate data less the two grid-edge records for each species. The permutation-importance top-three and top-five counts in Table 12 each total 60 and 100 across the listed predictors over 20 fits, and the mean ranks sum to about the expected 136. The threshold spreads in Table 8 and the sign agreement across thresholds were checked against the printed values.

Two statements in the text were compared with the tables and not sealed. The kernel-radius statement at m = 0.25 reads 'at most 0.03' while the printed spongy-moth range is 0.032, which is within half a unit at two decimals. The statement that the spread between climate models is two to eight times the spread between fits is a derived ratio whose printed-SD values range from about 2.3 to 8.5. Neither is a printed-value mismatch, so neither was sealed as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

The cross-table checks test whether the same reference model is reported consistently in the summary and detail tables. Table 8 and Table 7 report the same P10 change for the stink bug, and Table 10 and Table 7 report the same ACCESS-CM2 change for the lanternfly. Table 6 and Table 7 agree for the spongy moth reference setting. Table 5 and Table 3 agree on the reference test score at m = 0.25.

The printed sensitivity results are not recomputed here. Threshold sensitivity was checked for sign agreement and spread. The climate-model and background-draw comparisons in Table 10 were checked for the sign counts stated in the text, and the ACCESS-CM2 values were matched to Table 7 for every species and pathway.

## Falsification Checks & Alternative Explanations

A mismatch would appear if the two tables used different thresholds, periods, or model sets. For each sealed comparison the tables name the same threshold, period and fit population, so no alternative explanation was required beyond a different subgroup, which the printed rows do not show.

The most plausible alternative explanation for an agreement is that both tables were generated from the same stored output. That cannot be excluded from the printed values alone, and it does not affect the arithmetic consistency that was checked.

## Limitations & Scope of Verdict

The verdict covers the printed values in the main tables that could be compared across locations. The supplementary tables and figures were not retrieved, and statements that rely on them, including the spongy-moth change of −37 percent under the highest-CBI background setting, could not be checked. The verdict does not address whether the modeling choices are appropriate, whether the models transfer to new records, or whether the projections describe future occupation. The paper states that its maps describe climatic suitability and not occupation, and this audit does not assess that claim.
