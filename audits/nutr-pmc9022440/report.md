# Audit Report: Exposure to air pollutant mixture and gestational diabetes mellitus in Southern California: Results from electronic health record data of a large pregnancy cohort.

- Work ID: `nutr-pmc9022440`
- Track: `nutrition-epi`
- DOI: `10.1016/j.envint.2021.106888`
- PMCID: `PMC9022440`
- Journal: Environment international

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS XML for PMC9022440, retrieved from the NCBI E-utilities endpoint (SHA-256 `1477036438eb19fa932ed22a3fcb2f9b5c7f4fb80d8b40bdec0165daca584ef5`). The study is a retrospective cohort of 395,927 singleton pregnancies at Kaiser Permanente Southern California between 2008 and 2018, with 42,970 gestational diabetes (GDM) cases (10.9%, which recomputes as 10.85% and rounds to the printed value). The paper reports single-pollutant odds ratios per interquartile range, multi-pollutant quantile g-computation mixture effects, and three descriptive tables. Table 1 compares GDM and non-GDM mothers, Table 2 gives exposure summary statistics and Pearson correlations, and Table 3 gives multi-pollutant coefficients and odds ratios.

The cached XML carries a Crossref notice for this article (erratum, 2022-05-01), recorded in `proof.json` under `prior_scrutiny`. The corrigendum that the XML cites (Environ Int 163 (2022) 107207) was read at the publisher's record. It corrects Table 3 and the abstract: the krigged mixture odds ratio becomes 1.233 (1.199 to 1.268) and the constituent mixture odds ratio becomes 1.694 (1.538 to 1.875), while the printed log odds ratios stay 0.091 and 0.229. It does not mention Table 1 or the PM10 single-pollutant estimate. This report audits the article as originally published in the cached XML. The supplementary appendices (Appendices A to G, cited in the text) were not downloaded.

## Audited Claims & Verbatim Quotes

The audited claims are the descriptive counts and percentages in Table 1, the within-table consistency of the mixture coefficients and odds ratios in Table 3, and the numeric claims in the Results text that restate Table 3 and the single-pollutant estimates. Quotations below were taken with the verification tool from the cached XML; table rows are shown with cells separated by vertical bars where a row spans several cells.

Table 1, Smoking and Season rows (verbatim): "Smoking during pregnancy 2011 (5.1) 17,852 (4.7) 19,863 (5.0)" and "Warm season 20,492 (47.7) 174,705 (49.5) 195,197 (48.5) Cool season 22,478 (52.3) 178252(50.5) 200,730 (51.5)".

Table 1, Pre-pregnancy BMI row (verbatim): "Obese (≥30.0) 17,904 (42.3) 83,467 (23.8) 101,374 (25.8)".

Table 1, median household income band $43,973 to $56,396 (verbatim): "11,292 (26.4) 87,382 (24.8) 98,674 (25.0)".

Table 3, Model 1 mixture row (verbatim): "Krigged PM 10 | −0.051 | 0.091 | (0.079, 0.103) | 1.095 | (1.082, 1.108)".

Table 3, Model 2 mixture row (verbatim): "PM 2.5 ammonium | 0.065 | 0.229 | (0.187, 0.273) | 1.258 | (1.206, 1.314)".

Results text (verbatim): "PM 10 (OR = 1.09, 95% CI: 1.007–1.11)". This sentence is the source of the ratio interval sealed as a finding below.

## Deterministic Forensic Verification

Every printed percentage in Table 1 was recomputed as count divided by denominator and compared with the printed value at the printed decimal. The sealed denominators are the printed column totals in each table header (42,970 for GDM, 352,957 for non-GDM and 395,927 for total). Of the 96 categorical cells (32 rows by 3 columns), 90 reproduce and 6 do not. The six failing cells are sealed as four checks, one per row. Of the 90 reproducing cells, 14 are sealed on the printed column n: passive smoking (four cells), chronic hypertension (six cells) and season in the GDM and non-GDM columns (four cells). The other 76 reproduce only on block sums, which are not printed numbers and cannot be bound (the insurance rows and the multi-category blocks, plus two passive smoking cells), so they are listed as unsealed.

Sealed as FINDING_CONFIRMED (contingency kernel, CONTINGENCY_MARGIN_IMPOSSIBILITY): the Smoking during pregnancy row, where the GDM value 5.1 should be 4.7 (2,011 / 42,970 = 4.68) and the non-GDM value 4.7 should be 5.1 (17,852 / 352,957 = 5.06), so the two printed values are swapped; the total-births Season row, where 48.5 and 51.5 should be 49.3 and 50.7 (195,197 / 395,927 and 200,730 / 395,927); the GDM Obese row, where 42.3 should be 42.0 (17,904 / 42,670 = 41.96); and the GDM income band $43,973 to $56,396, where 26.4 should be 26.3 (11,292 / 42,859 = 26.347, which falls 0.003 below the lower rounding bound of 26.35). The first three are tier 2 table arithmetic and the income band is tier 3 minor rounding. The overall severity tier recorded is tier 2.

Two further checks are sealed as findings. In the Obese row, the GDM and non-GDM counts add to 101,371 (17,904 + 83,467), and the printed total is 101,374, a gap of 3. All 32 categorical rows were tested this way, and the other 31 add exactly. In the Results text, the PM10 odds ratio of 1.09 does not sit at the log-scale centre of its printed interval, 1.007 to 1.11, whose midpoint is 1.057.

Sealed as REPRODUCED_CLEAN: three Table 1 checks covering 14 cells on the printed column n (passive smoking, chronic hypertension, and season in the GDM and non-GDM columns), and two Table 3 odds ratios on the log scale, krigged mixture 1.095 (1.082 to 1.108) and constituent mixture 1.258 (1.206 to 1.314). Both pass as originally published. The 2022 corrigendum replaced both odds ratios and their intervals, so these two passing checks describe the original article and do not support the original values as final. The corrected ratios are not the exponentials of the unchanged log odds ratios (exp 0.091 is 1.095 and exp 0.229 is 1.257, derived), and the corrigendum's basis for them was not audited. For the Table 3 pair, the coefficient sums are also consistent: the krigged mixture coefficients 0.031, −0.051 and 0.111 sum to 0.091 exactly, and the five constituent coefficients sum to 0.228 against a printed 0.229, a difference inside the tolerance of five coefficients printed to three decimals. The positive-coefficient shares printed in the text (NO2 78%, PM2.5 22%, black carbon 48%, nitrate 29%, ammonium 23%) reproduce from those coefficients.

Run by hand and not sealed: the single-pollutant odds ratios in the abstract and Results text for NO2 (1.176, 1.147 to 1.205), PM2.5 (1.12, 1.09 to 1.14) and O3 (0.77, 0.75 to 0.78) pass the log-scale midpoint check. The PM10 ratio (1.09, 1.007 to 1.11) fails it and is sealed as described above. The Table 1 weighted means for maternal age (30.3 from 32.6 and 30.0) and PM2.5 (11.6) reproduce. The weighted mean of krigged PM10 (28.51 from 28.6 and 28.5 at the printed group sizes) differs from the printed total of 28.6 by 0.09, which is within the 2 half-unit tolerance of a weighted-mean comparison, so it is not a finding. Table 2 correlations match the coefficient statements in the text (0.83, 0.66, 0.61, −0.36, and the 0.53 to 0.91 range), by reading only; they print no n or p, so no significance test was run on them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed FINDING_CONFIRMED check, the kernel was rerun under each benign alternative denominator that the table could support, and no alternative reproduces the printed value. For the GDM smoking value, the alternatives are 42,970 (4.68) and the Never plus Ever subtotal of 40,959 (4.91); a printed 5.1 would need a denominator between 39,048 and 39,822, and no such subtotal is printed. For the non-GDM smoking value, 352,957 and 352,944 both give 5.06 and the Never plus Ever subtotal of 335,092 gives 5.33; a printed 4.7 would need a denominator between about 375,800 and 383,900. For the season row, 395,927 is the only denominator with zero unreported births, and it gives 49.30.

For the obese row, 42,970 gives 41.67 and the block sum of 42,670 gives 41.96; printed 42.3 would need a denominator between 42,281 and 42,386. The printed 42.3 percent of 42,670 corresponds to 18,049 cases, which is 145 more than the printed count of 17,904. Replacing 42.3 with 42.0 closes the printed GDM BMI column at 100.0, while the printed value sums to 100.3.

For the income row, 42,970 gives 26.28 and 42,859 gives 26.347; printed 26.4 would need a denominator between 42,687 and 42,848. The printed four GDM income percentages sum to 100.0, which is consistent with a largest-remainder adjustment in the source table, but the paper does not state one. With 26.3 the four sum to 99.9.

The paper does not footnote the unreported births in each block (for example 489 GDM births outside the insurance categories and 300 outside the BMI categories). The 76 cells that reproduce only on block sums are reported here and not sealed, because those sums are not printed numbers. The reproduction of most blocks on their own sums shows that the table's percentages use the block sums as denominators. Under them, the reproducing cells include the blocks with unreported births (race 66, education 768, income 111, BMI 300, insurance 489 in the GDM column), so the reproducing cells confirm that those blocks are the denominators the table uses.

## Falsification Checks & Alternative Explanations

The PM10 single-pollutant ratio in the Results text, 1.09 with a 95% CI of 1.007 to 1.11, was run through the log-scale midpoint check. The geometric midpoint of the bounds is 1.057, and the kernel flags the printed estimate as off-center (asymmetry z = 1.23). It is sealed as a finding. The first alternative is an asymmetric interval method. The Methods state multilevel logistic regression, which gives intervals that are symmetric on the log scale, and name no bootstrap or profile-likelihood method; with 395,927 births a likelihood-based interval would be almost symmetric as well. The other single-pollutant intervals (NO2, PM2.5 and O3) are symmetric. The second alternative is a transcription difference: a lower bound of 1.07 instead of 1.007 gives a symmetric interval with midpoint 1.0885, which rounds to the printed 1.09. The Figure 1 image, which is the source of these single-pollutant estimates, was not retrieved, so the printed value there was not checked. The paper does not say which value is intended. Under either lower bound the interval stays above 1, so the direction and the significance of the PM10 estimate do not change.

The Table 1 GDM and non-GDM means and standard deviations were not tested with a t statistic. The means and SDs are rounded to one decimal and the paper prints only P values, so the stated P less than 0.001 for PM2.5 and NO2 and P = 0.24 for PM10 cannot be recomputed from printed numbers without a test statistic. By hand, with approximate standard errors from the printed SDs, the PM10 difference of 0.1 gives a P value near 0.2, and the PM2.5 and NO2 differences give P values well below 0.001; these are approximate hand estimates and no kernel check was run on them.

Claims in the text that the tables do not contain were not checked: the 44% of women who moved during pregnancy, the 13% who moved more than once, the 12% of GDM cases diagnosed in the first trimester, the 78% diagnosed after late second trimester, the 64% overweight or obese share among Hispanic mothers, and the Moran's I statistic. Methods exclusion counts (8,912; 680; 7,454; 5,518; 30,355) are sequential and cannot be tested against 395,927 from the printed numbers.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on six sealed checks: four Table 1 percentage rows, one Table 1 row total and one odds-ratio interval in the Results text. The headline outcome of the paper, the mixture odds ratios for air pollution and GDM, is not affected by any sealed check, so the headline impact is recorded as does_not_affect_headline. The Table 1 findings are descriptive and concern how the counts were transcribed or reported, not the estimates. Whether the smoking columns were swapped in the source or in production can only be settled from the authors' data.

The check is limited to the printed tables and text in the cached XML. Figure 1 and the supplementary appendices were not retrieved. The denominators used are the block sums, which are the only denominators the printed counts support, but the paper does not footnote the unreported births in each block; a reader who assumes a different denominator would need the authors' data to confirm it. The corrigendum's replacement odds ratios were read but not recomputed, because the paper does not print the inputs. Nothing in this bundle assesses the causal design, the confounding control, or the mixture method itself.
