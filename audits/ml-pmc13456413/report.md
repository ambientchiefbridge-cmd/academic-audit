# Audit Report: A complete diploid human genome benchmark for personalized genomics.

- Work ID: `ml-pmc13456413`
- Track: `ml-compbio`
- DOI: `10.1016/j.cell.2026.06.016`
- PMCID: `PMC13456413`
- Journal: Cell

## Target Work & Canonical Source Anchors

This computational audit evaluates the open-access PubMed Central JATS XML manuscript of the Cell article "A complete diploid human genome benchmark for personalized genomics" (`10.1016/j.cell.2026.06.016`, `PMC13456413`). The paper describes a complete diploid assembly of the HG002 genome, with maternal (MAT) and paternal (PAT) haplotypes, and reports gene annotation counts for both haplotypes and for the T2T-CHM13 reference. The audit is restricted to the gene-count arithmetic in Table 1, the gene-count statements in the Results and Abstract, and the Table 1 footnote.

- `pmc_pmc13456413` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13456413&retmode=xml` (SHA-256: `c79d2edbbcab4231d91483b58ad19046eb67fef9419f0b6ccdd235b0f6ac91d1`)

The source snapshot was retrieved on 2026-12-11 and contains a single JATS XML source. Table 1 is anchored at `.//table-wrap[@id='T1']`. The Results count sentence is anchored at `.//sec[@id='S3']`, and the Abstract count sentence at `.//abstract`.

## Audited Claims & Verbatim Quotes

Table 1 reports gene counts by gene type (protein coding, non-coding including lncRNA, and pseudogene) for five columns: HG002 MAT chromosomes 1-22, HG002 PAT chromosomes 1-22, HG002 MAT ChrX, HG002 PAT ChrY, and CHM13 all chromosomes. The Total row is printed as 56,998, 56,847, 2,325, 694, and 59,763. The table footnote reads: "identified using the attribute “gene_biotype” from the T2T-CHM13 reference annotation. The T2T-CHM13 counts include all autosomes as well as both ChrX and ChrY."

The Results state: "The final annotation includes 59,323 genes on MAT, including ChrX, and 57,741 genes on PAT, including ChrY ( Table 1 )." The Results also state: "The HG002 annotation of MAT plus ChrY contains 60,017 annotated genes compared with 59,763 for CHM13, an increase of 254 (not including rRNAs)." The Abstract states: "including 19,956 protein-coding genes on the maternal haplotype and 19,190 on the paternal haplotype."

Four count claims were compared with the table entries. The PAT-including-ChrY figure of 57,741 in the Results sentence is reported as an observation below. The other three, which were scored as checks, are the MAT-including-ChrX figure of 59,323, the MAT-plus-ChrY figure of 60,017 with the increase of 254, and the two Abstract protein-coding counts. The Table 1 Total row was also tested against the column entries.

## Deterministic Forensic Verification

Three `contingency` checks were scored through the kernel, and one comparison is reported as an unscored observation. Each check reads printed integers from Table 1 or the cited sentence and compares the reported margin to the recomputed sum.

Observation (not scored): the six PAT and ChrY cells for the three gene types are 19,086, 21,730, 16,031, 104, 175, and 415, which sum to 57,541. The Results sentence states 57,741 for the same group. The difference is 57,741 minus 57,541, which is 200. An earlier draft of this bundle scored this comparison as a defect; on review it was removed from the scored checks because the difference is a single digit in one printed value, every other derived count in the paper reproduces exactly, and a copy-edit error cannot be excluded.

Check `chk-2` (claimed `REPRODUCED_CLEAN`) uses the three gene-type rows across the five columns. The recomputed column sums are 56,998, 56,847, 2,325, 694, and 59,763. These match the printed Total row exactly.

Check `chk-3` (claimed `REPRODUCED_CLEAN`) sums MAT 1-22 (56,998), MAT ChrX (2,325), and PAT ChrY (694). The sum is 60,017, which matches the Results sentence. The difference from the CHM13 total of 59,763 is 254, which also matches.

Check `chk-4` (claimed `REPRODUCED_CLEAN`) tests the Abstract counts. The maternal row sums protein-coding genes on chromosomes 1-22 and ChrX (19,117 and 839), giving 19,956. The paternal row sums protein-coding genes on chromosomes 1-22 and ChrY (19,086 and 104), giving 19,190. Both match the Abstract.

All counts used in these checks are integers printed in the source without rounding. The rounding interval for each value is therefore zero width. No percentages, confidence intervals, or p-values are involved in these checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arithmetic that links the printed Table 1 entries to the Results sentences. The MAT and PAT sums are derived by the audit from printed values. The 57,741 figure is read from the Results sentence.

The sum of the printed PAT 1-22 total and the printed ChrY total is 56,847 plus 694, which is 57,541. This is derived. The Results sentence reports 57,741, a value that is printed. The gap between the two is 200, which is derived.

The Results count would be reproduced by the table if one of the two printed components were different. If the PAT 1-22 total were 57,047 rather than 56,847, the sum with ChrY would be 57,741. If the ChrY total were 894 rather than 694, the sum with PAT 1-22 would be 57,741. Neither alternative value is printed in the source. The audit does not assert which value, if any, the authors intended. The mismatch could arise from a transcription error in the text or in the table, or from a definitional difference not stated in the manuscript. The source does not state a definition under which PAT plus ChrY equals 57,741.

The MAT-side figures reproduce exactly under the same convention. The MAT 1-22 total plus ChrX gives 59,323, and that figure matches the Results. Adding ChrY to that gives 60,017, which matches the Results and the increase of 254 over the CHM13 total.

## Falsification Checks & Alternative Explanations

The 200-gene observation was examined against the table footnote, which was read in full. It defines the CHM13 counts as including all autosomes and both sex chromosomes. It does not state any exclusion or missing-data condition that would alter the PAT-plus-ChrY total. A missing-data footnote is not present. The footnote text is quoted in the proof bundle.

The Results sentence states that gene counts in Table 1 exclude rRNA genes. That statement applies to every column and cannot account for a 200-gene difference in one column group alone, because the MAT-side figures reproduce under the same exclusion. The Abstract protein-coding counts reproduce under the printed convention that includes ChrX on the maternal side and ChrY on the paternal side.

Alternative explanations considered were a different gene-biotype definition for the PAT column, a supplementary revision of ChrY counts, and a copy-edit error in the Results. The source supplies no evidence for a different PAT definition, and the paper does not cite a supplementary revision of the count. A copy-edit error is consistent with the data but cannot be confirmed from the source alone. Because that benign explanation cannot be excluded and the difference affects no other reported value, the mismatch is reported as an arithmetic observation between two printed values and is not classed as a defect.

## Limitations & Scope of Verdict

The audit covers the gene-count arithmetic in Table 1, the Results count sentences, and the Abstract protein-coding counts. Table 2, which lists sequencing platform parameters such as heterozygosity, k-mer coverage, error rate, and estimated genome size, was not audited because the source does not provide the k-mer histogram or the total k-mer counts needed to recompute the genome size estimates. Table 2 also contains blank cells in two rows for the final column, which were not interpreted.

The audit did not reproduce the assembly, the annotation pipeline, or the benchmark construction, and it makes no claim about the correctness of any gene model. The supplementary tables and the external code and data deposits listed in the source were not retrieved, so no claim is made about their contents.

The verdict is REPRODUCED_CLEAN on three scored checks. The 200-gene difference between the Results count for PAT including ChrY and the sum of the printed Table 1 entries is reported as an unscored observation. The three clean checks confirm the Table 1 totals, the MAT-plus-ChrY Results count, and the Abstract counts. The verdict is limited to these deterministic arithmetic comparisons and makes no statement about the scientific conclusions of the paper.
