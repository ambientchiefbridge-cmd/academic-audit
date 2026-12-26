# Audit Report: Diet Quality Indexes and Lung Cancer Risk in the Multiethnic Cohort Study

- Work ID: `nutr-pmc8151689`
- DOI and PMCID: see the work metadata in `proof.json`
- Source: PMC JATS XML, source id `pmc_pmc8151689`

## Target Work & Canonical Source Anchors

The article reports Cox proportional-hazards analyses of five diet-quality indexes (HEI-2015, AHEI-2010, aMED, DASH and DII) and incident lung cancer in the Multiethnic Cohort Study. The analytic sample is 179,318 participants (81,619 men and 97,699 women) with 5,350 incident cases over a mean follow-up of 17.5 years. The paper presents a correlation matrix (Table 1), baseline characteristics by HEI-2015 quintile (Table 2), hazard ratios by index, sex and quintile (Table 3) and hazard ratios by histologic type (Table 4). Supplementary Tables S1 to S4 and the supplementary figures were not retrieved. The audit uses the abstract, the main text and the four tables as provided in the JATS XML.

The sample arithmetic is internally consistent. The excluded counts (13,987; 438; 287; 8,210; 7,509; 5,893) total 36,324, which with the 179,318 analysed participants gives an implied starting count of 215,642; this is consistent with the stated "more than 215,000". The sex totals (81,619 + 97,699 = 179,318) and the quintile denominators in Table 2 sum to the block totals in both sexes.

## Audited Claims & Verbatim Quotes

The abstract reports, for the highest versus lowest quality group in the combined sample: HEI-2015 0.85 (0.77-0.93); AHEI-2010 0.84 (0.77-0.92); aMED 0.83 (0.76-0.91); DASH 0.83 (0.73-0.91); and DII 0.90 (0.82-0.99). The verbatim abstract sentence is "0.85 (0.77–0.93) for HEI-2015; 0.84 (0.77–0.92) for AHEI-2010; 0.83 (0.76–0.91) for aMED; 0.83 (0.73–0.91) for DASH; and 0.90 (0.82–0.99) for DII."

The Table 3 All-column values for the same comparisons are HEI-2015 0.85 (0.77-0.93), AHEI-2010 0.84 (0.77-0.92), aMED 0.83 (0.76-0.91), DASH 0.83 (0.76-0.91) and DII 0.90 (0.82-0.99). Four of the five intervals match exactly; the DASH lower limit does not (see chk-1). The Table 3 DASH row reads "28 to 40 535 0.92 (0.82–1.04) 400 0.73 (0.64–0.84) 935 0.83 (0.76–0.91)".

The Results state that the risk reduction for the highest versus lowest group was 10 to 27% in women and 8 to 13% in men, and 10 to 17% in men and women combined; these ranges reproduce from the Table 3 top-quintile estimates (women 19, 19, 22, 27 and 10%; men 9, 13, 13, 8 and 9%; combined 15, 16, 17, 17 and 10%). The Results also state that the squamous-cell reduction ranged 19 to 29% and the other/unspecified reduction 24 to 27%; these ranges reproduce from Table 4.

## Deterministic Forensic Verification

Precheck reported 4 tables, 0 figures and 0 scanned NHST statistics. The leads pass reported 10 count/percentage leads and 4 estimate-versus-CI leads. The ten count leads come from the leads script pairing the men's printed percentages with the women's quintile denominators (for example 15,327). Each lead's printed percentage reproduces against the men's block n (for example 1,058 / 20,323 = 5.2%), so the leads are not findings. The four CI leads come from reading the percent reduction as the estimate: for example 11% reduction (HR 0.89) lies inside 0.63 to 1.27. These leads are reported here and not sealed.

Rows run, with results:
- Abstract: 5 hazard-ratio and interval triples. One fails (DASH, lower limit 0.73). Sealed as chk-1 (matched comparison with Table 3). The log-scale midpoint kernel does not flag it (its tolerance is wider than this gap), so the midpoint result below is an interval-arithmetic finding, not a sealed kernel check.
- Table 3: 60 hazard-ratio cells with intervals (20 non-reference quintile rows x men, women, all). Every estimate lies inside its interval. Every cell is consistent with its printed estimate on the log scale under the printed rounding; the feasible midpoint range was checked for each. Passing cells, not sealed. The 15 reference cells (1.00) were not tested.
- Table 3 case counts: men + women = all in all 25 quintile rows; men totals are 2,929 and women totals 2,421 in each index block.
- Table 4: 25 quintile rows (5 indexes x 5 quintiles, each with 5 histology columns). Each row's histology cases sum to the Table 3 All-case count, and the column totals (2,158; 1,058; 546; 159; 1,429) are identical across all five indexes and sum to 5,350. Passing rows, not sealed.
- Table 2: 100 count-percentage cells (20 rows x 5 quintiles, men and women). Each cell reproduces at one decimal from its count over the block n. The race/ethnicity and smoking partitions sum to the block n in every quintile for both sexes. Passing cells, not sealed.
- Table 1: 10 printed coefficients. Their absolute values range from 0.48 to 0.77, consistent with the text.
- Text percentage checks: the 46% follow-up share (82,119 of 179,318) was sealed as chk-2 and reproduces. The histology shares (40%, 20%, 10%, 3%) reproduce by hand from sums of printed cells (40.3, 19.8, 10.2, 3.0), but the gate cannot bind a derived total, so they are not sealed.

- Histology heterogeneity: the Results state "all Ps for heterogeneity < 0.001" and cite Table 4. Table 4 prints 0.0038 for aMED. Sealed as chk-3.

Sealed checks: 4. Two are findings (chk-1 and chk-3). Two are clean (chk-2 on the 46% share, and chk-4 on the HEI-2015 case counts, where men plus women equal the printed total in all five quintiles).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The abstract's DASH hazard ratio is printed as 0.83 with limits 0.73 and 0.91. On the log scale, the midpoint of the interval is the geometric mean of the limits. For the printed limits, sqrt(0.73 x 0.91) = 0.815. Allowing each printed value its rounding half-unit (0.005), the midpoint range is 0.810 to 0.820. The printed estimate, allowing its own rounding, lies in 0.825 to 0.835. The two ranges do not overlap.

The Table 3 interval for the same comparison, 0.76 to 0.91, gives sqrt(0.76 x 0.91) = 0.832, with rounding range 0.827 to 0.837. That range overlaps the printed estimate. A lower limit of 0.76 would therefore reproduce the abstract's estimate, and the abstract's 0.73 is the only printed value in the pair that does not. The mismatch is 0.03 on the lower limit, against a tolerance of 0.01 from the two half-units of rounding.

The significance decision is unchanged: both the abstract interval (0.73 to 0.91) and the table interval (0.76 to 0.91) exclude 1.

## Falsification Checks & Alternative Explanations

Alternatives the paper does not rule out were considered for chk-1. A different covariate set would give a different estimate and interval, but no such model is printed, so there is no value to rerun. The paper describes one comprehensively adjusted model for the abstract and for Table 3 (Table 3 footnote 1). An asymmetric interval method would explain a non-symmetric interval on the log scale, but the paper does not disclose one. The kernel log-scale check with the asymmetric option set to false does not flag the gap (its tolerance is the larger of 2.5 half-units or 3% of the ratio), so this part of the argument uses interval arithmetic only. Rounding cannot close a gap of 0.03 on a 2-decimal print with a tolerance of 0.01.

Other textual claims were checked against the tables:
- "all Ps for heterogeneity ≥ 0.23" (sex). Table 3 values are 0.43, 0.70, 0.95, 0.23 and 0.89. Consistent.
- Histology heterogeneity "all Ps < 0.001". Table 4 prints <0.001 for HEI, AHEI, DASH and DII, but 0.0038 for aMED. This is a text-table discrepancy in a P value, sealed as chk-3. The aMED value is still below 0.05, so the statement that associations differ by histologic type is unchanged.
- "a significant association was found only between aMED and small cell carcinoma" among adenocarcinoma, small cell and large cell. Across the five indexes, only the aMED top-quintile interval for small-cell carcinoma (0.74, 0.56-0.99) excludes 1 in those three columns. Consistent.
- "except for the DASH and DII in men, for which only the fourth and third quintiles showed a significant reduction." Men DASH quintile 4 (26 to 27) is 0.84 (0.74-0.95) and men DII quintile 3 is 0.88 (0.78-0.98). Consistent. In women, the DII top quintile is 0.90 (0.79-1.03), which includes 1; the text's statement about women is supported by the women's DII trend P of 0.030, not by the top quintile.
- The Discussion's DII effect of 10% against 15 to 17% for the others matches the All column.

## Limitations & Scope of Verdict

The overall verdict is FINDING_CONFIRMED because one abstract limit (chk-1) and one text statement about P values (chk-3) differ from the tables. The verdict does not state that the associations are causal or that the correlation structure is correct. The sealed checks do not test the Cox models; hazard ratios cannot be recomputed from the printed counts because person-years and model covariance are not printed. The clean verdict applies only to the printed case and sample counts that were checked.

The population of the Results' race/ethnicity and sex shares (16, 7, 26, 22 and 23%; 55% women) is the full cohort of more than 215,000 adults at entry. Shares in the analytic sample, computed from Table 2, are 16.4, 7.3, 29.3, 21.7 and 25.4 percent, and 54.5% women. These differ because the analytic sample excludes participants, so the pairs were not compared as matched claims.

Unsealed items, each with the reason:
- Histology shares 40%, 20%, 10% and 3%: derived sums of five printed cells per type; the gate cannot bind derived totals. Hand values 40.3, 19.8, 10.2 and 3.0.
- Race/ethnicity and women shares of the cohort (16, 7, 26, 22, 23 and 55%): full cohort, not the analytic sample; see the limitations section.
- Risk reduction of 11 to 20% and 7 to 25% in the updated-exposure analyses: the source is Supplementary Table S4, not retrieved.
- Smoking-by-histology figure (96% of squamous cases among ever smokers): not tabulated in the article.
- Cited values from other studies (meta-analysis, NIH-AARP, WHI-OS and Mediterranean-diet meta-analysis): external sources; their data were not retrieved. The meta-analysis values (11%, 26% and 14% reductions, each with an interval) are consistent with their intervals under the same log-scale test, but they are not this paper's data.
- Methods typo: the text refers to "AHEI-2015" where the index is AHEI-2010. This does not affect any number.

Rows run: about 100 Table 2 cells, 60 Table 3 cells, 25 Table 4 rows, 10 Table 1 coefficients and 5 abstract triples, with the text checks listed above. Sealed: 4 checks (2 findings, 2 clean). Unsealed: the rows above, each with its reason.
