# Audit Report: Microbiota Supplementation with Bifidobacterium and Lactobacillus Modifies the Preterm Infant Gut Microbiota and Metabolome: An Observational Study

- Work ID: `nutr-pmc7453906`
- Track: `nutrition-epi`
- DOI: `10.1016/j.xcrm.2020.100077`
- PMCID: `PMC7453906`
- Journal: Cell Reports Medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7453906 (SHA-256 `9a823363267729f106879cb5cdacb52eaf03583c75cf0d35a45f368d79b5f19f`). The study is an observational longitudinal comparison of 101 preterm infants given a combined Bifidobacterium and Lactobacillus supplement (Bif/Lacto group) and 133 non-supplemented preterm infants (control group) from four neonatal units. The main text reports 16S rRNA gene profiling of 592 fecal samples and 1H NMR metabolic profiling of 157 fecal samples. The 13 supplementary files listed for this article were not retrieved, so the supplementary tables (including the sample-size table cited in the text) were not checked. Only the main text, its figure legends and the cached JATS XML were used.

## Audited Claims & Verbatim Quotes

The audit covers the printed sample sizes that bear on each other. Verbatim quotes, each confirmed against the cached XML, are these.

1. Methods, NMR subset: "A subset of 157 paired fecal samples (75 from Bif/Lacto group, and 81 from Control group)".
2. Results, NMR subset: "metabolomes of a subset of fecal samples (75 from Bif/Lacto group, and 81 from control group; all time points; n = 157)".
3. Figure 5 legend, metabolite panels: "For metabolite data (N = 0-9 days (control: n = 17, Bif/Lacto: n = 18); 10-29 days (control: n = 23, Bif/Lacto: n = 21); 30-49 days (control: n = 22, Bif/Lacto: n = 23); 50-99 days (control: n = 13, Bif/Lacto: n = 11))".
4. Results, 16S profiling: "16S rRNA gene profiling was used to determine the fecal bacterial composition (n = 592)".
5. Methods, 16S subsampling: "which removed 63 samples with fewer than 20,000 reads".
6. Figure 2 legend, sequencing plots: "For all plots: 0-9 days (control: n = 110, Bif/Lacto: n = 64); 10-29 days (control: n = 109, Bif/Lacto: n = 100); 30-49 days (control: n = 57, Bif/Lacto: n = 48); 50-99 days (control: n = 33, Bif/Lacto: n = 41)".

7. Methods, sampling windows: "Time points of sample collection for this study included 0-9 days, 10-29 days, 30-49 days, 50-99 days". The four legend windows are therefore the whole sampling schedule.

Other printed sample sizes were also read: fecal pH "in a subset of infants (n = 74)", with a pH legend that lists sample counts of 35 (control) and 30 (Bif/Lacto); and the percentages 70% (Bif/Lacto, exclusive breast milk), 51% and 27% (control, mixed breast milk and donor milk, and exclusive breast milk) and 76% (control, exclusively breastfed or donor milk) with no denominator in the main text.

## Deterministic Forensic Verification

Five count-conservation rows were run with the supplement_conservation kernel, using integer samples and no rounding tolerance. Each of the five fails, and each is sealed as a FINDING_CONFIRMED check (chk-1 to chk-5). The sibling sweep was run for the metabolite table on both of its printed partitions (group and time point) and for the sequencing legend on both of its printed partitions; each failing partition is listed below.

- R1, NMR group split: 75 + 81 = 156 against the printed 157 (gap -1). Sealed as chk-1. A change of one digit (76 + 81 or 75 + 82) would close the gap.
- R2, NMR time-point cells: 17 + 23 + 22 + 13 = 75 (control) and 18 + 21 + 23 + 11 = 73 (Bif/Lacto), total 148 against the printed 157 (gap -9). Sealed as chk-2.
- R3, control NMR cells against the control total: 75 against 81 (gap -6). Sealed as chk-3.
- R4, Bif/Lacto NMR cells against the Bif/Lacto total: 73 against 75 (gap -2). Sealed as chk-4.
- R5, 16S: 592 printed, 63 removed, leaving 529. The eight plotted cells sum to 110 + 64 + 109 + 100 + 57 + 48 + 33 + 41 = 562, which is 33 above 529. Without the removal the gap is 30 (562 against 592). The paper does not say whether 592 was counted before or after the removal. Sealed as chk-5 with the printed 63 as the declared exclusion, and the failure holds under either reading.

Rows run: 5 conservation rows, all failing and sealed. Further printed values were checked by hand and are not sealed, as listed in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count rows are integer comparisons, so the kernel tolerance is zero and any difference is a failure. The values that would reproduce each printed total are computed as follows. For R1, the group parts would need to sum to 157, which one digit change achieves. For R2, the eight time-point cells would need to sum to 157, nine more samples than printed. For R3 and R4, the control cells would need 81 and the Bif/Lacto cells 75, six and two more samples than printed. For R5, the plotted cells (562) would need to equal 529 after removal, or the printed total would need to be 625 (562 + 63) if the removal were not subtracted.

Derived values. The printed counts are from the text and legends. Sums, gaps and the 625 figure were computed from them. No value in this report was read off a figure image.

Percentage bounds, derived from the control denominator of 133 printed in the Abstract and Methods: 51% lies between 67.17 and 68.50, which admits only 68; 27% lies between 35.25 and 36.58, which admits only 36; 76% lies between 100.42 and 101.75, which admits only 101. The two control categories (68 + 36 = 104, or 78.2%) therefore do not reproduce the printed 76% if they are disjoint.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives the paper leaves open. None of them clears the check.

- Subgroup denominator explained by a footnote. The NMR legend and the Results sentence print the same group and time labels, with no footnote explaining a different denominator. The 16S legend says "For all plots" and gives no footnote for a smaller base.
- Missing data or exclusions. The paper prints one exclusion, the 63 low-read samples removed before 16S analysis. It states that NMR samples were "chosen pragmatically based on remaining sample quantity" but gives no count. Because no NMR exclusion is printed, the declared value of 0 was used, and no exclusion count was inferred from the sums.
- Samples without a time-point label. The Results sentence states "all time points", and the Methods define the same four windows as the sampling schedule, so a missing time label is not the paper's stated rule. The check stands on that wording.
- Unstated sample definition. The NMR legend and the 16S legend both label their counts as samples, as does the text (157 fecal samples; 592 fecal samples), so the definitions match.

Items that were not sealed, with the reason for each:

- Fecal pH: the text gives n = 74 infants, while the pH legend gives sample counts summing to 65 (35 control, 30 Bif/Lacto). The text counts infants and the legend counts samples, and the paper does not state that they are the same unit, so the rows are not sealed. If the 74 were samples, the legend would fall 9 short. The Methods give a third figure, 39 samples from each group (78 in total), which also differs from the 65 in the legend. The legend may omit samples with a missing value, so this is not sealed.
- Control breast-milk categories: 51% (mixed breast milk and donor milk) and 27% (exclusive breast milk) sum to 78%, against the printed 76% for "exclusively breastfed or received donor breast milk". Both categories are printed without counts, and Table S1 was not retrieved, so the category membership and denominator are not confirmed. Not sealed.
- Figure 3 and Figure 4 Bif/Lacto counts by days after supplementation: Figure 3 gives 97, 45 and 38 for the 10-29, 30-49 and 50-99 day windows, and Figure 4 gives 97, 46 and 39 for the same windows. The figures measure different variables (genus-level Bifidobacterium and species-level B. bifidum), and the paper does not state why the counts differ by one. Not sealed.
- B. bifidum panel (Figure 4A) control counts of 62, 70, 38 and 22 against the sequencing legend counts of 110, 109, 57 and 33: the paper gives no rule for the subset. Not sealed.
- Infants per window: the Methods give 55, 83, 48 and 39 Bif/Lacto and 93, 99, 53 and 32 control infants with samples after normalization (502 in total). The Figure 2 legend counts samples (562), and an infant can give more than one sample, so the two sets are not the same unit. Not sealed.
- Figure 3D antibiotic split: 3 + 44 = 47 at 30-49 days and 3 + 37 = 40 at 50-99 days, against 48 and 41 Bif/Lacto samples in the Figure 2 legend. Missing antibiotic records would explain a difference of one, and the paper does not say. Not sealed.
- PERMANOVA values (R2 of 8.2%, 12%, 15% and 12%, each p < 0.01) and the OPLS-DA p values: no test statistic or degrees of freedom are printed for these, so no kernel can test them. Not sealed.
- Fecal pH means (5.5, SD 0.7, and 7.0, SD 0.5): no test statistic or per-group n is printed in the main text, and Table S9 was not retrieved. Not sealed.

## Limitations & Scope of Verdict

The verdict covers only the printed sample counts in the main text and figure legends. It concerns internal consistency of those counts. It does not test the microbiome or metabolome results, the reported significance tests, or the study's conclusions. The raw sequence archive (ENA accession PRJEB31653) was not retrieved, and the supplementary tables were not retrieved, so any reconciliation that depends on them remains open. The five sealed rows describe counts that do not reconcile as printed. The paper may contain a clarifying statement in material not retrieved, such as a supplementary note on sample handling. The FINDING_CONFIRMED verdict is provisional until those materials are examined. Severity is tier 2 (table arithmetic), and the headline impact is recorded as not affecting the headline claim, because the sample conflicts do not change the direction of the reported comparisons.
