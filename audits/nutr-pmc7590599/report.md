# Audit Report: Pubertal timing and breast cancer risk in the Sister Study cohort.

- Work ID: `nutr-pmc7590599`
- Track: `nutrition-epi`
- DOI: `10.1186/s13058-020-01326-2`
- PMCID: `PMC7590599`
- Journal: Breast cancer research : BCR

## Target Work & Canonical Source Anchors

The audited source is the full-text JATS XML of the article, `pmc_pmc7590599` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7590599&retmode=xml` (SHA-256 `cd2a3855adb55eb0743d94505f0caf853762fac16e256b42ec3b51cacb9dc1e2`). The study is a prospective cohort of 49,686 analysed women (from 50,884 enrolled, 2003 to 2009) who have a sister with breast cancer. Exposures are age at thelarche (breast development), age at menarche, age reached adult height and the derived tempo variables. The outcome is incident invasive breast cancer or ductal carcinoma in situ, with 3,295 cases over a mean follow-up of 9.3 years. The analysis uses Cox proportional hazards models with attained age as the time scale and stratification by birth cohort.

The audited numbers are the printed contents of Table 1 (participant characteristics by age-at-thelarche group) and Table 2 (hazard ratios, confidence intervals and person-years), together with the abstract and the results and discussion sentences that quote those numbers. The supplementary files and the figure images were not downloaded or read for this audit, so the checks below rely on the article's full-text XML.

## Audited Claims & Verbatim Quotes

The central claims are the hazard ratios in Table 2 and the abstract: early thelarche (under 10 years) HR 1.23 (95% CI 1.03–1.46), early menarche (under 12 years) HR 1.10 (95% CI 1.01–1.20), and tempo HR 0.99 (95% CI 0.97–1.02) per 1-year longer interval. The printed Table 2 row for age at thelarche under 10 years reads "Age at thelarche < 10 years 15,806 135 1.22 1.03, 1.46 1.23 1.03, 1.46 1.15 0.95, 1.39", and the fully adjusted column carries the values the abstract reports.

Table 1 prints, for each of the four age-at-thelarche groups, the column N (1743, 13,569, 25,762 and 8,612), counts and column percentages for birth cohort, race/ethnicity, family income, relative weight at age 10 and relative height at age 10. The table footnote reads "Missing data are excluded from percentages." The Missing rows for relative weight (1, 26, 75, 22) and relative height (2, 18, 39, 5) are printed with no percentages.

The text states that there were "n = 64 women with missing childhood height and n = 124 missing childhood weight" and that "The mean age at menarche in the cohort was 12.6 years" and "the mean thelarche-menarche tempo was 0.4 years in our cohort". Each of these is a printed number that the table values can test. The abstract's statement that "3295 eligible women were diagnosed" and the Methods' "N = 50,884" were also compared with the tables.

## Deterministic Forensic Verification

Seventeen checks were sealed. Sixteen reproduced the printed values and one is a finding, at the smallest severity tier.

Table 1 was run as contingency checks, one per printed block, with the four age-at-thelarche groups as columns; the >13 years Taller cell is a separate sixth check. Column counts sum exactly to the printed column N in all five blocks. Sixty of the 72 printed percentages in these blocks are sealed, and all sixty reproduce at zero decimals. Twelve are recomputed by hand and not sealed: the 10-11 and 12-13 percentages of the relative weight and relative height blocks. Their denominators (the column N minus the Missing count, 13,543, 25,687, 13,551 and 25,723) need a comma-grouped printed operand, which the gate cannot parse. On those denominators all twelve reproduce at zero decimals. The one printed percentage in the 72 that does not reproduce is relative height, >13 years, Taller. That cell, 2,107 of 8,607 non-missing women, gives 24.48% (derived), which rounds to 24; the article prints 25. It is sealed as a separate check, `chk-t1-height-taller-over13`, and the other cells of that block are sealed as `chk-t1-relative-height`.

Table 2 person-year columns were run as `supplement_conservation` checks in denominator-conservation mode against the printed total of 459,726. The thelarche, tempo and menarche-to-height blocks sum exactly to the total. The age-at-menarche block sums to 459,725 (93,485 + 258,756 + 107,484), and the age-reached-adult-height block sums to 459,725 (116,762 + 188,674 + 154,289). Each is one person-year below the printed total. Person-years are a continuous quantity printed as whole numbers, so three rounded categories and a rounded total can differ by up to 2 (half a unit for each of four printed values). Both gaps are inside that tolerance, so neither block is sealed.

Two text-to-table matches passed: the missing-count sums (1 + 26 + 75 + 22 = 124 and 2 + 18 + 39 + 5 = 64) against the printed text counts. Two weighted-mean checks were run on the raw means that Table 1 prints by thelarche group, weighted by the printed group N. The menarche mean weights to 12.62 (derived), matching the printed 12.6. The tempo mean weights to 0.44 (derived), matching the printed 0.4 at one decimal.

Four Table 2 hazard-ratio cells were sealed under the log-scale CI midpoint rule: the fully adjusted columns for age at thelarche under 10 years and age at menarche under 12 years, and the mutually adjusted columns for tempo (continuous) and age at thelarche under 10 years. Fifty-four printed HR and CI cells were run in total, and all reproduced at two decimals. The other fifty cells are recorded as explained, not sealed. None of the 54 printed intervals failed the midpoint rule.

Sealed finding (severity tier 3, not affecting a headline estimate):

- `chk-t1-height-taller-over13`: Table 1, relative height, >13 years, Taller. Printed 25; derived 24.48 from 2,107 of 8,607.

Counts for this run: 6 contingency checks covering 60 sealed printed percentages (72 printed in total; 12 recomputed by hand and not sealed) and the column counts of every block; 5 `supplement_conservation` checks (3 on person-years, 2 on missing counts); 2 weighted-mean checks; 4 sealed log-ratio checks from 54 cells run. In total 17 checks are sealed, of which 16 are REPRODUCED_CLEAN and 1 is a finding.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the Table 1 height cell, the printed value 25 needs a denominator of 8,600 or fewer. At exactly 8,600 the share is 24.50, which rounds to 25 only under half-up rounding. The printed non-missing denominator is 8,607 and the printed N is 8,612, and both give 24. The printed count would need to be 2,109 or more over the 8,607 denominator (2,109 / 8,607 = 24.50) for the printed 25 to reproduce. A union denominator of 8,585 (the column N minus the weight and height Missing counts) would give 25, but the Middle income cell in the same column (4,940 of 8,585 = 57.54%, printed 57) rules it out. No other printed total or block sum in Table 1 gives a denominator near 8,600. Rounding twice (24.48 to 24.5, then to 25) would give the printed value, but the article does not describe it.

For the two Table 2 person-year blocks, the article does not print unrounded person-years. For example, three categories that each end in .4 before rounding would print a sum one unit below their rounded total. No printed value has to be wrong for the one-unit gap to appear.

The sealed discrepancy does not enter a hazard-ratio estimate, a confidence interval or a p value. It is a table mismatch of one percentage point. The headline associations in the abstract (thelarche, menarche, tempo) are unaffected, so it is marked `does_not_affect_headline`.

## Falsification Checks & Alternative Explanations

The Table 1 percentage finding was re-run under each plausible denominator. The non-missing denominator (8,607) and the printed N (8,612) both give 24. The union-missing denominator (8,585) gives 25 for the Taller cell, but it fails the Middle income cell in the same column, which is printed as 57 and computes to 58 on that denominator. The article's footnote, "Missing data are excluded from percentages," supports the non-missing denominator, and the other relative-height percentages in the same column (33 and 42) reproduce on it.

The twelve unsealed percentages were recomputed on their own denominators and reproduce, so they give no finding. The two person-year blocks that sum to 459,725 were tested against rounding. A one-unit gap is smaller than the 2 units that rounding three categories and a total can produce, so rounding accounts for it. The other three Table 2 blocks sum exactly to 459,726.

Alternative explanations for the hazard ratios themselves were not tested, because the article does not print p values or the model degrees of freedom. The heterogeneity p values quoted in Results and Figure 2 (0.19, 0.06, 0.33, 0.86) depend on model terms that are not printed, so they are untested. The Figure 1 joint-exposure estimate (30%, 95% CI 1.07–1.57) is a figure value and was not read from the image; its printed percentage and interval are consistent with a ratio of 1.30 (derived).

Text claims that depend on supplementary tables were not tested: the sensitivity range 1.18 to 1.31, the invasive and post-menopausal estimates of 1.32, the Spearman correlations and the 37% tempo-zero share. The Generations Study comparison is external to this article.

## Limitations & Scope of Verdict

The verdict covers the full-text XML of the article and its printed Tables 1 and 2, and the text sentences that quote them. Supplementary files (Additional files 1 to 6) were not downloaded for this audit, so the supplementary tables and the flow chart were not checked. Figure images were not read, so Figure 1 and Figure 2 values are untested. No p values are printed in Table 2, so no p-value check was possible.

The one finding is a small arithmetic mismatch: a percentage off by one unit. It does not change a hazard ratio or its interval. The finding verdict reports only this printed mismatch and does not evaluate the study design, the measurement of age at thelarche by recall, or the interpretation of the associations. The verdict is stated only for the deterministic checks listed above.
