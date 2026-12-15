# Audit Report: Dysfunction of NaV1.4, a skeletal muscle voltage-gated sodium channel, in sudden infant death syndrome: a case-control study

- Work ID: `nutr-pmc5899997`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30021-7`
- PMCID: `PMC5899997`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the case-control genetic and electrophysiological study by Mannikko et al. published in The Lancet on April 14, 2018 (DOI 10.1016/s0140-6736(18)30021-7). The study tested whether rare, functionally disruptive variants in SCN4A (encoding the skeletal muscle voltage-gated sodium channel NaV1.4) are over-represented in infants who died of sudden infant death syndrome (SIDS) compared with ethnically matched adult controls. The sole canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc5899997`), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical values discussed below come directly from the JATS XML text and Tables 1 and 2. No external registry record exists because this is a non-interventional case-control study. Neither figure images nor supplementary appendix PDFs were read.

## Audited Claims & Verbatim Quotes

Four numerical claims from the Results section (`sec[@id='cesec60']`) were selected for deterministic verification:

1. Combined cohort functional variants: "Therefore, four of 278 SIDS cases had a functionally disruptive SCN4A missense variant (1·4%) compared with none of the 729 ethnically matched controls (p=0·0057, Fisher's exact test)."
2. US replication cohort functional variants: "Three (1·5%) of 194 infants in this second cohort carried functional SCN4A variants, compared with none of 729 ethnically matched controls (p=0·009 Fisher's exact test)."
3. Overall rare SCN4A alleles: "We identified rare alleles in the SCN4A gene in six (2%) of 278 infants of white European descent who died of SIDS and in nine (1%) of 729 ethnically matched controls (p=0·21, one tailed Fisher's Exact test;"
4. Exome sequencing sample disposition: "We obtained exome data from 427 SIDS cases (95 from the UK and 332 from the USA) and 729 controls. After sequence alignment, seven cases were excluded from further analysis because less than 75% of the Gencode-defined protein-coding exome was covered by fewer than 20 reads. One further case from a half-sibling pair was excluded from downstream analysis."

The Methods section (`sec[@id='cesec20']`) specifies the statistical test used for case-control variant comparisons: "We compared the number of ultra-rare and functionally deleterious SCN4A gene variants between cases and controls using a one-tailed Fisher's Exact test."

## Deterministic Forensic Verification

Four kernel checks were executed against the printed counts, percentages, and exact p values:

1. `chk-sids-functional-combined` (contingency). The 2x2 table of functionally disruptive SCN4A missense variants (`[[4, 274], [0, 729]]`) sums to the printed group totals of 278 SIDS cases and 729 controls (grand total 1007). The proportions `4/278 = 1.44%` and `0/729 = 0.0%` match the printed `1.4%` and `0%`. Both one-sided and two-sided Fisher's exact tests give `p = 0.005718`, matching the printed `p = 0.0057`. Verdict: REPRODUCED_CLEAN.
2. `chk-sids-functional-us-rep` (contingency). In the US replication cohort (`[[3, 191], [0, 729]]`), row totals are 194 and 729, and `3/194 = 1.55%` matches the printed `1.5%`. Fisher's exact test yields `p = 0.009172`, matching the printed `p = 0.009`. Verdict: REPRODUCED_CLEAN.
3. `chk-sids-all-rare-alleles` (contingency). All rare SCN4A alleles combined (`[[6, 272], [9, 720]]`) reproduce the printed whole-percent figures (`6/278 = 2.16%` -> `2%`; `9/729 = 1.23%` -> `1%`). A direct one-tailed Fisher's exact check gives `p = 0.2100`, matching the printed one-tailed `p = 0.21`. Verdict: REPRODUCED_CLEAN.
4. `chk-sids-cohort-conservation` (supplement_conservation). Starting from 427 exome cases (`95` UK plus `332` US), subtracting 7 low-coverage samples, 1 half-sibling, and 141 non-white-European cases leaves exactly `278` cases (`84` UK plus `194` US). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified result depends solely on integer participant counts and exact hypergeometric probabilities. Under a counterfactual sensitivity check documented in the Results (treating the single control intronic variant `393-1C->T` as deleterious alongside the four SIDS variants, giving `4/278` vs `1/729`), one-tailed Fisher's exact test gives `p = 0.0223`, consistent with the text's `p = 0.02`. Comparing functional versus non-functional variants among rare-allele carriers (`4/6` SIDS vs `0/9` controls) yields one-tailed `p = 0.0110`, matching the text's `p = 0.011`.

## Falsification Checks & Alternative Explanations

For `chk-sids-all-rare-alleles`, the contingency kernel defaults to two-sided Fisher's exact testing (`p = 0.264`), whereas the paper explicitly labels the `p = 0.21` comparison as a one-tailed Fisher's exact test (`p = 0.2100`). Because one-tailed testing was explicitly disclosed in the quoted sentence and in Methods, no p-value discrepancy exists.

Table 2 reports 98 biophysical patch-clamp comparisons (14 variants across 7 parameters) using Kruskal-Wallis/Dunn's test or one-way ANOVA with Games-Howell post-hoc tests against a Bonferroni threshold of `p = 0.00051`. Because raw per-cell recordings are not printed and Dunn's/Games-Howell tests cannot be recomputed from summary means and SEs alone, Table 2 asterisks were not tested via parametric two-sample t-tests.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the case-control genetic counts, proportions, Fisher's exact p values, and cohort accounting in the main text. It does not independently verify Sanger chromatograms, raw patch-clamp electrophysiology traces, or the supplementary appendix tables.
