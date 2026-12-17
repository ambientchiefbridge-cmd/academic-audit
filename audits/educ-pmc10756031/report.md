# Undergraduate Lay Theories of Abilities: Mindset, universality, and brilliance beliefs uniquely predict undergraduate educational outcomes

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756031/) in CBE life sciences education (2023, [DOI 10.1187/cbe.22-12-0250](https://doi.org/10.1187/cbe.22-12-0250)) with the authors’ [public deposit](https://osf.io/beayz/). The files used here are `Phase4Data.csv`, `Phase4_analyses_OSF.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This analysis concerns phase four of a survey development study. Do the three beliefs predict intent to persist and course grades in the way reported? I checked the two academic outcomes in Tables 6 and 7, then compared the counts for the phase four sample with Table 4. Intent to persist is a survey measure. Course grades are a separate outcome.

## Audited Claims & Verbatim Quotes

The selected passages include “β 0.51*** -0.30*** 0.54*** -0.13* -0.37*** 0.51*** 0.31***” and “β 0.17* 0.21*** 0.15* 0.12 -0.04 -0.11 -0.10”. The methods anchor reads “Each SEM included a target outcome”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Persistence beta, mindset. The paper gives 0.51. The calculation gives 0.511084.
- Grade beta, mindset. The paper gives 0.31. The calculation gives 0.3141329.
- Persistence beta, brilliance. The paper gives -0.11. The calculation gives -0.1078004.
- Grade beta, brilliance. The paper gives -0.10. The calculation gives -0.09989599.
- Persistence beta, universality. The paper gives -0.31. The calculation gives -0.3140461.
- Grade beta, universality. The paper gives -0.29. The calculation gives -0.2929393.
- Persistence, CFI. The paper gives 0.922. The calculation gives 0.9221065.
- Persistence, TLI. The paper gives 0.915. The calculation gives 0.9145207.
- Persistence, RMSEA. The paper gives 0.052. The calculation gives 0.05238568.
- Persistence, CHISQ. The paper gives 1908. The calculation gives 1907.914.
- Persistence, DF. The paper gives 421. The calculation gives 421.
- Persistence, R2. The paper gives 0.21. The calculation gives 0.2052366.
- Grade, CFI. The paper gives 0.918. The calculation gives 0.9179168.
- Grade, TLI. The paper gives 0.909. The calculation gives 0.9093711.
- Grade, RMSEA. The paper gives 0.056. The calculation gives 0.05630518.
- Grade, CHISQ. The paper gives 1611. The calculation gives 1611.25.
- Grade, DF. The paper gives 365. The calculation gives 365.
- Grade, R2. The paper gives 0.13. The calculation gives 0.1296552.
- Phase four sample. The paper gives 1396. The calculation gives 1396.
- Race or ethnicity answered. The paper gives 1382. The calculation gives 1382.
- Men. The paper gives 504. The calculation gives 504.
- Women. The paper gives 859. The calculation gives 859.
- First generation. The paper gives 286. The calculation gives 286.
- Continuing generation. The paper gives 1101. The calculation gives 1101.
- Hispanic or Latin(x). The paper gives 154. The calculation gives 154.
- Black or African American. The paper gives 141. The calculation gives 141.
- South Asian. The paper gives 144. The calculation gives 144.
- East Asian. The paper gives 102. The calculation gives 102.
- Native American or Alaskan Native. The paper gives 16. The calculation gives 16.
- Middle Eastern or North African. The paper gives 32. The calculation gives 32.
- Table 4, White. Printed 908. The deposit has 784 reporting only this category and 134 selecting this alongside others, giving 918.
- Table 4, Southeast Asian. Printed 34. The deposit has 16 reporting only this category and 19 selecting this alongside others, giving 35.
- Table 4, Native Hawaiian or other Pacific Islander. Printed 7. The deposit has 1 reporting only this category and 8 selecting this alongside others, giving 9.

## Deterministic Forensic Verification

I reran the deposited second-order models in R with lavaan, coding Woman, FirstGen and the supplied URM indicator as binary controls. The Python implementation independently fits the implied covariance matrix by maximum likelihood with marker loadings fixed at one, freely correlated belief predictors and a fixed control covariance block. As in the R calls, complete records are selected per model. This leaves 1,287 observations for persistence and 1,077 for grades. Both implementations recover the standardized paths. The chi-square statistics are compared at whole-unit precision.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The mindset and universality paths have opposite signs. Brilliance has a smaller negative estimate with p around 0.14 and 0.15 for these two outcomes. Additional digits matter at display boundaries. For persistence the R mindset slope is 1.10495 and for grades the universality slope is −0.59461. The printed 1.11 and −0.60 are consistent with rounding the three-place R display again. The persistence universality and grade URM probabilities are 0.00142 and 0.00127. Both display as 0.001 but exceed the strict three-star cutoff before rounding. They still clear the study’s 0.01 criterion.

## Falsification Checks & Alternative Explanations

For each race or ethnicity label, I divided records into those selecting only that category and those selecting it with others. These two groups are mutually exclusive within each check. The script asserts all three partitions. Commas inside parenthetical examples are ignored. Fourteen people preferred not to respond, leaving the stated 1,382. The other six counts agree. Neither counting only single selections nor counting every selection recovers all of Table 4.

## Limitations & Scope of Verdict

The checks cover two second-order models. They do not evaluate whether the measures are interchangeable, whether other outcomes distinguish the three beliefs, or why an individual persisted. The counts describe category labels in the public file. Raw survey exports and the code that produced the demographic table could clarify the reconciliation. I did not infer identities from the analysis controls.

The sample description needs clarification. Both fitted models reproduce the standardized results using the supplied controls. The count differences do not change either association.
