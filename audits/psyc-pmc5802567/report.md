# Audit Report: Accelerated epigenetic aging and mitochondrial DNA copy number in bipolar disorder.

- Work ID: `psyc-pmc5802567`
- Track: `psych-behavior`
- DOI: `10.1038/s41398-017-0048-8`
- PMCID: `PMC5802567`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc5802567` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5802567&retmode=xml` (SHA-256: `26bb658f430e827e9f278297efbd427035f0f2959d632df5520346f8a8380ca7`)

The article is a cross-sectional study of 22 patients with bipolar I disorder (BD), 16 siblings of patients and 20 healthy controls. It compares epigenetic age acceleration, mitochondrial DNA (mtDNA) copy number and telomere length between the groups, and repeats the epigenetic comparison in a public data set of 94 postmortem cerebellum samples. The full-text XML was read in full. The supplement was not retrieved.

## Audited Claims & Verbatim Quotes

The main failing claim is in the section on clinical parameters: "a higher mtDNA copy number was associated with a greater number of episodes within the BD group (r s = 0.353, p = 0.02)". The Table 1 header gives the size of that group: "BD I (n = 22)".

The other claims tested are the thirteen F statistics printed in the Results with both degrees of freedom and a p value, and the three chi-square p values in Table 1 for sex, ethnicity and race.

## Deterministic Forensic Verification

Seventeen checks are sealed: one fails and sixteen reproduce.

- `chk-rs-mtdna-episodes`: a correlation of 0.353 in 22 people has 20 degrees of freedom and a two-tailed p of 0.107. The printed p is 0.02. The printed result is below 0.05 and the recomputed one is above it.
- Thirteen F tests reproduce. Examples are F(2, 46) = 2.043 (recomputed p 0.141), F(2, 17) = 3.924 (0.040), F(2, 43) = 3.963 (0.026) and F(1, 91) = 1.854 (0.177). The partial eta squared printed beside each F also agrees with the F and its degrees of freedom; this was checked by hand.
- Three Table 1 chi-square tests reproduce: sex 0.852, ethnicity 0.668 and race 0.757. The counts in each row add up to the group sizes of 20, 22 and 16.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding of the coefficient does not matter: values from 0.3525 to 0.3535 give p from 0.1066 to 0.1076 at n = 22. Missing data make the gap larger, because p rises to 0.127 at n = 20 and 0.138 at n = 19. A p of 0.02 would need about 43 people. That is close to the number implied by the previous correlation in the same sentence (rs = -0.364 with p = 0.013 fits n = 46), so one possibility is that the calculation used a wider sample than the BD group. The paper does not say so.

## Falsification Checks & Alternative Explanations

Tails: the paper does not state them. The one-tailed p at n = 22 is 0.054, which does not round to 0.02 either. Other correlations in the paper match two-tailed values; r = -0.206 with p = 0.383 and r = 0.068 with p = 0.777 both fit about 20 patients. Adjustment: the Methods describe simple Pearson or Spearman correlations with no covariates, and a multiple-testing correction would raise p.

Differences seen and left unsealed, with the reason:

- Table 1 percentages for the BD group. Out of 22 patients, 27.2%, 45.4% and 18.1% are the truncated forms of 6/22, 10/22 and 4/22, which round to 27.3%, 45.5% and 18.2%. The 23.8% for lithium and for anticonvulsants is 5/21, and 4.7% is close to 1/21 (4.76%), so some rows may have one missing patient. Smoking is 30% for both patients and siblings, and no whole number out of 22 or 16 gives 30%. The text says seventy-two percent of patients were medicated; 16/22 is 72.7%. The table prints no counts for these rows, and the article prints no constant 100 to convert them, so no kernel check can test them.
- Table 1 ANOVA p values. Recomputed from the printed means, SDs and group sizes, age gives 0.275 (printed 0.325) and education gives 0.164 (printed 0.198). Body mass index gives 0.630 (printed 0.626). The table prints no F or degrees of freedom, and no kernel check can test an ANOVA from summary values. The GAF test has 47 error degrees of freedom instead of 55, so some variables have missing values.
- The correlation between GAF and mtDNA copy number is called "positive" and printed as -0.364. The word and the sign disagree. The sentence has one number only, so no kernel check can test it against a second value.
- The text says age acceleration "did not differ between men and women" and adds "(p < 0.05)", and one p value is printed as "802". Both read as typing slips with no second value to test.

## Limitations & Scope of Verdict

The finding concerns one secondary correlation. It does not change the group differences in epigenetic age acceleration or mtDNA copy number, whose F tests reproduce, and the abstract does not mention it. The checks confirm that printed statistics agree with each other; they do not test the underlying data, the covariate models or the split at the median age. Supplementary tables and figures were not examined. Sample sizes for individual correlations are not printed, so the other correlation p values were only compared by hand with plausible sample sizes.
