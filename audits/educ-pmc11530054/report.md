# How Do Personal Attributes Shape AI Dependency in Chinese Higher Education Context? Insights from Needs Frustration Perspective

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11530054/) in PloS one (2024, [DOI 10.1371/journal.pone.0313314](https://doi.org/10.1371/journal.pone.0313314)) with the authors’ [public deposit](https://osf.io/rys9q/). The files used here are `SurveyDataset.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How closely do the students’ responses reproduce the model for dependency on ChatGPT? The target is the standardized association of each predictor with the next construct in the published diagram. The final three paths relate performance expectations, needs frustration and negative academic emotions to reported dependency.

## Audited Claims & Verbatim Quotes

The selected passages include “10.1371/journal.pone.0313314.t005 Table 5 Structural path analysis. Path B β SE t p NEU → NF .174 .169 .035 4.997 < .001 IM → NF .191 .158 .04 4.753 < .001 SCP →NF .252 .224 .04 6.308 < .001 NF → NAE .276 .284 .033 8.397 < .001 NEU → NAE .214 .214 .033 6.446 < .001 IM → NAE .097 .083 .038 2.572 .01 SCP → NAE .123 .113 .038 3.269 .001 NAE → PE .384 .353 .038 10.231 < .001 NF → PE .349 .331 .036 9.656 < .001 PE → CD .210 .242 .039 5.381 < .001 NF → CD .125 .136 .037 3.365 < .001 NAE → CD .038 .04 .039 .976 .329 Note : B = unstandardized estimates, β = standardized” and “.391 6 Performance Expectation .316 .277 .26 .467 .48 7 ChatGPT Dependency .281 .171 .191 .26 .204 .325 Structural model analysis Test of model fit The structural model demonstrated an acceptable fit (χ 2 / df = 1.139, CFI = .996, GFI = .96, TLI = .96, RMSEA = .012[.007-.016], SRMR = .047). Despite the data not exhibiting multivariate normality,”. The methods anchor reads “The second-order constructs of impulsivity, needs frustration, and negative academic emotion were analyzed using composite scores derived from their respective first-order constructs.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- PE → CD standardized path. The paper gives .242. The calculation gives 0.2419535.
- NF → CD standardized path. The paper gives .136. The calculation gives 0.1361195.
- NAE → CD standardized path. The paper gives .04. The calculation gives 0.03975093.
- NEU → NF standardized path. The paper gives .169. The calculation gives 0.1687621.
- IM → NF standardized path. The paper gives .158. The calculation gives 0.1579417.
- SCP →NF standardized path. The paper gives .224. The calculation gives 0.2238237.
- NF → NAE standardized path. The paper gives .284. The calculation gives 0.2843797.
- NEU → NAE standardized path. The paper gives .214. The calculation gives 0.2135218.
- IM → NAE standardized path. The paper gives .083. The calculation gives 0.0827397.
- SCP → NAE standardized path. The paper gives .113. The calculation gives 0.1125051.
- NAE → PE standardized path. The paper gives .353. The calculation gives 0.3531033.
- NF → PE standardized path. The paper gives .331. The calculation gives 0.330611.
- Model error of approximation. The paper gives .012. The calculation gives 0.0120434.
- Survey records. The paper gives 958. The calculation gives 958.

## Deterministic Forensic Verification

I reconstructed the model from the public survey using both lavaan in R and a separate Python likelihood fit. The authors describe AMOS, and I did not locate their AMOS file in the deposit. The reconstruction uses 39 indicators for seven constructs. It retains the supplied subscale scores for the three higher-order factors. I allowed the three predictors to covary and estimated the twelve paths in Table 5. Python calculates the implied covariance by propagating each latent disturbance through the path matrix, then adds indicator-specific error variance. It minimizes the normal likelihood on the sample correlation matrix.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The lavaan estimate for the emotion path to dependency is 0.040 with p = .329. Its association through performance expectations could differ from this direct association. The fit has 687 degrees of freedom. Using 957 as the covariance multiplier gives a chi-square of 782.36. The default 958 in lavaan gives 783.18. Either convention yields approximately .012 for the root mean square error of approximation.

## Falsification Checks & Alternative Explanations

The reconstructed Tucker–Lewis index in lavaan is .996, while the text gives .96. This is too large for simple rounding. The comparative fit index and standardized residual measure reproduce at .996 and .047. Comparison of the exact baseline models would require more information about the original AMOS setup. I restrict the verified fit target to the error of approximation and leave the Tucker–Lewis value unresolved.

## Limitations & Scope of Verdict

I cannot verify the 5,000 resamples, the precise marker items in AMOS, or the original model file. The association paths do not establish a causal order among self-reported attitudes. Alternative measurement specifications may give different unstandardized effects.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
