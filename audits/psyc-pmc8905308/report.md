## Target Work & Canonical Source Anchors

This bundle covers "Clinical severity of, and effectiveness of mRNA vaccines against, covid-19 from omicron, delta, and alpha SARS-CoV-2 variants in the United States: prospective observational study", published in BMJ in 2022 (DOI 10.1136/bmj-2021-069761, PMC8905308). The canonical source is the cached JATS full-text XML for PMC8905308. Tables 1 and 2 are the principal numeric anchors. The results text supplies the counts and percentages that were compared with those tables. Supplementary tables S4 to S6 and supplementary figure S1 were not retrieved, so every statement that depends on them is outside this audit.

The paper reports a test-negative case-control design with 5728 cases and 5962 controls. The vaccine effectiveness estimates and the adjusted proportional odds ratios come from fitted models, and no model output is printed in a form that allows deterministic recomputation from the paper alone.

## Audited Claims & Verbatim Quotes

The audit tested every printed count, percentage and p value in Table 1 and Table 2, and every count-with-percentage statement in the results paragraphs on sequencing, vaccination, exclusions and in-hospital death. The main quoted statements are the following. The results text states that "582/5413 (11.7%) patients with covid-19 died within 28 days during the index hospital admission". The same paragraph gives 81/1060 (7.6%), 461/3788 (12.2%) and 40/565 (7.1%) for the three variant groups. Table 2 prints the outcome counts, percentages and chi-square p values for vaccinated and unvaccinated patients in each group. The methods state that "Missing values were not imputed". The abstract and results report vaccine effectiveness and adjusted odds ratios; those values are listed as not recomputed in the verification section.

## Deterministic Forensic Verification

Table 1 was checked in seven blocks (women; race and ethnicity; US Census region; long-term care, prior admission and tobacco; medical conditions; vaccination status; vaccine product). Each block was run as one contingency check with the printed counts and each printed percentage against its own printed group denominator. The race, region, vaccination status and vaccine product blocks were also run as count-sum reconciliations against the printed group sizes of 5962, 1072, 3951 and 559 controls and cases, and 3908, 119, 1080 and 291 vaccinated controls and cases. All 100 percentage cells in Table 1 reproduce at one decimal place.

Table 2 was checked row by row: 11 outcomes in each of the three variant groups, 33 rows in total. Each row was run as one contingency check covering the two printed percentages and the printed p value. The p value was recomputed as an uncorrected Pearson chi-square test on the 2 by 2 table formed from the printed vaccinated and unvaccinated counts and the printed group sizes; the non-event counts were derived by subtraction. All 66 percentages in Table 2 reproduce. Of the 33 p values, 32 reproduce at their printed precision. The alpha-group renal replacement therapy row does not: the recomputed p is 0.9048 and the printed value is 0.91.

Text percentages were run as 16 further checks: the sequencing proportions, the exclusion proportion, the complete-outcome proportion, the vaccinated proportions by variant period, and the six per-group death proportions. Fifteen reproduce. The overall death percentage does not: 582/5413 recomputes to 10.75%, which prints as 10.8%, not 11.7%.

Totals used in the text reconcile. The printed group deaths 81, 461 and 40 sum to 582. The unvaccinated deaths 76, 323 and 25 sum to 424, and the vaccinated deaths 5, 138 and 15 sum to 158, both as printed in the text. The printed outcome-group sizes 1060, 3788 and 565 sum to 5413, and 1072, 3951 and 559 sum to 5582. In total 56 checks were run and sealed. Of those, 54 reproduce and 2 do not.

Two sealed checks do not reproduce. The first is the text percentage 11.7% for 582/5413. The second is the alpha-group renal replacement therapy p value.

## Counterfactual Mechanism & Sensitivity Analysis

For the overall death percentage, the printed numerator and denominator were tested under each denominator the paper prints: 5413 gives 10.8%, 5728 gives 10.2%, and 5582 gives 10.4%. No printed denominator produces 11.7%. A numerator of about 633 deaths out of 5413 would produce 11.7%; the printed rounding band of 11.65% to 11.75% corresponds to between 631 and 636 deaths. The printed group deaths sum to 582, so the discrepancy is between the percentage and its printed numerator and denominator.

For the alpha-group renal replacement therapy row, the uncorrected chi-square p value is 0.9048, which rounds to 0.90. The Yates-corrected and Fisher exact p values are both 1.0000. The printed value of 0.91 differs from the uncorrected recomputation by 0.0052, slightly beyond the 0.005 half unit at two decimals. The row's percentages, 4.3% and 4.6%, reproduce from 5/116 and 43/944.

Several other p values sit close to a rounding boundary and were not rerun under alternatives, because they reproduce under the stated method. Delta-group myocardial infarction recomputes to 0.2251 (printed 0.23; difference 0.0049). Omicron-group renal replacement therapy recomputes to 0.8355 (printed 0.84; difference 0.0045). Omicron-group myocardial infarction recomputes to 0.9055 (printed 0.91; difference 0.0045). Omicron-group venous thromboembolism recomputes to 0.1541 (printed 0.15; difference 0.0041). These rows reproduce within the half unit and are listed here as near the boundary.

## Falsification Checks & Alternative Explanations

The death percentage could be consistent with a different population that the paper does not print. The results text states that 5413 of 5728 case patients had complete outcome data, and the sum of group outcome sizes equals 5413. No population stated in the paper gives 11.7%. The text does not identify a separate numerator for this sentence.

The alpha-group p value could depend on a correction, a test or a rounding convention. The printed table note states that the p values were obtained by chi-square testing without adjustment for other factors. Under that stated method the recomputed value is 0.9048. Under a Yates correction or the Fisher exact test the value is 1.0000. None of the three alternatives reproduces 0.91, so the difference is not explained by these choices.

Table 1 and Table 2 do not report the same case counts. Table 1 gives 1072, 3951 and 559 cases in the alpha, delta and omicron periods; Table 2 gives 1060, 3788 and 565 outcome-analysed patients. The results text states that 5413 patients had complete outcome data and that 146 cases were excluded from the vaccine-effectiveness analysis. The paper does not state which people form the Table 2 groups beyond complete outcome data, so the differences are reported here as unsealed. The omicron group in Table 2 is larger than in Table 1, which the text does not explain. These count differences were not sealed as findings.

Medians, interquartile ranges, and the length-of-stay row in Table 2 were not checked because they carry no counts. The adjusted odds ratios, the adjusted proportional odds ratios and the vaccine-effectiveness estimates with confidence intervals depend on model specifications that the paper does not print in recomputable form; they were not recomputed and are not counted.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached full-text XML. Supplementary tables and figures were not retrieved, and the audit relies on the printed tables for denominators. The derived non-event counts in the 2 by 2 tables are the audit's arithmetic and are not printed in the paper. Percentages were compared at the printed number of decimals with a half-unit tolerance.

The findings are provisional. The overall death percentage and the renal replacement therapy p value do not change the vaccine-effectiveness headline, which was not recomputed. The audit does not establish why either value differs from its recomputation. The unsealed count differences between Table 1 and Table 2 are listed above, and they are not counted as failures.

Two sealed rows, the overall death percentage and the alpha renal replacement p value, are the only failing checks. The overall verdict is FINDING_CONFIRMED with headline impact recorded as not affecting the headline finding.

![Count and percentage verification diagram](diagrams/mechanism.svg)
