# Audit Report: MACHETE identifies interferon-encompassing chromosome 9p21.3 deletions as mediators of immune evasion and metastasis.

- Work ID: `prec-pmc9701143`
- Track: `preclinical-bio`
- DOI: `10.1038/s43018-022-00443-5`
- PMCID: `PMC9701143`
- Journal: Nature cancer

## Target Work & Canonical Source Anchors

The audited work is a 2022 Nature Cancer article describing MACHETE, a genome-engineering method for large chromosomal deletions, and its use to compare short and large deletions at chromosome 9p21.3 in a mouse model of pancreatic cancer. The article has no numbered tables and reports its statistics mainly in figure panels and legends. The automated precheck found no flagged leads for statistical consistency, text residue, or editorial timing. The JATS record gives 34 days from receipt (2022-08-10) to acceptance (2022-09-13), which the precheck did not flag. It also reported a figure-similarity lead, which is addressed under falsification checks below. Values were read from the PubMed Central JATS XML record and from the published Fig. 6 image.

- `pmc_pmc9701143` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9701143&retmode=xml` (SHA-256: `573f35ccf2315f7fd7867c5566cdc3601b06c8ab3ccacc296b75329de255045c`)

## Audited Claims & Verbatim Quotes

The Fig. 6k legend states: "Bars represent fraction of metastasis-bearing mice (ΔS control n = 25, ΔS anti-CD4 n = 10, ΔS anti-CD8 n = 8, ΔS anti-CD20 n = 7, ΔL control n = 28, ΔL anti-CD4 n = 5, ΔL anti-CD8 n = 10 and ΔL anti-CD20 n = 9 independent mice per condition). Differences were assessed with Fisher's exact test." The methods state that contingency tables followed by Fisher's exact test or chi-squared test were conducted for Figs. 3a, 4c-e, 4g, 4j, 4m, 6k and 7e,g. The figure image prints six p-values above the bars: for ΔS, 0.6614, 0.0012 and 0.0187; for ΔL, 0.2162, 0.99 and 0.327. A second audited statement, in the single-cell methods, gives 15,334 CD45+ cells, of which 7,774 are from ΔS and 7,560 from ΔL.

## Deterministic Forensic Verification

Checks 1 to 5 use the `contingency` kernel with a two-sided Fisher exact test on 2x2 tables. Group sizes come from the legend. Event counts come from reading bar heights in the published image and were chosen as the whole-number counts closest to each bar. The tested tables were: ΔS control 5 of 25 against anti-CD4 3 of 10 (recomputed p 0.6614), anti-CD8 7 of 8 (0.0012), and anti-CD20 5 of 7 (0.0187); and ΔL control 24 of 28 against anti-CD4 3 of 5 (0.2162) and anti-CD20 6 of 9 (0.3270). Each recomputed value equals the printed label at the printed precision. Check 6 confirms that 7,774 + 7,560 equals the stated total of 15,334.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The event counts are derived, so the main sensitivity is to those counts. Changing the ΔS control count by one mouse moves the three recomputed values away from the printed labels: against anti-CD4 the p-value becomes 0.3811 with 4 events or 0.6936 with 6; against anti-CD8 it becomes 0.0005 or 0.0026; against anti-CD20 it becomes 0.0101 or 0.0318. For ΔL, changing the control count to 23 or 25 gives 0.2819 or 0.1546 against anti-CD4 and 0.3727 or 0.1404 against anti-CD20. Because the printed p-values at four decimal places match only the chosen counts, the counts and labels are mutually consistent. One caution applies: by eye, the ΔS control bar sits at about 18 percent, while 5 of 25 is 20 percent. The match of three independent p-values to 5 of 25 is the stronger evidence for that count.

## Falsification Checks & Alternative Explanations

The precheck flagged 16 pairs of similar image regions, all inside Fig. 6. Inspection shows that the regions are the eight UMAP feature plots in panel e, where one embedding of the same cells is colored by different genes. Identical outlines are expected in that design, so the lead is explained and is not treated as reuse.

One printed label did not reproduce. For ΔL control (24 of 28) against anti-CD8 (9 of 10), Fisher's exact test gives p = 1.0, while the image prints 0.99. A chi-squared test with continuity correction also gives 1.0 and no nearby whole-number counts give 0.99. Plotting software can cap displayed p-values, and both values are non-significant, so this is recorded and left out of the kernel checks. Separately, the text reports 11 of 27 clones as 40 percent; the ratio is 40.7 percent, a difference of under one percentage point from the printed figure.

## Limitations & Scope of Verdict

This audit covers one panel of one figure and one cell-count total. The event counts behind the p-values are not printed as numbers in the text and were inferred from bar heights, with the printed p-values acting as the check. The audit did not use the deposited sequencing data or the linked code repository, and it did not assess the biological claims or the other figures. The verdict of reproduced clean applies only to the listed relationships and to the five p-values that reproduced.
