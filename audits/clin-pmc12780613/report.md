# Audit Report: Efficacy and safety of fruquintinib in refractory metastatic colorectal cancer: a systematic review and meta-analysis.

- Work ID: `clin-pmc12780613`
- Track: `clinical-trials`
- DOI: `10.21037/jgo-2025-385`
- PMCID: `PMC12780613`
- Journal: Journal of gastrointestinal oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc12780613` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12780613&retmode=xml` (SHA-256: `2be5da39935ebf0cff2cb1da2814df76230e1a3f1242ab9149ee8fc904a99888`)

The target is a systematic review and meta-analysis of fruquintinib in refractory metastatic colorectal cancer, published in 2025. The paper reports 15 included studies, which correspond to 13 references, since two references (Xu 2017 and Xie 2024) each contribute two study arms. Three studies are randomized trials (Xu 2017 II, Li 2018 and Dasari 2023). The remaining studies are prospective or retrospective cohorts. Pooled outcomes are given for overall survival (OS), progression-free survival (PFS), objective response rate (ORR), disease control rate (DCR), and adverse events (AEs).

The canonical source is the PMC full-text JATS XML identified above. Its six tables and the body text were read in full. The text states that there are no supplementary files. Forest plots, the PRISMA flow diagram and the funnel plot (Figure S1) were not retrieved as image data, so no value in this bundle was read off a figure.

## Audited Claims & Verbatim Quotes

Five passages were audited against the printed tables.

1. Table 4, row "Fatal adverse events": beta 1 = 1.27, standard error 1.1298, z = 0.98, Prob > |z| = 0.32. The table footnote states that z is beta 1 divided by its standard error.
2. Table 2, row "He, 2025": printed DCR 43, with CR 0, PR 4, SD 38 and PD 34. The footnote states "DCR = CR + PR + SD".
3. Results text: "An exception was Li 2024 ( 10 ), which scored lower (3/7) due to limited reporting on efficacy and follow-up." Table 5 prints six stars and "High [6]" for the row Li, 2024 ( 10 ).
4. Safety paragraph: "A phase IV real-world study found treatment-emergent AEs in 76.2% of patients". The sentence cites reference 6 (Zhang 2022); the included study whose title names a phase IV design is reference 10 (Li 2024). Table 3, row Li, 2024, prints AE 2,169 and N 2,798.
5. Safety paragraph: "Grade 3 events included hypertension (6.6%), palmar erythrodysesthesia (2.2%)". Table 3, row Li, 2024, prints grade 3 hypertension 196 and grade 3 hand-foot skin reaction 67, both against N 2,798.

The Table 3 footnote reads "AE denominators vary based on reporting completeness; refer to individual study protocols for specifics".

## Deterministic Forensic Verification

Eight checks are sealed in total. Three are failing kernel checks on printed values and support the FINDING_CONFIRMED verdict. Five pass and are sealed as REPRODUCED_CLEAN: the pooled OS and PFS hazard ratios, the randomized-trial ORR and DCR relative risks, and the complete response row of Table 4. The verification output lists these eight checks.

- Check chk-fatal-ae-egger-se (regression_consistency). The printed beta 1 of 1.27 divided by the printed standard error of 1.1298 gives z = 1.124. Rounding the printed values gives a range of 1.1196 to 1.1286. The printed z is 0.98. The kernel returns REGRESSION_CI_STAT_IMPOSSIBILITY.
- Check chk-he2025-dcr-sum (supplement_conservation, denominator_conservation). The categories CR 0, PR 4 and SD 38 sum to 42. The printed DCR is 43. The kernel returns SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY.
- Check chk-li2024-nos-score (claim_consistency, matched). The text value 3 and the table value 6 differ by 3. The matched-mode tolerance is half a unit on each side, so the kernel returns CLAIM_CONSISTENCY_MISMATCH.

Passing and unsealed kernel runs, counted by the script after the last change:

- Egger regression rows: 9 run, 8 passed by the regression kernel, 1 sealed as a failure (fatal AE row).
- Egger z and p pairs (nhst, two-sided normal): 9 run, 9 passed. Two p values printed as less than 0.001 were rerun with the "<" operator.
- Ratio midpoints (table_ratio_and_subgroup, log_ratio_ci_midpoint): 4 run, 4 passed (OS HR 0.66, PFS HR 0.30, DCR RR 3.90, ORR RR 7.53).
- Table 2 ORR equal to CR + PR: 17 rows run, 17 passed by hand recomputation.
- Table 2 DCR equal to CR + PR + SD: 17 rows run, 16 passed, 1 sealed (He, 2025).
- Table 2 response categories against printed N: 17 rows run, 8 sum exactly to N, 9 fall short and are not sealed (see the falsification section).
- Table 1 percentages against printed N (feasibility of k/N at the printed precision): 68 run, 67 passed, 1 not sealed (Wang, 2024, RAS 65.4%).
- Safety percentages in the text against the Li 2024 row of Table 3: 3 run (76.2%, 6.6%, 2.2%), 3 do not reproduce, none sealed (see the falsification section).
- Text count claims against tables: 6 run, 5 passed (1,917; 1,963; 4,047; 4,566; 1,178), 1 not reproducible (15 studies, n = 3,703).

The rows checked by hand and not counted as kernel runs are the text percentages for Gou 2022 (ORR 11.1% and DCR 62.2%, both reproduced from printed counts over 45) and the text median values for Xu 2017 (PFS 5.80, OS 8.88), which agree with Table 2 at printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Fatal AE row. The printed SE of 1.1298 gives z = 1.124. A printed z of 0.98 needs an SE of about 1.296. An SE of 1.298 gives z = 0.978, which rounds to the printed 0.98. The printed SE has one more character than 1.298, so a one-character deletion would close the arithmetic. With z = 0.98, the two-sided normal p is 0.327, which rounds to 0.33. The printed 0.32 is inside the kernel tolerance. These figures are derived from the printed coefficient and SE. No degrees-of-freedom choice changes the result, because the mismatch is between the printed coefficient, its SE and its statistic.

He, 2025 DCR row. The footnote fixes the definition as CR + PR + SD. The printed categories give 42, not 43. If SD were 39, the DCR would be 43 and the four categories would sum to 77, the printed N. The printed SD of 38 and the printed DCR of 43 cannot both stand under the footnote definition. Which value is wrong is not determined from the paper.

Li 2024 quality score. The table value and the text value differ by 3 points on a 0 to 7 scale. The check records the difference and does not determine which value is correct.

## Falsification Checks & Alternative Explanations

Alternative readings of each sealed check were tested.

- Fatal AE row: a different degrees-of-freedom reference does not change the algebra, since the printed coefficient, SE and statistic are mutually inconsistent at the printed precision. A typographical error in the SE is the most likely reading, as noted above.
- He, 2025 DCR: the footnote defines the DCR, so no other denominator applies. The check is not a percentage and does not depend on a denominator.
- Li 2024 quality score: the text sentence does not name a domain or subscore, so a domain-level reading does not fit the value 3 of 7. No other Li 2024 row is printed in Table 5.

Checks run and not sealed, with the reason:

- Safety percentages in the text: the sentence on a phase IV real-world study gives treatment-emergent AEs in 76.2%, grade 3 hypertension in 6.6% and palmar erythrodysesthesia in 2.2%. Against the Li 2024 row (N 2,798) the printed counts 2,169, 196 and 67 give 77.52%, 7.01% and 2.40% (derived). The sentence cites reference 6 (Zhang 2022), not reference 10 (Li 2024), and it speaks of treatment-emergent events, a label Table 3 does not use. Zhang 2022 does not fit either: 98 of 110 (89.1%), 3 of 110 (2.7%) and 2 of 110 (1.8%). The Table 3 footnote adds that AE denominators vary. The population and endpoint behind the sentence are therefore not stated, and the comparison is not deterministic.
- Table 2 categories short of printed N: Xu 2017 I (3 of 42), Xu 2017 II (3 of 47), Xu 2017 placebo (2 of 24), Dasari 2023 FRESCO-2 (66 of 461), Dasari 2023 placebo (50 of 230), Deng 2023 (6 of 55), Deng 2023 regorafenib (2 of 50), Wang 2024 (64 of 140) and He 2025 (1 of 77, the row with the sealed DCR check). The table prints no not-evaluable column and the paper does not state that the categories are exhaustive, so the shortfall is not sealed.
- Deng 2023 percentages in the text: ORR 6.1% for fruquintinib equals 3/49, DCR 65.3% equals 32/49, regorafenib DCR 54.2% equals 26/48, and regorafenib ORR 2.0% equals 1/50. The first three fit the sum of response categories, the last fits the printed N. The paper gives no reason for the categories to sum to less than N, so these are listed as unsealed.
- Wang 2024 RAS mutation 65.4% (Table 1): no count at N 140 gives 65.4% (nearest values 91/140 = 65.0% and 92/140 = 65.7%). The other Wang 2024 percentages fit N 140. A grim binding needs a printed 100 to convert the percentage to a proportion, and the paper prints no standalone 100, so the check cannot be bound. The feasibility result is reported here and not sealed.
- Text count "15 studies; n=3,703": the FQ-arm N values in Table 1 sum to 4,761, and excluding Li 2024 gives 1,963. No subset found by the script reproduces 3,703 without an unstated rule. Listed as unsealed.
- Table 4 study counts (for example 14 for ORR) match the number of FQ study arms with printed values rather than the number of references, which the text uses (12 for ORR). This is a difference of unit, not a finding. The fatal AE count of 12 does not match the 13 FQ rows with printed fatal counts. The unit used for that row cannot be determined from the paper, so it is listed as unsealed.
- Pooled random-effects estimates (for example the pooled ORR 4.9% and pooled AE rate 86.7%) cannot be recomputed from printed data because the random-effects weights are not printed. Their confidence intervals are symmetric about the point estimate within rounding.
- Log-midpoint check for RR 7.53 (1.45 to 39.28): the midpoint of the log interval is 7.547. The kernel returns REPRODUCED_CLEAN within its tolerance, and this is not sealed.
- Text against Table 2 for Xu 2024: the text gives MSS-subgroup values of OS 19.8 months, PFS 5.5 months and DCR 84.3%. The subgroup is not printed in any table, so the values cannot be tested.
- Citation numbering: Table 5 labels the row "Wang, 2024 ( 15 )", but reference 15 is He 2025 and Wang 2024 is reference 16. This is a labelling error and not a numeric claim.
- Text describes Xu 2017 phase Ib as part of an RCT, while Table 1 labels that study prospective. This is a description difference and is not numeric.
- The efficacy section gives FRESCO PFS HR 0.26 and OS HR 0.65. These are single-trial values, not the pooled values (0.30 and 0.66), so they are different quantities and are not compared.

## Limitations & Scope of Verdict

The verdict covers the tables and text of the JATS XML only. Supplementary files are listed as none by the paper and were not retrieved. Forest plots, the PRISMA flow diagram and Figure S1 were not retrieved as image data and no figure values were read. Pooled random-effects estimates were not recomputed, as their weights are not printed. The PubMed, Embase, OVID and Cochrane search records and the ClinicalTrials.gov entries were not retrieved, so no search result or registry entry is verified. The PRISMA checklist at the journal site was not retrieved.

The three sealed findings are all small arithmetic or reporting inconsistencies. Their effect on the pooled survival and response estimates is not shown by this audit. The pooled hazard ratios for OS and PFS were checked against their printed intervals and are consistent with them within rounding. The verdict does not assess whether the included studies are comparable, whether the pooling choices are appropriate, or whether the conclusions follow from the evidence. It reports only what the printed numbers do and do not reproduce.
