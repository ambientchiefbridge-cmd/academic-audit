# Audit Report: Genome-wide identification and phenotypic characterization of seizure-associated copy number variations in 741,075 individuals.

- Work ID: `ml-pmc10359300`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-023-39539-6`
- PMCID: `PMC10359300`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc10359300` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10359300&retmode=xml` (SHA-256: `d3f39bd037269f05d88d1dc5a4ff88c008e2a3791454d6250bdb3f6d1b251e69`)

The paper reports a genome-wide meta-analysis of copy number variants (CNVs) in 26,699 individuals with epilepsy or seizures and 492,324 population controls, identifying 25 loci at genome-wide significance. It then reports phenome-wide associations in a Phenomic cohort of 10,880 individuals with non-acquired epilepsy. The audit used the JATS full text of the article. In that source, Tables 1 and 2 are embedded image files with no cell text, so their values were not available. Supplementary Data 1 to 4 and the supplementary figures are not in the source and were not retrieved. The Table 3 cell values are machine-readable and were used in full.

## Audited Claims & Verbatim Quotes

The sealed checks use these passages, each taken with the quotation tool from the cached source:

1. Results, new loci: "identified CNVs (22/25, 88%) represent new genome-wide significant loci for seizures, with 10/22 (59%) loci previously implicated in neurological and psychiatric disorders, 6/22 (23%) specifically in epilepsy by studies" (checks chk-1 and chk-2).
2. Results, new loci: "2/22 (9%) reported in individuals without neurological or psychiatric disorders, and 4/22 (18%) not previously reported regions." (check chk-3).
3. Results, Phenomic cohort: "15q11.2 ( N = 56, 0.52%, eyelid myoclonia and absence seizures)" with the denominator "comprising 10,880 individuals with non-acquired epilepsy and deep phenotypic data" (check chk-4).
4. Results, Phenomic cohort: "N = 498 / 4.6% carried one credible interval, N = 64 / 0.6% carried 2-5 credible intervals" (check chk-5).
5. Introduction: "a meta-analysis of GWAS studies comprising 26,699 individuals with diagnosed epilepsy or seizures and 492,324 controls" against the Table 1 caption: "the genome-wide CNV meta-analysis in 25,345 individuals with seizures and 492,324 controls" (check chk-6).
6. Abstract: "Using genetic data from additional 248,751 individuals with 23 neuropsychiatric phenotypes" against the Results: "in an additional 238,161 individuals with neuropsychiatric disorders" (check chk-7).
7. Discussion: "We identified 25 novel loci with genome-wide significance for seizure disorders" against the Abstract: "25 genome-wide significant loci, 22 of which are novel for seizure disorders" (check chk-8).

## Deterministic Forensic Verification

Eight checks were sealed: six failing (chk-1, chk-2, chk-4, chk-6, chk-7, chk-8) and two passing (chk-3, chk-5). The checks were run with contingency and matched-claim kernels. Other printed values were recomputed with scipy 1.18.1 where the printed precision allows, as described below.

Results, new loci: four count-percentage pairs over a stated total of 22. Two fail. 10/22 is 45.5% against a printed 59%, and 6/22 is 27.3% against a printed 23%. The two passing pairs are 2/22 (9.1%) and 4/22 (18.2%).

Phenomic cohort: fourteen count-percentage pairs over the stated denominator of 10,880. Thirteen reproduce at printed precision. The exception is 56 carriers printed as 0.52%, which computes to 0.515% and rounds to 0.51% (check chk-4). The pairs 498 (4.6%) and 64 (0.6%) pass (check chk-5). The other pairs are 562 (5.2%), 114 (1.0%), 25 (0.23%), 17 (0.16%), 4 (0.037%), 46 (0.42%), 114 (1.05%), 42 (0.39%), 24 (0.22%), 6 (0.055%) and 8 (0.074%).

Table 3: all 19 rows were recomputed. The printed proportions of carriers and the relative risks match at printed precision in all 19 rows. The raw P-values match two-sided Fisher exact tests computed from the printed 2x2 counts in all 19 rows. Odds ratios were recomputed as exact conditional estimates with 95% intervals. Fourteen of the 17 finite point estimates match, and all 17 finite lower limits match. Three point estimates do not match (93.8, 69.1 and 81.5, computed as 93.7, 69.2 and 81.6). Four upper limits do not match (482, 3540, 471 and 18.4, computed as 477.1, 3640.7, 472.7 and 18.35). The paper names R's fisher.test for these tests. R is not available in this environment, so these seven figures are listed as unsealed rather than as findings. The three Fisher p checks that would have been sealed could not be bound, because the non-carrier totals are printed with thousands separators and the derived complement counts cannot be expressed from them. The minP-adjusted P-values (column 7) need the simulation described in the Online Methods, and they were not recomputed.

Matched count (chk-6): the Introduction gives 26,699 individuals, and the Table 1 caption gives 25,345 for the same genome-wide meta-analysis of individuals with seizures against 492,324 controls. Neither passage gives a quality-control step that would reduce the count. The Abstract's 10,590 plus 16,109 sums to 26,699. The effective sample size is printed as 101,302. Computed as 4/(1/26,699 + 1/492,324), it is 101,302.3, so the Introduction figure reproduces it.

Matched count (chk-7): the Abstract gives 248,751 additional individuals with 23 neuropsychiatric phenotypes, and the Results give 238,161 additional individuals for the same pleiotropy analysis. The Introduction also gives 238,161. The gap is 10,590, which is the number of seizure cases that the Abstract already lists separately.

Matched count (chk-8): the Discussion says 25 novel loci were identified and then adds the three previously reported loci. The Abstract and Results give 25 loci in total, of which 22 are new.

Unsealed items, with the reason for each: the abstract's "six CNVs" is not sealed, because the paper prints no count of loci for Table 3 to compare with it. The table lists associations at five distinct CNV loci and the text also discusses a sixth locus (1p36.33 [2.02-2.49 Mb]) with no Table 3 row. The Discussion's "16 of 25" previously implicated loci is not sealed, because the Results' categories sum to 19 or 16 depending on whether the three loci with prior genome-wide support are counted, and the paper does not say which. The statement that "about two thirds (60%)" of CNVs are highly pleiotropic, the median odds ratio of 11, and the 36% neurodevelopmental figure all rely on Table 1, which is an image in the source. The 622 nominally significant associations rely on Supplementary Data 3, which is not in the source. The binomial 95% intervals in the Figure 3 legend are no wider than 1.9%; the recomputed maximum width at p = 0.5 is 1.88%, which matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The computed counterfactuals are these. For chk-1, a printed 59% with a denominator of 22 requires a count between 12.87 and 13.09 (58.5% to 59.5%), so the count is 13. A printed 23% requires a count between 4.95 and 5.17, so the count is 5. Using the printed counts 13, 5, 2 and 4 would give a total of 24, not 22. The printed counts 10 and 6 give 45.5% and 27.3%. For chk-2, a printed 23% is reproduced by 5 of 22 (22.7%), not by 6 (27.3%).

For chk-4, a printed 0.52% with a denominator of 10,880 requires a count between 56.03 and 57.12 (0.515% to 0.525%). The only integer in that range is 57, which gives 0.524%. The printed count of 56 gives 0.515%, which is just outside the rounding interval.

For chk-6, the effective sample size is 101,302.3 with 26,699 cases and 96,416.4 with 25,345 cases. The printed value of 101,302 therefore corresponds to the Introduction count.

For chk-7, 248,751 minus 10,590 is 238,161, the Results figure. For chk-8, 25 loci minus the 3 with earlier genome-wide support is 22, the Abstract figure.

The rounding sensitivity of the Table 3 odds ratios is not sealed. The three point estimates that differ from the printed value at printed precision are about 0.09 to 0.13 units from it. The corresponding upper limits differ by up to 2.8%.

## Falsification Checks & Alternative Explanations

For chk-1 and chk-2, the denominator of 22 is stated in the text as the new-locus total (22/25). Scanning whole-number denominators from 1 to 199, 10 gives 59% only at 17 (58.8%), and 6 gives 23% only at 26 (23.1%). Neither denominator is stated, and neither reproduces the other printed shares. Category overlap would not rescue the figures either. If one locus could belong to two categories, the counts could exceed 22, but the printed 59% still fails for a count of 10 under any denominator the paper states.

For chk-4, the Phenomic denominator of 10,880 is stated, and the other percentages in the same paragraph reproduce with it. The rounding convention does not matter, because 0.5147% is not near a tie. The only benign explanation within the paper's own figures is a one-digit change in the count to 57.

For chk-6, a quality-control subset of 25,345 cases is not described anywhere in the text, so it cannot be treated as a documented alternative. The Neff value, which is printed in the Introduction, reproduces only with 26,699. The check is therefore classed as a claim mismatch between two stated sample sizes, not as a documented subset.

For chk-7, the Methods describe the full aggregated dataset as 248,751 individuals with at least one of 24 disorders, including 10,590 with seizures. That explains where the Abstract figure comes from. It does not reconcile the Abstract, which counts the 10,590 separately and calls the 248,751 additional.

For chk-8, the Discussion figure could be read as the total number of loci. The next sentence adds the three earlier loci to it, which rules that reading out.

For chk-3 and chk-5, the printed percentages reproduce at their printed decimals, so no falsification was needed.

The seven unsealed Table 3 odds-ratio figures could have a benign explanation in the estimator used by R's fisher.test for sparse, extreme tables. That explanation is plausible, but it cannot be tested here without R, so these seven figures are recorded as untested, with the computed values and limits shown above.

## Limitations & Scope of Verdict

This audit covers the JATS full text in the cache. Tables 1 and 2 are image files, so the 25 loci, their odds ratios and confidence intervals, and the credible intervals were not checked. The supplementary data files, including the 622 nominal associations and the minP-adjusted values, are not in the source. The verdict is FINDING_CONFIRMED, and it rests on six failing checks (two percentage mismatches in the new-locus sentence, one rounding-level percentage in the Phenomic cohort, one case-count mismatch between the Introduction and the Table 1 caption, one count mismatch between the Abstract and the Results, and one novel-locus count mismatch between the Discussion and the Abstract). The headline_finding_impact is does_not_affect_headline for the three percentage checks, chk-7 and chk-8, and unclear for the chk-6 sample-size check. The chk-6 check could affect the Table 1 odds ratios, which were not retrievable. None of the sealed failures bears on whether the 25 loci reach genome-wide significance, because that analysis is not reproducible from the source. The verdict does not address the biological interpretation of any locus or the clinical claims about pleiotropy.
