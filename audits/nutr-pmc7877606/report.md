# Audit Report: Antimicrobial resistance and interspecies gene transfer in Campylobacter coli and Campylobacter jejuni isolated from food animals, poultry processing, and retail meat in North Carolina, 2018-2019.

- Work ID: `nutr-pmc7877606`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0246571`
- PMCID: `PMC7877606`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7877606` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7877606&retmode=xml` (SHA-256: `3d7a0e88254edf0473718ed9041397a7e175716d57db8bbfea46967328187431`)

The target is a genomic surveillance study of 541 Campylobacter isolates (C. coli n = 343, C. jejuni n = 198) collected in North Carolina in 2018 and 2019 from live food animals, poultry processing, and retail meat. The study uses whole genome sequencing to compare antimicrobial resistance genes, virulence genes associated with Guillain-Barre syndrome, multilocus sequence types, and shared species-indicator genes. The cached JATS XML is the canonical source for every number below. The cached editorial record gives receipt on 2020-08-14, acceptance on 2021-01-21, and publication on 2021-02-11, one handling editor, three tables, six figures, and five supplement files. Data deposit links point to the staramr and abricate repositories and to BioProjects PRJNA292664, PRJNA292668 and PRJNA287430. Precheck found no retracted references and the Crossref update list is empty. The citation lookup returned HTTP 429 (Too Many Requests) and checked none of the 54 extracted reference DOIs, so citation integrity is not assessed in this bundle.

## Audited Claims & Verbatim Quotes

The abstract states: "Overall, 90.4% (489/541) Campylobacter isolates tested positive for AMR genes." The results state: "Most isolates from live chicken and chicken carcasses were C. coli at 54% (38/71) and 60% (162/270) respectively, while C. jejuni was the prominent species in retail chicken at 69% (36/52)." The turkey and swine shares read: "95% comminuted turkey (21/22) and 94% swine (66/70)." The Table 3 total row prints 71, 270, 52, 35, 21, 1, 21, 70 and 541. The Methods state: "Tests for statistical analysis included the use of contingency tables to estimate odds ratios and confidence intervals for the odds ratio."

Two claims were tested. First, the Table 3 species-by-source counts reconcile to the printed row totals (343 and 198), column totals, and grand total (541). Second, the printed percentages in the abstract and results that cite a count and denominator reproduce from those counts at the printed precision.

## Deterministic Forensic Verification

Table 3 has two species rows and eight source columns. Every row total (343, 198), column total (71, 270, 52, 35, 21, 1, 21, 70), and the grand total of 541 reconciles with the printed cells. Five printed percentages with denominators printed beside them were sealed as chk-1: 95% (21/22), 94% (66/70), 54% (38/71), 60% (162/270), and 69% (36/52). All five reproduce at zero decimals. Chk-2 covers the species split of 343 and 198 with the printed total of 541, and five percentages: 90.4% (489/541), 43.1% (233/541), 57.6% (114/198), 30.8% (61/198), and 26.8% (53/198). All five reproduce at one decimal. Two checks were run and both were sealed as REPRODUCED_CLEAN. The contingency kernel was used for both.

Further printed percentages were recomputed from their counts and denominators but were not sealed because their counts are not cells of Table 3 or because their denominators are not printed as a single cell. Examples, computed from the printed counts:

- AST pan-susceptible C. coli: 12/87 = 13.79%, printed 13.8%.
- pan-susceptible overall: 22/111 = 19.82%, printed 19.8%.
- quinolone resistance: 44/111 = 39.64%, printed 39.6%.
- gyrA among quinolone resistant: 41/44 = 93.18%, printed 93%.
- tet(O) in tetracycline-resistant: 82/83 = 98.80%, printed 99%.
- macrolide C. coli: 25/87 = 28.74%, printed 28.7%.
- macrolide C. jejuni: 1/24 = 4.17%, printed 4.2%.
- 23S in macrolide resistant C. coli: 24/25 = 96.00%, printed 96%.
- clindamycin C. coli: 29/87 = 33.33%, printed 33.3%.
- clindamycin C. jejuni: 2/24 = 8.33%, printed 8.3%.
- gentamicin C. coli: 30/87 = 34.48%, printed 34.5%.
- retail quinolone resistance: 2/18 = 11.11%, printed 11%.

Rows that sit near a rounding boundary (within 0.05 point) and still reproduce: 54% live chicken C. coli (53.52, 0.02 point from the boundary at 53.5), 95% comminuted turkey (95.45, 0.05 point from 95.5), 90.4% abstract AMR carriage (90.39, 0.04 point from 90.35), and 43.1% molecular multidrug resistance (43.07, 0.02 point from 43.05).

Printed values that do not reproduce are listed here and were left out of the checks in proof.json:

- Cattle share. The results state "76% cattle (17/22)". Table 3 gives 16 C. jejuni and 5 C. coli from cattle, a total of 21. The printed 76% matches 16/21 (76.19%). The stated 17/22 gives 77.27%. The results also state "53% (9/17) in cattle", which uses the same count of 17. The count implied by the printed percentage and the Table 3 totals is 16, out of 21.
- Retail species split. The results state "53 retail meat Campylobacter isolates (18 C. coli and 35 C. jejuni)". Table 3 retail columns give 16 + 1 = 17 C. coli and 36 + 0 = 36 C. jejuni, which also total 53. The same report uses 36 as the retail chicken C. jejuni denominator (36/52), which agrees with Table 3, and then uses 35 for the CC 353 (13/35) and CC 21 (6/35) shares.
- C. jejuni pan-susceptibility. The antimicrobial susceptibility paragraph states "42.7% (10/24)" for C. jejuni. 10/24 gives 41.67%. No integer denominator between 23 and 25 gives 42.7% with a count of 10. The same paragraph's total of 22 pan-susceptible isolates equals 12 + 10, so the count of 10 is supported by the other cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path used by the sealed checks. Table 3 cells sum to the printed row and column totals, and each printed percentage is a printed count divided by a printed denominator. Printed values, derived values and figure-read values are distinguished here: every count, total, and percentage above is printed; sums, quotients and rounding intervals are derived by computation; no value was read from a figure image.

For the cattle share, the printed 76% implies 16 of 21 given Table 3, while 17 of 22 implies 77.3%. If the cattle denominator were 22, Table 3 would need one additional cattle isolate, and the grand total would then be 542 rather than the printed 541. For the retail split, the Table 3 cells imply 17 C. coli and 36 C. jejuni. For the C. jejuni pan-susceptible share, the printed 42.7% would need a count of about 10.25 out of 24, which is not an integer. The sensitivity of these discrepancies to the choice of denominator was checked as described above, and no alternative denominator reproduces the printed value except the implied counts stated.

Odds ratio. The results state an odds ratio of 3.0 (95% CI 1.6 to 5.7), P = 0.0004, for retail versus live and processing chicken. A crude two-by-two table built from Table 3 (retail chicken 36 C. jejuni and 16 C. coli; live and processing chicken 141 C. jejuni and 200 C. coli) gives an odds ratio of 3.19. The model and the confidence interval method are not stated, so this value was not counted as a check.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested for the cattle share. A denominator of 22 would require a 22nd cattle isolate that the Table 3 column total (21) and grand total (541) do not contain. The retail and cattle discrepancies therefore cannot be resolved by a different denominator without changing a printed total.

The supplement tables may explain the difference between the text and Table 3 if they use a different isolate set. Five supplement files are indicated in the cache but their contents are not available here, so this alternative cannot be tested.

For the odds ratio, benign alternatives include adjustment for source or year, a continuity correction, or a different comparator group. The methods name contingency tables but not the adjusted model, so the printed odds ratio was not sealed.

The two sealed checks are margin and percentage reconciliations. They include no p values, because no test for those cells is printed in the paper.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the two Table 3 and printed-percentage contingency checks listed in proof.json. Table 1 (allele lengths and allele numbers) and Table 2 (isolate accession list) contain no printed statistics, so no check was run on them. The antimicrobial resistance gene calls, MLST assignments, clonal complex assignments and the phylogeny were not re-derived because the assemblies and tool outputs are not in the cached sources. The supplement files and figures were not examined. The reference-level citation screen returned no results because the source service rate-limited the request. The printed odds ratios, confidence intervals and p values other than the listed percentages were not recomputed. The verdict is limited to the arithmetic of the printed counts and percentages and makes no statement about the validity of the sequencing methods or the study design.
