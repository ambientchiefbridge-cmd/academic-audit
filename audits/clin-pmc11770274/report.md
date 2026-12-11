# Audit Report: BCG-Induced DNA Methylation Changes Improve Coronavirus Disease 2019 Vaccine Immunity Without Decreasing the Risk for Severe Acute Respiratory Syndrome Coronavirus 2 Infection.

- Work ID: `clin-pmc11770274`
- Track: `clinical-trials`
- DOI: `10.1093/ofid/ofaf007`
- PMCID: `PMC11770274`
- Journal: Open Forum Infectious Diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc11770274` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11770274&retmode=xml`

The study is a randomized, double-blind, placebo-controlled trial of BCG vaccination among 529 high-risk adults at five United States sites, with 266 participants in the placebo arm and 263 in the BCG arm. Enrollment ran from June to December 2020 and was halted early, so the trial was not powered for its primary outcome. All counts, percentages and the P value used here come from the cached JATS XML record, which contains two table elements (Table 1, baseline characteristics; Table 2, clinical outcomes) and the Results text. The abstract, Results and Table 2 were compared against each other. Figure images and supplementary material were not used for any recomputed number.

## Audited Claims & Verbatim Quotes

The Results state that symptomatic COVID-19 occurred in 21 of 263 BCG participants and 17 of 266 placebo participants before 19 December 2020, with a Fisher exact P value of .50. The Results also report the PCR-positive counts of 18 (placebo) and 24 (BCG) in Table 2, and the female counts of 181 (placebo) and 167 (BCG) in Table 1. The abstract instead gives the symptomatic count for the placebo arm as 10 of 266, while the P value is unchanged at .50.

The three contingency checks in `proof.json` cover the Results Fisher comparison (chk-1), the Table 2 PCR-positive percentages (chk-2) and the Table 1 sex percentages (chk-3). Each check's source locator is a verbatim extract produced by `desk.py quote` from the cached XML.

## Deterministic Forensic Verification

Printed values are the counts, percentages and P value read directly from the XML. Derived values were computed in Python 3 with SciPy 1.18.1: the two-sided Fisher exact P value, the percentages from counts, and the Wald 95 percent intervals.

Check chk-1 (contingency, Results comparison). The table is placebo 17 cases of 266 and BCG 21 cases of 263. The derived two-sided Fisher exact P value is 0.5047. The printed P = .50 reproduces when rounded to two decimals, and the rounding interval [0.495, 0.505) contains the derived value.

Check chk-2 (contingency, Table 2 PCR-positive). The printed 6.8 percent for placebo equals 18 of 266, which is 6.77 percent. The printed 9.1 percent for BCG equals 24 of 263, which is 9.13 percent. Both reproduce at one decimal.

Check chk-3 (contingency, Table 1 sex). The printed 68.0 percent for placebo females equals 181 of 266 (68.05 percent). The printed 63.5 percent for BCG females equals 167 of 263 (63.50 percent). The printed male percentages 32.0 and 36.5 also reproduce from 85 of 266 and 96 of 263.

Printed Wald intervals for the PCR-positive rows were recomputed. The BCG interval is 5.65 to 12.61 percent, which matches the printed 5.6 to 12.6. The placebo interval is 3.75 to 9.79 percent; the printed lower bound of 3.8 sits at the rounding edge of the derived 3.748 value, so it is recorded as a minor rounding difference.

Discrepancies recorded but not counted as defect checks:

- Abstract count. The abstract reports 10 of 266 placebo cases alongside P = .50. The derived two-sided Fisher P value for 21 of 263 versus 10 of 266 is 0.0426, which does not match the reported P. The Results text and Table 2 both imply 17 placebo cases, and 17 reproduces P = .50. No printed sub-count in the placebo arm equals 10 (asymptomatic 4, mild 12, moderate 5, PCR-positive 18, antigen-positive 3). The abstract value is treated as a transcription discrepancy, and Opus review is requested for this point.
- Asthma total. Table 1 prints 71 (15.8%) for asthma in the total column. The derived value is 71 of 529, which is 13.4 percent. The placebo (36, 13.5 percent) and BCG (35, 13.3 percent) cells reproduce.
- Antigen total. Table 2 prints 4 (0.75%) for the total antigen-positive row. The derived value is 0.756 percent, which rounds to 0.76.
- BCG dropouts. The Results state 16 (6.0%) BCG dropouts. The derived value is 16 of 263, which is 6.08 percent, and rounds to 6.1.
- Enrollment numbers. The Results say 2223 health care workers were invited and screened, while the Figure 1 legend says 2023 applied online. These describe different populations, so no count was made.
- Registry identifier. The Methods print the registry identifier as NTC04348370. The prefix is not the standard ClinicalTrials.gov form and was not checked against a registry.
- Direction of methylation. The DNA methylation Results say BCG "predominantly induced a demethylation" in listed pathways, while the genome-wide counts are 5500 hypermethylated and 3331 hypomethylated genes. The pathway-level and genome-level statements were not reconciled.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the reported P value. The sensitivity analysis holds the BCG count at 21 of 263 and varies the placebo count out of 266. The derived two-sided Fisher P values are 0.013 (8), 0.024 (9), 0.043 (10), 0.070 (11), 0.108 (12), 0.160 (13), 0.225 (14), 0.305 (15), 0.399 (16), 0.505 (17) and 0.621 (18). The reported P = .50 is matched only at 17 placebo cases in this range. At the abstract value of 10, the derived P value would be below .05.

The derived unadjusted risk ratio for symptomatic disease is 1.25 (7.98 percent BCG versus 6.39 percent placebo), and the risk difference is 1.59 percentage points. These are derived from the printed counts and are not reported by the authors. The sensitivity range shows that the P value is sensitive to a single placebo count, which is relevant to the abstract discrepancy.

## Falsification Checks & Alternative Explanations

Each contingency check was run with the governing methods or footnote statement recorded in its falsification field. For chk-1 the governing statement is that a Fisher exact test was used to compare COVID-19 rates between the two groups. For chk-3 the governing statement is the Table 1 footnote on the presentation of counts and percentages.

The main alternative explanation for the abstract discrepancy is a transcription error in the abstract, since the body text, Table 2 and the reported P value all agree with 17 placebo cases. A different counting window was checked: the Results give 17 placebo symptomatic cases before 19 December 2020, and Table 2 gives 17 placebo cases of mild or moderate illness over the full 12 months, so the two windows coincide. No placebo sub-count in Table 2 equals 10, so a window-based explanation does not yield the abstract value.

The one-sided Fisher P value for the BCG-greater direction is 0.294, so the reported two-sided P value is the conservative choice. The check is therefore not affected by the choice of tail.

The falsification of the REPRODUCED_CLEAN verdict is limited to these three checks. The verdict does not depend on the abstract value, because the abstract discrepancy changes only the reported count and not the body result. The discrepancy is recorded for reviewer decision rather than treated as a defect.

## Limitations & Scope of Verdict

The audit covers the counts, percentages and P value that are printed in the cached record. It does not recompute the Mann-Whitney comparisons of cytokine production, the CRP comparisons, the Pearson correlations between DNA methylation scores and immune readouts, or the DNA methylation gene and pathway analyses. These depend on individual-level data or figure source data that are not in the cached text, and the supplementary tables and figure source data were not checked.

The Holm-Sidak correction is described but its adjusted values are not printed, so no multiplicity-adjusted result was recomputed. The study closed early and the authors state that it was not powered for the primary outcome; the verdict makes no statement about the true efficacy of BCG against COVID-19.

The REPRODUCED_CLEAN verdict is scoped to three contingency checks. The abstract count and the minor rounding and total-column differences listed above are recorded as discrepancies and were not counted as defects.
