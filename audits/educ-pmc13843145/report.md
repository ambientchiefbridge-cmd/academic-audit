# PE-class-referenced body surveillance scores and physical activity enjoyment: a four-wave random-intercept cross-lagged panel study of female university students

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13843145/) in BMC psychology (2026, [DOI 10.1186/s40359-026-05557-4](https://doi.org/10.1186/s40359-026-05557-4)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13843145/). The files used here are `40359_2026_5557_MOESM1_ESM.zip`, `40359_2026_5557_MOESM2_ESM.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

When students reported monitoring their appearance more than usual in physical education, did they report less enjoyment three weeks later? I checked the primary model at all four waves, separating stable differences between students from changes within each student. I also checked the reverse direction.

## Audited Claims & Verbatim Quotes

The selected passages include “Random intercepts -0.112 0.025 -0.243” and “Participants were 1,038 students”. The methods anchor reads “Autoregressive and cross-lagged paths constrained equal over time”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Between-person covariance. The paper gives -0.112. The calculation gives -0.1122914.
- Between-person correlation. The paper gives -0.243. The calculation gives -0.2430407.
- Sample. The paper gives 1,038. The calculation gives 1038.
- Equal lag AIC. The paper gives 22168.995. The calculation gives 22168.99.
- EBS to PAE common lag. The paper gives -0.053. The calculation gives -0.05278942.
- EBS to PAE standardized lag 1. The paper gives -0.091. The calculation gives -0.0907419.
- EBS to PAE standardized lag 2. The paper gives -0.095. The calculation gives -0.0947993.
- EBS to PAE standardized lag 3. The paper gives -0.090. The calculation gives -0.08998274.
- PAE to EBS common lag. The paper gives 0.022. The calculation gives 0.02236872.
- PAE to EBS standardized lag 1. The paper gives 0.015. The calculation gives 0.01473172.
- PAE to EBS standardized lag 2. The paper gives 0.014. The calculation gives 0.01392335.
- PAE to EBS standardized lag 3. The paper gives 0.013. The calculation gives 0.01289028.
- EBS to EBS common lag. The paper gives 0.135. The calculation gives 0.1350542.
- EBS to EBS standardized lag 1. The paper gives 0.137. The calculation gives 0.1365649.
- EBS to EBS standardized lag 2. The paper gives 0.143. The calculation gives 0.1429028.
- EBS to EBS standardized lag 3. The paper gives 0.132. The calculation gives 0.1320855.
- PAE to PAE common lag. The paper gives 0.130. The calculation gives 0.129607.
- PAE to PAE standardized lag 1. The paper gives 0.145. The calculation gives 0.1451011.
- PAE to PAE standardized lag 2. The paper gives 0.137. The calculation gives 0.1369168.
- PAE to PAE standardized lag 3. The paper gives 0.130. The calculation gives 0.1301712.

## Deterministic Forensic Verification

I ran the archived R random-intercept fits on the scale scores. The wave-adjusted share of variation between students for body surveillance was 0.35260, consistent with 0.353. I translated the equal-lag Mplus specification into a normal likelihood. Each pair of scores contains a stable random intercept and a deviation propagated by the same two-by-two matrix at each interval. The within-wave innovation covariances are free. The optimizer fits eight means, four slopes and fifteen covariance parameters using each observed pattern of responses.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Repeating the fit on the 818 students with complete four-wave data changes the surveillance to enjoyment estimate to −0.06068 and the reverse estimate to 0.01892. This restriction preserves the direction in each case. The two estimates have different units and should not be directly subtracted. Differing variances across waves also explain why a common raw slope gives three different standardized slopes.

## Falsification Checks & Alternative Explanations

Dropping partially observed respondents could alter the estimated within-student association. I used the submatrix for the observed scores of each missingness pattern, with no substitution of zero for an absent response. Reproducing the information criterion checks the fitted likelihood as well as the number of parameters. Neither check establishes that the missingness assumptions hold.

## Limitations & Scope of Verdict

I used the supplied scale scores and translated the primary model. I did not run Mplus, reconstruct each questionnaire response or recalculate the robust intervals. Timing is specific to the three weeks between assessments. Changing classroom circumstances could affect both measures.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
