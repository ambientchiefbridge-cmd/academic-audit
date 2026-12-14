# Forensic Verification Report: Induced abortion among female students in higher education institutions in Ethiopia (PMC9858066)

## Target Work & Canonical Source Anchors

We audited Bereket Kefale, Yitayish Damtie, Mastewal Arefaynie, Melaku Yalew, Bezawit Adane, Tenagnework Dilnesa, Segenet Zewdie, Yitbarek Wasihun, and Metadel Adane (2023), "Induced abortion among female students in higher education institutions in Ethiopia: A systematic review and meta-analysis," PLoS ONE (DOI: 10.1371/journal.pone.0280084; PMCID: PMC9858066; published 2023-01-20). The overall 10-study DerSimonian-Laird random-effects prevalence matches the reported 8.64% (95% CI: 5.94 to 11.33; I2 = 92.8%), and all eight subgroup pooled estimates reproduce from the Figure 2 study estimates. However, Table 1 and Table 2 contain three deterministic participant-count conservation errors.

Canonical evidence bytes are pinned by SHA-256 across repeat fetches:

- Target article JATS XML (PMC9858066): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9858066&retmode=xml (sha256: 03c8e689c6857e65bcc405e065171098e9e36e22c9b87a7d6c859c05e9c04326).
- Included primary study Muche et al. (2021) OA PDF (DOI: 10.69614/ejrh.v13i4.509): https://ejrh.org/index.php/ejrh/article/download/509/170 (sha256: e14be237e423f276419c9d917c33df12c8f84b796271e0a5378a94385363cd3f).
- Included primary study Gelaye et al. (2014) JATS XML (PMC3983888): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3983888&retmode=xml (sha256: 1de76025ebc55127dce7e436dde2aff8e385bc4b571bcc3e1581aaf35a25bd95).

![PMC9858066 Conservation & Subgroup Sample-Size Mismatches](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Three published passages and tables establish the baseline claims and sample counts:

1. Results (sec013) states: "Overall, this systematic review and meta-analysis included a total of 4656 study participants."
2. Table 1 (pone.0280084.t001) prints the 10 individual sample sizes as 741, 509, 493, 461, 813, 548, 213, 222, 420, and 238, closing Row 10 with: "Muche ZT, et al, 2021 2021 Debre Tabor Town Institutional based cross-sectional 238 98.3 18.64 56% Not reported".
3. Table 2 (pone.0280084.t002) reports: "By study quality High 4 2976 9.15 (3.76, 14.54) 96.5 < 0.001 Low 6 1680 8.24 (5.25, 11.24) 86.6 < 0.001 By response rate High 7 3234 8.90 (5.27, 12.53) 94.8 < 0.001 Low 3 1422 7.97 (5.85, 10.08) 44.5 0.165", alongside "Total 10 4656 8.64 (5.94, 11.33) 92.8 < 0.001".

In the primary source PDF for Muche et al. (2021), page 1 states: "A total of 236 female students were recruited from Debre Tabor Health Science College", and pages 5 to 6 state: "Spontaneous 14(24.1) Induced 44(75.9)". In Gelaye et al. (2014), the text states 32 total abortions out of 493 students and notes: "Virtually all abortions (96.9%) were induced abortions".

## Deterministic Forensic Verification

Deterministic checks in proof.json and the network-isolated sandbox script repro.py establish both what reproduces cleanly and what fails conservation.

| Check | Reported value | Recomputed or actual value | Status |
| --- | --- | --- | --- |
| Overall random-effects pooled prevalence (k = 10) | 8.64% (5.94 to 11.33), I2 = 92.8% | 8.64% (5.94 to 11.33), I2 = 92.82% | Clean |
| Muche et al. (2021) sample size and prevalence | N = 238, 18.64% | N = 236, x = 44 (44/236 = 18.64%; 44/238 = 18.49%) | Mismatch |
| Table 1 participant sum vs. Table 2 Total | 4,658 vs. 4,656 | 4,658 - 4,656 = +2 | Mismatch |
| Quality High (k = 4) participant sum | 2,976 | Max 4-study sum = 2,611; quality >= 78% N = 2,467 | Impossible |
| Quality Low (k = 6) participant sum | 1,680 | Min 6-study sum = 2,045; quality < 78% N = 2,189 | Impossible |
| Response Low (k = 3) participant sum vs. pooling | N = 1,422, 7.97% (I2 = 44.5%) | Unique k = 3, N = 1,422 yields 11.13% (I2 = 93.86%); rate < 95% yields N = 1,215 and 7.97% | Mismatch |

First, under N = 238 printed in Table 1 for Muche et al. (2021), no integer count yields 18.64% (44/238 = 18.49%; 45/238 = 18.91%). The primary article enrolled 236 participants with 44 induced abortions (44/236 = 18.64%), matching the Figure 2 forest-plot confidence interval (18.64%, 95% CI: 13.68 to 23.61; Wald SE = 2.533%) and Table 2 totals (Small sample size N = 1,552; Year >= 2015 N = 3,137; Overall N = 4,656).

Second, across all 210 possible 4-study combinations of the 10 included studies, the largest four sample sizes (813 + 741 + 548 + 509) sum to 2,611, well below 2,976. Across all 210 possible 6-study combinations, the smallest six sample sizes sum to 2,045 (2,047 if Muche uses 238), above 1,680.

Third, across all 120 possible 3-study combinations, only [Biza N et al. 2018 (n = 509), Gelaye AA et al. 2014 (n = 493), Nigussie T et al. 2020 (n = 420)] sums to 1,422. Pooling those three studies yields 11.13% (95% CI: 4.86 to 17.40; I2 = 93.86%), contradicting the reported 7.97% (5.85 to 10.08; I2 = 44.5%).

## Counterfactual Mechanism & Sensitivity Analysis

Re-running all eight subgroup analyses in Table 2 isolates the exact transcription mechanism behind each discrepancy without invalidating the underlying random-effects pooled estimates:

1. Study quality partition (78% cutoff): The four high-quality studies (>= 78%: Geda 78%, Gelaye 78%, Animaw 89%, Nigussie 78%) contain 2,467 participants and pool to 9.15% (95% CI: 3.76 to 14.53; I2 = 96.45%). The six low-quality studies (< 78%: 56% to 67%) contain 2,189 participants (with Muche n = 236) and pool to 8.24% (5.25 to 11.24; I2 = 86.59%). Adding Biza N et al. (2018) (n = 509, quality score 56%) to the high-quality sum and subtracting 509 from the low-quality sum transforms (2,467, 2,189) into the printed Table 2 counts (2,976, 1,680) without altering the STATA subgroup pooled estimates or study counts (4 and 6).
2. Response rate partition (95% cutoff): The three studies below 95% (Biza 93.2% [n = 509], Gelaye 93.0% [n = 493], Thomas 86.2% [n = 213]) contain 1,215 participants and exactly reproduce 7.97% (5.85 to 10.08; I2 = 44.51%). The seven studies at or above 95% contain 3,441 participants and reproduce 8.90% (5.27 to 12.53; I2 = 94.81%). Replacing Thomas (n = 213, 86.2%) with Nigussie (n = 420, 99.3%) in the sample-size sum adds 207 participants to Response Low (1,215 + 207 = 1,422) and subtracts 207 from Response High (3,441 - 207 = 3,234).
3. Table 1 typographical differences: Printing 238 rather than 236 for Muche et al. (2021) shifts Table 1's total to 4,658, while Table 2 Small (1,552) and Year >= 2015 (3,137) retain 236. In Row 3, Table 1 prints 6.23% for Gelaye et al. (2014), whereas Figure 2 plots 6.29% (4.15 to 8.43), matching 31 induced abortions out of 493 respondents (96.9% of 32 total abortions in PMC3983888).

Two methodological observations do not alter the numerical conservation verdict. Figure 4 applies Duval and Tweedie's trim-and-fill method linearly on un-transformed percentages, imputing four synthetic studies at negative percentages below 0% to shift the pooled estimate from 8.64% to 5.06% (2.16 to 7.96). Furthermore, Egger regression test p-values recomputed directly on raw prevalence (p = 0.0019), ln(p) (p = 0.0163), and logit(p) (p = 0.0579) differ slightly from the reported p = 0.012.

## Falsification Checks & Alternative Explanations

We tested and excluded three benign explanations:

- Undisclosed missing-data exclusions or weighting: Table 1 carries no footnote or `<table-wrap-foot>` note in XML, and Results (sec013) explicitly summarizes 4,656 total participants across the same 10 cross-sectional studies. Even if a two-participant exclusion explained 4,658 versus 4,656, it cannot explain why Table 2 (High quality) prints 2,976 for four studies when the four largest studies in Table 1 sum to 2,611.
- Alternative response-rate or quality cutoffs: No monotone quality cutoff places Biza et al. (2018) (56%) in High while excluding studies scored at 67% (Mitiku, Beyene, Thomas), and no monotone response-rate cutoff places Nigussie et al. (2020) (99.3%) in Low while keeping Thomas et al. (2016) (86.2%) in High. Moreover, those hypothetical subsets fail to reproduce the printed pooled prevalences and heterogeneity I2 values, whereas the 78% quality cutoff and 95% response cutoff reproduce all eight subgroup estimates to the printed decimal.
- Editorial or formatting residue checks: Both automated LLM prompt-residue screening and the 268-day submission-to-acceptance timeline check passed cleanly with zero anomalies, and PubMed co-authorship queries between handling editor Aklilu Habte Hailegebireal and the nine authors returned zero shared publications.

## Limitations & Scope of Verdict

Because all eight STATA subgroup pooled prevalences and the overall 10-study random-effects estimate (8.64%) reproduce cleanly when mapped to the true primary-study sample sizes and Figure 2 parameters, the core pooled prevalence findings in PMC9858066 stand intact. The confirmed errors are confined to participant-count transcription and subgroup total summation in Table 1 (4,658 vs. 4,656; Muche N = 238 vs. 236; Gelaye 6.23% vs. 6.29%) and Table 2 (Quality N = 2,976 / 1,680 vs. 2,467 / 2,189; Response N = 3,234 / 1,422 vs. 3,441 / 1,215).

Full-text or PDF access was verified directly for Gelaye et al. (2014), Muche et al. (2021), Nigussie et al. (2020), and Beyene and Meshesha (2020), and via Crossref/PubMed abstracts for Animaw and Bogale (2014) and Geda et al. (2020). Full primary PDFs for Biza et al. (2018), Mitiku et al. (2015), Thomas et al. (2016), and Romano and Bekele (2020) were not downloaded; for those four studies, Figure 2 prevalence confidence intervals exactly match integer numerators (45/509, 27/461, 21/213, 7/222).

## License & AI-Assistance Disclosure

This audit report, proof metadata, reproduction script, and diagram are released under CC0-1.0. Cited excerpts from PMC9858066 and PMC3983888 fall under their respective Creative Commons Attribution (CC BY) licenses, and excerpts from Muche et al. (2021) are quoted for factual verification under fair use. An AI coding assistant helped run the deterministic scripts and draft this report from verified outputs.
