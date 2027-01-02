# Audit Report: Anti-LAG-3 with or without anti-PD-1 in recurrent glioblastoma: a phase 1 trial.

- Work ID: `clin-pmc13375532`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04475-7`
- PMCID: `PMC13375532`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc13375532`, SHA-256 `f403f31fe3a27ec2aff2e71551a631f86a48507ffe5052710e373634b54a7595`). Two registry records are anchored as well: `ctgov_nct02658981` (`https://clinicaltrials.gov/api/v2/studies/NCT02658981`, SHA-256 `346bde9bb9fbc787ef78b73a4086ef1c8d773d67e67aef4a523b6de973f62991`) and `ctgov_nct06325683` (`https://clinicaltrials.gov/api/v2/studies/NCT06325683`, SHA-256 `776f5799b6b6b4c48ed74ff81577756047ee9b3e5f7bcf4dcc517bcfacf75f12`).

The study is an open-label, multicenter phase 1 trial of the anti-LAG-3 antibody relatlimab, given alone (23 patients) or with nivolumab (23 patients), in people with first recurrent glioblastoma. The primary endpoint is safety and the maximum tolerated dose. The paper prints 4 tables and 8 figures. Its published date is 2026-07-10 according to the JATS record, and the Author Correction is dated 2026-12-03. The cached full text already shows the corrected progression sentence.

Values in this report are labelled as printed (copied from the JATS tables or text), derived (computed by the auditor from printed values), or read from a figure image. No value was read from a figure image. Survival values from Figure 5a are printed only in the text.

## Audited Claims & Verbatim Quotes

The audited statements are the baseline counts and percentages in Table 1, the adverse-event counts and percentages in Table 2 parts A and B, the dose-limiting toxicity (DLT) count in Table 2 part C and the text, the survival percentages in the Results and Discussion, and the counts in the abstract.

Verbatim passages used: "Of those patients, 9 of 46 (19.6%) had undergone previous subtotal resection, and 37 of 46 (80.4%) had received gross total resection for their surgery at time of diagnosis." "No patients treated with relatlimab monotherapy experienced a dose-limiting toxicity (DLT) (0/23, 0%)." "6 of 23 patients (26%) receiving combination therapy developed a DLT." "The 12-month OS rate for all patients who received relatlimab monotherapy was 34.8% compared with 52.2% for patients who received combination therapy." "the combination relatlimab and nivolumab arm demonstrated a 12-month OS of 52% (95% confidence interval: 31-73), with five of 46 patients (11%) exhibiting extended survival beyond 24 months." "only six of 46 (13%) patients required steroids prior to trial enrollment."

## Deterministic Forensic Verification

Three contingency checks were sealed. Each covers every printed row of one table. Table 1 (`chk-1`) has 4 partition rows (gender, IDH status, MGMT status, surgery type) with 8 printed percentages, each with denominator 46. Table 2 part A (`chk-2`) has 35 rows and part B (`chk-3`) has 65 rows, with printed totals and percentages over a denominator of 23. In total 104 rows and 108 printed percentages were run. All 108 percentages reproduced at the printed decimals. The Table 1 blocks each sum to 46, and each adverse-event row total is checked against its printed percentage.

For the adverse-event tables the check uses one column of printed totals, so the grade columns are not inside the kernel check. The grade columns were summed by script in every row: each grade sum equals the printed total in all 100 rows. Those count-only sums are reported here and are not sealed as separate checks.

Close-to-threshold values: 10 of 23 = 43.48% rounds to 43%, 0.02 points from the rounding boundary; the printed 43% is correct. Several 1-decimal values in Table 1 sit 0.007 to 0.03 points from a rounding boundary (63.04, 36.96, 86.96, 13.04, 56.52, 43.48, 19.57, 80.43). All reproduce at the printed decimal.

The survival values 34.8% and 52.2% are consistent with 8/23 and 12/23, which are derived (34.78% and 52.17%). Kaplan-Meier estimates are not restricted to such fractions, so this is a consistency statement only and is not a sealed check.

The DLT statements agree across the text and tables. Table 2 part C lists six DLT rows. Table 2 part B carries six superscript markers (cerebral edema twice, hypertension, muscle weakness, syncope and thyroiditis). 6/23 = 26.1% is derived.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed value failed a kernel check, so no counterfactual value is proposed. For sensitivity: in a table of 23 patients, one patient is 4.35 percentage points (derived, 1/23); in a table of 46 patients one patient is 2.17 points (derived, 1/46). Among the alternative denominators from 20 to 46, 23 is the only one that reproduces every printed adverse-event percentage in part A and every printed percentage in part B. Denominator 23 is also the printed header value ("Total (n = 23)") and matches the text ("Twenty-three patients were given combination relatlimab and nivolumab therapy").

## Falsification Checks & Alternative Explanations

The checked claims reproduce, so no alternative explanation is needed to account for a discrepancy. The following printed values were examined and left out of the sealed checks, with reasons.

The KPS block in Table 1 (29 and 17, summing to 46) has values that are placed inconsistently against the KPS labels in the source layout, so the pairing cannot be confirmed. The race block prints only White (42 of 46, 91.3%), and steroid use (6, 13.0%) and anticonvulsant use (28, 60.9%) print one category each. Each percentage reproduces at 46, but the blocks cannot be tested for a partition, and the paper does not state that these items were complete.

The survival statements (34.8%, 52.2%, the 52% with interval 31-73, the median overall survival values of 8.6 and 16.7 months and their intervals) are Kaplan-Meier estimates. The paper does not name the interval method for the rates. A Wald interval for 12/23 gives 31.8-72.6, so the printed 31-73 is not reproduced by that form; the estimator is not stated, so the value was not recomputed.

The enrollment statement "A total of 46 patients were enrolled in the Adult Brain Tumor Consortium (ABTC) 1501 trial" differs from the registry's actual enrollment of 63. The Methods say the paper reports the relatlimab portion and that anti-CD137 patients are reported separately, but the number of anti-CD137 patients is not printed, so the difference cannot be attributed.

The Methods give the preregistration date as 24 August 2016. The registry's first-submitted date is 2016-01-15, and 2016-08-24 is its study start date. The registry's primary outcome sets the DLT threshold at 33%, and the Methods state a target below 30%; the registry also specifies a 95% interval for the DLT proportion that the paper does not print.

The gene-expression P values are attributed to three different tests: a negative binomial GLM with Wald statistics (Methods), two-sided t-tests (Figure 3 legend), and a two-tailed Student t-test (statistics section). Without the expression data the P values cannot be recomputed. The T-cell clonality P value names no test.

## Limitations & Scope of Verdict

The verdict covers the printed tables of the cached JATS full text and the arithmetic they support. The audit does not cover Extended Data Tables 1 and 2 or Extended Data Figure 1, which are image files not in the cached source, and the supplementary PDFs were not downloaded, so their contents are not retrieved. Figure 5a survival curves and the Figure 2 to 4 data were not retrieved. No patient-level survival, expression or sequencing data were available, so no survival or immune-correlate statistic was recomputed.

The PubPeer thread linked from Crossref (5 comments, last 2026-12-19) was not read, and its content is not assessed here. The Author Correction of 2026-12-03 is recorded in the prior-scrutiny field; its clarified wording is present in the cached text.

The verdict states that the printed adverse-event and baseline percentages in this paper reproduce from the printed counts at the printed decimals. It does not state that the trial results are correct or complete.
