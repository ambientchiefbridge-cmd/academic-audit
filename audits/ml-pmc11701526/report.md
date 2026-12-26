# Audit Report: Harmonizome 3.0: integrated knowledge about genes and proteins from diverse multi-omics resources.

- Work ID: `ml-pmc11701526`
- Track: `machine-learning`
- DOI: `10.1093/nar/gkae1080`
- PMCID: `PMC11701526`
- Journal: Nucleic acids research (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc11701526` (`jats_xml`): cached JATS XML of the article (SHA-256 as recorded in the bundle manifest).

Harmonizome 3.0 is a database and web resource. It processes omics resources into gene-attribute associations, adds 26 datasets (19 new and 7 updated, listed in Table 1), and adds a dataset-crossing feature, a large-language-model chatbot, a dataset-overlap hypothesis generator, and a knowledge-graph interface. The article's quantitative content is descriptive: summary counts of datasets, attributes, genes and gene-set lengths. It contains one printed table (Table 1), and Figure 1 gives summary statistics as plots, which were read from the caption only. No value was read off a figure image. The supplementary material (Supplementary Table S1, Supplementary Figures S1 to S3, Supplementary Videos S1 and S2, and the Supplementary Text files) was not retrieved, so nothing in it is checked here.

## Audited Claims & Verbatim Quotes

The article states that the core database contains "83 472 718 associations between 58 400 genes and their 379 691 attributes." The Results then state: "Similarly, attributes associated with genes can be divided into nine groups (Figure 1B). The Harmonizome database contains 159 580 functional terms, phrases or references; 101 313 chemicals; 57 743 diseases, phenotypes or traits; 29 447 cell lines, cell types or tissues; 21 207 genes, proteins or microRNAs; 11 014 structural features; 7815 sequence features; 2873 molecular profiles; and 434 organisms." For the added datasets, the text says: "These datasets contain nearly 12 million gene-attribute associations." It also says: "The addition of these new and updated datasets represents ∼132 000 gene sets with an average set size of 74 genes per term." The six dataset categories are printed as "40 transcriptomics datasets, 23 structural or functional annotation datasets, 22 disease and phenotype association datasets, 19 genomics datasets, 17 proteomics datasets, and 16 physical interaction datasets," within "137 datasets."

Table 1 lists the 26 added datasets with attributes (gene sets), genes, and the minimum, mean and maximum gene set length. The first row reads "CellMarker Gene-Cell Type Associations | 36300619 | 7217 | 13 607 | 91 | 9 | 1169."

## Deterministic Forensic Verification

Printed values are those in Table 1 and the Results text. Derived values are my own arithmetic from them.

Rows and checks run. Table 1 has 26 rows with three length statistics each. For all 26 rows I checked whether the printed mean lies between the printed minimum and maximum: 25 rows satisfy this, and one row (CellMarker) does not. I ran the bounded-mean check (grim, with the printed minimum and maximum as scale bounds) on the CellMarker row and sealed it. Across the 26 rows I also ran the subgroup weighted-mean check (sealed once). Results-text sums were checked as follows: the nine attribute groups against the printed total (sealed), the six dataset categories against 137 (passes; count-only, not sealed), and the 26 rows against "19 new and 7 updated" (passes; count-only, not sealed). In total, 3 checks were sealed as discrepancies and no check was sealed as REPRODUCED_CLEAN.

Finding 1 (ml-1, supplement denominator conservation). The printed nine attribute-group counts sum to 391,426 (159,580 + 101,313 + 57,743 + 29,447 + 21,207 + 11,014 + 7,815 + 2,873 + 434). The printed total is 379,691. The gap is 11,735 (3.09% of the printed total). The Results state that the attributes "can be divided into nine groups," which is the partition assumption the check relies on. No declared missing or excluded count is printed, so the declared term is 0. Neither a single-digit change nor a transposed digit pair in one printed count can produce a difference of 11,735, so no one-digit typo accounts for the gap. The tier is tier2_table_arithmetic and the headline impact is unclear, because the total is a descriptive statistic of the resource rather than a result the paper's main claims depend on.

Finding 2 (ml-2, subgroup weighted mean). The 26 rows give 132,254 gene sets in total (the paper prints about 132,000) and 7,947,520 gene-set memberships (attributes times printed mean length). The weighted mean is 7,947,520 / 132,254 = 60.09. The printed value is 74. Each printed mean is an integer, so rounding can move the weighted mean by at most 0.5, which gives a range of 59.59 to 60.59. The gap to 74 is 13.9, far outside that range. I tested the two obvious alternative averages. The unweighted mean of the 26 printed means is 178.4, and the gene-count-weighted mean (weighting by the printed genes column) is 246.1. Neither gives 74. For a mean of 74 over 132,254 gene sets, the total membership would need to be 9,786,796, against the 7,947,520 implied by the table. The tier is tier2_table_arithmetic and the headline impact is unclear.

Finding 3 (ml-3, bounded mean). The CellMarker row prints a minimum of 91, a mean of 9 and a maximum of 1,169. A mean cannot lie below the minimum of its own values. Using n = 7,217 (printed) and the printed minimum and maximum as bounds, no integer total of gene-set lengths gives a mean that rounds to 9 at zero decimals, because every admissible total implies a mean of at least 91. The rounding interval 8.5 to 9.5 lies entirely below the minimum of 91. The tier is tier2_table_arithmetic, and this finding's headline impact is does_not_affect_headline, because the row describes one of 26 added datasets and none of the paper's headline counts depends on its mean. The proof-level headline impact is set to unclear to cover the other two findings.

Rows that pass. The other 25 Table 1 rows have minimum less than or equal to mean less than or equal to maximum. The mean is at most the maximum in all 26 rows. The count-only sums (137 datasets, 26 rows) match their printed totals. Attribute totals for the table (132,254) match the printed "∼132 000."

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sums that fail and the one row that fails on its bounds. The counterfactual for Finding 2 is the table's own gene-set total. For the printed mean of 74 to hold over 132,254 gene sets, the total gene-set membership would need to be 9,786,796, which is 1,839,276 (23.1%) more than the table implies. For Finding 1, if the printed total of 379,691 is correct, the nine group counts would need to be lower by 11,735 in total, or overlapping attributes would need to account for 11,735 memberships. Neither is printed in the paper, so both are derived values.

For the rounding bounds: each printed mean in Table 1 is rounded to an integer, so the subgroup weighted mean is bounded to [59.59, 60.59] by the printed rounding. The printed 74 lies outside this interval. The grim bound for the CellMarker row uses rounding of ±0.5 on the printed mean 9, which gives an admissible mean interval of [8.5, 9.5], also outside the printed bounds of 91 to 1,169.

The approximate total "nearly 12 million" was tested for sensitivity. The derived total of 7,947,520 associations is 66.2% of 12 million. The paper does not state how associations were counted, so this is reported and not sealed.

## Falsification Checks & Alternative Explanations

For Finding 1, the alternative explanation is that some attributes belong to more than one group, which would make the group sum exceed the unique total without any arithmetic error. The Results state that attributes "can be divided into nine groups," which describes a partition, so the overlap alternative contradicts the paper's own wording. An overlap count is not printed, and no printed figure allows it to be computed. The alternative of a different total denominator is ruled out because the total is printed in the same paragraph as the groups.

For Finding 2, the alternative explanations are different averaging schemes (unweighted, gene-weighted) and a different population (only the 7 updated datasets, or the core database). The unweighted and gene-weighted averages do not give 74. The population alternative is excluded by the sentence itself, which refers to "these new and updated datasets," and the gene-set total of 132,254 from the 26 rows matches the printed "∼132 000," so the population is the same as the one the table describes. A mean over the core database is not printed and cannot be tested.

For Finding 3, the alternative explanation is a transposed or mislabelled column. If the printed minimum (91) and mean (9) were swapped, the row would be consistent with the bounds. This alternative cannot be confirmed or excluded from the printed table, so the finding is reported as printed, with the observation that the values are inconsistent as printed.

The dataset-category sum (137) and the 26-row count were tested as sibling variables of the attribute group sum and passed.

## Limitations & Scope of Verdict

The verdict covers only whether the printed counts and summary statistics of the article reproduce arithmetically: the nine attribute group counts, the weighted mean gene-set size, and the bounds of one table row. It does not assess the database's data processing, the reliability of the source resources, the LLM features, the knowledge-graph interface, or the biological use cases. The supplementary table with per-dataset URLs and attributes was not retrieved, so the Table 1 counts were checked only against themselves and the text. The statements about nearly 12 million associations and about 132,000 gene sets are approximate and were not treated as deterministic. Figure values were not read from images. The verdict is FINDING_CONFIRMED with three sealed discrepancies. Each discrepancy is an arithmetic inconsistency in the printed numbers, and the paper's own stated partition and averaging wording were used as the basis for each check.
