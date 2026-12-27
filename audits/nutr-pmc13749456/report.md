# Audit Report: Sex differences in cardiovascular-kidney-metabolic syndrome: the FINE-HEART pooled analysis.

- Work ID: `nutr-pmc13749456`
- Track: `nutrition-epi`
- DOI: `10.1093/eurheartj/ehag162`
- PMCID: `PMC13749456`
- Journal: European heart journal

## Target Work & Canonical Source Anchors


- `pmc_pmc13749456` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13749456&retmode=xml` (SHA-256: `f02a3e0806aa079c38d5ccc56d4b494b6585c5b955fb878425a6c09ce11c7b7c`)
- `ctgov_nct02540993` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02540993` (SHA-256: `5713b878afd6498bb7b8bd670be8fb697b299fa304c58bffd1842d040d8043c3`)
- `ctgov_nct02545049` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02545049` (SHA-256: `248fb53c693c784b469c4229442bd0591ab60c4a1b751df66a94f303059fba68`)
- `ctgov_nct04435626` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04435626` (SHA-256: `5cfdead2bb1e2939698345fe844e3f087093ff73d37d01dffc865d2af21bb26d`)

The target is a prespecified pooled analysis of three randomized trials: FIDELIO-DKD and FIGARO-DKD (chronic kidney disease with type 2 diabetes) and FINEARTS-HF (heart failure with mildly reduced or preserved ejection fraction). The paper reports 18,991 participants, of whom 6,664 (35%) are women, with a median follow-up of 2.9 years. Every quotation and count below comes from the cached JATS full text. The three trial registry records were retrieved and hashed when the snapshot was taken, but they were not compared with the published outcomes, so no registry check is counted. The supplementary tables (Table S1 to Table S3) were not retrieved, so they were not downloaded or checked, and the CKM-stage percentages that appear only in figures were not read off the image files.

## Audited Claims & Verbatim Quotes

The audit covered the three printed tables (Table 1 baseline characteristics, Table 2 outcomes and Table 3 adverse events), the Results and Methods sentences that give counts, percentages or confidence intervals, and the Abstract figures that restate them. Representative verbatim passages, with their sources, are listed below.

- Table 1 header: "Men (n = 12 327) Women (n = 6664)", followed by rows such as "Asian 2742 (22.2) 1114 (16.7)".
- Table 3 header: "Placebo n = 6216 Finerenone n = 6111" for men and "Placebo n = 3274 Finerenone n = 3390" for women, followed by rows such as "Any serious adverse events 2259 (36.4%) 2157 (35.4%) 0.96 (0.89-1.03), P = .22".
- Results, Clinical outcomes: "During 2.9 years of median follow-up, 2177 participants (12%) experienced the primary outcome of HF hospitalization or CV death."
- Methods, Clinical outcomes: "Incident atrial fibrillation/flutter (AFF) was evaluated after excluding participants with baseline history of AFF (n = 2828)."
- Results, Prevalence of CKM syndrome: "Baseline use of SGLT2i (8% vs 10%, P < .001)" and "There was no difference in glycated haemoglobin (7% [IQR 6-8.3] vs 7.1% [IQR 6.3-8.1]; P = .88)".
- Table 1: "Baseline glycated haemoglobin (%) 7.1 [6.3-8.1] 7.0 [6.0-8.3] <.001".

## Deterministic Forensic Verification

Seventeen checks were sealed. Eight are REPRODUCED_CLEAN and nine are failures. The eight passing checks are: Table 1 race (4 categories by 2 sexes), region (5 by 2), BMI category (5 by 2), number of CKM conditions (3 by 2), the men's eGFR block (4 categories), 13 history, diuretic and medication rows (26 cells), the 13 Table 3 adverse-event percentages that reproduce on the printed column n, and the Table 2 event total (1333 + 844 = 2177 participants). Each Table 1 check conserves the printed sex totals, and every printed percentage in those checks reproduces at its printed decimals.

The nine failures are of two kinds. First, six Table 3 percentages do not reproduce on the n in their column header: serious adverse events in all four arms (men placebo 36.4 printed against 36.34 derived on n = 6216; men finerenone 35.4 against 35.30 on 6111; women placebo 35.5 against 35.37 on 3274; women finerenone 31.8 against 31.68 on 3390), and AKI leading to discontinuation in the men's placebo arm (9 patients, 0.2 printed against 0.145 on 6216) and the women's finerenone arm (5 patients, 0.2 against 0.147 on 3390).

Second, three text figures disagree with the tables. The text gives P = .88 and no difference for glycated haemoglobin by sex, while Table 1 prints <.001 for the same medians and ranges. The men's SGLT2i use is given as 10% (1165 of 12,327 is 9.45%). The atrial-fibrillation exclusion of n = 2828 differs from the 2600 men and 1777 women with that history in Table 1 (sum 4377, derived).

Thirteen further Table 3 cells were recorded but not sealed. They are potassium and systolic-pressure cells that miss the printed n. Within each arm, all rows of that block fit one smaller denominator (see the Counterfactual section), which probably counts patients with a follow-up measurement. The paper prints no denominator for those rows. Six confidence limits, one odds ratio and two P values were also recorded but not sealed (see below).

The verdict is FINDING_CONFIRMED. The percentage failures are small. The glycated haemoglobin P values lead to opposite statements about significance, but that comparison is not part of the abstract.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The odds ratios and Wald intervals for the sixteen finerenone-versus-placebo comparisons were recomputed from the printed event counts and the header n values (derived). Fifteen of the sixteen odds ratios reproduce at their printed two decimals. The exception is the men's discontinuation ratio, which is printed as 1.30 (1.08 to 1.48) but gives 1.27 from the counts; the printed interval is centred near 1.26 to 1.27, not 1.30. Thirty-two confidence limits were compared; twenty-six reproduce at the printed decimals and six differ by 0.01 in the last digit (men's potassium above 5.5, lower limit 2.20 against 2.19; men's potassium below 3.5, upper limit 0.50 against 0.49; women's discontinuation, upper limit 1.31 against 1.32; women's AKI-discontinuation, upper limit 6.74 against 6.73; women's potassium above 5.5, lower limit 1.87 against 1.88 and upper limit 2.56 against 2.57). The paper does not name its interval method, so these six limits were not sealed.

Of the sixteen printed P values, thirteen reproduce within rounding under the uncorrected chi-square test. The other three are discussed in the Falsification section and are not sealed. The percentages are the values that do not reproduce from the header n. For each arm, the printed percentages reproduce on the header n in only two to five of the eight rows. The sex totals (12,327 men; 6,664 women) reproduce none of the rows. Two patterns emerge. The serious-adverse-event rows each fit a denominator close to, but just below, the header n: 6197.5 to 6214.6 for men's placebo, 6084.6 to 6101.8 for men's finerenone, 3257.4 to 3266.6 for women's placebo and 3372.1 to 3382.7 for women's finerenone (all derived). The potassium and systolic-pressure rows fit a single smaller denominator within their arm: 6080.5 to 6118.2 (men's placebo), 6006.0 to 6042.6 (men's finerenone), 3185.9 to 3202.5 (women's placebo) and 3288.8 to 3308.9 (women's finerenone), all derived.

The serious-adverse-event rows cannot be explained by the potassium block denominator, and the potassium block cannot be explained by the serious-adverse-event denominator. Each sealed serious-adverse-event cell was tested against the other rows of its arm. At its own n-band, the potassium row for that arm is ruled out (for example, 453 / 6206 = 7.30%, against a printed 7.4%), so the serious-adverse-event cells are not excused by the block denominator. A safety population a few patients smaller than the header n would explain the serious-adverse-event rows, but the table prints no such n, and it would not explain the two AKI cells, which need at most 6000 and 3333 patients. The gaps are 0.053 to 0.13 percentage points for the sealed cells and 0.05 to 0.44 points for the potassium and blood-pressure cells.

## Falsification Checks & Alternative Explanations

Each sealed failure was rerun under the benign alternatives that the paper does not rule out: the header n, the sex total, and the single denominator that best fits the potassium block. The sex totals reproduce none of the failing cells. The header n reproduces none of the serious-adverse-event cells at their printed decimals. The potassium block denominator reproduces none of the serious-adverse-event cells, and it does not reproduce the men's placebo AKI cell (9 / 6100 = 0.15%, printed 0.2; derived). The paper states no alternative denominator for any row, so no alternative is a genuine non-finding.

Two P values are not sealed because the paper names no test for its safety comparisons and the rows do not use the header n exactly. For men's serious adverse events (printed .22) the uncorrected chi-square on the header n gives .2265, and for women's discontinuation (printed .79) it gives .7952. On the denominators that fit the serious-adverse-event percentages, the same test spans .18 to .30 and .76 to .83 (all derived), so both printed values are attainable.

The women's AKI-discontinuation P value (printed 0.52) was not sealed. Its uncorrected chi-square is 0.5103, but the Wald test on the paper's own printed odds ratio (1.61) and interval (0.38 to 6.73) gives 0.516, which rounds to 0.52. That reproduction is within the paper's own method, so the value was left unsealed.

Two text sentences admit more than one reading. The SGLT2i sentence gives "8% vs 10%" after the statement that women are less likely to receive the drug. The paragraph gives its HbA1c values women first, so the 10% was read as the men's value. Under the reverse reading both figures fail (derived 9.45% for men and 7.9% for women), so the sentence fails either way. The UACR sentence ("Men had a higher median UACR ... 183 mg/g ... vs 337 mg/g") agrees with Table 1 only if women are listed first. The order is not labelled, so no check was sealed on it.

For glycated haemoglobin, the text and Table 1 print the same medians and ranges, and the text names no subset, so they describe one comparison. The paper prints no test statistic, so it cannot be shown which P value is right. For atrial fibrillation, the Methods, the Table 1 label and the Table 2 footnote all describe the same population, and the paper prints no narrower definition, so no alternative explanation is available from the paper.

Other items were recorded but not sealed. The 2177 participants described as 12% of 18,991 (derived 11.46%) is not sealed: the denominator 18,991 is printed with a space, so it cannot be bound as a source token, and the sentence is listed for the reader to check. The Table 1 eGFR block for women sums to 6661 and the albuminuria blocks sum to 12,223 (men) and 6,559 (women), against sex totals of 6664, 12,327 and 6664. Each block's printed percentages reproduce on its own sum, but the paper prints no missing-count footnote, so the shortfalls were not sealed. The Methods give 5674, 7352 and 6001 as trial sizes; these sum to 19,027, and removing the 36 patients excluded after database lock gives the printed 18,991, so the flow reconciles. The GLP-1 percentages in the text (7% and 8%) use the indicated subgroups of the Figure 2C footnote, whose counts are not printed. The stage percentages appear only in figures.

For Table 2, each printed P value agrees with a log-scale Wald P computed from the printed hazard ratio and interval within the rounding of all three printed values. No standard error is printed, so no kernel check was counted for the primary or all-cause-mortality results.

## Limitations & Scope of Verdict

The verdict covers the cached full text and the tables and sentences it contains. The supplementary tables were not retrieved, so the supplementary subgroup and sensitivity analyses were not checked. Figure values were not read from image files. The registry records were not compared with the published outcomes. The paper gives no person-time, so the event rates in the Abstract (4.8 and 3.9 per 100 patient-years) cannot be recomputed. The Cox model standard errors are not printed, so the hazard ratios were checked only by the rounding-bounded recomputation described above.

The sealed findings concern table percentages and three text figures. They are classed as not affecting the headline claims in the Abstract: the sex differences in CKM stage and therapy use, the similar primary-outcome risk, the lower all-cause mortality, and the absence of sex-by-treatment interaction. None of the sealed items feeds those claims. The audit does not establish why the adverse-event percentages differ from the printed counts, and it does not assess the trial design, covariate choice or interaction analyses, which need the full model output.

Counts for this bundle: 17 checks sealed, 8 REPRODUCED_CLEAN and 9 failing. Rows and cells run: Table 1 (both sexes, 12 categorical blocks), Table 2 (13 hazard ratios with P values and one event sum), and Table 3 (32 percentage cells, 16 odds ratios, 16 P values and 32 confidence limits). Rows near a threshold and not sealed are listed in the Counterfactual and Falsification sections.
