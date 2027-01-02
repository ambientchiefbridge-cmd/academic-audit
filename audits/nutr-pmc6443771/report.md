# Early pregnancy exposure to endocrine disrupting chemical mixtures are associated with inflammatory changes in maternal and neonatal circulation

## Target Work & Canonical Source Anchors

The target is a 2019 Scientific Reports article by Kelley and colleagues (DOI 10.1038/s41598-019-41134-z; PubMed Central PMC6443771). It reports urinary exposure measures from the first trimester and cytokine measurements in maternal plasma and cord blood for 56 mother-infant dyads drawn from the MMIP cohort. The canonical source is the PMC JATS full-text XML. Table 1 (subject characteristics and birth outcomes, caption "n = 56") is present in the XML with its cell values. Tables 2 to 6 are present as text rows with effect sizes, standard errors and P values. Figures 1 to 4 are images, and no value was read from a figure. The online supplement was not retrieved for this audit.

## Audited Claims & Verbatim Quotes

The claims tested are the Table 1 blocks for education, income, mode of delivery and infant sex, each with counts and percentages on n = 56. The sample size is quoted from the Table 1 caption ("Subject characteristics and birth outcomes (n = 56)") and from the Methods sentence "Subjects in the current analysis represent 56 mother-infant dyads". The education block is quoted as "Education High school 4 7.1 Some College 34 60.7 College Graduate 18 32.1". The income block is quoted as "Income ($USD) <49,000 8 14.3 50,000–100,000 22 39.3 >100,000 26 46.4". The mode block is quoted as "Mode of delivery Vaginal 37 66 Cesarean 19 34", and the infant sex block as "Infant sex Female 29 52 Male 27 48".

The Results text states "an average of 30 detected EDC exposures during the first trimester, including a mean of 12.8 metals, 10.5 phthalate metabolites, and 7.7 phenols". This sentence was checked arithmetically and is discussed below.

Table 1 also prints smoking rows ("Former Smoker 6 10.7", "Current Smoker 0 0"), married and white counts (56, 100%) and continuous rows with means, standard deviations and ranges. Table 2 and Table 3 print effect sizes with standard errors and P values, and their captions state the significance thresholds used for display.

## Deterministic Forensic Verification

Four checks are sealed. Each is a contingency check on one printed block of Table 1, with the printed counts, the block total and the printed percentages.

chk-1-education-partition: the counts 4, 34 and 18 sum to 56. The printed percentages 7.1, 60.7 and 32.1 reproduce as 4/56 = 7.14, 34/56 = 60.71 and 18/56 = 32.14. This check passes.

chk-2-income-partition: the counts 8, 22 and 26 sum to 56. The printed percentages 14.3, 39.3 and 46.4 reproduce as 8/56 = 14.29, 22/56 = 39.29 and 26/56 = 46.43. This check passes.

chk-3-delivery-mode-partition: the counts 37 and 19 sum to 56. The printed whole-number percentages 66 and 34 reproduce as 37/56 = 66.07 and 19/56 = 33.93. This check passes.

chk-4-infant-sex-partition: the counts 29 and 27 sum to 56. The printed whole-number percentages 52 and 48 reproduce as 29/56 = 51.79 and 27/56 = 48.21. This check passes.

Dry runs that were not sealed. The smoking rows (6 of 56 at 10.7%, and 0 at 0%) reproduce, but no never-smoker row is printed, so they do not form a partition. The married and white rows (56 of 56 at 100%) reproduce. The two integer-scored means were tested for feasibility at n = 56 and two decimals: a gravidity sum of 118 gives 2.11 and a parity sum of 72 gives 1.29, so both are feasible. Each continuous mean in Table 1 lies inside its printed range.

Table 3 gives nine regression rows with effect, standard error and P value. Each t statistic (effect divided by SE) gives a two-sided P value between the normal approximation and the value at one degree of freedom. For example, the first-trimester MIP-1 alpha row has t = 2.106, a normal-approximation P of 0.035, and a printed P of 0.043. The residual degrees of freedom are not stated, so no single P value can be fixed. Table 2 gives BH-adjusted P values, and the number of tests behind the correction is not stated, so the adjusted values cannot be recomputed.

The text sentence on detected exposures lists means of 12.8, 10.5 and 7.7, which sum to 31.0. The stated total is 30. The three listed categories are not stated to be mutually exclusive, so a sum above the total is not treated as a finding under this bundle's rules, and the sentence is listed as unsealed. The arithmetic also reconciles the text's exposure counts: 12 phthalates, 12 phenols and 17 metals make 41 exposures, which matches the 41 stated in the Methods.

Counts for this report, taken after the final seal: four checks are sealed and all four pass. Fourteen printed Table 1 percentages are in scope: ten in the four sealed blocks, two in the smoking rows and two in the married and white rows. All fourteen reproduce at their printed decimals, and there are zero sealed failures.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) shows how each sealed block was tested: the printed counts, the block total compared with n = 56, and the printed percentages compared with each count over 56. The blocks sum exactly to the sample size, so no missing-data explanation is needed for them.

For the text sentence, the sensitivity analysis is as follows. Each printed mean can be off by half a unit in its last digit, so the three means could sum to any value from 30.85 to 31.15. That range lies entirely above 30.5, so rounding cannot reconcile the sentence with a total of 30. Alternatives that would reconcile it are a total defined differently (for example a median rather than a mean), overlapping categories, or a different detection rule for the total. The paper states none of these.

For Table 3, the sensitivity analysis is the degrees of freedom. Across the nine rows, the printed P values are above the normal-approximation values and fall within the range from df 1 to the normal limit, so each is consistent with some residual df. If the residual df were near 48 (56 minus eight parameters), the printed values would sit slightly above the t-distribution values. The paper does not state the df, so the rows are not findings.

## Falsification Checks & Alternative Explanations

For the four sealed blocks, the methods quote used is "Subjects in the current analysis represent 56 mother-infant dyads". An alternative explanation for a block failing to sum would be unanswered items left out of the block. None of the four blocks fails, so the alternative does not arise here.

For the smoking block, the alternative explanation is an unprinted never-smoker category, which would make the block a partition. This explanation was not tested further because the row is not sealed.

For the text sentence, alternative explanations include a typographical error in the total (30 in place of 31), a median in place of a mean, and overlapping exposure categories. The paper does not say which applies, so the sentence is not treated as a finding.

For Table 2 and Table 3, alternative explanations include a residual df different from the one implied by the listed covariates, a missing covariate in the model, and the number of tests in the BH correction. None of these is printed, so the rows are not sealed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on four sealed partition checks in Table 1, which is more than the two substantive checks required. It covers the printed subject counts and percentages, the feasibility of the two integer means, and the text sentence on sample size and exposure counts. It does not cover the cytokine regressions in Tables 2 to 6, the Spearman correlations in Figures 1 to 3, the mixed-model results, or the principal-component associations, because their test statistics, degrees of freedom or number of tests are not printed. The online supplement was not retrieved. The verdict makes no statement about whether the reported associations are causal or generalize beyond the 56 dyads.

![Mechanism of the sealed Table 1 checks](diagrams/mechanism.svg)
