# Audit Report: Detectable clonal mosaicism and its relationship to aging and cancer

- Work ID: `nutr-pmc3372921`
- Track: `nutrition-epi`
- DOI: `10.1038/ng.2270`
- PMCID: `PMC3372921`
- Journal: Nature Genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc3372921` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3372921&retmode=xml` (SHA-256: `d6ca894bb926e5c6468524947676946c3932c8b7f6fd2e46765ee0655ce47c61`)

The paper (Jacobs et al., 2012) reports mosaic autosomal abnormalities larger than 2 Mb detected in SNP-array data from 13 cancer genome-wide association studies. The Abstract and Results cite 31,717 cancer cases and 26,136 cancer-free controls, 57,853 individuals in total, and 681 mosaic segments on 641 autosomal chromosomes in 517 individuals. Table 1 classifies events by type and location, Table 2 gives counts by first cancer site with hematological cancers shown separately, and Table 3 lists recurrent events. The JATS full text was the only source used. The supplementary tables and figures were not downloaded, and Figure 3 was not checked.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 event-type and location percentages and sums, the overall mosaic frequency given in the Results and Abstract, the cancer-free frequency of 0.74%, the subgroup of 43 individuals with hematological cancers whose DNA predates diagnosis, the case total of 31,717, the 8,470 individuals excluded from the sex analysis, and the cancer odds ratio, printed as 1.27 in the Results and 1.25 in the Abstract. The Results also state that copy-neutral LOH accounts for 48.2% of events, gains for 15.1% and losses for 34.8%, that 18.7% of events span the whole chromosome, and that 31.5% are interstitial. Each of these was tested directly against the Table 1 total row.

The verbatim quotations are stored with each check in the proof file, with their XML locations. They are not reproduced in this report.

## Deterministic Forensic Verification

The verification ran 13 checks. Seven reproduced clean: the main odds ratio of 1.27 against its interval of 1.05 to 1.52, the Table 1 total-row percentages, the whole-chromosome and interstitial shares, the cancer-free frequency of 0.74% (194 of 26,136), the Table 3 totals (225 plus 456 equals 681), and the Table 1 location rows and event-type columns (both sum to 641). Six produced sealed findings, each a printed-number inconsistency:

1. The Results give an overall mosaic frequency of 0.87%. The printed 517 individuals over the 57,853 tested give 0.89%, which is the value the Abstract prints.
2. The Results give a 1.8% share for events that span the centromere or are complex. Those are 4 plus 8, or 12 of 641, which is 1.87% and rounds to 1.9%. 
3. The Results describe 43 individuals with hematological cancers whose DNA predates diagnosis. Table 2 gives 8 mosaic and 34 non-mosaic individuals in that category, which total 42. Its own frequency column reads 19.05%, which is 8 of 42.
4. The Results report 31,717 cancer cases. The sex analysis divides the cases into 23,093 that were kept and 8,470 that were excluded, which total 31,563, 154 fewer.
5. The Results say the 8,470 excluded individuals had leukemia, lymphoma, multiple myeloma, or cancers of the breast, endometrium, ovary, testis or prostate. The Table 2 rows for those cancers total 8,585, which is 115 more.
6. The Abstract gives an odds ratio of 1.25 (p = 0.016) for mosaicism in solid tumors. The Results give 1.27 (p = 0.012) for non-hematological cancers.

Separately, all 65 frequency cells in Table 2 were recomputed from the printed counts. Each reproduces at two decimals, and every row sums correctly. These recalculations are reported here but are not sealed as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

For the first finding, 517 over 57,853 is 0.894%. A printed value of 0.87% would need a denominator between about 59,086 and 59,769. The value 0.87% reproduces only as 498 over 57,201, which divides the mosaic individuals by the non-mosaic count. Table 2's own frequency column uses 498 over 57,699, which gives 0.86%. The choice of denominator does not touch the cancer association.

For the second finding, a printed 1.8% would need a denominator between about 649 and 685 for those 12 events. Table 1 prints 641. Adding the two rounded table shares, 0.6 and 1.2, gives 1.8, which is a possible source. The difference is a rounding matter.

For the third finding, 8 over 43 is 18.6%, while the table prints 19.05%. Reaching 43 would need one more likely-untreated individual that no printed row contains. The lymphoma and myeloma likely-untreated cells are both zero, so the printed rows already account for every likely-untreated individual in that category.

For the fourth and fifth findings, the five solid-tumor rows named in the sentence total exactly 8,470, so the printed count leaves out the 115 hematological cases (19 mosaic and 96 non-mosaic) that the sentence names. Correcting that count to 8,585 raises the case total to 31,678, which is still 39 below 31,717. The two findings therefore share part of one cause. The Table 2 case rows also total 31,678. The table does not state that its rows cover every case, so the 39-person difference was not tested as a separate table check.

For the sixth finding, rounding of two values with two decimals allows a gap of 0.01, and the printed gap is 0.02. Both values lie inside the printed interval, so the direction and the significance statement are the same with either.

## Falsification Checks & Alternative Explanations

Each finding was tested against the explanations the paper itself offers. The Table 2 footnote defines the overall total as cancer-free individuals plus non-hematological cancers, and it states that hematological cancers are shown separately. That footnote explains why the 498 overall mosaic count excludes the 19 hematological cases. It does not explain the case-count differences, because no unknown-site or exclusion row is printed. The sex analysis uses all 26,136 controls and states no exclusion for missing data.

For the 43-individual subgroup, the text describes DNA collected at least a year before diagnosis, while Table 2 uses the wider category of DNA collected before or at diagnosis and before treatment. The text group could therefore be smaller than the table group but not larger. The text also cites the table for its 20% and 22% frequencies, which are the table cells 4 of 20 and 4 of 18. No printed row contributes an individual beyond the 8 and 34 already counted, so the category total is 42. For the 1.8% share, the span-centromere count (4) and the complex count (8) sum to 12. The Results separately call 1.9% of chromosomes complex because they carry more than one type of event; that is the mixed column of Table 1, also 12 chromosomes but a different set, so the two sentences do not conflict.

For the odds ratios, the Abstract names no separate model, and the companion estimate for untreated cases (1.45, p = 0.0005) is the same in both places. An unreported model could explain the gap, and "solid tumors" could in principle be narrower than "non-hematological cancers", but the paper describes neither.

## Limitations & Scope of Verdict

The verdict covers the JATS text and the three tables only. Supplementary tables and figures were not downloaded, so confounder models, age analyses and the Figure 3 frequencies were not checked.

Two other odds ratios could not be reproduced from the printed counts and are left unsealed. The odds ratio of 35.4 for hematological cancers (CI 14.7 to 76.6, Fisher p = 3.8e-11) gives about 31.5 from the Table 2 counts for the likely-untreated group (8 of 34 against 194 of 25,942), and its p-value is not reproducible from those counts. The chromosome 14 odds ratio of 3.32 (1.42 to 9.00) depends on individual-level data that are not printed; event-level counts from Table 3 give about 2.1, a different unit. The verification has no check that derives a ratio from counts. Other intervals were checked by hand for containment only, because no standard errors are printed. The Abstract's solid-tumour frequency of 0.97% also does not reproduce: 304 of 31,563 is 0.963%, and Table 2 prints 0.96%. Dividing by the 31,259 non-mosaic cases gives 0.973%, the same pattern as the 0.87% finding. It is reported here and not sealed, because its denominator is a sum of two printed cells that the verification could not bind as an input, and the two printed percentages alone differ by exactly the rounding allowance.

The mechanism diagram is in `diagrams/mechanism.svg`.
