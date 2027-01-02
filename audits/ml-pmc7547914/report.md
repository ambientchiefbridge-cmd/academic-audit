# Audit Report: Mapping and characterization of structural variation in 17,795 human genomes.

- Work ID: `ml-pmc7547914`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-020-2371-0`
- PMCID: `PMC7547914`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7547914` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7547914&retmode=xml` (SHA-256: `b06e6f197dcbde9f9ccbf711bcdfe2dfb1ca16d4924553bad25e53eff52aaa52`)

The paper is a resource article that maps structural variants (SV, 50 bp or longer) in 17,795 deeply sequenced genomes from two callsets. The B37 callset covers 8,426 samples aligned to GRCh37, and the B38 callset covers 23,175 samples aligned to GRCh38. The Results state that 26,347 distinct samples form the union of the two callsets, and that 17,795 of them are permitted for aggregate release. The audit used only the JATS XML full text. The supplementary files, the supplementary tables and the deposited site-frequency data were not retrieved, so all checks are limited to counts and figures printed in the main text, the Methods and Extended Data Table 1.

## Audited Claims & Verbatim Quotes

The sample-flow statements in the Methods and the sample totals in Extended Data Table 1 were audited. The quotations below are taken from the cached JATS text.

- Results: "Of the 26,347 distinct samples in the union of the two callsets" and "from 8,426 samples sequenced at the McDonnell Genome Institute".
- Results: "from 23,175 samples sequenced at four CCDG sites".
- Methods, Build 37: "This callset was constructed starting from a set of 8,455 individuals", "17 such samples were removed", "Nine samples with retracted consents, and two hydatidiform mole samples were removed from the callset", and "Nine samples were removed in this way".
- Methods, Build 38: "Per-sample calling was performed on 23,547 samples", "We removed 213 samples where variant counts", "to create a single set of variants for the entire set of 23,331 remaining samples", "These QC filters removed a total of 120 additional samples", and "Finally, we removed 64 samples that were identified as duplicates or twins".
- Extended Data Table 1, ancestry block: "AFR 3683 5501 6170", "AMR 698 4165 4136", "EAS 65 929 972", "FE 2898 1207 2884", "NFE 682 9588 10254", "Not Specified 105 428 436", "Other 123 751 777", "PI 110 87 110", "SAS 62 519 558".
- Extended Data Table 1, ethnicity and continent blocks: "Hispanic 586 2829 2829", "Non-Hispanic 3758 8022 10559", "Not Specified 4082 12324 12959", "North American 4641 18563 19800" and the other continent rows.

Every quotation above was checked against the cached source text and matches it verbatim, with spacing as flattened from the JATS XML.

## Deterministic Forensic Verification

Five kernel checks were run and all five failed. Each is sealed as a finding with the same printed numbers in its locators.

1. Extended Data Table 1, ancestry block, Combined column (`supplement_conservation`, denominator conservation). The nine combined rows sum to 26,297 (6,170 + 4,136 + 972 + 2,884 + 10,254 + 436 + 777 + 110 + 558). The Results state 26,347 distinct samples in the union. The gap is 50 samples, which is 0.19% of the union. Printed values: 26,347 (Results), 26,297 (computed from the rows).
2. Build 37 sample flow (`supplement_conservation`). Starting set 8,455; retained 8,426; printed removals 17 (per-sample QC), 11 (nine with retracted consents plus two hydatidiform moles) and 9 (count screen). The retained and removed parts sum to 8,463, which is 8 more than the starting set. The two worded counts cannot be bound to digits, so the check was run without input bindings as permitted for this check type.
3. Build 38 per-sample QC (`claim_consistency`, flow). Called samples 23,547; removed 213; remaining 23,331. The parts sum to 23,544, which is 3 fewer than the printed total.
4. Build 38 large-callset QC (`claim_consistency`, flow). Remaining 23,331; removed 120 (QC) and 64 (duplicates or twins); final 23,175. The parts sum to 23,359, which is 28 more than the remaining pool of 23,331.
5. African share in the Results (`contingency`). The text states that "The final ancestry composition includes 24% African, 16% Latino, 11% Finnish, 39% non-Finnish European, and 9% other diverse samples" and cites Extended Data Table 1. The Combined column prints 6,170 AFR samples, and the Results state 26,347 distinct samples. 6,170 / 26,347 = 23.42%, which rounds to 23, not 24. The gap is 0.58 points against a half unit of 0.5 (tier 3, does not affect the headline).

Rows run by hand and passed, not sealed: the ethnicity Combined column (2,829 + 10,559 + 12,959 = 26,347), the continent Combined column (26,347), the Build 37 and Build 38 columns of the ancestry, ethnicity and continent blocks (8,426 and 23,175 each), and the 17,795 arithmetic (14,623 + 3,172). The rare-SV allele counts 9,416 + 26,337 + 7,012 = 42,765 and the three shares 63%, 19.8% and 17.2% summing to 100.0% also reproduce. These passing rows are recorded for comparison and were not sealed.

Ancestry percentages recomputed by hand: the shares in the Results (24% African, 16% Latino, 11% Finnish, 39% non-Finnish European, 9% other diverse) were recomputed on the 26,347 Combined denominator. The values are 23.42%, 15.70%, 10.95%, 38.92% and 9.17%. The other four figures round from the Combined column, so that column is the base of the sentence, and only the African figure fails (check 5). The ancestry rows' own sum, 26,297, gives 23.46% and also rounds to 23. The Build 38 column gives 23.74% African but 17.97% Latino, and the Build 37 column gives 43.71% African, so neither build column fits the sentence.

A further pattern in Extended Data Table 1 is unsealed because no kernel mode tests a subset bound. The Combined column counts the union of the two callsets, yet three Combined cells are smaller than one of their build columns: AMR 4,136 against 4,165 in Build 38, FE 2,884 against 2,898 in Build 37, and European 2,971 against 2,985 in Build 37. A union cannot be smaller than one of its parts unless some samples carry different labels in the two callsets, and the paper does not say whether that happened.

Neither the estimates that depend on figures or supplementary tables (validation rates, sensitivity, false discovery rate, per-genome SV means, gene-burden and impact-score means) nor the 12-sample gap between 23,559 individuals and 23,547 called samples could be recomputed from the main text, so they are unsealed for lack of printed inputs.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lists the four sealed sample-count sums with their printed values. For each sum, the counterfactual value is the total that the printed parts would need to reach. For the ancestry block, the Combined column would need 50 more samples, spread across rows that the paper does not itemise. For the Build 37 flow, the starting set would need 8 more samples, or the removals would need 8 fewer. For the Build 38 per-sample step, the remaining pool would need to be 23,334 rather than 23,331 if the 213 removal is correct, or the total 23,547 would need to be 23,544. For the Build 38 large-callset step, the final callset would need to be 23,147 if the 120 and 64 removals are correct, which is 28 below the printed 23,175.

Sensitivity: the gaps are 50, 8, 3 and 28 samples. These are counts taken directly from printed numbers. Nothing was adjusted for rounding, because the sample counts are exact integers. The Build 38 large-callset gap would close if 28 of the 64 duplicate or twin samples had already been removed by the 120 QC removals. It would also close if only 36 of the 64 belonged to this pool, which is possible because the Methods say the 64 were "identified as duplicates or twins in a larger set of data". The Methods describe the steps sequentially, say "we removed 64 samples", and state neither reading, so the sealed check assumes 64 disjoint removals from the pool. The ancestry gap would close only if 50 samples had no ancestry row, and the paper prints a Not Specified row already; that explanation is not stated. No benign rounding explains any of the four count gaps. For the African share, a count of 6,192 or more on 26,347 would be needed to print 24%, which is 22 more than the printed 6,170.

## Falsification Checks & Alternative Explanations

Every sealed check was rerun with its stated assumption. The alternatives considered and the reason each does not clear the check are as follows.

- Ancestry Combined column: the union could be computed on a different sample set. The Results give 26,347 for the union, and the ethnicity and continent Combined columns both sum to that figure exactly, so the ancestry column is the outlier. The ancestry block is exhaustive because it includes a Not Specified row. No footnote in Extended Data Table 1 gives an exclusion.
- Build 37 flow: the wording "starting from a set of 8,455 individuals" and the sequential removals imply disjoint parts. The two worded counts (11 and 9) are used only as printed words and are not bound to digits. No sentence in the Methods explains the 8-sample excess.
- Build 38 per-sample flow: the paper does not describe any other removal between 23,547 and 23,331. The 23,559 individuals figure and the 23,547 called figure differ by 12, which is not stated as a removal and was not used.
- Build 38 large-callset flow: the 120 and 64 removals are assumed to be taken from the 23,331 pool without overlap. If 28 duplicate or twin samples were among the QC removals, the check would close. The Methods do not say so, so the overlap is not assumed. The phrase "in a larger set of data" leaves open that some of the 64 were outside the pool, but the paper prints no count for that.
- African share: the sentence gives no denominator of its own, but it cites Extended Data Table 1. Both candidate totals for the Combined column (26,347 and 26,297) round to 23%, and the other four shares in the sentence match the Combined column.

No tolerance, footnote, degree-of-freedom or correction explanation applies, because these are counts and one share of a printed count rather than tested statistics. The two remaining Methods figures used in the dosage section, 14,623 and 3,172, sum to 17,795 as printed.

## Limitations & Scope of Verdict

The verdict covers only the printed counts in the cached main text, Methods and Extended Data Table 1. Supplementary Files 1 and 2, the supplementary tables and the deposited site-frequency data were not retrieved, so any sample-level reconciliation in them was not examined. The sealed rows do not show that the analysed sample sets behind the headline estimates differ from the printed totals; that is why the headline impact is recorded as unclear. The validation, sensitivity and burden estimates were not sealed because their underlying tables are not printed in the main text. The verdict makes no statement about the biological interpretation of the structural variants.
