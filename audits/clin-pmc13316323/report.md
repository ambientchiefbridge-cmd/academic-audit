# Audit Report: Lithium's effects on serum neurofilament light in Parkinson's disease: A post hoc analysis.

- Work ID: `clin-pmc13316323`
- Track: `clinical-trials`
- DOI: `10.1016/j.ibneur.2026.03.003`
- PMCID: `PMC13316323`
- Journal: IBRO Neuroscience Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13316323` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13316323&retmode=xml` (SHA-256: `a8aa741fe20940101f25b0f67ad0bee4ad7115ddacf68d4b0b6329a00ab2709f`)
- `ctgov_nct06099886` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06099886` (SHA-256: `5828ee4d9cdd744738a1d0e6c4614e242693ae816556187f7580b5a77acd95a3`)
- `ctgov_nct06592014` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06592014` (SHA-256: `49f5e84c16ccc07e382f1bacb960407edcb59bd6656b5524e78e6839dbe9165a`)

The paper is a post hoc pooled analysis of serum neurofilament light chain (NfL) and glial fibrillary acidic protein (GFAP) in Parkinson's disease. It combines 15 patients from the trial registered as NCT06099886 with 13 patients from an earlier pilot study for whom serum was available. Patients were grouped by week-24 serum lithium level: high (n = 10), medium (n = 8) and low (n = 10). The extension trial NCT06592014 is the source of no reported number and was read for context only.

## Audited Claims & Verbatim Quotes

- Grouping and pooling (Methods): "After reviewing the serum NfL results, the 15 patients who completed the current study and 13 PD patients from the previous pilot".
- Analysed total (Results): "Patient flow and baseline characteristics for all 28 analyzed patients from both studies".
- NfL change, in the abstract and again in the Results: "-12.8, -2.0 and 11.2 in the high, medium and low lithium groups, respectively".
- Status of the analysis (Conclusions): "In this pooled, post hoc analysis from two small clinical trials".
- Pairwise test (Methods): "Post hoc pairwise comparisons were performed using the Fisher-Pitman permutation test."
- Registered primary outcomes (NCT06099886, current record): "MRI-derived Free Water (FW) Levels" and "Peripheral Blood Mononuclear Cell (PBMC) Nuclear Receptor-related 1 Protein (Nurr1) mRNA Expression."
- Registered secondary outcomes (same record): "Serum Neurofilament Light (NfL)" and "Serum Glial Fibrillary Acidic Protein (GFAP)", each with change from baseline to 24 weeks.

## Deterministic Forensic Verification

Three checks were sealed and all three reproduce.

1. Group sizes in Table 1: 10 + 8 + 10 = 28, the number of analysed patients in the text.
2. Pooled sources: 15 trial patients + 13 pilot patients = 28.
3. Median NfL change in the high lithium group: -12.8 percent in the abstract and -12.8 percent in the Results.

These checks are light. They show that the patient counts and the headline value are printed consistently. They do not test whether lithium lowered NfL.

The following were recomputed or compared by hand. The female percentages are exact at the printed group sizes: 60 is 6 of 10, 62.5 is 5 of 8 and 30 is 3 of 10. The consent flow gives 17 - 1 - 1 = 15. The other NfL and GFAP medians and all six pairwise p values are the same in the abstract, the Results and the figure captions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count checks leave no slack. If one pilot patient were dropped or added, neither the source sum nor the group sum would equal 28. A change of one patient in any group would also break its printed female percentage, because 62.5 percent needs a multiple of 8 and 60 and 30 percent need a multiple of 10 at these sizes.

The result the paper stresses, the difference between the high and low groups (p = 0.0001), depends on individual values that are not printed. No change to a printed number can be used to test it.

## Falsification Checks & Alternative Explanations

Registry comparison. The registered primary outcomes of NCT06099886 are MRI free water and Nurr1 mRNA. This paper reports neither. It does not mention Nurr1, and it mentions free water as the pilot study's primary MRI outcome and as a measure to be studied further in the extension trial. Serum NfL, the paper's main result, is a registered secondary outcome. A reader should know this, because a result on a secondary outcome with groups formed after the results were seen is exploratory.

It is not sealed as a discrepancy for a concrete reason. The registry check compares registered primary outcomes with the primary outcomes a paper states. This paper states none. It calls itself a pooled, post hoc analysis in its title, abstract and conclusions, and says in its limitations that the post hoc groups increase the chance of Type I errors. Entering NfL as the paper's primary outcome would supply a claim the paper does not make.

Registry history. The auditor read the public history pages and saw serum NfL and GFAP first listed in version 6, dated 2025-03-28, after the primary completion date of 2024-12-06. Those pages are not in the cached sources and could not be fetched again at review, so this observation carries no verdict. The introduction says the trial was needed to explore lithium's effects on the earlier biomarkers "as well as serum NfL" and does not say when NfL was added to the registration.

Enrollment and eligibility. The current record gives 15 enrolled and a minimum age of 45 years. Both match the paper.

Not tested: the Fisher-Pitman p values for NfL (0.0001, 0.0203, 0.0907) and GFAP (0.0075, 0.1763, 0.3950). The test statistics and individual values are not printed, and the paper offers individual data on request only. The Table 1 footnote gives values as "median (standard deviation)". That pairing is unusual but is stated, and no kernel check can test medians of 8 or 10 values.

## Limitations & Scope of Verdict

The audit used the cached article XML and the current registry records. The figures were not read, so individual points in the box plots were not compared with the printed medians. The article lists no supplement.

The verdict covers the patient counts and the agreement of one headline value between the abstract and the Results. It does not confirm the association between lithium level and NfL. The paper itself notes the small sample, the lack of randomization to the three groups and the lack of adjustment for confounders.
