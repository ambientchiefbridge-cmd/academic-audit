# Audit Report: Cytokines and tryptophan metabolites can predict depressive symptoms in pregnancy.

- Work ID: `nutr-pmc8789799`
- Track: `nutrition-epi`
- DOI: `10.1038/s41398-022-01801-8`
- PMCID: `PMC8789799`
- Journal: Translational Psychiatry (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc8789799` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8789799&retmode=xml` (SHA-256: `3965ce42d29558ce40b33f5b457459a23480b8cbbd264f5d2cfb52b145531eff`)
- `ctgov_nct02566980` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02566980` (SHA-256: `b043acdf79ed75883541b4c6e43bd6ac19a6eb97945a52ee69e6bdf480cf3e87`)

The target is a single-centre longitudinal cohort of 114 pregnant women in Grand Rapids, Michigan, recruited in 2015 to 2018. Plasma cytokines (IL-1 beta, IL-2, IL-6, IL-8, IL-10 and TNF) and tryptophan and kynurenine-pathway metabolites were measured at each trimester and postpartum. The authors used ordinal and logistic mixed-effects models, principal components, and Bayesian prediction models to relate these markers to Edinburgh Postnatal Depression Scale (EPDS) scores. The audit used the PMC JATS full text as the canonical source. The ClinicalTrials.gov record NCT02566980 was cached but was not compared with the publication. The supplementary tables and figures were not downloaded.

## Audited Claims & Verbatim Quotes

The audit tested the printed claims below. Each quote comes from the cached JATS text.

1. Table 1 prints race, highest education, annual household income and marital status, each as a count and a percentage of a population of N = 114. The Methods state that "Inclusion criteria for enrollment were: all races and national origins of pregnant females", and the cohort is described as "leaving 114 women in the final cohort".
2. The Methods state that "The following number of individuals without missing data for at least one of the analyses were included at each timepoint: 112 (1st trimester), 88 (2nd trimester), 82 (3rd trimester), 78 (postpartum)." The Results give the percentages of women with significant symptoms as "19.3%, 13.6%, 15.8%, and 14.1%".
3. The Abstract states that "the odds of experiencing significant depressive symptoms increased by >30% per median absolute deviation for both IL-1 beta and IL-6 (both P = 0.01)." The Results give IL-1 beta as an "OR increase of 32.3% (95% CI: 7.0, 63.6)" per MAD.
4. Table 2 prints a percent change in odds of 68.2 for rQK with a 95% credible interval of 138.8 to 146.0.

## Deterministic Forensic Verification

Three checks were sealed: one finding in Table 2 and two clean results in Table 1. The race block (2, 54, 30, 12 and 16) and the highest-education block (19, 31, 5, 41 and 18) each sum to 114 and reproduce every printed percentage at one decimal, so they are recorded as REPRODUCED_CLEAN. The methods sentence on the individuals included at each timepoint is the cited methods quote. Together these checks cover 10 printed percentages.

The Table 2 rQK row, in the column for the EPDS score, prints a percent change of 68.2 with a 95% credible interval of 138.8 to 146.0. The estimate is below the lower limit of its own interval. The other 15 estimates in the two outcome columns lie inside their intervals. This row is sealed as REGRESSION_CI_STAT_IMPOSSIBILITY, with tier 2 (table arithmetic) severity and no effect on the headline.

The household-income counts sum to 111 and the marital-status counts to 113, against N = 114. The printed percentages reproduce on N = 114 (for example, 41 / 114 = 36.0% and 46 / 114 = 40.4%). The paper does not state that the demographic answers are complete, and prints neither a missing row nor a block total. An unanswered item would explain the shortfall, so neither block is sealed.

Two of the four timepoint percentages do not reproduce on the numbers in the Methods. The first-trimester 19.3% has no whole-number count on 112 and fits 22 / 114. The third-trimester 15.8% has no whole-number count on 82 (13 / 82 = 15.9%). The 2nd-trimester (12 / 88) and postpartum (11 / 78) values reproduce. The Methods numbers count women included in at least one biomarker analysis, and the Results sentence does not say that it uses them, so the item is listed without a verdict.

Two further items are recorded without a verdict. First, the QUIN row gives P = 0.02, but the printed interval (1.8 to 96.6 per cent) implies a Wald P of 0.039 when recomputed on the log scale; a Bayesian or profile-likelihood interval may account for the difference. Second, the mean age is given as 25 in Methods, the average as 26 in Results, and the median as 25 in Table 1.

Items the audit did not seal, with the reason: the IL-1 beta odds-ratio values reproduce by hand (geometric midpoint 1.3231 against 1.323; Wald P 0.0098 against 0.01), but no kernel mode tests percent-change values, so no check was sealed. The 83.3% sensitivity (10 of 12) and the 37 of 114 (32%) figures were also reproduced by hand only. The PCA contribution column sums to 91.54%, consistent with the text, but the kernel has no PCA mode.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the rQK interval with its estimate outside it, and the two Table 1 blocks that reproduce.

For the timepoint percentages, the alternatives were the stated timepoint denominators (112, 88, 82 and 78) and the cohort size of 114. The 2nd and postpartum values reproduce on their stated denominators. The first-trimester value reproduces only on 88 or 114, and the third-trimester value only on 114, which suggests the printed percentages may have used a different denominator from the one stated in Methods.

For the rQK row, the printed estimate of 68.2 is below both bounds of its interval. The estimate may be misprinted, or the lower bound may be (for example, 38.8 or 13.8 rather than 138.8). Neither reading can be confirmed from the cached text. Under either reading the interval stays above zero, so the direction of the association is unchanged.

## Falsification Checks & Alternative Explanations

For the rQK row, three alternatives were tested. A change of scale, from percent change to odds ratio, keeps the order of the numbers and cannot bring the estimate inside the interval. An asymmetric Bayesian interval can sit unevenly around its estimate, but a 95% interval that excludes the central estimate altogether is not a usual summary of any posterior, and the paper describes no such case. A different unit for this row is not stated in the table notes, which give a special unit only for rKT.

For the income and marital-status blocks, unanswered questions are a plausible explanation that the paper does not rule out. For the timepoint percentages, a different number of women with a depression score at each visit is also plausible, and the table with those counts is in the supplement, which was not available.

The sealed finding is limited to printed numbers in one table row. The Bayesian and mixed models were not recomputed, and the headline association between the markers and depressive symptoms is not affected.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the cached JATS file. The supplementary tables and figures were not downloaded, so the model estimates (Tables S2 and S3), the per-timepoint medians (Table S1) and the ROC and PR curves (Fig. S1) were not checked. Individual-level records were not available, so the mixed-effects and Bayesian models could not be refitted. The ClinicalTrials.gov record was cached but not compared with the publication.

Rows run: 4 Table 1 blocks (race, education, income, marital status), with 2 additional single-category rows checked by hand, and 1 Table 2 PCA contribution column. The 16 Table 2 estimates were tested for containment. Checks sealed: 3 (2 REPRODUCED_CLEAN, 1 finding). The finding does not affect the headline and has tier 2 (table arithmetic) severity. Items listed without a verdict: the income and marital-status blocks, the timepoint denominators, the QUIN P value, and the age statistic.
