# Appearance-ideal internalization and appearance-related physical activity avoidance among female university students in Sichuan, China: the role of social physique anxiety and body surveillance

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13593480/) in Frontiers in psychology (2026, [DOI 10.3389/fpsyg.2026.1870099](https://doi.org/10.3389/fpsyg.2026.1870099)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13593480/). The files used here are `Data_Sheet_1.ZIP`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Are stronger beliefs about ideal body shape linked to students avoiding physical activity for appearance reasons? I checked the two direct associations with avoidance, the paths through anxiety and body surveillance, and the totals. The archive supplies individual item responses and the statistical specifications.

## Audited Claims & Verbatim Quotes

The selected passages include “[0.221, 0.340] 0.289 MA → BS 0.275 0.038 7.176 <0.001 [0.200, 0.351] 0.228 TLB → APAS 0.188 0.029 6.394 <0.001 [0.130, 0.245] 0.198 MA → APAS 0.190 0.036 5.244” and “0.351] 0.228 TLB → APAS 0.188 0.029 6.394 <0.001 [0.130, 0.245] 0.198 MA → APAS 0.190 0.036 5.244 <0.001 [0.119, 0.261] 0.160 SPA → APAS 0.205 0.029 7.155”. The methods anchor reads “Standardized beta values are STDYX estimates.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- TLB → APAS coefficient. The paper gives 0.188. The calculation gives 0.1878743.
- TLB → APAS standardized. The paper gives 0.198. The calculation gives 0.1980017.
- MA → APAS coefficient. The paper gives 0.190. The calculation gives 0.1899645.
- MA → APAS standardized. The paper gives 0.160. The calculation gives 0.1603166.
- SPA → APAS coefficient. The paper gives 0.205. The calculation gives 0.2046756.
- SPA → APAS standardized. The paper gives 0.193. The calculation gives 0.1933028.
- BS → APAS coefficient. The paper gives 0.203. The calculation gives 0.2031226.
- BS → APAS standardized. The paper gives 0.207. The calculation gives 0.2073606.
- TLB → SPA coefficient. The paper gives 0.207. The calculation gives 0.2068664.
- TLB → SPA standardized. The paper gives 0.231. The calculation gives 0.2308445.
- MA → SPA coefficient. The paper gives 0.245. The calculation gives 0.2451001.
- MA → SPA standardized. The paper gives 0.219. The calculation gives 0.2190168.
- TLB → BS coefficient. The paper gives 0.280. The calculation gives 0.2802588.
- TLB → BS standardized. The paper gives 0.289. The calculation gives 0.2893294.
- MA → BS coefficient. The paper gives 0.275. The calculation gives 0.2753815.
- MA → BS standardized. The paper gives 0.228. The calculation gives 0.2276527.
- TLB total. The paper gives 0.287. The calculation gives 0.2871417.
- TLB indirect. The paper gives 0.099. The calculation gives 0.09926739.
- MA total. The paper gives 0.296. The calculation gives 0.2960667.
- MA indirect. The paper gives 0.106. The calculation gives 0.1061022.

## Deterministic Forensic Verification

I ran the data checks, scoring and five-factor measurement fit from the deposited R script with lavaan. The independent calculation fits the covariance matrix of 35 responses from 1,687 students. It estimates one loading per item, fixing the first in each group to one, and estimates distinct residual variances. A triangular matrix supplies a positive latent covariance matrix. This identifies the two regressions on the appearance factors and the regression of avoidance on all four other factors.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For thinness, the estimated direct coefficient is about 0.188. Adding the two products along the indirect paths increases the total by about 0.099. For muscularity the increment is about 0.106. These are algebraic decompositions of a cross-sectional relationship. A different temporal order of the variables could also produce a similar pattern of covariance.

## Falsification Checks & Alternative Explanations

Both upstream constructs covary, as do the two intermediate disturbances. That freedom makes the structural model unrestricted at the level of the five latent variables. Imposing zero residual correlation would change this calculation. I checked the model specification in the archive and used estimated latent covariances rather than treating arithmetic scale averages as error-free predictors. The R and Python measurement fits give a chi-square near 630.349 versus 630.350 in the Amos comparison, consistent with small differences in numerical optimization.

## Limitations & Scope of Verdict

I did not run Mplus or Amos. These calculations target point estimates. They do not establish how the robust errors or bootstrap intervals would behave under alternative clustering assumptions. The sample consists of women at universities in one province. The outcome is avoidance associated with appearance, a distinct measure from minutes of exercise.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
