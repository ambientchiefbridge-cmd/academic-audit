# Audit Report: TCRMatch: Predicting T-Cell Receptor Specificity Based on Sequence Similarity to Previously Characterized Receptors.

- Work ID: `ml-pmc7991084`
- Track: `ml-compbio`
- DOI: `10.3389/fimmu.2021.640725`
- PMCID: `PMC7991084`
- Journal: Frontiers in immunology

## Target Work & Canonical Source Anchors

- `pmc_pmc7991084` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7991084&retmode=xml` (SHA-256: `2bdf3e6864dc64735cea66ca6129c4d519b50aaee003fa84efc3c5831543cc27`)

The paper is a computational benchmark. It compares seven sequence-similarity metrics for predicting whether two CDR3 beta sequences of T-cell receptors (TCRs) recognize the same epitope. Three datasets were used. The first is a curated set from the Immune Epitope Database (IEDB), queried on 30 May 2020, which after filtering contains 24,678 CDR3 beta sequences and 498 epitopes. The second is a public 10x Genomics dataset, which after filtering contains 3,218 sequences and 18 epitopes. The third is a set of 2,656 paired CDR3 alpha-beta pairs from the IEDB. The canonical source is the PMC JATS XML record above. The paper also links a preprint (10.1101/2020.12.11.418426) and one supplementary file. The five figures are images, and their values were not read. The supplementary file and the 10x match output were not retrieved.

## Audited Claims & Verbatim Quotes

Three printed percentages were tested against their printed counts. Each was quoted from the cached JATS text and bound to its tokens.

1. Methods, IEDB dataset: "Of the 24,678 receptor groups, 21,851 (88.5%) recognized one epitope, while 2,827 (11.5%) recognized multiple epitopes."
2. Results, 10x dataset: "of these matches, 171 (73.7%) recognized the same epitope." The matches are from "232 10x sequences that had exact matches in the IEDB."
3. Discussion: "the five most common epitopes accounting for 15,243 of 28,001 (54.4%) total epitopes recognized."

Other printed values were also compared with the tables and the text. These include the bootstrap AUCs with their 95% intervals, the precision and recall values quoted at a similarity cutoff of 0.94 (recall 0.213, precision 0.532), and the 0.699 precision and 0.078 recall at the recommended threshold of 0.97, which appear in both the Results and the Discussion with identical values. Table 2 reports AUC 0.5 values for the paired dataset. Its ordering of the top four methods (Alignment Score 0.235, TCRdist 0.223, TCRMatch 0.220, Levenshtein 0.213) matches the text.

## Deterministic Forensic Verification

Three contingency checks were sealed. They cover four printed percentages, and all four reproduce at the printed one decimal place.

- `chk-1`: table of 21,851 and 2,827 with row total 24,678, and percentages 88.5 and 11.5. The two counts sum exactly to 24,678. Printed values: 21,851, 2,827, 24,678, 88.5, 11.5. Derived values: exact percentages 88.5445 and 11.4555.
- `chk-2`: count 171 with denominator 232 and printed 73.7. Derived value: exact percentage 73.7069.
- `chk-3`: count 15,243 with denominator 28,001 and printed 54.4. Derived value: exact percentage 54.4373.

Row count: 4 printed percentage rows were run, and 4 were sealed. Each percentage passes.

Checked by hand and not sealed, because they are count arithmetic or interval containment rather than kernel tests:

- 993 epitopes minus 495 singleton epitopes equals 498, the printed number of epitopes. This reconciles exactly.
- 24,973 receptor groups before filtering and 24,678 after filtering differ by 295. The paper names the excluded epitopes but does not print the number of receptor groups removed for that reason, so this difference cannot be tested.
- 1/498 equals 0.00201, which rounds to the printed 0.002.
- The worked precision example (2 of 5 matched epitopes) and the worked recall example (1 of 3) are arithmetically correct.
- Each bootstrap estimate lies inside its own printed interval. TCRMatch 0.241 lies in [0.235, 0.247], Identity Long 0.182 in [0.179, 0.190], TCRdist 0.224 in [0.221, 0.230], and Alignment Score 0.227 in [0.217, 0.232]. The TCRMatch interval does not overlap the TCRdist or Alignment Score intervals. The text names no test statistic for its p below 0.01, so that significance claim is not deterministic from the printed values.

Verdict: REPRODUCED_CLEAN, with 3 substantive checks sealed. No sealed check failed, and no discrepancy was found that fails a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check failed, so no counterfactual count is required. The table below gives the rounding margin of each printed percentage. The exact values are derived from the printed counts and denominators. The rounding interval is the printed value plus or minus half a unit in the first decimal place.

| Check | Exact value | Rounding interval | Margin to nearer bound |
| --- | --- | --- | --- |
| chk-1, 21,851 / 24,678 | 88.5445 | [88.45, 88.55) | 0.0055 points (upper) |
| chk-1, 2,827 / 24,678 | 11.4555 | [11.45, 11.55) | 0.0055 points (lower) |
| chk-2, 171 / 232 | 73.7069 | [73.65, 73.75) | 0.0431 points (upper) |
| chk-3, 15,243 / 28,001 | 54.4373 | [54.35, 54.45) | 0.0127 points (upper) |

The narrowest margins are in chk-1. The two partition percentages sit close to their rounding bounds, but both still round to the printed values. Counts that would reproduce each printed percentage with the same denominator fall in these ranges: 21,828 to 21,852 for the one-epitope count, 2,826 to 2,850 for the multiple-epitope count, 171 for the 10x matches (170.9 to 171.1), and 15,219 to 15,246 for the five-epitope count. The printed counts lie inside each range.

## Falsification Checks & Alternative Explanations

- Alternative denominator for chk-1: the 24,973 receptor groups before filtering would give 21,851 / 24,973 = 87.5%, which does not match the printed 88.5. The printed percentage therefore relies on the 24,678 total, which the paper prints as the final dataset size.
- Alternative denominator for chk-2: 3,218 (the 10x total after filtering) would give 171 / 3,218 = 5.3%, not 73.7%. The printed percentage relies on the 232 exact-match sequences named in the same sentence.
- Rounding convention: none of the four exact values lies within 0.0001 of a rounding tie, so half-up and half-even rounding give the same printed value.
- The 88.5% and 11.5% figures are two printed percentages of one partition. They are counted as one substantive check, not two.
- The 495 excluded singleton epitopes and the 295-receptor difference are described above. They are not tested and not counted.

## Limitations & Scope of Verdict

The verdict covers the three percentage checks above and the arithmetic reconciliations listed. It does not cover the precision and recall curves in Figures 2 to 4, the bootstrap p values, or the Table 2 AUC values. The published tables print no sample size or interval for those quantities, and the raw IEDB extraction and the 10x match output were not retrieved. The GitHub data deposit linked in the paper (github.com/IEDB/TCRMatch) was not retrieved. The supplementary file was not retrieved. The figure images were not read for values.

A reference screen for retracted or corrected citations returned HTTP 429 (too many requests) and was not completed, so 0 of 27 extracted references were checked. No retraction, expression of concern, or correction for the target paper was found in the Crossref relations returned for the DOI. The preprint version was not compared with the published version.
