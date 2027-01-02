# Audit Report: An integrated analysis of lymphocytic reaction, tumour molecular characteristics and patient survival in colorectal cancer.

- Work ID: `nutr-pmc7188805`
- Track: `nutrition-epi`
- DOI: `10.1038/s41416-020-0780-3`
- PMCID: `PMC7188805`
- Journal: British journal of cancer (2020)

## Target Work & Canonical Source Anchors

- `pmc_pmc7188805` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7188805&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The paper is a pooled analysis of two US prospective cohorts with a molecular pathological epidemiology database of colorectal carcinoma cases. It examines four lymphocytic reaction measures (Crohn's-like reaction, intratumoural periglandular reaction, peritumoural reaction and tumour-infiltrating lymphocytes) against colorectal cancer-specific and overall survival, using inverse probability weighted Cox models. The cached source has four tables, two figures and one supplement, which was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts and percentages, the hazard ratios for intratumoural reaction in the Results and Table 2, the cohort size and neoantigen sample size stated in the Methods, and the stratum counts in Tables 3 and 4. Two quotes anchor the central comparisons. The Methods state: "Neoantigen load ... was predicted for 505 cases". The Results give the intratumoural hazard ratios as "0.55 (95% CI, 0.42–0.71)" for intermediate reaction and "0.20 (95% CI, 0.12–0.35)" for high reaction. The stratum counts used in the findings are quoted directly from the rows of Table 3 and Table 4, and every bound literal appears in its locator quote.

## Deterministic Forensic Verification

Twenty checks were sealed. Six are contingency checks on Table 1: sex by intratumoural reaction and by tumour-infiltrating lymphocytes, with the printed column percentages; MSI status by intratumoural reaction and by lymphocytes, with row totals; and CD274 (PD-L1) score by intratumoural reaction and by lymphocytes, with row totals. All pass. Two are ratio checks on the log-scale midpoint of the intratumoural hazard ratios, which pass. The intermediate ratio 0.55 with interval 0.42 to 0.71 has a geometric midpoint of 0.546, and the high ratio 0.20 with interval 0.12 to 0.35 has a midpoint of 0.205. Both round to the printed values.

Three flow checks reconcile. The Crohn's-like rows of Table 3 sum to 881 for non-MSI-high (721, 128 and 32) and 176 for MSI-high (69, 58 and 49), matching the Table 1 MSI totals exactly. The Crohn's-like neoantigen strata in Table 4 (205, 43, 174 and 83) sum to 505, matching the Methods count.

Nine flow checks fail, and each is sealed as a finding. For the intratumoural, peritumoural and TIL rows of Table 3, the strata sum to more than the Table 1 totals of 881 non-MSI-high and 176 MSI-high cases. The non-MSI-high sums are 1080 (intratumoural), 1076 (peritumoural) and 1079 (TIL). The MSI-high sum is 214 for all three. In Table 4, the intratumoural, peritumoural and TIL neoantigen strata sum to 575, 574 and 573, while the Methods give 505 cases with neoantigen data.

Hand checks not sealed: the percentages in the categorical blocks of Table 1 reproduce with their column sums, with one exception described below, the row totals add up, and the printed chi-square P values reproduce. All 104 hazard-ratio intervals in Tables 2, 3 and 4 pass the log-midpoint check. The group sizes in Table 2 match the marker counts in the Results (1461, 1462, 1456 and 1195). The Results state "Pinteraction > 0.2", and every multivariable interaction P for colorectal cancer-specific survival is 0.23 or higher. The 0.090 in Table 4 is a univariable value, and the Methods say interaction was tested in the multivariable model.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The gaps are too large for rounding: 195 to 199 cases for non-MSI-high, 38 for MSI-high, and 68 to 70 for neoantigen data.

Other numbers in the paper indicate which side is out of line. The Methods say MSI status was missing for 11.6 percent of cases, which leaves about 1295 of the 1465. The two MSI groups of Table 3 together give 1294 (intratumoural), 1293 (TIL) and 1290 (peritumoural), which fits. Table 1 gives 881 plus 176, or 1057, which would mean about 28 percent missing. The 881, 176 and 505 totals equal the sums of the Crohn's-like rows in Tables 3 and 4, and the Crohn's-like reaction was scored in only 1195 cases. A plausible mechanism is that the molecular rows of Table 1, and the 505 in the Methods, count only cases that also have a Crohn's-like score. Table 1 heads its columns N = 1462 and N = 1461 and does not state such a restriction.

## Falsification Checks & Alternative Explanations

The main alternative is that the smaller totals describe a subset. The pattern above supports that reading, but no footnote, heading or sentence states it, so the printed totals still conflict. If the authors confirm the subset, Table 1 and the Methods would need a note on the sample, and the Table 3 and Table 4 counts could stand.

A second alternative is that Tables 3 and 4 use weighted counts, because the survival models use inverse probability weights. The Table 2 group sizes equal the unweighted marker counts in the Results, and the Table 3 sums fit the unweighted missing-data rate, so this reading is not supported.

A third alternative is that the peritumoural rows cover different cases from Table 1, which has no peritumoural column. At most 3 of the 1465 cases lack an intratumoural score, so this cannot account for a gap of 195 or 38.

Items not sealed, with reasons. The PD-L1 score 4 row of Table 1 prints 33 cases as 4.9 percent. The five printed row totals sum to 681, and 33 of 681 is 4.846 percent, which rounds to 4.8. The paper does not print the 681, the check needs a printed denominator, and 680 would give 4.9. The Methods say nuclear CTNNB1 status was missing for 35.8 percent of cases, while Table 1 classifies all 1462 cases, with 524 (35.8 percent) positive. The matching shares suggest that missing cases were shown as positive, but the paper prints no missing count, so a check would need a derived number. The P-trend and interaction P values cannot be recomputed from the printed hazard ratios. The supplementary tables were not in the source. The figures were not read as images.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED covers nine count discrepancies between tables and the sealed Table 1 and Table 2 checks. It does not show that any hazard ratio is wrong. The headline impact is recorded as does_not_affect_headline: the abstract hazard ratios come from Table 2, whose group sizes match the text, and the counts in Table 3 fit the missing-data rate in the Methods. The counts most likely to need a note are the molecular rows of Table 1 and the 505 cases in the Methods. The supplementary tables were not available, so any explanation that depends on them remains open. The cached source is the PubMed Central full text only.
