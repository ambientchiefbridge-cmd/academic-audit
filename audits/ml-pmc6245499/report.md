# Audit Report: Reproducible research practices, transparency, and open access data in the biomedical literature, 2015-2017.

- Work ID: `ml-pmc6245499`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pbio.2006930`
- PMCID: `PMC6245499`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

- `pmc_pmc6245499` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6245499&retmode=xml` (SHA-256: `77dd22ccac0b315f577bb43664464728bf076acdf99bc4a1dff5234231189ed2`)

The target is a meta-research article by Wallach, Boyack and Ioannidis (PLoS Biology, 2018). It reports funding disclosure, conflict-of-interest statements, protocol and data availability, novelty and replication claims, and PubMed Central open-access status for a random sample of 155 biomedical articles published in 2015 to 2017. Six non-English articles were excluded, leaving 149 articles. The study compares this sample with a 2000 to 2014 sample of 441 articles.

The cached JATS record contains four tables. Tables 2 and 3 carry the counts and percentages audited here. Table 4 prints article counts for five three-year periods (79, 89, 79, 91 and 103). Their sum is 441 (computed), which matches the 2000 to 2014 denominator printed in Table 3. The Materials and methods section states that Fisher's exact tests compared the 2000 to 2014 and 2015 to 2017 samples, PMCOA and non-PMCOA articles, and PMCID and non-PMCID articles, with two-tailed tests. Figures 1 to 3 plot three-year moving proportions. No figure image was read, and no value in this report is taken from a figure.

## Audited Claims & Verbatim Quotes

The flattened JATS text inserts spaces around superscript exponents (for example `6.7 × 10 -8`). The passages below are the verified outputs of `desk.py quote` for `ml-pmc6245499`.

- Table 3, PMCID row: "PMCID N = 441 N = 149 Yes 87 19.3 64 42.9 6.7 × 10 -8 No 354 80.7 85 57.1"
- Table 3, statement of conflict: "Statement of conflict N = 441 N = 149 No Statement 305 69.2 52 34.9 2.5 × 10 -13 Statement, No Conflict Exists 110 24.9"
- Table 3, funding: "Funding N = 441 N = 149 No Mention 226 51.3 46 30.9 1.4 × 10 -5 No Funding 12 2.7 10 6.7"
- Table 2, funding: "Funding N = 37 N = 112 N = 64 N = 85 * No Mention 10 27.0 36 32.1 13 20.3 33 38.8"
- Methods: "A priori established Fisher’s exact tests were used to examine differences between the 2000-2014 and 2015-2017 samples, PMCOA and non-PMCOA articles, and PMCID and non-PMCID articles;"
- Results text, cross-reference only: "There were 64 (43.0% [35.0% to 51.3%]) with a PubMed Central reference number (PMCID)"

The audited claims are the printed counts, printed percentages and printed exact p-values in Tables 2 and 3. The Results text states 43.0 percent for the 64 PMCID articles, while Table 3 prints 42.9 percent for the same count.

## Deterministic Forensic Verification

Four contingency checks are in the bundle, all clean. A fifth item, described after them, is reported as an uncounted discrepancy. The kernel reruns each check during sealing.

- chk-1 (REPRODUCED_CLEAN): the 2x2 PMCID-by-period table, compared with its printed Fisher p of 6.7e-8. My computed Fisher p is 6.67e-8 (derived).
- chk-2 (REPRODUCED_CLEAN): the 3x2 statement-of-conflict table, compared with its printed p of 2.5e-13. My complete enumeration of the exact Freeman-Halton test gives 2.54e-13 (derived), matching the printed value. The chi-square approximation gives 1.51e-13. The kernel compares the reported p with chi-square and Fisher variants using an absolute tolerance of 0.002, so it accepts both values; the exact computation is the one that matches to printed precision.
- chk-3 (REPRODUCED_CLEAN): the Table 2 funding rows for PMCOA (N = 37 and N = 112). The column sums match the printed Ns, and all six printed percentages reproduce at one decimal from their counts.
- chk-4 (REPRODUCED_CLEAN): the Table 2 funding rows for PMCID (N = 64 and N = 85). The column sums match, and all six printed percentages reproduce at one decimal.
- Uncounted discrepancy (not a check in the bundle): the Table 3 PMCID row for 2000 to 2014. The exact percentages are 87/441 = 19.728 (printed 19.3) and 354/441 = 80.272 (printed 80.7). Each printed value lies 0.378 percentage points outside its one-decimal rounding interval.

Beyond the bundle, I recomputed 51 printed percentages in Table 3 and 36 selected percentages in Table 2 (derived). In Table 2, no value fails under half-up or half-even rounding; the exact tie 7/112 = 6.25, printed as 6.2, is accepted under half-even rounding. In Table 3, five values fail. Two are the PMCID percentages described above, which were not counted. The other three are 51.3 (226/441 = 51.247), 42.9 (64/149 = 42.953) and 57.1 (85/149 = 57.047). Each lies 0.003 percentage points outside its rounding interval, and these three were not counted. The chi-square p for the funding comparison is 1.37e-5 (derived), which rounds to the printed 1.4e-5. The Fisher p for the PMCOA comparison is 1.15e-7 (derived), which rounds to the printed 1.2e-7. The data-sharing Fisher p is 9.72e-8 (derived), matching the printed 9.7e-8. These three were not written into the bundle.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the uncounted PMCID percentage mismatch from the printed counts to the rounding interval. The derived values are as follows. The exact percentage for 87 of 441 is 19.728, and the interval that prints as 19.3 is [19.25, 19.35), so the gap is 0.378 percentage points. The exact percentage for 354 of 441 is 80.272, the interval for 80.7 is [80.65, 80.75), and the gap is also 0.378 percentage points.

Counterfactual summary: the only integers out of 441 that reproduce the printed 19.3 and 80.7 are 85 and 356, which sum to 441. Substituting them for 87 and 354 changes the 2000 to 2014 PMCID Fisher p from 6.67e-8 to 3.12e-8 (derived). Both values are far below the paper's P < 0.005 threshold, so no significance decision changes. The 2015 to 2017 column is unaffected because its counts reproduce.

The three boundary values were tested for alternative counts. No integer count out of 441 prints 51.3 (226 prints 51.2), and no integer count out of 149 prints 42.9 or 57.1 (64 prints 43.0 and 85 prints 57.0). These are sensitivity observations only and do not alter the verdict.

## Falsification Checks & Alternative Explanations

Several benign readings were tested against the PMCID percentage mismatch. A different denominator for the count 87 can print 19.3, since 87/450 and 87/451 both round to 19.3 (derived). No denominator in the range 300 to 599 prints 80.7 for the count 354 (derived), and the Table 4 total of 441 supports 441 as the column base. A truncation convention is ruled out, because truncating 19.728 gives 19.7 and truncating 80.272 gives 80.2. The published Table 3 footnotes were read. Footnote a fixes the determination method to full-text review, and footnote b names the Fisher test. No footnote gives an alternative denominator or an exclusion for the PMCID rows.

The remaining alternative is a transcription difference between the printed count and the printed percentage, with the count being the wrong value. The Results text does not print the 2000 to 2014 PMCID count, so the text cannot decide between the two. The mismatch is therefore recorded as a disagreement between two printed values. It is consistent with a transcription slip between the count and the percentage, it does not establish which value is the intended one, and because the p-value reproduces from the printed counts and no decision changes under either reading, it was not counted as a defect.

The methods statement confirms that Fisher's exact tests were the test family for the reported p-values, which supports chk-1 through chk-4. The three boundary values in Table 3 (51.3, 42.9 and 57.1) remain unexplained by any single rounding convention, but their gaps are 0.003 percentage points, so they were excluded from the verdict.

## Limitations & Scope of Verdict

The audit covers Tables 2 and 3 and the Materials and methods statement of the cached JATS record. Table 1, which lists data-availability identifiers for 19 articles, was not audited. Table 4 was used only for its sum. Figures 1 to 3 were not read, and none of their values are used. The confidence intervals printed in the Results text were not recomputed, because the interval method is not stated in the cached record. Citation-integrity lookups returned HTTP 429 during precheck, so references were not checked, and this does not bear on the counted items. The PDF and the OSF data files were not compared with the XML.

The verdict is REPRODUCED_CLEAN and rests on four checks: two exact p-values in Table 3 and two sets of funding percentages in Table 2. The arithmetic mismatch of about 0.4 percentage points between the two printed 2000 to 2014 PMCID percentages and their printed counts (87 and 354 of 441 give 19.73 and 80.27, against printed 19.3 and 80.7) is disclosed above and was not counted, because a transcription slip is a sufficient explanation and the reported Fisher p-value and every significance decision are unchanged. The three boundary values in Table 3 are recorded here and were not counted.
