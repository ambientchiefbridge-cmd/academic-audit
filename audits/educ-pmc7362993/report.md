# Home Literacy Activities and Children's Reading Skills, Independent Reading, and Interest in Literacy Activities From Kindergarten to Grade 2

## Target Work & Canonical Source Anchors

I examined the open [article in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7362993/) published in Frontiers in psychology (2020, [DOI 10.3389/fpsyg.2020.01508](https://doi.org/10.3389/fpsyg.2020.01508)). The source snapshot identifies the version by its SHA-256 digest. Each calculation in the proof points to the passage containing the printed numbers and a second passage identifying the analysis or its design.

The paper distinguishes teaching a child to read from reading with a child. I checked the time, skill and interaction results for each activity. I also checked the test for the pattern of missing observations and the number of participants implied by each between-group comparison.

## Audited Claims & Verbatim Quotes

The central comparison checked here is Teaching by time and reading skill. The article gives “F [6,492] = 10.41, p < 0.001;”. The following 7 comparisons keep each reported probability next to its own statistic. An inequality describes a bound, so any compatible probability on the stated side is sufficient.

- Missing data test. chi2(424) = 481.08, reported p =0.03, calculated p 0.028641. Probability compatible.
- Teaching over time. F(2, 492) = 44.97, reported p <0.001, calculated p 1.1571e-18. Probability compatible.
- Reading groups, teaching. F(3, 246) = 12.22, reported p <0.001, calculated p 1.762e-07. Probability compatible.
- Teaching by time and reading skill. F(6, 492) = 10.41, reported p <0.001, calculated p 7.0567e-11. Probability compatible.
- Shared reading over time. F(2, 498) = 77.77, reported p <0.001, calculated p 4.0489e-30. Probability compatible.
- Reading groups, shared reading. F(3, 249) = 1.71, reported p =0.17, calculated p 0.16546. Probability compatible.
- Shared reading by time and skill. F(6, 498) = 1.97, reported p =0.07, calculated p 0.068303. Probability compatible.

## Deterministic Forensic Verification

For each F statistic I used the upper tail with the numerator and denominator degrees of freedom in their reported order. For chi-square tests I used the upper tail with the stated degrees of freedom. I allowed the underlying statistic to vary by half a unit in its last printed place. The same allowance applies to an equality for the probability. For a bound I kept the threshold fixed. I also allowed fractional degrees of freedom to vary at their displayed precision. A printed equality passes when the two resulting ranges overlap. The point estimates below and in the list are rounded only for display.

![Reported and calculated probabilities for selected contrasts](diagrams/mechanism.svg)

The teaching interaction has a very small probability under the stated null model. The interaction for shared reading gives about 0.068. The distinction concerns how trends vary with skill rather than whether there is any change over time. The main comparison over time is significant in both analyses.

## Counterfactual Mechanism & Sensitivity Analysis

The methods state “The analyses included participants with no missing values on maternal reports for teaching of reading and shared reading ( N = 253). Then, we divided the sample in four equal groups”. For teaching, 246 plus four gives 250 children under the specified model. The within-person denominator of 492 also equals twice 246. The shared reading denominators of 249 and 498 fit 253 children. Using 498 instead of 492 for the first interaction leaves its probability well below 0.001. Changing the printed denominator alone cannot reconstruct the three potentially missing observations.

The teaching analysis implies three fewer children than stated. The interactions for teaching and shared reading remain on different sides of 0.05. The sample used for each needs clarification.

## Falsification Checks & Alternative Explanations

The study gives 253 complete cases and four reading groups for the mixed design. I used the between-group main effects for checking the number of children. The time and interaction tests use repeated observations, so their residual degrees of freedom have a different interpretation. Bonferroni adjustment applies to subsequent contrasts.

## Limitations & Scope of Verdict

The descriptive table lists different available counts by wave. Those marginal counts cannot establish which children provided complete data across the waves. I did not audit the correlation matrix or the supplementary analyses. An outcome-specific exclusion, a sample count carried over from another analysis or an additional fitted term could explain the difference. The complete-case description gives one count for both analyses. I did not rerun the longitudinal path model or establish the direction of influence between parent and child.

The calculation takes the reported statistics as inputs. It establishes how those statistics translate into probabilities under the named reference distributions. A discrepancy alone cannot identify which entry would change if the authors supplied their analysis output. Agreement likewise cannot establish the quality of the measurement or the adequacy of the fitted model.
