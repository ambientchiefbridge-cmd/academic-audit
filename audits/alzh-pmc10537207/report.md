# Audit Report: The Q/R editing site of AMPA receptor GluA2 subunit acts as an epigenetic switch regulating dendritic spines, neurodegeneration and cognitive deficits in Alzheimer’s disease

- Work ID: `alzh-pmc10537207`
- Track: `alzheimers-neuro`
- DOI: `10.1186/s13024-023-00632-5`
- PMCID: `PMC10537207`
- Journal: Molecular Neurodegeneration

## Target Work & Canonical Source Anchors

The target is a 2023 Molecular Neurodegeneration article on the GluA2 Q/R editing site in mouse models that combine a targeted Gria2 allele with the J20 model of Alzheimer's disease. The paper reports electrophysiology, stereology, long-term potentiation, seizure, and behavioural measures across four genotypes (WT, Gria2 G/G, J20, and Gria2 G/G/J20). The canonical source is the PMC JATS XML pinned in `source_snapshot.json` (SHA-256 `e833b94efeaa1d3e2f286a2e1987f50868bdc23fced90f256b7eb18cb6c73353`). The cached record has one table (Table 1, a genotype description with no statistics), four figure image files, and eight supplementary files. The supplementary files were not parsed for this bundle. The paper was received 11 January 2023, accepted 3 June 2023, and published 28 September 2023.

## Audited Claims & Verbatim Quotes

The audited claims are the one-way and two-way ANOVA F statistics printed in the Results text and in figure legends, each with its degrees of freedom and printed p value. Each counted row quotes the statistic in context, for example: "RI ANOVA; F (3,22) = 17.38 p < 0.0001" for the rectification index in J20 neurons, and "ANOVA F (3,86) = 5.36 p < 0.01" for Y-maze spontaneous alternation. The methods sentence that names the test family is: "differences between means were assessed, as appropriate, by one- or two- way ANOVA with or without repeated measures, followed by Bonferroni post hoc analysis". Every quote was located with `desk.py quote`.

## Deterministic Forensic Verification

Rows scanned: 32 F statistics appear in the cached text. Of these, 27 have integer degrees of freedom and were recomputed. Five have corrected, mixed-model, or unadjusted repeated-measures degrees of freedom (F(117,2184), F(3.8,154.9), F(10.25,1886), F(69,689), F(2,232)). Those five were not recomputed because the correction method is not stated.

Counted checks: 22, each run as an `nhst` kernel check with test type F, the printed statistic, the printed p operator and precision, and the printed degrees of freedom. The 22 counted checks are chk-1 through chk-22 in proof.json, and the examination inventory maps each one to its place in the paper.

Not counted, because the printed p does not reproduce at its printed precision and the significance decision at alpha 0.05 is unchanged:

- CA3 ANOVA, F(3,16) = 0.46, printed p = 0.72. Recomputed p = 0.7141. The miss is 0.0009, below 0.2 point.
- LTP 0–10 min, F(3,24) = 4.536, printed p < 0.01. Recomputed p = 0.0118. The miss is 0.18 point.
- DG ANOVA, F(3,12) = 1.262, printed p = 0.24. Recomputed p = 0.331. No integer df pair with df1 from 1 to 7 and df2 from 1 to 399 gives a p within 0.005 of 0.24.
- Y-maze entries, F(3,8) = 2.271, printed p = 0.09. Recomputed p = 0.157. The printed p matches F(3,df2) for df2 from 80 to 98, for example 0.086 at df2 = 86. The text also reports F(3,86) for Y-maze alternation. A truncated degrees-of-freedom value is the likely explanation.
- PPF two-way RM ANOVA, F(3,81) = 0.386, p = 0.76. This is the same tuple as row U, repeated within one sentence. It is counted once.

Near-threshold rows: F(3,31) = 4.566 (printed p = 0.009; recomputed 0.0092) sits near the 0.01 boundary. F(3,15) = 2.9 (printed 0.07; recomputed 0.0695) sits near a rounding edge. Both are consistent at printed precision.

Automated panel-similarity leads: the image pass returned four pairs. The two pairs in Figure 1 (I/V plots and trace panels), the Figure 4 pair (Y-maze and object recognition), and a cross-figure pair (Figure 1b bar chart and Figure 3 fEPSP bar chart) were compared visually at crop scale. The compared panels differ in axis ranges, plotted values, and error bars. No duplication was established, and the pairs are not counted.

Sibling-split rule: no subgroup, weighted-mean, or conservation checks were run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the path from printed F and degrees of freedom to a recomputed p, compared with the printed p at its printed precision. Each counted row passes when the recomputed p rounds to the printed value (or lies below the printed bound). For the three uncounted rows that miss, the printed value would have to change to reproduce the recomputed value. For CA3 the printed value would need to be 0.71, for LTP 0–10 min the printed bound would need to be 0.012 or higher, and for DG the printed value would need to be 0.33. The Y-maze row would reproduce at df2 = 86 (0.086, printed 0.09). These values are derived, not asserted as errors.

The recomputed values come from the F survival function with the printed degrees of freedom. No value in this report is read off a figure image.

## Falsification Checks & Alternative Explanations

Benign alternatives were considered for each uncounted miss. For the DG row, no integer df pair reproduces 0.24. For the LTP row, a p below 0.01 at F = 4.536 requires df2 of about 30 or more. The paper states df2 = 24, so a different df would have to be undisclosed. For the Y-maze row, the printed df2 appears truncated. The text reports F(3,86) for the same test family, so that explanation is the most direct.

Repeated tuples: the input/output and PPF statistics share an identical tuple within one sentence. Repeated tuples of this kind are not treated as independent tests, so the second is not counted.

Two statistics share the degrees of freedom (3,92). The main-text object recognition discrimination ratio gives F = 1.476, p = 0.23. A supplementary-legend object recognition statistic gives F = 0.754, p = 0.52. The legend does not say which measure it reports, so both are counted as separate statistics and the pairing is unresolved.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN is limited to 22 ANOVA F statistics recomputed from printed degrees of freedom and printed p values. Raw animal-level data were not available. The corrected and mixed-model statistics, and the corrections used, were not recomputed. The eight supplementary files were not parsed, and the abstract was not extracted for recomputation. Figures were not reviewed at pixel level, and the four automated image leads were not established as duplications. The verdict does not address experimental design, sample independence, or the biological interpretation of the reported effects.
