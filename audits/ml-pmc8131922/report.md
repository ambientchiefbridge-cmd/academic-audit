# Audit Report: IonQuant Enables Accurate and Sensitive Label-Free Quantification With FDR-Controlled Match-Between-Runs.

- Work ID: `ml-pmc8131922`
- Track: `ml-compbio`
- DOI: `10.1016/j.mcpro.2021.100077`
- PMCID: `PMC8131922`
- Journal: Molecular & cellular proteomics : MCP

## Target Work & Canonical Source Anchors

- `pmc_pmc8131922` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8131922&retmode=xml` (SHA-256: `24b9c38b321484a6f2a9748a8ff1dc07700cc75b0825f278a6723c568f0ff87d`)

The target is a 2021 article in Molecular & Cellular Proteomics on IonQuant, a label-free quantification tool for proteomics that transfers peptide identifications between runs (match-between-runs, MBR) with a false discovery rate estimate. The article reports benchmark comparisons with MaxQuant on a two-organism dataset (H. sapiens and S. cerevisiae), a HeLa timsTOF dataset, a three-organism mixture dataset, single-cell HeLa runs, and run times. The source used here is the JATS XML of the article as provided by PubMed Central. The article prints five tables. Table 2 reports identified peptide counts and per-run identification rates for the two-organism dataset, and it is the only printed table in which counts and percentages are given together. Table 3 gives protein counts and median coefficients of variation, Table 4 protein counts with parenthesised totals, and Table 5 run times. Table 1 lists score definitions and contains no counts. The supplementary tables and figures (including Figure 3, Tables S4 and S5, and Table S12), and the linked software repository, were not retrieved for this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages of Table 2 and the text values that repeat or summarise printed numbers. The table is available as flattened text in the source. The following passages were extracted and used as locators:

- Table 2, H. sapiens and S. cerevisiae totals: "Total unique H. sapiens peptides 38,405 Total unique H. sapiens peptides 45,875" and "Total unique S. cerevisiae peptides 3527 Total unique S. cerevisiae peptides 4610".
- Table 2, MaxQuant and IonQuant rows: "Sample H, MBR+ 31,129 ± 637 81.0%" and "Sample H, MBR+ 98 ± 10 2.7%" and "Sample H, MBR- 26,032 ± 499 56.8%".
- Table 2 footnote: "For each analysis, unique peptide counts (±range of counts) are listed along with per run identification rates (% of all observed peptides".
- Results text: "IonQuant had a lower false positive rate than MaxQuant, 2.3% compared with 2.7%."

The text also states that IonQuant identified "45,875 unique H. sapiens peptides and 4610 unique S. cerevisiae peptides, ∼19% and ∼31% more" than MaxQuant, that it is "approximately 19 or 38 times faster" than MaxQuant, and the abstract gives "6–18% more proteins quantified".

## Deterministic Forensic Verification

Table 2 prints sixteen identification percentages, one for each count cell (two tools, two sample types, two organisms, with and without MBR). The footnote defines each percentage as the per-run identification rate, that is, the share of all observed peptides found in each run. Every percentage was recomputed as the printed count divided by the printed total unique peptides for the same organism and tool (38,405 and 45,875 for H. sapiens; 3,527 and 4,610 for S. cerevisiae), rounded half-up to one decimal. Thirteen of the sixteen reproduce. Three do not:

| Cell | Count (mean ± range) | Recomputed (%) | Printed (%) | Band from count rounding (%) |
| --- | ---: | ---: | ---: | --- |
| MaxQuant, H. sapiens, Sample H, MBR+ | 31,129 ± 637 | 81.0546 | 81.0 | 81.0532 to 81.0559 |
| MaxQuant, S. cerevisiae, Sample H, MBR+ | 98 ± 10 | 2.7786 | 2.7 | 2.7644 to 2.7927 |
| IonQuant, H. sapiens, Sample H, MBR- | 26,032 ± 499 | 56.7455 | 56.8 | 56.7444 to 56.7466 |

Each printed count carries a ± range across runs, and the integer may be rounded, so the band shows the values the printed integer could represent. All three bands lie entirely on the wrong side of the rounding boundary for the printed percentage. Each mismatch is sealed as its own contingency check (chk-f1, chk-f2 and chk-f3), classified as CONTINGENCY_MARGIN_IMPOSSIBILITY. The thirteen reproducing rows were sealed as one check (chk-p1-table2-reproducing-rows, REPRODUCED_CLEAN). In total, four checks were sealed: sixteen percentages run, thirteen passing, three failing.

The totals are stated and used consistently. Each of the three failing cells has three sibling cells on the same denominator that reproduce. For example, the other three MaxQuant H. sapiens cells reproduce on 38,405, and the other three IonQuant H. sapiens cells reproduce on 45,875.

Other printed and text values were checked as follows. The text values "19%" and "31%" more peptides are consistent with 45,875/38,405 (19.45%) and 4,610/3,527 (30.71%). The Table 5 run-time ratios of 699/37 (18.9) and 1,056/28 (37.7) round to the text's 19 and 38. In Table 3, the text's "9% more proteins (5527 versus 5061)" matches 5,527/5,061 (9.2%), and the text values 6,346 and 5,950 with CVs of 4.0% and 5.3% match the printed table. The Table 4 values quoted in the text (1,230, 557 and 1,156) match the printed table.

No test statistic, p value, confidence interval or degrees of freedom is printed anywhere in the article. The Table 3 median CVs and the Table 4 averages cannot be recomputed, because the per-protein values and the number of runs behind each average are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each mismatch, the reproduction was tested against the alternatives that the article does not rule out.

A different denominator. The denominator that would give the printed value is not the printed total. For MaxQuant H. sapiens Sample H, MBR+ the printed 81.0 requires a denominator between 38,408 and 38,454, against the printed 38,405. For MaxQuant S. cerevisiae Sample H, MBR+ the printed 2.7 requires a denominator between 3,564 and 3,698, against the printed 3,527. For IonQuant H. sapiens Sample H, MBR- the printed 56.8 requires a denominator between 45,791 and 45,871, against the printed 45,875. The printed totals reproduce the sibling cells, so they are the denominators the table uses.

Truncation rather than rounding. Truncation reproduces the printed 81.0 and 2.7 but fails the sibling cells: truncating 29,747/38,405 gives 77.4 (printed 77.5), and truncating 20/3,527 gives 0.5 (printed 0.6) and 1,848/3,527 gives 52.3 (printed 52.4). Truncation does not reproduce the printed 56.8 at all, since it gives 56.7.

Averaging of per-run rates. The footnote defines each percentage per run. With a single denominator for every run, the mean of the per-run rates equals the mean of the counts divided by the total, so this alternative gives the same values as the check above. Per-run denominators are not printed, and the sixteen printed percentages reproduce on the printed totals in thirteen cases, which is the evidence that a single total is used.

Integer rounding of the counts. The printed counts may be rounded from run-level values. The bands given above show that no value of the count within its rounding interval moves any of the three percentages to the printed value.

The direction of the comparison in the text is unchanged. The text reports that IonQuant has "a lower false positive rate than MaxQuant, 2.3% compared with 2.7%". With the recomputed 2.8% for MaxQuant, IonQuant remains lower. The three mismatches are each smaller than one-tenth of a percentage point, and none is used in the abstract. They are classified as tier3_minor_rounding, with the headline impact recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Table 2 has a footnote that defines the percentages and states no missing-data treatment; the footnote quoted above is the only one attached to the table. The footnote defines the denominator as all observed peptides found in each run, and the printed totals are the only denominator values the article gives. No missing-data statement changes the denominator for any of the sixteen cells.

The footnote states that "There are 20 runs in each sample type" and gives each count with a ± range. The printed integer is therefore treated as the count's value, with its rounding band shown above.

Claims in the text that are not in the printed tables were not sealed. The abstract's "6–18% more proteins quantified" is not reproduced by any printed pair under matched settings. Table 3 gives 10.5%, 20.9%, 6.7% and 8.9% for the four matched pairs, and no pair gives 18%. The abstract does not identify the comparison behind its range, and the figure and supplementary values that may define it were not retrieved, so the claim is recorded as inconclusive.

The single-cell and FAIMS values in the text (for example 1,409 against 1,208 peptides, and the median CVs of 19.3% and 27.0%) appear in figures or supplementary tables that are not printed in the article, so they are recorded as inconclusive. The text's "68 proteins from a replicate of the blank run" refers to one replicate, while Table 4 prints averages over blank runs; the labels do not establish the same quantity, so no comparison was sealed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED is limited to three printed percentages in Table 2 that differ from the rounding of their printed counts over the printed totals. It makes no claim about the IonQuant software, the MBR method, the benchmark design, the single-cell analysis or the run-time comparisons. The audit used the article's XML text and tables only. Supplementary Tables S1 to S12, the figures, and the linked software repository were not retrieved, so the comparisons that depend on them were not tested. The abstract's "6–18%" range was not reproduced and is recorded as inconclusive. Because the article prints no test statistics, no inferential claim in it could be recomputed. The three mismatches are rounding-scale differences in descriptive identification rates, and each is reported as a discrepancy between a printed value and the value its printed inputs give.
