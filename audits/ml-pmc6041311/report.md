# Audit Report: The influenza virus hemagglutinin head evolves faster than the stalk domain.

- Work ID: `ml-pmc6041311`
- Track: `ml-compbio`
- DOI: `10.1038/s41598-018-28706-1`
- PMCID: `PMC6041311`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc6041311` (`jats_xml`): cached full-text JATS XML for PMC6041311 (Scientific Reports, 2018). The XML contains the main text, Tables 1 to 5, the Methods and the figure captions. Figure images and the supplementary files were not retrieved.

The paper estimates amino acid substitution rates for the head and stalk domains of influenza A (sH1N1, pH1N1, H3N2) and influenza B (B/Yamagata, B/Victoria) hemagglutinin from empirical phylogenetic trees sampled by MCMC. It also reports dN/dS ratios and a fixed-effects likelihood selection analysis on three subsamples of each data set. Its headline statement is that the head domain evolves faster than the stalk domain.

## Audited Claims & Verbatim Quotes

Four numerical statements in the Results were compared with the printed tables:

1. "The whole head domain of sH1N1 evolves 3.4 times faster than the stalk domain (4.46 × 10−3 a/s/y and 1.30 × 10−3 a/s/y, respectively) (Table 1)."
2. "Overall, sH1N1 had the highest dN/dS ratio of 0.32 while B/Victoria/2/87-like lineage viruses had the lowest dN/dS ratio of 0.13."
3. "For pH1N1, the head antigenic sites have a slower evolutionary rate than that of sH1N1 (9.74 × 10−3 a/s/y) but this rate is still 3.0 times higher than that for the stalk epitopes (3.26 × 10−3 a/s/y) (Fig. 2C, Table 2)."

Each statement was matched to the same quantity in a table, with the same endpoint, population and units. The Methods sentences that describe how the rates and ω values were estimated are quoted in the falsification section.

## Deterministic Forensic Verification

Four `claim_consistency` checks (mode `matched`) were run. Each compares a number in the Results text with the same printed quantity in Table 1 or Table 2. Each check returns REPRODUCED_CLEAN, because the two printed values agree at their printed precision.

Kernel rows run: 4. Kernel rows passing: 4. Kernel rows failing: 0. Checks sealed: 4.

The following were recomputed by hand from printed values, because no kernel mode fits a ratio of two printed rates:

- Table 1 head:stalk rate ratios: sH1N1 4.46 / 1.30 = 3.43 (printed 3.4); pH1N1 6.26 / 3.02 = 2.07 (printed 2.1); H3N2 5.99 / 2.38 = 2.52 (printed 2.5); B/Yam 2.55 / 0.584 = 4.37 (printed 4.4); B/Vic 2.76 / 0.706 = 3.91 (printed 3.9). Each lies inside the range allowed by the printed rounding of both inputs.
- Table 1 head:stalk omega ratios: sH1N1 0.44 / 0.13 = 3.38 (printed 3.2; the rounding range 3.22 to 3.56 overlaps the printed interval 3.15 to 3.25); pH1N1 0.28 / 0.16 = 1.75 (printed 1.7); H3N2 0.48 / 0.16 = 3.00 (printed 3.0); B/Yam 0.21 / 0.05 = 4.20 (printed 4.3); B/Vic 0.26 / 0.06 = 4.33 (printed 4.2). Each is consistent with the printed rounding.
- Table 2 ratios: sH1N1 9.90 × 10−3 / 9.11 × 10−4 = 10.9 (printed 10.9); pH1N1 9.74 / 3.26 = 2.99 (printed 3.0); H3N2 1.29 × 10−2 / 2.96 × 10−3 = 4.36 (printed 4.3; the lower bound of the rounding range is 4.33, so the printed value is consistent).
- Influenza B: the head and stalk rates of B/Victoria and B/Yamagata are higher in the head than in the stalk, and the head:stalk ratios for influenza B (4.4 and 3.9) exceed those for pH1N1 (2.1) and H3N2 (2.5), as the text states.
- Table 3 lists one stalk-domain positive-selection site (sH1N1 site 468), which matches the text.
- The number of sites per virus in Table 3 (sH1N1 four head and one stalk, H3N2 eleven, B/Victoria two, B/Yamagata one) matches the text.
- Table 4 has no numerical content to recompute.

Rate values of exponent notation in the text and Table 1 (for example 2.76 × 10−3 and 7.06 × 10−4) agree on a hand comparison, but these were not bound to the kernel because the exponent notation cannot be bound to the plain decimal literal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The head:stalk rate ratio, the dN/dS values and the pH1N1 ratio each reproduce from the printed values under their printed rounding. No counterfactual value is needed for a clean result. For the Table 1 approximate omega ratios with credible intervals, the log-midpoint test was considered. All five pass the kernel. Two sit slightly off the geometric midpoint beyond rounding: sH1N1 3.0 (2.2 to 3.8), midpoint 2.89, and B/Yam 3.4 (2.1 to 4.9), midpoint 3.21; their offsets are 0.26 and 0.27 standard errors, below the kernel threshold of 0.35. These intervals are Bayesian credible intervals computed from MCMC samples, which need not be symmetric on the log scale, so these passes are not sealed as evidence.

## Falsification Checks & Alternative Explanations

The text and table agree for each sealed statement. A clash would have appeared as a disagreement in the last digit printed, and none did. The Methods define the estimates in the sentences quoted in each check's falsification record: the head and stalk rates were estimated with a structurally informed partitioning scheme, the overall dN/dS was calculated as a rate ratio, and the antigenic-site and footprint rates were estimated from 500 sampled trees.

Two alternatives were considered. First, the text could quote a different quantity that happens to share a number with the table. The endpoint, population and units in each check were set to be the same on both sides, and the Results sentences name the same table row. Second, the table could be a transcription of a different analysis. The paper does not give a second set of values, so this cannot be tested from the printed material.

The sentence "almost 10-fold slower" (Results, sH1N1 paragraph) is not sealed. Table 2 prints 10.9 for the same ratio, and "almost 10-fold" is approximate wording that lies within one unit of the printed value, so it is reported as unsealed.

The text names H3N2 sites 138, 161 and 175 as positively selected sites linked to N-glycosylation. Table 3 lists 161 and 175 but not 138; the nearest listed site is 137. The paper does not say which row 138 refers to, so there is no pair of values to compare and this is reported as unsealed. It does not affect the rates or ratios.

Statements about positive selection and significance ("significant", "significantly slower", "strong purifying selection") were not tested. The p values in Table 3 are averages over three subsamples, and no test statistic is printed for the rates.

## Limitations & Scope of Verdict

This is a thin clean verdict. The four sealed checks show that four values quoted in the text match the printed tables, and the ratios in the tables reproduce within rounding by hand. The underlying rates and dN/dS values come from Bayesian MCMC sampling and from a maximum-likelihood selection analysis on subsampled alignments. These cannot be recomputed from the printed values, so the verdict does not test whether the rates are correct. No sequence data were re-analysed, and no model was re-run. The Supplementary Information and the figure images were not retrieved. The verdict is limited to the printed tables and to the numbers quoted in the Results text.
