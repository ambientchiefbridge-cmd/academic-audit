# Audit Report: Genome-wide gene expression tuning reveals diverse vulnerabilities of M. tuberculosis

- Work ID: `ml-pmc8382161`
- Track: `ml-compbio`
- DOI: `10.1016/j.cell.2021.06.033`
- PMCID: `PMC8382161`
- Journal: Cell (2021)

## Target Work & Canonical Source Anchors

The target is a 2021 Cell research article that builds a CRISPR interference (CRISPRi) library for Mycobacterium tuberculosis and Mycobacterium smegmatis, titrates target gene expression with anhydrotetracycline, and estimates a per-gene "vulnerability" index from sgRNA-level fitness costs. The Results benchmark CRISPRi essentiality calls against an earlier transposon-sequencing (TnSeq) dataset, report overlap percentages, and describe conservation and pathway analyses. Precheck found one table (the key resources table), thirteen figures and three supplementary files, and no reported null-hypothesis tests in the text.

Canonical source anchor:

- `pmc_pmc8382161` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8382161&retmode=xml` (SHA-256: `8f60fdb036ba1fe23cb58cd775c4287c3857260851b1afdeb537a4f079d71f65`)

Only the article full text from PubMed Central was retrieved. The supplementary tables and data files (Table S1, Data S1 and Data S2) were not retrieved, and the figure images were not machine-read. The deposited sequencing and mass-spectrometry data are listed in the article and were not retrieved.

## Audited Claims & Verbatim Quotes

The central quantitative sentence in the TnSeq benchmark paragraph reads: "Of the CRISPRi essential calls that were not shared with TnSeq (n = 105), 53 (7.2% of all CRISPRi essential calls) were upstream of an essential gene in a potential operon". The same paragraph states that "89% of TnSeq essential calls (555 of 624) and 98% of non-essential calls (3,132 of 3,196) are shared with CRISPRi". The denominator for the 7.2 per cent figure is not printed as a number. It is the sum of the shared essential calls (555) and the non-shared CRISPRi essential calls (105), which gives 660.

Seven further percentages were checked, each printed with its count and denominator: 73 per cent (291 of 401) for the Msmeg overlap with TnSeq, 92 per cent (78 of 85) and 82 per cent (70 of 85) for conservation of vulnerable and invulnerable Msmeg genes, 65 per cent (55 of 85) for operon first-gene effects, and 93 per cent (580 of 624) for confident vulnerability assessments. The conversion constant 100 was taken from the Figure 2 legend passage "90%–100% GC (n = 458) bins", which contains the percent sign and the number.

## Deterministic Forensic Verification

Nine checks were sealed: eight GRIM checks and one matched-count check. Each GRIM check compares a printed percentage, entered as a proportion, with an integer count out of the stated denominator at the printed number of decimals. One GRIM check failed and seven reproduced. The matched-count check also failed.

The failing check is the 7.2 per cent figure. With denominator 660, the nearest whole-number counts are 47, which gives 7.12 per cent, and 48, which gives 7.27 per cent. Neither rounds to 7.2 at one decimal, so no integer count out of 660 reproduces the printed value. The check is sealed as ARITHMETIC_IMPOSSIBILITY with tier2_table_arithmetic and headline_finding_impact does_not_affect_headline.

The second failing check compares two printed sizes of one group. The legend of the evolutionary conservation figure gives 3,271 TnSeq non-essential genes in the dN/dS comparison, and the Methods give 3,201 for the same t-test. Both passages give 624 essential genes. The check is sealed as CLAIM_CONSISTENCY_MISMATCH with tier3_minor_rounding and does not affect the headline.

The seven passing checks reproduce at whole-percent precision: 89 per cent (555 of 624), 98 per cent (3,132 of 3,196), 73 per cent (291 of 401), 92 per cent (78 of 85), 82 per cent (70 of 85), 65 per cent (55 of 85), and 93 per cent (580 of 624). Each has at least one integer count that rounds to the printed value.

The count 53, the 105 count and the 555 count are each printed in the paper, and the denominator 660 is their sum. The paper splits the CRISPRi essential calls into those shared with TnSeq and those not shared, so the two counts together are all of them. It does not print the total.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison sealed for the failing check. The printed 7.2 per cent is entered as 0.072. The denominator is the sum of the two printed counts. A GRIM test asks whether any integer count, divided by that denominator and rounded to three decimals, gives 0.072. For 660 it gives none.

Sensitivity to the denominator: the printed 7.2 per cent is reproduced only by denominators from 732 to 741. No denominator in the paper's stated components equals those values, so the discrepancy cannot be explained by a different choice of denominator within the article. Sensitivity to the count: with 660 as denominator, the printed count 53 gives 8.03 per cent, which rounds to 8.0. The count of 53 agrees with the rest of the paragraph (53 + 30 + 22 = 105), which suggests that the percentage is the misprinted value.

Sensitivity to direction: the sentence describes a subset of CRISPRi essential calls that are upstream of an essential gene. Under either 7.2 or 8.0 per cent, the fraction is small and the paper's interpretation that the CRISPRi call in these cases is likely explained by a polar effect is unchanged. The discrepancy is therefore not headline-affecting.

## Falsification Checks & Alternative Explanations

For the failing check, the required falsification fields were completed. The instrument field records one 0/1 indicator per gene, so items per score is 1. The items quote is the sentence containing the count and the percentage. The unweighted-sample field records that no weighting is described and that the denominator is the sum of two printed counts.

Benign alternatives were recomputed by hand as sensitivity tests; the kernel was not rerun under them. If the denominator were the shared count alone (555), 53 would give 9.5 per cent, which does not match 7.2. If the denominator included the uncertain calls, the paper does not print that number, so that alternative cannot be tested. No alternative in the article reproduces 7.2 per cent from the printed counts.

For the seven passing checks, the REPRODUCED_CLEAN falsification field records the sentence that prints the count and denominator, which serves as the methods-level statement of the unit. These checks reproduce, so no alternative explanation was required.

Items checked and not sealed: coverage fractions of 98.2 per cent (4,052 of 4,125) and 99.4 per cent (6,642 of 6,679) were recomputed by hand and agree at printed precision. The M. tuberculosis library components sum to the printed 96,700 guides and 4,052 genes. The five listed M. smegmatis components sum to 176,286 guides against a printed 159,073, and the difference is exactly the 17,213 intergenic guides that the text marks as not analyzed, so this is explained. Vulnerability quartiles are 138 genes in the legends and 136 in the Methods, each a quarter of its own printed base (552 and 543), so this is also explained. Correlation coefficients, regression R-squared values, and the rank-based p-values in the conservation analysis depend on per-gene and per-sgRNA data that were not retrieved, so they were not tested. The only table lists reagents and software and contains no numeric results.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one printed percentage that does not reproduce from its own printed components (severity tier 2) and one group size printed with two values (tier 3). Both are recorded with headline_finding_impact does_not_affect_headline. The percentage does not change the direction of the comparison or the polar-effect interpretation.

The verdict does not evaluate the CRISPRi library design, the sgRNA strength model, the Bayesian vulnerability model, the choice of TnSeq comparator, or the biological interpretation of vulnerability. Supplementary tables and data files were not retrieved, so the per-gene and per-sgRNA values were not reproduced. The figure images were not machine-read, and no figure value was used as an input. The seven passing checks test only whole-percent rounding of counts printed in the article, and they do not test the underlying experiments.
