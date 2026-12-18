# Audit Report: Gut uropathogen abundance is a risk factor for development of bacteriuria and urinary tract infection.

- Work ID: `psyc-pmc6893017`
- Track: `education-policy` in the scaffold; the paper is a clinical microbiology study (see Limitations)
- DOI: `10.1038/s41467-019-13467-w`
- PMCID: `PMC6893017`
- Journal: Nature Communications (published 2019-12-04)

## Target Work & Canonical Source Anchors

- `pmc_pmc6893017` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6893017&retmode=xml` (SHA-256: `43f43f3514465c87ef6424c29f06c53cf96815802b86e18eee0f613c712c9907`).

The study followed 168 kidney transplant recipients for the first months after transplantation. Gut microbiota were profiled from 510 fecal specimens by 16S rRNA sequencing, and urine cultures were taken at every clinic visit. Of the 168 recipients, 102 developed bacteriuria and 66 did not in the first six months. The main analysis is a time-dependent Cox regression of future bacteriuria on the relative gut abundance of Escherichia and of Enterococcus, expressed per 1% of relative abundance. Table 1 gives the Escherichia model and Table 2 the Enterococcus model, each with univariate and multivariable hazard ratios (HR), 95% confidence intervals and P values. The precheck found two tables, two figures, six supplementary files and no retraction, expression of concern or statistical flags.

## Audited Claims & Verbatim Quotes

The claims tested are the four headline hazard ratios and the five table rows they rest on. The Results text states "a 1% relative gut abundance of Escherichia was associated with future development of Escherichia bacteriuria (Hazard Ratio [HR]: 2.8, P = 0.002) (Table 1)" and "a 1% relative gut abundance of Enterococcus was associated with future development of Enterococcus bacteriuria (HR: 2.4, P = 0.01) (Table 2)". The Table 1 row quote is "1% Escherichia relative abun dance 2.8 (1.4-5.4) 0.002 2.8 (1.5-5.5) 0.002", and the Table 2 row quote is "1% Enterococcus relative abundance 2.4 (1.2-4.8) 0.01 2.3 (1.2-4.6) 0.02". Both quotes were extracted with `desk.py quote` and are stored in each check. The text and table agree for these four values.

## Deterministic Forensic Verification

The kernel check was `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode with the printed P value. Five rows were run and all five reproduced: Escherichia univariate (2.8, 1.4 to 5.4, P = 0.002), Escherichia multivariable (2.8, 1.5 to 5.5, P = 0.002), Enterococcus univariate (2.4, 1.2 to 4.8, P = 0.01), Enterococcus multivariable (2.3, 1.2 to 4.6, P = 0.02) and deceased donor transplantation in Table 2 (2.2, 1.1 to 4.2, P = 0.02). For each, the log-scale midpoint of the CI, the rounding bounds at the printed one decimal, and the decision (CI excludes 1 with P below 0.05) are consistent.

Computed Wald P values from the printed CIs (my arithmetic, standard error = (ln upper minus ln lower) / 3.92) were: Escherichia univariate 0.0028 (printed 0.002); Escherichia multivariable 0.0019 (printed 0.002); Enterococcus univariate 0.0133 (printed 0.01); Enterococcus multivariable 0.0151 (printed 0.02); deceased donor 0.0211 (printed 0.02). These agree at printed precision, with one qualification: the kernel reproduces the decision and the log-scale symmetry, not the magnitude of P.

The Table 1 and Table 2 rows were also run through the kernel and the same derived Wald calculation; all 34 HR rows with a non-degenerate CI (both tables, univariate and multivariable) returned REPRODUCED_CLEAN in the kernel. Two non-significant rows have a point Wald P that differs from the printed P: Table 2 female gender (HR 1.7, CI 0.9 to 3.2) gives a computed P of 0.101 against the printed 0.13, and Table 1 cefazolin (HR 0.5, CI 0.2 to 1.0) gives 0.091 against the printed 0.06. These differences are within rounding of the printed one-decimal values. Taking every combination of the HR and both CI bounds at plus or minus 0.05, the derived Wald P ranges from 0.067 to 0.143 for the female row and from 0.019 to 0.229 for the cefazolin row; each printed P lies inside its range. Neither row is a discrepancy at printed precision, and neither was sealed because they do not test the headline hazard ratios.

The supplementary-file claims were not checked (see Limitations). The counts 102 + 66 = 168 in the text reconcile arithmetically; no printed percentage was available to test against them, so no count check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the five sealed rows, the decision would change only if the printed CI upper bound fell below 1 or the lower bound rose above 1, or if the printed P were above 0.05. None of these changes is implied by the rounding of the printed one-decimal hazard ratios: the largest rounding half-step is 0.05 on the HR and on each CI bound, and each CI still excludes 1 under those bounds. The Table 1 cefazolin row is the closest to a threshold: its printed upper bound of 1.0 lies within 0.05 of 1, so rounding alone allows the CI to exclude 1 and change the significance decision. That row was not sealed for this reason; its printed P of 0.06 lies inside the 0.019 to 0.229 range derived above, so it is consistent with its CI at printed precision.

The Table 1 age row has a CI of 1.0 (1.0 to 1.0) at one decimal and carries no test. Two sensitivities were run for each of the five sealed rows: the decimal precision set to two decimals instead of one, and the asymmetric-method flag set to disclosed. All four variants per row reproduce the sealed verdict.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Methods sentence that defines the model: "A Cox Proportion Hazard Model was used to assess the relationship between gut microbial abundance and future development of Escherichia bacteriuria. A 1% relative gut abundance of Escherichia was assessed as a time-dependent covariate. The hazard ratio (HR) with 95% confidence intervals (CI) is reported with the associated P value." The Enterococcus version of that sentence is the same with the organism name changed. The verdict is REPRODUCED_CLEAN, which requires only the `methods_quote` falsification field, and the model specification in Methods agrees with the table headings.

Alternative explanations considered: the time-dependent covariate could alter the HR scale, but the paper states a single 1% cutoff in its Methods, and the kernel does not depend on how the covariate was defined. A different CI method (for example profile likelihood) would produce an asymmetric interval, and the kernel's asymmetry test did not fire for any sealed row. A multiplicity correction could change a P, but the paper does not mention one, and the printed P values already agree with the Wald values.

## Limitations & Scope of Verdict

The audit used the JATS full text and the precheck output. The six supplementary files are listed in the S3 manifest but were not in the source snapshot, so Supplementary Tables 1 to 5 and the UTI analyses that cite them (for example HR 2.9 and 2.8 for Escherichia UTI and HR 1.8 for Enterococcus UTI) were not examined and are outside this verdict. The Cox models were not rerun because no individual-level data were available. The verdict therefore confirms only that the printed HRs, CIs and decisions are mutually consistent.

The scaffold lists the track as `education-policy`, but the paper is a clinical microbiology and transplant study. The track label should be checked by whoever assigns tracks. The verdict covers only the printed numbers and text.
