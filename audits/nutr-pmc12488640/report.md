# Audit Report: Particulate matter as a possible risk factor for eosinophilic esophagitis

- Work ID: `nutr-pmc12488640`
- Track: `nutrition-epi`
- PMCID: `PMC12488640`
- DOI: `10.3389/falgy.2025.1675928`

## Target Work & Canonical Source Anchors

- `pmc_pmc12488640` (`jats_xml`): the cached PMC full-text JATS for PMC12488640 is the source for every quotation and every printed number in this report. The article, published in Frontiers in Allergy in 2025, is a case-control study that links residential particulate matter estimates (PM2.5 and PM10, five-year averages of county-level emissions) to eosinophilic esophagitis (EoE) case status in a national pathology database. It reports 12,062 EoE cases and 229,397 non-EoE controls.
- Table 1 describes registry participants in four nested cohort columns. Table 2 compares cases with controls and gives single-variable p values. Both tables were parsed from the cached JATS and checked cell by cell. The two figures are maps and a histogram, so they were examined for their captions only.
- The supplementary files were not retrieved. Any supplementary tables or sensitivity analyses are outside the scope of this verdict.

## Audited Claims & Verbatim Quotes

The Results open with the sentence that frames the whole comparison: "Compared with controls, cases were more commonly male (62.2% vs. 42.4%), were younger (43.8 vs. 56.3 years old) and lived in more economically advantaged neighborhoods ($67,513.43 vs. $62,704.86 median family income)." The first half of that sentence matches Table 2 for sex. The age figure does not match Table 2, which prints the case mean as 44.78 (16.47) and the control mean as 56.27 (16.27). The control value matches to one decimal place. The case value is off by a full unit.

The same paragraph states that "Population density, as previously observed (13), was 31.4% lower among the EoE cases." Table 2 prints a case mean of 1.77 and a control mean of 2.58, and (2.58 - 1.77) / 2.58 is 31.4%, so this sentence reproduces by hand.

The main estimates appear in the Abstract and are repeated in the Results. The unadjusted and adjusted odds ratios for PM2.5 are 1.12 (0.99–1.25) and 1.10 (0.99–1.23). The unadjusted and adjusted odds ratios for PM10 are 1.04 (1.00–1.07) and 1.02 (0.99–1.06). The Results describe these as a small positive association that is moderated after adjustment. The Abstract and Results give the same four values, and each interval was checked as a log-scale midpoint.

Table 1 reports the count of males and females in each cohort column. The four columns contain 626,929, 250,401, 246,950 and 241,459 participants. Table 2 reports the sex counts for EoE cases (12,062) and controls (229,397). Every sex count in Table 2 and in three of the four Table 1 columns reproduces from the printed counts and the printed column total.

## Deterministic Forensic Verification

Fourteen deterministic checks are sealed. Thirteen reproduce cleanly and one is a finding.

The five contingency checks cover the sex rows of Table 2 (cases and controls) and of the three Table 1 columns that have a matching denominator. Each count table and each percentage was recomputed from the printed counts and the printed column total, with the printed decimal precision. All five reproduce.

The four subgroup weighted-mean checks cover age at biopsy, census tract population density, five-year mean PM10, and five-year mean PM2.5. Each row pools the case and control means and SDs into an overall mean and SD, and each is compared with the overall printed value in Table 1 or Table 2. All four reproduce within rounding. The age check gives an implied weighted mean of 55.696 against the printed 55.70, and an implied pooled SD of 16.471 against the printed 16.47.

The fourth check group covers the four odds ratios. Each printed estimate was checked against the geometric mean of its printed interval limits, which is the expected value for a symmetric log-scale Wald interval. All four lie within the rounding tolerance.

One check is a finding, the Results age claim above. The text gives 43.8 for the case mean, while Table 2 gives 44.78, which rounds to 44.8 at one decimal place. It is sealed with tier 2 severity.

The family income row was also compared by hand and is unsealed. The case mean of $67,513.43 and the control mean of $62,704.86, weighted by the full column counts, give $62,945.07, and Table 1 prints $62,945.03. That comparison needs the number of participants with an income value, which the paper does not print. The falsification section below gives the reason in full.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The age finding has a simple counterfactual. If the case mean were 43.8, the weighted overall mean would be 55.65, which differs from the printed 55.70 by more than rounding allows. The Table 1 overall mean is therefore consistent with the Table 2 case mean of 44.78, and the Results sentence is the value that departs from the rest of the paper. The control mean of 56.3 in the same sentence is consistent with Table 2 to one decimal place, so the error is confined to the case value.

The income row is very sensitive to who has a value. The printed overall mean of $62,945.03 implies a case share of 4.9946%, against 4.9955% for 12,062 of 241,459. On 241,459 participants that difference is about two cases.

The age finding does not touch the odds ratios. The PM2.5 and PM10 estimates reproduce from their intervals, and the headline result, a small association that is attenuated after adjustment, is unchanged.

## Falsification Checks & Alternative Explanations

For the age claim, the first alternative is that 43.8 is a median rather than a mean. The Methods state that continuous variables are described by "mean (standard deviation) or median (interquartile range)", and Table 2 labels its age row as a mean. No case median is printed, so this alternative cannot be tested directly. The sentence gives no sign of it: 43.8 is set against 56.3 for controls, which is the Table 2 control mean (56.27) at one decimal, and the other figures in the sentence are the Table 2 percentages and mean incomes. The second alternative is a transcription error in the text, which is the most direct reading.

For the income gap, missing census values are a sufficient explanation. The Results model 239,361 participants "without any missing covariates", which is 2,098 (0.9%) fewer than the 241,459 in the tables, and a Table 1 footnote to the median move-in year row reads "Missing in 0.9%." The paper does not say which census variables are missing or how many cases and controls have an income value. If 2,098 participants lacked income, the printed means would fit when about 107 of them were cases, close to the 105 expected from the overall case share. The four-cent gap is therefore inconclusive and is not a finding.

The Table 1 all-registry column was not sealed. Its sex counts sum to 626,348, which is 581 below the printed N of 626,929. The printed percentages (44.27 and 55.73) reproduce on the sum and not on the printed N, but no missing-sex row is printed, so the difference cannot be attributed. This is recorded as inconclusive.

The Methods statement used for the odds ratio checks is "We performed mixed effects logistic regression with nested random effects for census tract areas within counties". The paper's stated model is therefore a random-intercept model, and a symmetric log-scale interval is the appropriate construction for the printed estimates.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Abstract and the Results sentences that restate them. It does not cover the adjusted model coefficients, which are not printed, or the single-variable p values in Table 2, whose test statistics are not given. The Results mention 239,361 participants without missing covariates, but that count is not in any table and cannot be recomputed. The population density 31.4% figure is derived by hand and was not run as a kernel check.

The supplementary files were not retrieved, and the two figures were examined for their captions only. The verdict assumes the cached JATS reproduces the printed article. The overall pooled SDs were checked with the sample formula. The checks do not establish how the Results sentence came to differ. They establish only that the printed age values disagree.
