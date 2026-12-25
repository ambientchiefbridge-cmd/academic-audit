# Audit Report: Evaluation of a Culturally Responsive Mentorship Education Program for the Advisers of Howard Hughes Medical Institute Gilliam Program Graduate Students

- Work ID: `educ-pmc9582832`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-11-0321`
- PMCID: `PMC9582832`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc9582832` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9582832&retmode=xml` (SHA-256: `b0235f27debfac5d98bc7d386e7563619333068b7c17020b89e9636ba7091b8e`)

The paper is a program evaluation of a yearlong mentor training course at HHMI Gilliam sites, reporting survey data for the 2016 to 2018 cohorts. Its quantitative content is six tables of counts and a set of percentages in the Results text. The audit used the cached JATS full text for this PMCID; the figures were not read. The mechanism diagram is `diagrams/mechanism.svg`, which summarizes the four sealed checks.

## Audited Claims & Verbatim Quotes

Four checks were sealed. Their quotes are the JATS text as extracted by `routine.py desk quote`:

- Check chk-1 (passing, three cells): the 2017 cohort sentence "Of the 2017 cohort, 87.1% of mentors (27/31) reported having made changes", the 2018 sentence "Of responding mentors in the 2018 cohort, 94.1% (16/17)", and the Results sentence "identified as White (81%) and more than half, as male (57%)" with the Table 2 Male row (62).
- Check chk-2 (miss): the same Results sentence for the White share, with the Table 2 White row (89) and the denominator sentence "Demographic data collected via survey from 109 of these mentors".
- Checks chk-3 and chk-4 (margin misses): the Table 2 Female row and Native Pacific Islander row.

Printed values are: 27, 31, 87.1; 16, 17, 94.1; 62, 109, 57; 89, 81; 10, 13, 11, 45; 0, 0, 0, 1. Derived values are: 27/31 = 87.10%; 16/17 = 94.12%; 62/109 = 56.88%; 89/109 = 81.65%; 10+13+11 = 34; 0+0+0 = 0. The sealed rounding rule is half-up or half-even, and both give 87.1, 94.1, 57 and 82 for the three values above.

## Deterministic Forensic Verification

Rows run: 21 count rows and 4 printed percentages. Table 1 (Fellows) has 9 rows, and all cohort sums match their printed totals; the female and male totals (65 and 54) sum to the 119 Fellows stated in the text. Table 2 (mentors) has 12 rows. Ten match. The Female row (34 against 45) and the Native Pacific Islander row (0 against 1) do not. Race rows in Table 2 are multi-select, so their totals sum to 120 against 109 respondents, which is not a finding. The four printed percentages were 87.1, 94.1, 81 and 57. Three reproduce (chk-1). The 81% does not (chk-2). The institution split was read but not sealed (see below).

Sealed: 4 checks. Passing: 1 (chk-1, three cells). Findings: 3 (chk-2 to chk-4). The overall verdict is FINDING_CONFIRMED because the paper's own counts do not close in three places. Every failing check carries the headline impact `does_not_affect_headline`, because none of the three misses changes the paper's reported direction of its program outcomes, and each is tier 2 or tier 3.

The White share (chk-2) misses by 0.65 percentage points. The printed integer precision gives a half-unit tolerance of 0.5 points, so the miss is outside the kernel tolerance. The count that would produce 81% out of 109 is 88 (88/109 = 80.73%). The alternative denominator of 116 faculty, which the text also prints, gives 76.7%, which matches neither value.

The Female row (chk-3) is 11 counts short of its printed total. The printed gender totals (Female 45, Male 62, Prefer 2) sum to 109, which matches the stated survey denominator, so the cohort cells, not the total, are the element that does not reconcile in this row. The Native Pacific Islander row (chk-4) would close if the Total digit changed from 1 to 0.

The institution split is not sealed. The text says the participants "came from 50 unique institutions", that forty-three of these are Carnegie R1, and that "Twenty-three are publicly supported, and twenty-two are private". The two counts sum to 45. The paper does not say that they cover all 50 institutions, so the other 5 may be unclassified and the sum cannot be tested as a partition.

## Counterfactual Mechanism & Sensitivity Analysis

Three alternatives were checked for each finding. For chk-2, the denominator of 116 faculty gives 76.7%, not 81%. A floor (truncation) convention gives 81.65 becomes 81, which would pass, but truncation is not a convention the paper states and is not one of the kernel's benign-tolerance exceptions, so the finding stays. For chk-3, no alternative denominator or missing cohort is printed, and the Female total of 45 cannot be reached from the cohort cells with any allowed exclusion. For chk-4, the one-digit change 1 to 0 closes the mismatch, and this is stated here as the single-digit alternative.

The passing check (chk-1) is the only check that the paper's percentages reproduce under the stated denominators. Its three cells use different cohorts and different denominators (31, 17 and 109), and none of them depends on a footnote.

## Falsification Checks & Alternative Explanations

The paper's own statement that data were collected from 109 of 116 mentors bears on chk-2 and chk-3. If the 109 is a sub-sample of mentors who answered the demographic item, the printed 89 and 45 are counts from that sub-sample, and the 81% and the total of 45 would then share one denominator. That reading does not close the gap for the Female row, because its cohort cells already sum to 34, which is smaller than 45 and not explained by missing answers. The reading does not affect chk-4.

Other claims in the paper could not be tested by kernel checks and are listed as unsealed in the inventory. These include the Wilcoxon gains (untested because item-level data are not printed), the "more than 85%" abstract claim (inconclusive because the 2016 cohort is not reported for the same item), and the "Ninety-seven percent" claim about Fellows (inconclusive because the paper does not define which groups count as historically excluded; excluding only the 4 White Fellows gives 96.6%, which rounds to 97%, while excluding the 2 Asian American Fellows as well gives 95.0%). The paper gives 25 to 30 hours of total engagement in one place and "nearly 20 hours" in another. These cover different periods, the full year and the first 8 months, so they do not conflict.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the Results percentages in the cached JATS full text. It does not cover the figures (item-level Likert distributions and box plots), the qualitative coded responses (Tables 5 and 6, which print counts without totals), or any supplementary material, because none was supplied. The audit did not recompute the Wilcoxon, Mann-Whitney or Kruskal-Wallis tests, since their inputs are not printed. Findings are arithmetic and reporting-consistency findings within the paper's own printed numbers. They do not assess the program's effectiveness, the quality of the survey instruments, or the interpretation of the qualitative responses. The verdict is FINDING_CONFIRMED, and the three findings are provisional until the authors' correction or data is available.
