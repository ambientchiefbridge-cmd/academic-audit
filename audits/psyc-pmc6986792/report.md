# Audit Report: Cannabinoid exposure and altered DNA methylation in rat and human sperm.

- Work ID: `psyc-pmc6986792`
- Track: `psych-behavior`
- DOI: `10.1080/15592294.2018.1554521`
- PMCID: `PMC6986792`
- Journal: Epigenetics

## Target Work & Canonical Source Anchors

- `pmc_pmc6986792` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6986792&retmode=xml` (SHA-256: `646c8c7705364744693a8cbca244fb452703e7c53c88d13bc977b7cb26d65240`)

The study compares sperm DNA methylation measured by reduced representation bisulfite sequencing in 24 men (12 cannabis users and 12 non-users, per the Methods) and in rats dosed orally with THC (vehicle n = 9, THC n = 8, per the Methods). The paper was published online in 2018. Two tables are present: Table 1 (participant characteristics, with group means, standard deviations and p-values) and Table 2 (KEGG pathways enriched with differentially methylated genes, with fold-enrichment, FDR and gene lists for human and rat). The human Table 2 block is the basis for the two sealed checks.

## Audited Claims & Verbatim Quotes

The two sealed checks compare a fold-enrichment value printed in the Results text with the same value printed in Table 2. The results-text quote for ascorbate and aldarate metabolism is "(4.8-fold enrichment; 11 genes, Bonferroni p = 0.010)". The Table 2 value for the same pathway is "4.7235", with the 11-gene list. The results-text quote for the Hippo signaling pathway is "(2.3-fold enrichment; 29 genes, Bonferroni p = 0.013)". The Table 2 value for that pathway is "2.2267", with the 29-gene list. Both quotes were extracted with `desk.py quote` and passed Gate A.

A third quoted claim was the sperm-concentration comparison, "t = -2.4; p < 0.05", from the Results text. Its inputs are the Table 1 means and standard deviations. A further quoted row is the race percentage, "58.3" and "75", from Table 1. These two rows were recomputed but not sealed, for the reasons given in the verification section.

## Deterministic Forensic Verification

Run summary: 2 rows sealed (both below). Rows run and not sealed: 11 Table 1 rows with printed means and SDs (10 labelled NS, plus sperm concentration), 1 race-percentage row, 2 THC rows (not testable), and 3 Table 2 text-table fold comparisons that fall inside tolerance. Table 2 gene counts were also counted for the five pathways named in the text; one differs.

Sealed rows (`claim_consistency`, mode `matched`, FINDING_CONFIRMED, tier2): (1) ascorbate and aldarate fold-enrichment, text 4.8 (one decimal) against Table 2 4.7235 (four decimals). The admissible text interval is [4.75, 4.85) and the table interval is [4.72345, 4.72355]; the intervals do not overlap, and the combined half-unit tolerance used by the kernel is 0.05005, against an observed gap of 0.0765. (2) Hippo signaling fold-enrichment, text 2.3 against Table 2 2.2267. The table interval is [2.22665, 2.22675] and the text interval is [2.25, 2.35); the observed gap is 0.0733, above the 0.05005 tolerance. Both rows bind the same pathway, the same gene count and the same analysis, as the matched-context fields state.

Derived recomputations that were run and not sealed. Table 1 has 14 data rows. Of these, 11 report a mean and standard deviation for both groups. Ten of them are labelled NS, and the pooled-variance t from the printed values (n = 12 per group) with two-tailed p above 0.05 is consistent with that label for: age t = 1.80 (p above 0.05), height t = 0.60, weight t = 0.79, IQ t = -0.15, abstinence duration t = 0.98, interval to analysis t = 1.33, volume t = 0.38, percent motile t = 0.10, percent normal morphology t = 0.18, and pH t = 0.00. The test used by the paper for Table 1 is not stated, so these are derived values, and Welch's test would differ slightly. The sperm-concentration row is the closest to a threshold. The printed means (58.1 and 96.3) and standard deviations (26.5 and 49.7) give a derived |t| of 2.349 (pooled, df = 22). Rounding the three values gives a range of |t| from 2.340 to 2.358 across the rounding corners. The printed t of -2.4 requires a true |t| in [2.35, 2.45), which overlaps the derived range, so it is inside rounding tolerance and was not sealed. At the point estimate, two-tailed p is about 0.028 (df = 22), consistent with the printed p < 0.05.

Race percentages: 58.3 equals 7 of 12 and 75.0 equals 9 of 12, so both reproduce with n = 12 per group. The row passes, and it was not sealed because it adds little evidence on its own. The two THC rows (unadjusted and creatinine-adjusted) cannot be recomputed deterministically: the control SD is 0.0, the test is not stated, and the creatinine-adjusted user n is not given (the Results mention one user without creatinine data). Both are reported here as not testable.

Table 2 fold-enrichment values were checked against the text for all five pathway claims. Three values match within tolerance (human Pathways in cancer 1.7 against 1.6816; rat Hippo 3.6 against 3.5721; rat Pathways in cancer 2.3 against 2.3425). The two mismatches are the sealed rows. The DAVID background size is not printed, so fold-enrichment cannot be recomputed from first principles. The gene lists in the table were counted directly. The counts match the text for human Ascorbate (11) and Hippo (29) and for rat Hippo (17) and Pathways in cancer (29). They do not match for human Pathways in cancer: the text gives 55 genes and the table lists 57 distinct symbols. The table prints no count, and the kernel accepts only printed numbers, so this difference is reported here and could not be sealed. The table also lists UGT genes, which it assigns to ascorbate and porphyrin metabolism, under Glutamatergic synapse, and glutamate-receptor genes (GRIN1, GRIK4, GRM4) under Retinol metabolism, which suggests that those two row labels are exchanged. No kernel check tests a pathway label.

Other observations not sealed. The Results text describes the Bonferroni-adjusted p-values for pathways, while Table 2 labels its p-values FDR; these are different adjustments and are not comparable, so no check was run. The Abstract says DNA methylation differed by at least 10% at 3,979 CpG sites, while the Data analyses section gives 6,640 sites meeting the p and 10% criteria and 3,979 after the 5,000 bp upstream window. The difference is explained by that window, so it was not sealed. The rat sample size is given as n = 9 vehicle and n = 8 THC in Methods, while the power statement refers to n = 8 per group; the power sentence describes the planned size, so this is treated as a planned-versus-actual description, not a discrepancy. The human Table 1 p-value for THC (p < 0.01) cannot be tested because the control group has zero variance. No conservation checks were sealed, so no sibling-split comparison was required.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed comparisons. Both values are printed in the paper. The gaps (0.0765 and 0.0733) are derived from those printed values. Neither difference is produced by rounding under the kernel's half-unit rule.

Counterfactual: the matched value that would reproduce the text is the table value rounded to one decimal, which is 4.7 for ascorbate and 2.2 for Hippo; neither matches the text (4.8 and 2.3). The value that would reproduce the text exactly, under the same table arithmetic, is a fold-enrichment of 4.8 for ascorbate (interval [4.75, 4.85)) and 2.3 for Hippo (interval [2.25, 2.35)). Both lie outside the table intervals.

Implied background ratios, derived from the printed gene counts and fold values. Ascorbate: 11/2077 divided by 4.7235 gives 0.0011212 (table); divided by 4.8 gives 0.0011034 (text). Hippo: 29/2077 divided by 2.2267 gives 0.0062705 (table); divided by 2.3 gives 0.0060706 (text). These show the size of the background mismatch that the text values would imply. The paper does not state a background size, so the implied values cannot be checked against a published denominator.

Sensitivity to the headline: the pathways named and the other three fold values match. Both sealed differences are in the text-reported fold values, and the headline finding is carried by the pathway enrichment itself, so headline_finding_impact is recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

For each sealed row the required falsification fields were run. matched_context: both values refer to the same pathway, the same human DAVID analysis, the same gene count, and the same unadjusted enrichment. alternative_explanation_checked: (a) rounding of the table value to one decimal would reduce its printed precision and does not test a different analysis, so it is not counted as a benign alternative; (b) an alternative background size would produce different fold values, but none is printed, so no alternative can be rerun from the paper; (c) the text and table could come from two DAVID runs, but the paper describes one analysis, and no second run is printed. A benign rerun could only clear a row if a printed rounding rule or a stated alternative denominator accounted for the gap, and neither applies here.

The sperm-concentration row was checked under pooled and Welch assumptions. Under the pooled test the point estimate is 2.349 with df = 22, and under Welch the t is the same with df about 16.8. The printed t of -2.4 is inside the rounding corners in both cases, so no alternative test assumption is needed to explain it.

The race percentages have no conflicting alternatives: 7 of 12 and 9 of 12 reproduce the printed 58.3 and 75.0 exactly.

Items reported but not sealed, with reasons: the Abstract's 3,979-site wording (explained by the stated window filter), the rat sample size wording (planned versus actual), the Bonferroni versus FDR labelling (different adjustments), and the THC zero-variance p-values (not testable).

## Limitations & Scope of Verdict

This audit covers the JATS XML of the article as retrieved on 2026-12-24 (SHA-256 above). Supplementary material was not available in the cached source: Figure S1 (the sperm-concentration plot), Figure S2 and S3, and Table S1 and S2 were not reviewed, so the paper's claims that rely on them are outside this audit. Figure 2 panels (pyrosequencing and regression plots, including the one-tailed Welch and F-test p-values cited for panels b to d) are image-only and were not read; no value from a figure was used in any sealed row.

Every number used in a sealed row is printed in the article: the two Table 2 fold values and the two text values. Every other number above is either printed (the Table 1 means, standard deviations and percentages; the t of -2.4) or derived from printed values as stated in the text. The derived values are the pooled t values for Table 1, the rounding interval bounds, the implied background ratios and the gene count checks. None of the derived values is a claim the paper makes.

The verdict is limited to what the printed tables and text support. The two sealed rows show that two fold-enrichment values in the Results text differ from Table 2 by more than rounding. They do not show how the difference arose, and this audit makes no claim about intent. The pathway conclusions and the headline finding are not altered by these differences as printed. The audit did not test the RRBS methylation data, the pyrosequencing validation, or the correlation analyses, because no printed table reports them in a form the kernel can recompute.
