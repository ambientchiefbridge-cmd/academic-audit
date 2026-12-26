# Audit Report: Brain proteome-wide association study implicates novel proteins in depression pathogenesis

- Work ID: `psyc-pmc8530461`
- Track: `psych-behavior`
- DOI: `10.1038/s41593-021-00832-6`
- PMCID: `PMC8530461`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

The audited article is a 2021 proteome-wide association study of depression. It integrates a discovery dataset of brain proteomes from 376 individuals with the depression genome-wide association study of 500,199 participants, followed by a replication analysis using 152 brain proteomes and a 23andMe depression GWAS of 307,354 participants. The source used for verification is the full-text JATS record for PMC8530461. Its three tables were parsed directly from the cached XML, and the body text was read from the same record. The supplementary material was not retrieved, so the full 38-protein meta-analysis list, the TWAS lists and the cell-type tables were not examined. The source anchor is recorded in `source_snapshot.json` with its SHA-256 digest.

## Audited Claims & Verbatim Quotes

Table 1 lists 24 genes with FDR-significant brain protein associations in the discovery PWAS. Nineteen of these are marked as consistent with causality by SMR and HEIDI. Table 2 lists the 13 genes carried into the replication analysis, with discovery, replication and meta-analysis p values, direction and a replication call. Table 3 lists 25 causal proteins from the 38 FDR-significant proteins of the combined meta-analysis. Eleven of these 25 rows share a gene with Table 2, and the meta-analysis p value for each shared gene is printed in both tables. The text also states that 12 of the 25 causal proteins were among the 19 discovery genes, and that nine of the 19 were replicated.

The verbatim quotes for the table rows were obtained with the verified quote tool from the JATS table windows. The Table 2 and Table 3 windows contain the exact printed values used as bindings for each check. The replication rule is quoted from the Methods: replication was declared when the unadjusted meta-analysis p value was smaller than both the discovery and replication PWAS p values and the direction of effect was consistent.

## Deterministic Forensic Verification

Eleven rows were run through the matched-results check, comparing the meta-analysis p value for each gene in Table 2 with the same quantity in Table 3. Each value is printed to two significant figures, so each carries a rounding bound of half a unit in the second digit, and two printed values can differ by up to one unit through rounding alone. Five rows are identical: CTNND1 (4.1E-09 in both), CNNM2 (1.0E-07), P2RX7 (2.8E-07), FAHD2B (7.6E-06) and SLC25A12 (7.7E-05). Three rows differ by exactly one unit, which is inside that bound, and pass: PSMB4 (2.9E-06 in Table 2, 3.0E-06 in Table 3), HIBADH (6.8E-05 vs 6.9E-05) and CACNA2D2 (6.9E-05 vs 7.0E-05). Three rows differ by more than rounding allows: B3GALTL (3.7E-08 vs 3.9E-08, two units), GMPPB (7.2E-06 vs 7.6E-06, four units) and THUMPD3 (7.1E-04 vs 7.4E-04, three units). These three are sealed as mismatch findings with tier 3 severity.

Two further deterministic relationships were recomputed with the z mode of the test-statistic check and all rows reproduce; they are reported here and not sealed as separate checks. For all 24 rows of Table 1, the two-sided normal p value from the printed PWAS Z agrees with the printed PWAS p within the rounding of Z. For all 25 rows of Table 3, the same agreement holds for the meta-analysis Z and p. The replication rule was also applied by hand to all 13 rows of Table 2 and gives the printed calls, including the B3GAT3 row, whose direction is opposite in the two datasets and is correctly marked not replicated. The count of nine replicated genes matches Table 2. The count of 19 consistent genes and the count of 24 FDR-significant genes match Table 1.

The sealed bundle contains 11 checks: 8 reproduced and 3 findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of the reported meta-analysis values is a single combined test of the discovery and replication PWAS results, applied in the same way in both tables. If both tables used the same weights and the same inputs, every shared gene would carry the same printed value at two significant figures. The three mismatches show that the two tables differ in some input, weighting or rounding step that is not described in the Methods. The Methods name two runs, a hypothesis-driven meta-analysis of the discovery genes (Table 2) and a proteome-wide meta-analysis (Table 3), but describe the same software, the same two inputs and one effective sample size formula, and state no difference that would change a single gene's p value. The discovery and replication p values for each gene are identical across the two tables, which means the difference lies in the combination step rather than in the inputs.

The sensitivity question is whether any replication call would change under either printed value. For the three mismatched genes, all called not replicated (B3GALTL, GMPPB and THUMPD3), the meta-analysis p value exceeds the discovery p under either printed value, so the call is also unchanged. The FDR-based combined list is not recomputed here because the supplementary Table 5 was not retrieved. The headline result is therefore not affected by the disagreement, and the impact is recorded as does_not_affect_headline.

A second quantity was not sealed. The text states that 12 of the 25 causal proteins were part of the 19 discovery genes. Intersecting the printed Table 3 causal rows with the 19 consistent genes of Table 1 gives 11: CTNND1, B3GALTL, CNNM2, P2RX7, PSMB4, GMPPB, FAHD2B, CACNA2D2, HIBADH, SLC25A12 and THUMPD3. TMEM33 is consistent in Table 1 but is not among the 25 causal rows of Table 3. The twelfth protein cannot be identified from the printed rows, so the count is listed as inconclusive rather than as a finding.

Several other statements were not sealed for stated reasons. The Results text uses ratios of 1468/8356 and 6,735/13,650, which are 17.6% and 49.3%; these round to the printed 18% and 49% and are treated as rounding. The summary of abstract and discussion statements is untested because it rests on the tables above. The supplementary Tables 4 to 6, 16 and 19 were not retrieved and are recorded as unavailable.

## Falsification Checks & Alternative Explanations

For each of the three mismatches, the first alternative explanation considered was rounding. Both printed values have two significant figures, and rounding allows a gap of at most one unit in the second digit. The sealed pairs differ by two, four and three units, so rounding does not account for them. The one-unit gaps for PSMB4, HIBADH and CACNA2D2 are treated as rounding. The second alternative is a difference in the input p values. This is excluded because the discovery and replication p values printed in Table 2 and Table 3 agree for every gene. The third alternative is a difference in the meta-analysis method. The Methods state one METAL meta-analysis for both tables and give the effective sample size formula, but they do not state a different weighting for either table. A difference in method therefore cannot be confirmed from the text, and the mismatch is recorded as a discrepancy whose cause is not stated in the paper.

For the eight passing rows, the falsification check was that the printed values agree within rounding, and that the methods quote defines the replication rule under which the calls were made. These checks passed. The B3GAT3 row was checked against the replication rule because its direction is opposite in the two datasets. Its call of not replicated is consistent with that rule.

The text statement of 12 causal proteins was checked against the complete printed list of 25 causal rows. The alternative explanations considered were a transcription error in the text, a different definition of causal status in Table 1 and Table 3, and a gene omitted from the printed list. A definition difference is not supported, because the same SMR and HEIDI criteria are stated for both tables. The omitted-gene explanation cannot be tested without the supplementary Table 6, which was not retrieved.

## Limitations & Scope of Verdict

The verdict covers the three printed tables and the Methods and Results statements quoted above. It does not cover the supplementary material, which was not retrieved, so the full FDR-significant list of 38 proteins, the TWAS lists and the cell-type enrichment tables were not checked. The Z-to-p agreement for Tables 1 and 3 was recomputed for every row and is not part of the sealed checks. The sealed checks cover only the meta-analysis p values that appear in both Table 2 and Table 3. The verdict does not address whether the statistical model is appropriate, whether the discovery and replication samples are independent of each other in every respect, or whether the biological interpretation is correct. The source text was obtained from the cached full-text record and has not been compared with the publisher PDF.

The overall verdict is FINDING_CONFIRMED with headline impact does_not_affect_headline. The three confirmed table discrepancies are minor in size, do not change any replication call, and do not change the headline list of replicated genes. The unsealed count discrepancy is recorded as inconclusive and is not counted as a confirmed finding. Readers should use the table values for the replication calls and treat the three second-digit differences in combined p values as unexplained until the authors state which combination step each table used.
