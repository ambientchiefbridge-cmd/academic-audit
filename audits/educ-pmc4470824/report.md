# Audit Report: Cassava Intake and Vitamin A Status among Women and Preschool Children in Akwa-Ibom, Nigeria

- Work ID: `educ-pmc4470824`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0129436`
- PMCID: `PMC4470824`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a cluster-randomized cross-sectional survey of 660 households in 30 clusters in Akwa Ibom State, Nigeria, with fieldwork in August and October 2011. Dietary recall was completed for 587 households, and blood samples were drawn from 640 mother and child pairs. The Background defines the children as aged 6 to 59 months and the women as of childbearing age. The paper reports usual intake of cassava, red palm oil and micronutrients, and serum biomarkers of vitamin A, iron and infection status. The publication year is 2015.

The canonical source is the cached JATS XML, `pmc_pmc4470824` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4470824&retmode=xml`, SHA-256 `1196d6b654109c2841664441be5516c4d4d9bf9e02b2e1a6fadc461f88e1d298`. The abstract, the four printed tables and the Results and Discussion text were examined in that XML. Figures 1 and 2 are images and were not read; no value in this report comes from a figure. The PDF and any supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

Four abstract or text claims disagree with a printed table, and one table row disagrees with its own interval. Each is sealed.

1. Abstract, Results: "Mean (±SD) cassava intake (expressed as raw fresh weight) was 348 ± 317 grams/day among children". The Results text states "348 ± 317 grams/day for children 24-59 mo", and Table 3 prints 276.8 ± 301.2 for all subjects aged 6 to 59 months. The 348 figure is the 24 to 59 month column (348.1 ± 317.0). Sealed as chk-2.
2. Abstract, Results: "Daily cassava consumption frequency was 92% and 95% among children and women". Table 3 prints 82 for all children aged 6 to 59 months, 66 for 6 to 23 months and 92 for 24 to 59 months. The Results text names 92% for "children 24-59 mo". Sealed as chk-3.
3. Results, dietary intake: "The prevalence of inadequate iron intake was also very high for children (84%) and women (96%) if considered 5% bioavailability". Table 4 prints 84.8 for children at 5% bioavailability. Sealed as chk-1.
4. Results, dietary intake: "166 ± 234 grams/day for children 6-23 mo". Table 3 prints 165.5 ± 235.5 for the same column. Sealed as chk-4 on the SD term only, because the mean term reproduces.
5. Table 1, characteristics of women: "Age (years) 28.2 ± 7.9 331, 347". The printed 95% confidence interval does not contain the printed mean. Sealed as chk-5.

The Results text also says "daily median intake" for values that Table 3 captions call usual mean intakes. This is a wording point and is not a numeric check.

The folate statement "Fifty percent of women and 38% of children had inadequate intake of folate" prints the women's value as a word. Table 4 prints 51.7 for women. A word cannot be bound to a numeric input, so this pair is not sealed.

## Deterministic Forensic Verification

Five checks were sealed: four `claim_consistency` checks in `matched` mode and one `regression_consistency` check of interval containment (chk-5). Each matched check compares two printed values for the same endpoint, population, scale and unit, with distinct locations. The tolerance is the sum of the two half units of the printed decimals.

- chk-1: 84 (integer, Results) against 84.8 (one decimal, Table 4). Tolerance 0.55. Gap 0.8. Fails.
- chk-2: 348 (integer, Abstract) against 276.8 (one decimal, Table 3, 6 to 59 months). Tolerance 0.55. Gap 71.2. Fails.
- chk-3: 92 (integer, Abstract) against 82 (integer, Table 3, 6 to 59 months). Tolerance 1.0. Gap 10. Fails.
- chk-4: 234 (integer, Results) against 235.5 (one decimal, Table 3, 6 to 23 months). Tolerance 0.55. Gap 1.5. Fails.
- chk-5: mean 28.2 against its printed 95% interval, 331 to 347 (Table 1, women's age). The interval does not contain the mean. Fails.

Eleven further matched pairs were run through the same comparison function and reproduce: infection 18.2 against 18.1 (women; the gap of 0.1 equals the tolerance); protein 30 against 29.9 (children); protein 8 against 7.9 (women); folate 38 against 37.8 (children); adjusted ferritin 9.7 against 9.65 (women; gap 0.05, tolerance 0.055); mean cassava 166 against 165.5 (children 6 to 23 months; gap 0.5, tolerance 0.55); abstract cassava 940 against 939.8 (women); abstract median vitamin A 1038 (children) and 2441 (women) against Table 4; abstract vitamin A deficiency 16.9 (children) and 3.4 (women) against Table 2. The threshold cases are the infection pair, the mean pair and the ferritin pair, and they are not sealed.

Printed values that no kernel mode can test were examined and left unsealed:

- Table 2, AGP at least 1 g/L. The printed prevalence is 59.7% for children, while the early plus late convalescence rows sum to 25.1 + 33.5 = 58.6%. For women, the printed 14.5% compares with 5.31 + 8.84 = 14.15%. The footnote defines the four infection categories at the individual level, so these rows share a denominator. Counts derived from the printed percentages (children 138 + 184 of 549; women 33 + 55 of 622) reproduce the category rows (derived), so the gaps of 1.1 and 0.35 points are not rounding. No kernel mode takes percentage-only partitions.
- Table 1, women's BMI. The mean is 24.0 with SD 4.7. The printed categories are thin 3.6%, normal 21.7%, overweight 10.4% and obese 64.3%. Using the lower bound of each category (30, 25, 18.5 and 0), the smallest mean these shares allow is 25.90 (derived). Lowering each share by its half unit leaves a minimum of at least 25.86, above the printed mean's upper bound of 24.05. The text's "74.7% overweight or obese" agrees with the table.
- Table 1, women's BMI interval. The printed half width is 0.25. At SD 4.7 and n = 622 the half width would be about 0.37 (derived), and the printed width implies n of about 1,358 (derived). No weighting or design effect is stated.
- Results, iron deficiency. The text gives 22% of children at the 30 μg/L threshold "in the presence of infection". Table 2 prints 22.0 unadjusted and 27.7 adjusted. The adjustment of the 22% figure is not stated, so the comparison is not sealed.
- Results and Discussion, portions of intake. The Discussion's 20 and 40 grams per day for red palm oil do not name a population, and Table 3 gives 17.6 and 39.1 for all subjects and 19.4 and 40.4 for consumers. Not sealed.
- Methods, samples. The text states 1,270 blood samples from 640 mother and child pairs. Two samples per pair would give 1,280, and the paper gives no account of missing samples. No kernel mode tests this count.

Recomputed and reproducing: children's stunting mean -1.04 with SD 1.8 gives bounds -1.19 and -0.89 at n = 549 (derived -1.191 and -0.889). Children's wasting mean -0.08 with SD 1.59 gives bounds -0.21 and 0.05 at n = 584 (derived -0.209 and 0.049). These are confidence-interval recomputations and are not counted as substantive checks.

Not substantive: Table 3 means are NCI usual-intake estimates rather than raw means, so subgroup weighted-mean conservation (228 + 356 = 584) does not apply. The count sums 506 + 78 = 584 and 228 + 356 = 584 are count-only.

Rows run: 15 matched pairs through the kernel comparison, of which 4 failed and were sealed and 11 reproduced. One word-form pair was not bound. Printed-value checks and two confidence-interval recomputations were done by hand and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed mismatch would reproduce under a single change to the printed text value. chk-1 reproduces if the text printed 85, the nearest integer to 84.8. chk-2 reproduces if the abstract printed 277, the nearest integer to 276.8 (the tolerance admits 276.25 to 277.35), or if the population were the 24 to 59 month column. chk-3 reproduces if the abstract printed 82. chk-4 reproduces if the text printed 235 or 236, the integers within 0.55 of the table's 235.5. chk-5 is consistent with an interval computed in months: 28.2 years is 338.4 months, and 331 and 347 months are 27.6 and 28.9 years (derived).

Truncation would give 84 for chk-1, but the paper rejects truncation for its own integers: children folate 37.8 is printed as 38, women protein 7.9 as 8, and women calcium 95.7 as 96. Under truncation these would print 37, 7 and 95. No other benign rounding reading closes the chk-1 gap of 0.8 points against a tolerance of 0.55.

The abstract's 348 and 92 match the 24 to 59 month column exactly. The abstract labels the population as "children", and the Background defines children as aged 6 to 59 months. Under that definition the table's values are 276.8 and 82. The sensitivity of the conclusion to this choice is recorded in the headline note.

## Falsification Checks & Alternative Explanations

For each sealed check, the two sides match on endpoint, population, arm, time, adjustment, scale and unit, and the locations differ.

chk-1: the alternatives tested are truncation (rejected by the paper's own rounding), the 10% bioavailability row (it prints 37.4 for children, not 84), a different children population (the Table 4 children column is the only one, with n = 584 as 506 plus 78), and a confusion with the women's value (Table 4 prints 95.7 for women, and the text gives 96).

chk-2: the alternatives are that the abstract meant the 24 to 59 month column (the Results text says so, so the abstract label is the point at issue); that the consumers-only mean (338.9) was meant (it does not give 348); and that rounding explains a gap of 71.2 grams (it cannot).

chk-3: the alternatives are that the abstract meant the 24 to 59 month column (92% exactly, as the Results text names it); that the figure is a different denominator (the all-children value 82% lies between 66% and 92%, as a pooled figure should); and that rounding explains a gap of 10 points (it cannot).

chk-4: the alternatives are rounding (a gap of 1.5 against a tolerance of 0.55 is outside it); the consumers-only SD (250.4 does not give 234); and an n minus 1 convention (it changes the SD by about 0.2 percent at n = 228, derived, which cannot turn 235.5 into 234).

chk-5: the only reading found that fits the interval is a change of unit from years to months. The row is labelled in years and the paper states no second unit, so the printed interval remains inconsistent with the row as labelled.

None of the five mismatches is cleared by a reading tested.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached JATS XML, including the abstract. The raw survey data, supplementary files and the PDF were not retrieved, so no recomputation from microdata was possible. Usual-intake values were not recomputed, because the NCI method cannot be reproduced from printed values. Figures 1 and 2 were not read.

The headline impact is recorded as unclear for chk-2 and chk-3, because they concern the abstract's cassava intake and consumption figures. The paper's stated conclusion is that cassava consumption and vitamin A intake were high, and that holds under the table's all-children values (276.8 grams and 82%). The chk-1, chk-4 and chk-5 mismatches are recorded as not affecting the headline, because iron inadequacy, the SD of intake and women's age are not stated conclusions. These impact calls are interpretations of the printed conclusions and have not been reviewed.

The unsealed items in the verification section are listed with their reasons and are not findings under the kernel. They are not scored in the verdict.
