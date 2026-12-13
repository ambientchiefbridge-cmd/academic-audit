# Audit Report: Implementation costs and relationships between costs and outcomes in the Faith, Activity, and Nutrition program: a church-based intervention.

- Work ID: `psyc-pmc13154457`
- Track: `psych-behavior`
- DOI: `10.1186/s43058-026-00911-4`
- PMCID: `PMC13154457`
- Journal: Implementation science communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13154457` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13154457&retmode=xml` (SHA-256: `94469d095e3fa7f4d7c27170a0cb004a1fb93bd719e5e8d248dd1730b79fb5a2`)

The target is an implementation-cost study of the Faith, Activity, and Nutrition (FAN) program delivered in churches. It reports time use (Tables 1 and 2), per-church annual costs under three labour-valuation models (Table 3), cost by church size and by meeting format (Table 4), and the relation between cost tertiles and two implementation-outcome indices (Table 5). The JATS record for PMC13154457 contains five tables and no figures. Precheck recorded two supplementary files and one funding group. No value was read from a figure image, and no supplementary file was consulted.

The text describes 93 churches implementing FAN, with 90 churches retained after three were removed for missing information. The cost analyses use 73 churches with complete Model 2 total costs, of which 48 met all or mostly in person at baseline and 25 met all or mostly online. The healthy-eating analysis uses the 48 in-person churches, split into three tertiles of 16. The physical-activity analysis uses all 73 churches, split into tertiles of 19, 28 and 26.

## Audited Claims & Verbatim Quotes

Table 3 states that the total average per church under Model 2 is "$1,803.57 ($185.52-$6,537.65) ( n = 73)", and that the in-person total under the same model is "$2,096.35 ($350.35- $6,537.65) ( n = 48)". Table 4 gives the all-church size-group totals as "Total average per church $1,395.66 ($1,069.69-$1,718.10) ( n = 4) $1,966.84 ($350.35-$6,537.65) ( n = 41) $1,622.75 ($185.52-$3,480.12) ( n = 28)". For the in-person subset it gives "$1,395.66 ($1,069.69-$1,718.10) ( n = 4) $2,286.48 ($350.35-$6,537.65) ( n = 28) $1,938.80 ($354.74-$3480.12) ( n = 16)", and for the online subset "$1,278.40 ($470.55-$2,897.95) ( n = 13) $1,201.35 ($185.52- $2,450.24) ( n = 12)".

Table 5 gives the healthy-eating tertile means as "Bottom 1/3 c 16 $1,451.36 ($1,019.99)", "Middle 1/3 16 $1,984.60 ($1,430.74)" and "Top 1/3 c 16 $2,853.10 ($1,722.39)", with "F-stat (p-value) 3.97 (0.026)". The physical-activity tertiles are "Bottom 1/3 19 $1,441.47 ($1,086.65)", "Middle 1/3 28 $1,907.55 ($1,507.28)" and "Top 1/3 26 $1,956.19 ($1,321.36)", with "F-stat (p-value) 0.94 (0.395)".

The text reports "F(4,68) = 3.20, p = 0.018" for region and "F(2,70) = 0.74, p = 0.48" for church size. The methods state that "One-way analysis of variance (ANOVA) and two-sample t-tests were used to assess statistically significant differences in total average per-church costs across church", and that "ANOVA was performed to examine whether mean societal costs per church significantly differed between outcome tertiles."

The text states that the Model 2 average is "$1,803.57 per church", which matches Table 3. It also states that total costs for 2020 to 2023 were "$28,685.07" with average costs of "$7,844.29" per year. The per-year figure is discussed under the limitations.

## Deterministic Forensic Verification

Nine checks were run. Four used the subgroup weighted-mean mode of the table_ratio_and_subgroup check, and one more used the same mode on the online Table 4 groups, so five subgroup checks in total. Four used the nhst check with test_type F to test whether each printed F statistic and p-value agree with the stated degrees of freedom. Group sizes served as weights in the subgroup checks.

The weighted means are as follows. The healthy-eating tertiles give 2096.3533 across 48 churches, against 2,096.35 printed for the in-person total. The physical-activity tertiles give 1803.5653 across 73 churches, against 1,803.57 printed; the gap of 0.0047 is inside the tolerance of two rounding half-units of 0.005. The Table 4 all-church size groups give 1803.5627 across 73 churches, and the Table 4 in-person groups give 2096.3517 across 48 churches. The Table 4 online groups give 1241.4160 across 25 churches, against 1,241.42 printed. All five subgroup checks agree within rounding.

For the F tests, the upper-tail p-value for F(2,45) = 3.97 is 0.02583, which rounds to the printed 0.026. The upper-tail p-value for F(2,70) = 0.94 is 0.39550, which sits on the rounding boundary of the printed 0.395. The F statistic recomputed from the healthy-eating tertile means, SDs and sizes is 3.9689, and from the physical-activity summaries is 0.9425. Their p-values, 0.02586 and 0.39454, round to the printed values. The region test F(4,68) = 3.20 gives p = 0.01814, which rounds to 0.018. The church-size test F(2,70) = 0.74 gives p = 0.48081, which rounds to 0.48.

Derived arithmetic from Table 3 was also checked, without a formal check type. The printed Model 2 FAN-coordinator cost of $911.29 for 72.7 hours implies $12.53 per hour. At the $12.54 minimum wage, 72.7 hours gives $911.66, and the rounding range of the mean hours (72.65 to 72.75) gives 911.03 to 912.28, which contains the printed value. The Model 3 cost of $1,890.20 equals 72.7 times $26.00. The Model 3 church-leadership cost of $123.62 equals 4.52 times $27.35.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed tertile means for the two implementation-outcome indices, with group sizes. It uses printed values only. The mechanism tested is whether a reported total could arise from the reported subgroup means and sizes. The healthy-eating weighted mean of 2096.3533 lies 0.0033 above the printed 2,096.35, which is inside the rounding window of two half-units of 0.005. The physical-activity weighted mean of 1803.5653 lies 0.0047 below the printed 1,803.57, which is also inside that window.

For the F tests, the p-value sensitivity was computed by moving each printed F statistic by plus or minus 0.005. For F(2,45) the range is 0.02572 to 0.02594, which contains 0.026. For F(2,70) at 0.94 the range is 0.39358 to 0.39743, which contains 0.395. For F(4,68) the range is 0.01800 to 0.01827, which contains 0.018. For F(2,70) at 0.74 the range is 0.47846 to 0.48317, which contains 0.48. Each printed p-value therefore lies inside the range implied by its printed F statistic under rounding of that statistic.

## Falsification Checks & Alternative Explanations

Each check carries the methods quote given in its proof entry. The alternatives considered were these. First, the subgroup totals could come from a different population than the subgroup means. The Table 5 footnote states that the healthy-eating analysis excludes churches with missing cost or outcome data, and the 48 churches in its tertiles equal the 48 in-person churches in Table 3. The minimum and maximum of the in-person healthy-eating tertiles, $350.35 and $6,537.65, equal the Table 3 in-person range, which supports the same population. Second, the F tests could use a different test or correction. The methods name one-way ANOVA, and the F values recomputed from the printed summaries match the printed statistics to two decimals. Third, the degrees of freedom could reflect a different number of churches. The stated degrees of freedom imply 48 churches for the in-person test and 73 for the all-church tests, which match the table sizes.

The all-church Table 4 groups of 4, 41 and 28 churches sum to 73 and match the F degrees of freedom. The personnel-cost sample of 90 churches in Table 4 is a different denominator from the 73 churches used for cost totals. The text attributes the difference to missing information, and the counts are consistent with that explanation.

## Limitations & Scope of Verdict

The verdict covers internal consistency of the printed subgroup means and totals in Tables 3, 4 and 5, and of four printed one-way ANOVA F statistics. It does not cover the time-tracking data, the choice of wage rates, the inflation and present-value adjustments, the regression or correlation analyses, or the causal and policy conclusions. No cost was recomputed from raw time or wage data, and the underlying study data were not accessed.

Four discrepancies were noticed and were not counted. First, the text gives the difference in mean total costs by active health ministry as "difference = − $242", while the printed means are $1,912.80 with a ministry and $1,671.15 without. That is +$241.65 in the with-minus-without direction. The sign convention is not stated, so this may be a labelling difference. Second, the text gives $28,685.07 as total cost for 2020 to 2023 and $7,844.29 as the average per year. Dividing the total by the 3.43 years implied by 171.57 weeks at 50 work weeks per year gives 8,359.58 per year. The text attributes part of the cost figures to inflation to 2024 and to a 3% present-value discount, and the year-by-year breakdown needed to test those adjustments is not printed. Third, the Table 3 footnotes give $26.00 per hour for a church administrator, while the methods text gives $27.35 per hour for a church administrator. Table 3 uses $27.35 for church leadership and $26.00 for the FAN coordinator under Model 3. Fourth, the personnel-cost group sizes in Table 4 (8, 52 and 30) sum to 90, and the total-cost group sizes (4, 41 and 28) sum to 73. These are different samples and were not treated as a conflict.
