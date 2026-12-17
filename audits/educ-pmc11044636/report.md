# All "wrapped" up in reflection: supporting metacognitive awareness to promote students' self-regulated learning

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11044636/) in Journal of microbiology & biology education (2024, [DOI 10.1128/jmbe.00103-23](https://doi.org/10.1128/jmbe.00103-23)) with the authors’ [public deposit](https://github.com/sapolnach/StudyStrategies). The files used here are `RCode_StudyStrategies.R`, `SS_data.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Can the reported differences in student performance be recovered from the survey data? I separated the students’ views of a reflection exercise from measured change between exams. The same students may report benefits even if the distributions of their grades overlap. I also compared the text to the captions that define the size of the groups.

## Audited Claims & Verbatim Quotes

The selected passages include “t (189) =1.20, P = 0.230, d = 0.285;” and “t (189) =1.00, P = 0.317, d = 0.205;”. The methods anchor reads “We employed a one-way ANOVA or independent samples t -test”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Identify improvements absolute t. The paper gives 1.20. The calculation gives 1.203968.
- Identify improvements probability. The paper gives 0.230. The calculation gives 0.2301076.
- Identify improvements absolute d. The paper gives 0.285. The calculation gives 0.2845238.
- Long-term habits absolute t. The paper gives 1.00. The calculation gives 1.003341.
- Long-term habits probability. The paper gives 0.317. The calculation gives 0.3169791.
- Long-term habits absolute d. The paper gives 0.205. The calculation gives 0.2052544.
- Resources absolute t. The paper gives 0.64. The calculation gives 0.6399982.
- Resources probability. The paper gives 0.523. The calculation gives 0.5229489.
- Resources absolute d. The paper gives 0.107. The calculation gives 0.1067596.
- Study plan F. The paper gives 1.25. The calculation gives 1.246475.
- Study plan probability. The paper gives 0.290. The calculation gives 0.2898816.
- Study plan variance share. The paper gives 0.013. The calculation gives 0.01308683.
- Reported improvement benefit. The paper gives 89.5. The calculation gives 89.5288.
- Figure 8A responses. Results use 191 while the caption uses 184. No filter is specified to explain this difference for the same group.
- Figure 8B adherents. Results use 114 while the caption uses 116. No filter is specified to explain this difference for the same group.

## Deterministic Forensic Verification

I ran the R script’s three equal-variance comparisons and one-way analysis of variance against the archived file. A second implementation groups the recorded grade changes by Q3, Q7, Tipsheets and Modification. It compares magnitudes because exchanging the two groups reverses the test sign. The standardized difference uses the pooled spread. For the three study plan categories the explained fraction follows from the F statistic and the model degrees of freedom.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The exported study plan groups have 86 yes, 51 partial and 54 no responses. With 191 rows those are 45.0%, 26.7% and 28.3%. Using 184 with 86, 47 and 51 would instead give the displayed 46.7%, 25.5% and 27.7%. There is no uniquely identified list of seven cases to exclude. For long-term habits the 163 positive Q7 rows give 85.3% against the prose value of 85.9%. Both are clear majorities.

## Falsification Checks & Alternative Explanations

The methods distinguish coded mentions from students. Both passages here describe the same response categories at the same time. Neither supplies a separate eligibility rule for the caption. At a denominator of 191, neither 46.7% nor 25.5% can follow by nearest-tenth rounding of an integer count. The 188 residual degrees of freedom in the three-group model independently support 191 observations for that analysis.

## Limitations & Scope of Verdict

The survey is self-reported and does not isolate a treatment effect. I did not recode the qualitative responses, assume one mention per student for the resource breakdown, or treat an unseeded bootstrap as exactly repeatable. The four comparisons target the unresampled results.

The differences concern response counts and percentages. The four grade tests remain nonsignificant and the majority endorsement of the reflection exercise persists.
