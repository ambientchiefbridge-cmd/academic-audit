# Audit Report: The impact of teacher emotional support on learning engagement among college students mediated by academic self-efficacy and academic resilience

- Work ID: `educ-pmc11779917`
- Track: `education-policy`
- DOI: `10.1038/s41598-025-88187-x`
- PMCID: `PMC11779917`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc11779917` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11779917&retmode=xml` (SHA-256: `f2b085b4e0f3158c2aa1411bb4e410160a5eb49e8dfe16363e1f8a46b03b6f73`)

The target is a cross-sectional questionnaire study of 414 valid responses from students at two universities in western Shandong Province (450 questionnaires distributed, 92.0 percent returned valid, derived). The article fits a sequential mediation model (PROCESS Model 6 in SPSS, with a structural equation check in AMOS) relating teacher emotional support to learning engagement through academic self-efficacy and academic resilience. The canonical source is the JATS XML listed above. The Figure 2 path image was not read, and the supplementary Table S1 was not retrieved. All numbers below are printed in the article unless marked as derived.

## Audited Claims & Verbatim Quotes

The audit covered the five printed tables (Tables 1 to 5) and the Results and Methods sentences that restate their numbers. Quotes are verbatim from the JATS text:

- Table 4 rows, for example "Academic Resilience—learning engagement 0.340 0.047 8.52*** 0.341 0.522", and the footnote "N = 414."
- Table 1 footnote "N = 414. **p < 0.01."
- Results, sample paragraph: "totaling 367 students (88.7%), with 47 students (11.3%) from the first and fourth years."
- Results, descriptive statistics: "The mean of academic self-efficacy is 3.618, with a standard deviation of 0.766"
- Results, path analysis: "bootstrapping procedure with 5,000 resamples"
- Methods, statistical analysis: "bootstrapping with 2,000 resamples was applied."
- Results, descriptive statistics: "the mean value of teacher emotional support is the highest"

## Deterministic Forensic Verification

Twenty-three kernel rows were run and sealed. Twelve pass, and eleven fail and are sealed as confirmed findings. Nine more unstarred correlations were computed by hand; all nine have p above 0.01, which agrees with the missing stars.

Passing rows: six regression rows from Table 4 (direct effect, the three indirect paths from teacher support and self-efficacy, the self-efficacy to learning engagement path, and the total effect), checked with beta, SE, t and the printed interval. Also six starred correlations from Table 1 (0.424, 0.359, 0.432, 0.492, 0.584, 0.510), each tested at N = 414 (df 412, derived) with the double-star footnote as the p bound.

Failing rows:

1. Table 4, academic resilience to learning engagement (beta 0.340, SE 0.047, t 8.52, interval 0.341 to 0.522). Beta divided by SE is 7.234 (derived; rounding range 7.147 to 7.323). The printed t lies outside that range, and the printed beta lies outside its own interval. Sealed as a confirmed finding.
2. Results, 367 of 414 printed as 88.7 percent. The exact value is 88.647 percent (derived), which rounds to 88.6. The gap of 0.053 is outside the half-unit tolerance of 0.05. Sealed.
3. Results, 47 of 414 printed as 11.3 percent. The exact value is 11.353 percent (derived), which rounds to 11.4. Sealed.
4. Results, academic self-efficacy mean 3.618 against Table 1 ASE mean 3.8754 (decimals 3 and 4). The text value matches the learning engagement column (3.6176), not the self-efficacy column. Sealed.
5. Bootstrap resamples: 5,000 in the Results paragraph against 2,000 in the Methods paragraph for the same bias-corrected intervals. Sealed.
6. Table 1, six unstarred correlations. The footnote reads "N = 414. **p < 0.01.", so a cell with no star is read as p of 0.01 or more. Six such cells give two-sided p below 0.01 at df 412 (derived): gender with teacher support (r 0.184, p 0.00017), academic year with teacher support (r 0.157, p 0.0014), academic major with teacher support (r 0.133, p 0.0067), gender with academic year (r 0.200, p below 0.0001), gender with academic major (r 0.286, p below 0.0001) and academic year with academic major (r 0.139, p 0.0046). The first three also disagree with the Results sentence that gender, academic year and academic major "showed no significant correlations with any of the primary variables". Each is sealed.

Table 5 was not sealed as a kernel row, because no kernel mode tests products of coefficients; the arithmetic is given in the counterfactual section. The ordering statement about the highest mean is likewise not tested by a kernel mode and is discussed under falsification checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Regression rows. For each printed coefficient, beta divided by SE is compared with the printed t. All rows except the academic resilience row match within rounding. For the academic resilience row, a printed t of 8.52 with SE 0.047 would need a beta of about 0.400 (derived). The printed beta of 0.340 would give a t of 7.23. The t statistic is a ratio of two printed quantities, so degrees of freedom cannot reconcile the two values.

Table 5 arithmetic (derived from printed Table 4 coefficients). The self-efficacy indirect effect 0.367 times 0.232 gives 0.085, which matches the printed 0.085. The resilience indirect effect 0.305 times 0.340 gives 0.104, against a printed 0.121. The chain effect 0.367 times 0.404 times 0.340 gives 0.050, against a printed 0.059. The printed 0.121 and 0.059 imply a resilience coefficient of about 0.397 to 0.398. The printed total effect 0.431 equals the direct effect 0.166 plus the printed Table 5 sum 0.265. Under the printed Table 4 coefficients the sum of indirect effects is 0.239, and the total would be 0.405. The ranking in the text still holds under either value of the resilience indirect effect, because 0.104 exceeds 0.085.

Percentages. 367 of 414 is 88.647 percent; any denominator from 1 to 414 fails to round to 88.7. 47 of 414 is 11.353 percent; the value 11.3 is reached only with denominators 415 to 417 (derived), which the paper does not print. Both sums reproduce exactly: 367 plus 47 is 414, and 88.7 plus 11.3 is 100.

Correlations. Table 1 prints double stars for six correlations. Recomputed two-sided p values at N = 414 are below 0.01 for all six. At this sample size any correlation of about 0.127 or more in size has a two-sided p below 0.01 (derived), and six unstarred cells exceed that. The three variables were entered as controls in the later models, so the mediation results do not depend on the missing stars.

Discipline shares. The printed shares of 12.6, 51.7, 12.1 and 23.7 percent reproduce at N = 414 with counts 52, 214, 50 and 98, which sum to 414 (derived). The shares sum to 100.1 percent, which is consistent with rounding.

## Falsification Checks & Alternative Explanations

Each sealed finding was rechecked under the benign alternatives the paper leaves open.

For the resilience row, the standardized coefficient in Table 3 (0.345, interval 0.207 to 0.511) was considered. Table 3 gives no standard error, so it cannot be converted to a t value, and its value does not match the unstandardized Table 4 row either. The printed t and the printed Table 5 values point to a coefficient near 0.40, not 0.340. No reading in the paper reconciles the printed row.

For the percentages, the rounding mode does not matter: 88.647 rounds to 88.6 under half-up, half-even and truncation. No other denominator from the paper is printed, and the counts sum to the printed total.

For the self-efficacy mean, the text value 3.618 equals the learning engagement mean 3.6176 to printed precision. The paper does not state whether the sentence was meant for a different column, so the mismatch is reported as printed.

For the bootstrap count, the paper does not describe a second bootstrap run. The two statements describe the same bias-corrected intervals.

Unstarred correlations. A one-sided test halves each p, so it does not help. The Methods name Pearson correlation analysis and state no adjustment for multiple tests. A different sample size is not printed: the footnote gives N = 414 for the table. The other reading is that the stars were left off these cells, but the Results sentence also calls the correlations with the primary variables non-significant.

Ordering statement. The Results sentence that teacher emotional support has the highest mean does not agree with Table 1, where academic resilience (3.9048) and academic self-efficacy (3.8754) are both above teacher emotional support (3.7936). No kernel mode tests ordering, so this is reported without a sealed check.

## Limitations & Scope of Verdict

The verdict covers only the numbers printed in the article text and tables, and the recomputations use only those numbers. Raw data, the supplement and the Figure 2 image were not available to this audit. The regression rows use a normal reference rather than a t distribution. The residual degrees of freedom follow from N = 414 and the listed terms (about 407 to 409, derived, with each control counted as one term), and the paper does not print its dummy coding. At those df the t multiplier is 1.966 against 1.960 for the normal, a difference too small to change any containment result. The academic resilience failure does not depend on df, because the beta divided by SE ratio does not use df, and the percentage failures do not use df either. The design is cross-sectional and self-reported, and the verdict makes no statement about causation, sample representativeness or whether the measures are valid.
