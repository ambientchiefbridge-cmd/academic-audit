# Revealing undergraduate biology students' conception of variability and error bars within graphing

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12952588/) in PloS one (2026, [DOI 10.1371/journal.pone.0343301](https://doi.org/10.1371/journal.pone.0343301)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC12952588/). The files used here are `pone.0343301.s003.docx`, `pone.0343301.s004.xlsx`, `pone.0343301.s005.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

When biology students drew different kinds of graphs, did they use different language to describe error bars? The published table counts all assessed students. The comparison by graph type is restricted to observations with a graph classification. I checked those two samples separately.

## Audited Claims & Verbatim Quotes

The selected passages include “main categories (249.23, df = 5,” and “Broad Terms (H = 50.24, df = 5,”. The methods anchor reads “a Kruskal Wallis test was run with the kruskal.test() function.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- All codes. The paper gives 249.23. The calculation gives 249.2315.
- Broad terms. The paper gives 50.24. The calculation gives 50.23953.
- Purpose. The paper gives 138.9. The calculation gives 138.9001.
- Trend and analysis. The paper gives 195.7. The calculation gives 195.698.
- Response confidence. The paper gives 102.49. The calculation gives 102.4908.
- Full sample. The paper gives 3506. The calculation gives 3506.

## Deterministic Forensic Verification

I combined the six worksheets into one table, harmonized capitalization in the total column and ran the five rank tests in the supplementary R document. The separate Python calculation ranks observations across the six groups, correcting for tied counts. For confidence I counted each response in one of three categories within each graph type and computed the Pearson statistic for the resulting six by three table.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Among the three types of bar graph, students who plotted raw values averaged 1.51 codes. The averages for those who graphed means without and with error bars were 2.06 and 2.70. The overall test includes three other types of graph. A significant overall difference does not specify which pairs differ. The four listed rank tests stay below 0.05 even with a factor of five for the five category tests. The additional error terminology comparison gives 4.4232 with a probability near 0.49.

## Falsification Checks & Alternative Explanations

The graph sheets contain seven rows with no total in the mean plus error bars sheet. Treating an absent code count as a measured zero would change the ranks. The usable groups have 1071, 484, 391, 184, 205 and 73 counts. The confidence table also totals 2408 observations, a useful check on the restricted sample.

## Limitations & Scope of Verdict

I used the archived codes and did not recode the written answers. The comparison is observational and cannot determine whether teaching students to add error bars would change the language they use. Pairwise tests and most demographic results remain outside this check.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
