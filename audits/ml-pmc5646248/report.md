# Audit Report: Impact of Dietary Resistant Starch on the Human Gut Microbiome, Metaproteome, and Metabolome.

- Work ID: `ml-pmc5646248`
- Track: `ml-compbio`
- DOI: `10.1128/mbio.01343-17`
- PMCID: `PMC5646248`
- Journal: mBio

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5646248 (source id `pmc_pmc5646248`, SHA-256 as recorded in the anchor line above). The article reports a crossover dietary study of resistant starch (RS) in insulin-resistant adults, combining 16S rRNA gene sequencing, metaproteomics and FT-ICR-MS metabolomics on stool samples. The paper states 39 participants (26 women and 13 men, per the Methods), of whom 16 were in the high-carbohydrate arm and 23 in the low-carbohydrate arm. The low-carbohydrate arm analyses use 23 participants with three samples each, stated as 69 fecal samples. The text states metaproteomics n = 24 and metabolomics n = 45 and does not give the sample flow for either.

The Methods state that DNA was extracted from 94 fecal samples (cited to supplementary Fig. S1). Three samples per participant across 39 participants would give 117, and the text does not reconcile 94 with that figure, so the value is listed as unsealed below. Supplementary figures S1 to S8 and supplementary tables S1 and S2 were not retrieved. The audit uses the article body, its two tables and the abstract as provided in the JATS XML. The abstract prints no numerical values.

Printed count sums that reproduce exactly in the text are: 16 + 23 = 39 participants; 26 + 13 = 39; 23 x 3 = 69 fecal samples; 1,103 human + 56,294 microbial = 57,397 proteins; and 3,416 + 2,136 = 5,552 metabolite features. The last two are sealed as checks; the participant and sample sums are not.

## Audited Claims & Verbatim Quotes

Four numerical claims in the metabolomics Results were examined. Each percentage is printed with its count and the printed total of 5,552 features:

1. "the majority (62%, 3,416 features) of which were unknown"
2. "Thirty-eight percent (2,136 features) could be assigned to compounds."
3. "Nine percent (525 features) of the total 5,552 features are listed in the Kyoto Encyclopedia of Genes and Genomes (KEGG) ( 28 ) pathways."
4. "This showed that almost half (46%, 2,566 features) of the total 5,552 features were altered by diet."

The Methods also state a protein count: "a total of 57,397 proteins that were quantitatively identified (human, 1,103; microbes, 56,294)."

The Results also state that 2.7% or 3.0% of the 46% significant features were related to the baseline or LRS diets, and that 74.7% of the total significant 2,566 features were related to the HRS diet. These are addressed under unsealed items.

## Deterministic Forensic Verification

Precheck reported 2 tables, 5 figures and 0 scanned NHST statistics. The leads pass reported 0 count/percentage leads and 0 estimate-versus-CI, SE or t leads. Neither output replaces the row-by-row checks below.

Table 1 lists OPLS-DA model statistics (R2Y(cum), Q2(cum), and CV-ANOVA P) for 13 comparisons, 10 of which print R2Y, Q2 and P values and 3 of which print only NS. No sample size is printed for any model, so the P values cannot be recomputed. Table 2 lists external calibration functions and R2 values for four short-chain fatty acids, with 8 calibration points stated in the Methods but no calibration values printed. By hand, Q2(cum) is below R2Y(cum) in all 10 numeric Table 1 rows and every R2 in Table 2 is below 1; these observations are not kernel checks.

Rows run: 4 percentage rows and 1 protein count sum. Two percentage rows and the protein sum were sealed as contingency checks. Two percentage rows were left unsealed because the printed percentage is a word. Checks sealed: 3. All three pass. The first check also tests that the 3,416 unknown and 2,136 assigned features sum to the printed 5,552.

| Row | Count / total | Printed | Recomputed (count / 5,552) | Result |
|---|---|---|---|---|
| Unknown features (chk-1) | 3,416 / 5,552 | 62% | 61.53% | pass, sealed (rounds to 62) |
| Altered by diet (chk-2) | 2,566 / 5,552 | 46% | 46.22% | pass, sealed (rounds to 46) |
| Human and microbial proteins (chk-3) | 1,103 + 56,294 | 57,397 | 57,397 | pass, sealed |
| Assigned to compounds | 2,136 / 5,552 | "Thirty-eight percent" | 38.47% | not bound: printed as a word |
| KEGG-listed features | 525 / 5,552 | "Nine percent" | 9.46% | not bound: printed as a word |

The 38% and 9% statements are printed only as words in the source, and no digit token for either percentage occurs in the text, so the gate cannot bind them. The arithmetic for both reproduces at the printed precision by hand. The 62% and 46% rows were sealed; the two counts they use, 3,416 and 2,566, are printed digits, and the denominator 5,552 is printed digits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed whole-number percentage is consistent with a range of counts over the 5,552 denominator. These bounds are derived by computing the count range that rounds to the printed percentage at zero decimals. For 62%, the count would lie between 3,414.5 and 3,470.0; the printed 3,416 is inside. For 46%, the range is 2,526.2 to 2,581.7; the printed 2,566 is inside. For the two unbound statements, the derived ranges are 2,082.0 to 2,137.5 for 38% (printed count 2,136, inside) and 471.9 to 527.4 for 9% (printed count 525, inside).

Changing the denominator by up to two features (5,550 to 5,554) leaves every printed percentage unchanged at zero decimals, as derived by direct division. The counts are the printed values, and the percentages were computed from them.

## Falsification Checks & Alternative Explanations

The two metabolite checks rest on the statement that 5,552 is the total number of features. If the percentages had been computed on a different total, the printed decimals would not generally reproduce. Dividing 525 by the 14,167 mass signals mentioned in the Methods gives 3.7%, not 9%, so that denominator is excluded by the printed figures. The paper uses 5,552 for the 9% and 46% statements explicitly, so the alternative is ruled out by its own wording.

The unknown and assigned counts (3,416 and 2,136) sum to 5,552, so the text describes a full split of the features. The altered-by-diet count is a separate result over the same total.

Percentages stated against the 2,566 significant features (2.7% or 3.0% for the baseline and LRS categories, and 74.7% for HRS) cannot be checked because no counts are printed for those categories. The implied counts are 69 (2.7%), 77 (3.0%) and 1,917 (74.7%), derived by multiplying the printed percentage by 2,566. Each implied count sits inside the rounding range for its printed percentage. Because the text does not state that these categories partition the 2,566 features, and they sum to 80.4% of that total, no partition check was run.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers two recomputed percentages of the metabolite feature counts, the split of the 5,552 features, and the split of the 57,397 proteins. This is a narrow scope. It does not cover the two word-printed percentages (38% and 9%), the OPLS-DA model statistics in Table 1, the calibration values in Table 2, the metaproteomic Kruskal-Nemenyi comparisons, the 16S OTU analyses, the figure-level percentages for fatty acyls, sterol lipids and Faecalibacterium, or the network and integration results. The main biological conclusions of the paper were not tested.

Unsealed items, each with the reason:
- 94 DNA-extracted fecal samples versus 39 participants x 3 samples = 117. The text does not reconcile the two values in the body, and supplementary Fig. S1 was not retrieved.
- 38% (2,136 features) and 9% (525 features). Both are printed as words ("Thirty-eight percent", "Nine percent"), so they cannot be bound to a numeric input. Both reproduce by hand (38.47% and 9.46%).
- Fatty acyl percentages (HRS 20.3%, LRS 1.9%, baseline 1.9%), sterol lipid percentages (HRS 25.6%, LRS 0.4%, baseline 1.1%) and Faecalibacterium percentages (HRS 1.4%, LRS and baseline 0.0%). The text says they are based on all significant OPLS-DA features, but no denominator is printed for any of them.
- 2.7%, 3.0% and 74.7% of the 2,566 significant features. No counts are printed and no partition is stated.
- Table 1 P (CV-ANOVA) values and R2Y/Q2 values. No model sample size is printed. The text describes the whole-profile baseline versus LRS comparison as hard to discriminate, while Table 1 lists P = 0.007 for the fatty-acyl-only baseline versus LRS model. These statements concern different feature sets and are not treated as a conflict.
- Table 2 SCFA calibration: slopes, intercepts and R2 values cannot be recomputed because the calibration points are not printed.
- Methods coding of RS amounts: the Methods state that values "approximating the concentrations" were 0.05 for LRS (3 g RS) and 1 for HRS (48 g RS). On a linear scale where 48 g maps to 1, 3 g maps to 0.0625. The paper calls these values approximations, and no kernel mode tests this coding, so it is reported here and not sealed.
- The 14% of proteins assigned a taxonomy and the OTU filtering counts (4,481 to 1,107 OTUs, 98.6% of observations) have no printed denominator or test statistic that a kernel mode can recompute.
- Kruskal-Nemenyi P values for the butyrate-pathway proteins (for example P < 0.001 and P < 0.0001) are printed without test statistics or group sizes, so they are not testable.

Rows run: 5. Checks sealed: 3. Two percentage rows were left unbound as described above. The check count in this report matches the sealed checks.
