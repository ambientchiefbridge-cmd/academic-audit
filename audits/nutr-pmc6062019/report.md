# Audit Report: Identification of 613 new loci associated with heel bone mineral density and a polygenic risk score for bone mineral density, osteoporosis and fracture.

- Work ID: `nutr-pmc6062019`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0200785`
- PMCID: `PMC6062019`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2018 genome-wide association study by Kim et al. of estimated heel bone mineral density (eBMD, a quantitative ultrasound T-score) in UK Biobank participants of European ancestry. The study reports 1,362 independent SNPs in 899 loci (613 new), a polygenic risk score built with LDpred and LASSO, and a combined score (BOG) for low eBMD, osteoporosis and fracture.

- `pmc_pmc6062019` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6062019&retmode=xml` (SHA-256: `81c9fd8d0c1d69385114dde37a667cf25bf2c7436313bc08bef1fd9efdc82ef2`)

The audit uses the JATS XML of the article, including its two main-text tables, the Results, Methods, Discussion, abstract and figure captions. Figure values are taken from the printed text; no figure image was read. Supplementary files S1 to S7 were not retrieved. Crossref lists a Correction dated 2019-03-13 (doi 10.1371/journal.pone.0213962; PMC6415842). The notice was read on PMC during review. It changes the linkage disequilibrium score regression intercept from 1.21 to 1.05 and adds comments on study limitations. It does not address any number sealed here.

## Audited Claims & Verbatim Quotes

The quotes below were verified against the cached XML with the verifier and are reproduced in `proof.json`.

1. Table 1, sex row: "(N = 217,674; 55%) (N = 177,253; 45%)", under the caption "Demographic characteristics of the UK Biobank cohort."
2. Results, first paragraph: "The result was a cohort of 394,929 individuals with genotype and phenotype data ( Table 1 )."
3. Methods, LASSO paragraph: "the UK Biobank cohort was divided into three parts", followed by "cohort A (50,000 individuals), cohort B (300,000 individuals) and cohort C (remaining, 44,924 individuals)."
4. Results, PRS paragraph: "the cohort was split into a training set (350,000 individuals) and a validation set (44,924 individuals)." The LDpred paragraph repeats the split as "validated on the remaining 44,924 individuals."
5. Results, LASSO4 bin paragraph: "Individuals in the lowest bin (2.2% of the total) had eBMD measurements with an average T-score of -1.37 (-0.94 to 2.81; 95% CI)", which "was 0.934 T-score units lower than the middle bin".
6. Results, fracture paragraph: "Of the 142,417 SNPs showing a genome-wide significant association to eBMD, 1,523 SNPs (1.1%) showed a significant association to bone fracture."
7. Results, LASSO4 cumulative paragraph: "with 50% of the total effect contributed by the top 21% of predictors (4,885/22,886)."
8. Abstract: "an increase in risk for fracture of 1.87 fold"; Results, BOG fracture paragraph: "a 1.88 fold increased risk for bone fracture relative to the middle bin (1.87 to 1.88; 95% CI)."
9. Table 2, GWS_PRS row: "GWS_PRS NA 1,182 None 0.370 (0.362 to 0.378)", with the text "the correlation with eBMD was 0.370."

Every printed number in these quotes is printed; no number in this report is read from an image.

## Deterministic Forensic Verification

The audit ran 7 kernel rows and sealed all 7. Four are FINDING_CONFIRMED (chk-1 to chk-4). Three are REPRODUCED_CLEAN (chk-5 to chk-7), and they are the substantive passing checks: each is a printed count with a printed percentage or a printed total that reproduces.

- chk-1, `supplement_conservation`, Table 1 sex counts. The counts 217,674 and 177,253 sum to 394,927 (derived). The printed cohort total is 394,929, so the gap is 2. Both printed percentages reproduce on either denominator. FINDING_CONFIRMED, tier 2.
- chk-2, `supplement_conservation`, Methods LASSO cohort split. The parts 50,000, 300,000 and 44,924 sum to 394,924 (derived), 5 below 394,929. The paper calls cohort C "remaining", which would make it 44,929 (derived). FINDING_CONFIRMED, tier 2.
- chk-3, `supplement_conservation`, Results PRS cohort split. The parts 350,000 and 44,924 sum to 394,924 (derived), 5 below 394,929. FINDING_CONFIRMED, tier 2.
- chk-4, `regression_consistency`, lowest LASSO4 bin. The printed mean -1.37 lies below the printed lower limit of -0.94 by 0.43 (derived). The estimate is outside its own printed interval. FINDING_CONFIRMED, tier 2.
- chk-5, `contingency`, Table 1 sex percentages. 217,674 / 394,929 = 55.12% and 177,253 / 394,929 = 44.88% (derived), which round to the printed 55% and 45%. REPRODUCED_CLEAN.
- chk-6, `contingency`, fracture SNP share. 1,523 / 142,417 = 1.069% (derived), which rounds to the printed 1.1%. REPRODUCED_CLEAN.
- chk-7, `contingency`, LASSO4 predictor share. 4,885 / 22,886 = 21.34% (derived), which rounds to the printed 21%. REPRODUCED_CLEAN.

Hand computations that were not sealed. (a) The 20 Table 2 intervals were recomputed by the Fisher-z method at n = 44,924, the cohort C size printed in the text. Nineteen reproduce within the rounding bounds of each printed correlation (derived). The Covar row (0.251, printed 0.240 to 0.262) does not: the Fisher-z interval is 0.242 to 0.260 (derived), and the paper does not state its interval method. (b) The text values 0.370, 0.305 to 0.084, 0.415, 0.496, 0.251 and -0.143 match Table 2. The printed 24.6% variance equals 0.496 squared (0.246, derived), and 2.0% equals 0.143 squared (0.020, derived). (c) The bin ratios 17.37, 6.19, 0.221, 1.52, 0.590 and 1.88 each lie inside their printed intervals, and each log-scale midpoint reproduces the printed ratio (derived). No p values are printed for them, so they are containment-only and not substantive.

Rows that miss or sit at a threshold and were not sealed, with reasons. The Covar interval is listed above. The abstract's 1.87-fold fracture value differs from the Results' 1.88 by 0.01; the Results interval (1.87 to 1.88) contains both values, and the gap equals the combined half-unit tolerance at two decimals. The Estrada SNP count is 62 in the Introduction and Results but 63 in the Results PRS paragraph, Table 2 footnote d and the Discussion; the one-SNP gap equals the combined half-unit tolerance for integer counts, so the matched-claim kernel passes it. The LDpred count is printed as the word "seven" in Methods and "nine" elsewhere, and a word cannot be bound. The fracture control counts (348,296 in Results, 451,457 in Methods) refer to populations the paper does not define. The fracture case sources (47,494 and 23,686) sum to 71,180 against a printed 59,378, and the overlap is not printed. The osteoporosis groups (455 and 28,819) sum to 29,274 against cohort C of 44,924, and the paper does not state the denominator. The Bonferroni threshold 3.56 x 10^-7 implies about 140,449 tests (derived), while 0.05 divided by 142,417 is 3.51 x 10^-7 (derived), and the paper does not state the test count. The Table 1 intervals labelled "95% CI" are symmetric about each printed mean, which fits mean plus or minus 1.96 SD of individual values; no kernel mode tests that label.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the count that closes the gap is a male count of 177,255 (394,929 minus 217,674, derived) or a female count of 217,676. A single changed digit in either count is enough. For chk-2, cohort C would read 44,929 (one digit changed), or the cohort total would read 394,924. For chk-3, the same two values apply, since the validation set is the complement of the training set. For chk-4, the estimate is 0.43 outside the lower limit. Half-unit rounding of the printed bounds moves each by 0.005 at most, so rounding cannot close the gap; the 0.934 contrast printed in the same sentence matches the interval midpoint of 0.935 (derived), which would be consistent with an interval printed for the contrast. The paper does not say so, and it prints a separate, much narrower interval for that contrast (0.927 to 0.942). For the correlation with the largest sensitivity to N, r = 0.496, changing N from 44,924 to 44,929 leaves the Fisher-z interval at 0.489 to 0.503 (derived), so the headline correlation does not move at printed precision.

## Falsification Checks & Alternative Explanations

Each sealed FINDING_CONFIRMED check was rerun under the benign alternatives the paper does not rule out. For chk-1, a different denominator does not help: 394,927 gives the same percentages, and the count gap remains. A missing-sex exclusion was tested against the Methods, which state that sex was determined by genotype and that mismatched individuals were excluded before the cohort was defined. No excluded count is printed, so the gap is not explained. For chk-2 and chk-3, the paper describes the parts as a division of the cohort ("divided into three parts", "remaining", "split into"). That wording rules out a silent exclusion, so the gap is treated as a discrepancy and not as a benign exclusion. For chk-4, the alternatives are a misprinted bound and an interval that belongs to the contrast. Both are possible, and the paper does not say which. The check is sealed as printed. The 62-versus-63 Estrada count and the 1.87-versus-1.88 fracture value are both inside the kernel's tolerance, so they are not sealed. The three passing checks test a count and its printed percentage, and no passing check tests a confidence interval.

## Limitations & Scope of Verdict

This verdict covers the two main-text tables and the printed text of the article. Supplementary files S1 to S7 were not retrieved, so the locus counts, the replication counts in S5, and the discrimination statistics in S7 were not recomputed. Figure values were not read from the images. The correlation intervals were recomputed by hand with the Fisher-z method, because no kernel mode tests correlation intervals from n. The four sealed FINDING_CONFIRMED checks concern count gaps of 2 and 5 individuals in cohort partitions and one printed interval in the Results text. They are not a judgement on the study's main conclusions.
