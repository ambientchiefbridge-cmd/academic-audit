# Audit Report: Developmental and genetic regulation of the human cortex transcriptome illuminate schizophrenia pathogenesis.

- Work ID: `ml-pmc6438700`
- Track: `ml-compbio`
- DOI: `10.1038/s41593-018-0197-y`
- PMCID: `PMC6438700`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc6438700` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6438700&retmode=xml` (SHA-256: `eb554eeee284ae1d0159449d7f885e2056d8beb9d2fe5d904cc611025e7c9122`)

The paper reports polyA+ RNA-sequencing of prefrontal cortex from 495 individuals, including 175 patients with schizophrenia, so 320 controls by subtraction. The eQTL analysis uses 412 post-adolescent subjects. The case-control differential expression analysis uses 351 adult samples (196 controls and 155 cases). The replication set from the CommonMind Consortium is described as 159 patients and 172 controls. The JATS XML was the only source used. The supplementary tables (S1 to S13), the figure image files, and the linked eQTL database were not retrieved, so any statistic that depends on them is not tested here.

## Audited Claims & Verbatim Quotes

The audit tested the percentages in the Results text that print both a count and its denominator, together with the Table 1 and Table 2 counts they refer to. Five percentage rows were run. Each is quoted from the cached XML section S2.

- Row 1: "51 risk SNP signals (of 106 tested, 48.1%, Table S8 )". Table 2 prints 106 for "# SNPs Tested" and 51 for "# SNP eQTLs" under SCZD GWAS, FDR<1%.
- Row 2: "found eQTL evidence for 8988 variants (37.9%) at FDR < 0.01", with 23,704 printed as the common NHGRI catalog SNP count and as "# SNPs Tested" in Table 2.
- Row 3: "(68.1%, 1415 of 2078 present)" for GWAS traits represented among the eQTL variants.
- Row 4: "(N=45,239, 94.2%), and the majority of these showed eQTL associations to exons belonging to a single transcript isoform (N=30,283, 66.9%)". The 94.2% row was not sealed because its denominator is not printed.
- Row 5: "using qSVA, 40.1% of differentially expressed genes at FDR < 5% (N=75/183) replicate in CMC data."

## Deterministic Forensic Verification

Five percentage rows were run with the contingency kernel. Four reproduce from their printed counts and denominators (48.1%, 37.9%, 68.1%, 66.9%). One does not (row 5), and it is sealed as a FINDING_CONFIRMED with headline_finding_impact does_not_affect_headline. Its severity tier is tier2_table_arithmetic, because a gap of 0.88 percentage points is too large to be a rounding difference. The kernel reports the exact values as 48.11%, 37.92%, 68.09%, 66.94% and 40.98%.

Row 5 is the only kernel failure. The paper prints 40.1% for 75 of 183 genes. The count and denominator together give 75/183 = 40.98%, which rounds to 41.0% at one decimal. The printed value lies 0.88 percentage points below the exact value, about 18 half-units at one decimal. The printed 40.1% is reproduced by 75/187 = 40.11%. A denominator of 187 would close the gap with one digit changed (183 to 187). Across denominators from 60 to 300, only 187 reproduces 40.1% with a count of 75. With the printed denominator of 183, no nearby count reproduces 40.1% (73/183 = 39.9%, 74/183 = 40.4%).

Count-only sums were checked by hand and are not counted as checks. The kernel does not treat them as substantive. They agree as follows. The 320 controls equal 495 minus 175. The 351 differential expression samples equal 196 plus 155. The 238 conditionally independent eQTLs equal the sum of their five feature classes (35, 73, 9, 55, 66). The 1,244 genome-wide FDR-significant pairs equal the sum of their five classes (83, 553, 49, 192, 367). The five Table 1 Bonferroni eQTL counts sum to 9,315,382, which matches the text's "9.3M".

The odds ratio of 2.54 in the eQTL and developmental-isoform comparison follows from the printed 44.0% and 23.6% (OR = 2.54), but the group sizes behind those percentages are not printed, so it was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single denominator change. The replication sentence prints the count 75 and the denominator 183, and the percentage 40.1 is not the percentage those two numbers give. If the denominator is 187, the printed percentage follows exactly. No rounding or truncation convention gives 40.1 from 75/183, since the exact value is 40.98. The only benign alternative that was tested is a different denominator, and only 187 closes the gap.

## Falsification Checks & Alternative Explanations

Rows 1 to 4 each reproduce within the printed precision (the kernel tolerance is half a unit of the last printed decimal). The overall verdict is FINDING_CONFIRMED because of row 5.

Four items were examined and not sealed:

1. Row 4's 94.2% (N=45,239). The denominator behind 94.2% is not printed. The implied total lies between 47,999 and 48,049. That value is not stated anywhere in the paper, so the row is not testable here.
2. The 33.6% replication rate at FDR<10% (237 genes). The denominator is not printed. The implied denominator is 705 or 706, and the paper does not state which.
3. Table 3 and the locus counts in the text. Table 3 lists 34 distinct locus numbers. The text gives 18 single-gene loci plus 15 two-gene loci, which totals 33. The table yields 18 single-gene loci and 14 two-gene loci when entries such as AC-prefixed identifiers are counted as genes, plus two intergenic-only loci (52 and 63). Whether the paper counts intergenic-only loci or lncRNA identifiers as genes is not stated, so the difference is not deterministic.
4. The text names ZSCAN23 downstream of rs1233578, and Table 3 lists ZSCAN26 for the same SNP. This is a gene-name difference that no kernel check tests, so it is reported without a verdict.

The proportion of unannotated features in Table 1 (for example 50.7% for transcripts at FDR<1%) and the 56.1% of expressed regions described as strictly exonic in the Results are different populations, so they were not compared.

## Limitations & Scope of Verdict

The audit covers the main-text tables and the printed percentages in the Results. It does not cover the supplementary tables, which were not retrieved. The verdict is a neutral statement about one printed replication denominator, and it does not address the paper's biological conclusions. The 40.1% replication rate is one supporting statistic for the RNA-quality adjustment, and the eQTL and developmental-isoform findings do not depend on it. With 41.0% in its place, the contrast the text draws with the 11.0% rate under the earlier adjustment would be slightly larger. Gate-level verification was run on the sealed bundle, and the checks are listed in proof.json.
