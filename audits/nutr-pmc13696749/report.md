# Audit Report: Neuropathologic features of cognitively defined Alzheimer's disease subgroups in the Adult Changes in Thought study.

- Work ID: `nutr-pmc13696749`
- Track: `nutrition-epi`
- DOI: `10.1002/alz.71938`
- PMCID: `PMC13696749`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

- `pmc_pmc13696749` (`jats_xml`): canonical JATS full text (see the source record for the retrieval URL and hash)

The target is a community-based brain donation study from the Adult Changes in Thought cohort, published in Alzheimer's & Dementia (2026). It compares post mortem neuropathology across cognitively defined Alzheimer's disease dementia subgroups. The printed analytic sample is 885 participants with neuropathology, of whom 370 had AD dementia, split into five subgroups (AD no-domain, memory, visuospatial, language, executive). The paper has four tables: Table 1 (participant characteristics), Table 2 (cognitive domain scores), Table 3 (neuropathology counts and percentages) and Table 4 (odds ratios and omnibus P values). Table 1 and Table 3 are the tables with counts and percentages that can be recomputed; Table 2 prints means and standard deviations, and Table 4 prints odds ratios from regression models whose data are not printed. The supplement and figure images were not retrieved.

## Audited Claims & Verbatim Quotes

The checked claims are the printed percentages in Table 1 and Table 3, the subgroup shares in the abstract (54, 15, 15, 8 and 7 percent of the 370 AD dementia participants), and the descriptive statistics in Results section 3.1. Table 1 quotes include "Women 512 (58%) 238 (54%) 38 (49%) 129 (64%) 39 (70%) 31 (56%) 20 (65%) 17 (63%)" and "Hippocampal sclerosis was unavailable for 19 (2%) of participants." Table 3 quotes include the total-column entries of each block, for example "95 (11%) 68 (16%)" for ADNC score and "Thal phase was unavailable for 9 (1%) of participants." The abstract quote is "Of 885 participants with post mortem neuropathology, 370 had AD dementia: 54% AD-no domain, 15% AD-memory, 15% AD-visuospatial, 8% AD-language, and 7% AD-executive."

## Deterministic Forensic Verification

Seventeen contingency checks are sealed, all with the verdict REPRODUCED_CLEAN. They cover 160 printed percentages: 40 in the five binary demographic and comorbidity rows of Table 1 over the printed column n; 32 in the CERAD block and 32 in the CAA block of Table 3, both complete with column n as denominator; 50 in the total columns of the twelve Table 3 blocks, each over 885 minus the footnoted number of unavailable participants; the timed walking task total (45 of 660 assessed); and five abstract shares over 370.

Every sealed percentage rounds from its count to the printed integer at zero decimals, using the same denominator the paper uses. The count rows of each Table 3 block add up to the total column denominator implied by its footnote (for example 95+250+261+262 = 868 = 885 minus 17 for ADNC score), and the total column equals the sum of the No dementia, non-AD dementia and AD subgroup columns in every row. No sealed check fails.

Rows that were not sealed, with the reason. The subgroup-column percentages of the incomplete Table 3 blocks use each column's block total as denominator. That total is a sum of four to seven printed counts, which the binding gate cannot represent with two operands, so these cells were recomputed by hand. Each of them reproduces at zero decimals. The hippocampal sclerosis row has no printed per-column unavailability; the implied subgroup denominators fit the footnoted 19 unavailable participants (for example 24/53 = 45.3% for AD-memory, against a column n of 56). The Table 1 walking task subgroup columns use an assessed denominator per column that is not printed; the total column is sealed.

Table 4 odds ratios were checked by hand. Each OR lies inside its printed 95% CI and within 0.02 log units of the geometric midpoint of its CI, for all 84 ORs (14 rows by 6 comparisons). The omnibus P values are not reproducible from printed values, and no per-model P values are printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual test for the total columns is the denominator. Using 885 instead of 885 minus the footnoted unavailable count fails for 12 of the 50 total-column cells that have a footnote (among them ADNC score low, 250/885 = 28.2%, printed 29%; arteriolosclerosis moderate, 398/885 = 45.0%, printed 51% against 398/773 = 51.5%). The footnoted subtraction reproduces all 50 cells. For AD-memory hippocampal sclerosis, the printed 45% requires a denominator of 53, consistent with three missing participants among the 56 in that column; a denominator of 56 would print 43%. The footnoted unavailable counts therefore determine the printed total-column percentages, and no alternative denominator in this family was needed to reproduce them.

The Table 4 relative odds ratios in the abstract were reproduced as ratios of the printed marginal ORs against no dementia, so their reference group is AD-no domain. Each ratio matches its printed value to rounding.

## Falsification Checks & Alternative Explanations

The timed walking task denominator was tested under two alternatives. The paper states that the percentage is calculated among those assessed, and the footnote gives 225 not assessed, so the assessed total is 660. The total-column percentage of 7% reproduces from 45/660 (6.82%). A denominator of 885 would give 5.1% and is rejected.

The total-column denominators were tested against the alternative that the printed percentages use the full n of 885. That alternative fails for 12 of 50 cells, listed in the counterfactual section, so the footnoted subtraction is the denominator the paper uses.

Results section 3.1 statements were checked by hand. The prevalence figures (no dementia 49%, non-AD dementia 9%, AD dementia 42%, and the five subgroups at 23, 6, 6, 4 and 3 percent) reproduce from the printed counts over 885. Women are 58% overall and above 60% in each AD subgroup except visuospatial, which holds. Education and age ranges match Table 1. The statement that 885 participants were 15% of 5729 ACT participants reproduces.

Two statements were not counted. The Results paragraph gives P values of 0.019 for LATE-NC and 0.006 for HS among AD subgroups, and reports no significant vascular associations among AD subgroups (all P above 0.05). These are tests among the AD subgroups that are not printed in any table. Table 4 gives omnibus P values comparing each subgroup with no dementia (LATE-NC 0.002, HS below 0.001, gross infarcts 0.004), which are a different comparison. The two sets of values therefore cannot be compared, and no inconsistency is asserted. The abstract's description of AD dementia subgroup shares as 54, 15, 15, 8 and 7 percent is sealed in its own check.

## Limitations & Scope of Verdict

The verdict covers the printed descriptive counts and percentages in Tables 1 and 3, the abstract subgroup shares, and the odds ratios as printed. It does not assess the regression models, the inverse-probability weights, the adjustment set, or the omnibus tests, because the model data and weights are not printed. The supplement and figure images were not downloaded, so the Table 1 comparison of the analytic cohort with the broader ACT sample and the figure-based results were not checked. Table 2 prints means and standard deviations, and no count or percentage in it was tested. The verdict is REPRODUCED_CLEAN, which requires at least two substantive verified checks; seventeen were verified. The verdict does not assess whether the cognitive subgrouping is valid or whether the neuropathologic conclusions follow from the data.
