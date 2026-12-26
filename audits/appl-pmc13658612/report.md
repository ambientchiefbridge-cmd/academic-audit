# Audit Report: The impact of male circumcision on risk of HIV infection in sub-Saharan Africa: a household fixed-effects analysis of 279,351 men from 29 countries.

- Work ID: `appl-pmc13658612`
- Track: `applied-econ`
- DOI: `10.3389/fpubh.2026.1810573`
- PMCID: `PMC13658612`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc13658612` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13658612&retmode=xml` (SHA-256: `ae89e8532259d1641cb809a93e23519c8e3025d781f96c92288c146655e71a62`)

The paper pools individual-level records from 48 Demographic and Health Surveys and AIDS Indicator Surveys in 29 sub-Saharan African countries, fielded between 2003 and 2018. It estimates an adjusted risk ratio (aRR) for HIV infection by male circumcision status with household fixed effects. The paper reports 344,832 men in its complete-case sample and 279,351 men (81.0%) with both circumcision and HIV status recorded. The audit used the JATS XML main text and the three numbered tables. The supplementary files were not parsed, and the supplement is not part of this audit.

## Audited Claims & Verbatim Quotes

The rows sealed or examined are quoted below. Quotations are verbatim from the source.

1. Table 1, summary row: "Sub-Saharan Africa (all data) Survey-level mean, median (IQR) N/A 344,832 N/A 15,652 (4.7%) 181,696 (64.7%)".
2. Results text, sample sentence: "broken down by men living with HIV (4.7%, n = 15,952) and circumcised men (64.7%, n = 183,460)".
3. Table 2, sample row: "Sample size 344,832 15,952 (4.7) 183,460 (64.7)".
4. Table 2, region block: "Central Africa 41,388 (12.0)", "Eastern Africa 83,661 (24.3)", "Southern Africa 98,768 (28.6)", "Western Africa 121,015 (35.1)".
5. Table 2, survey-period block: "Between 2000 and 2004 40,308 (11.7)", "Between 2005 and 2009 106,046 (30.8)", "Between 2010 and 2014 136,072 (39.5)", "Between 2015 and 2019 62,406 (18.1)".
6. Table 2, age block: "15-24 132,724 (38.5)", "25-34 91,326 (26.5)", "35-44 67,968 (19.7)", "45-54 42,206 (12.2)", "55+ 10,608 (3.1)".
7. Results text, circumcision split: "HIV prevalence was lower in circumcised (3.5%, n = 6,257) versus uncircumcised (8.6%, n = 8,440) men."
8. Abstract: "The mean survey-level prevalence of male circumcision was 65.9% (median 84.5%, IQR 28.8-68.1%) and HIV was 5.6% (median 2.5%, IQR 1.2-10.2%)."
9. Methods: "In the sample of complete-case analysis, 344,832 men from 241,447 different households were included."

## Deterministic Forensic Verification

Eight rows were sealed: four claim-consistency rows and four contingency rows. Five of the sealed rows show a mismatch and three reproduce.

Sealed mismatches:

- HIV-positive total. Table 1 prints 15,652 HIV-positive men for the sample. The text and Table 2 print 15,952 for the same sample of 344,832 men. The gap is 300 men. The printed 4.7% reproduces with 15,952 over the 338,746 men with a recorded HIV status (15,952 + 322,794), giving 4.71%. With 15,652 over the same base the result is 4.62%, which does not print as 4.7%.
- Circumcised total. Table 1 prints 181,696 circumcised men for the sample. The text and Table 2 print 183,460. The gap is 1,764 men. Table 2 uses 283,548 men with a recorded circumcision status (183,460 + 100,088). On that base 183,460 gives 64.70% and 181,696 gives 64.08%, which prints as 64.1 and not 64.7.

- Table 1 column sums. The 48 survey rows add up to 279,441 men, 14,384 HIV-positive men and 177,527 circumcised men. The row labelled "Sub-Saharan Africa (all data)" prints 344,832, 15,652 and 181,696. The gaps are 65,391, 1,268 and 4,169 men.
- Central Africa HIV range. The text gives a survey-level minimum of 0.5%. The lowest Central Africa value in Table 1 is 0.7% (Burundi 2016-17).
- Southern Africa circumcision range. The text gives a survey-level minimum of 8.9%. The lowest Southern Africa value in Table 1 is 8.3% (Eswatini 2006-07, 298 of 3,602).

Sealed passes, each reproducing exactly from its printed counts over the printed sample of 344,832:

- Region block: 41,388 + 83,661 + 98,768 + 121,015 = 344,832. Computed percentages 12.00, 24.26, 28.64 and 35.09 round to the printed 12.0, 24.3, 28.6 and 35.1.
- Survey-period block: 40,308 + 106,046 + 136,072 + 62,406 = 344,832. Computed percentages 11.69, 30.75, 39.46 and 18.10 round to the printed 11.7, 30.8, 39.5 and 18.1.
- Age block: 132,724 + 91,326 + 67,968 + 42,206 + 10,608 = 344,832. Computed percentages 38.49, 26.48, 19.71, 12.24 and 3.08 round to the printed 38.5, 26.5, 19.7, 12.2 and 3.1.

Rows run and not sealed. The HIV-prevalence column of Table 2 was tested against the printed category totals and does not reproduce for most rows (for example 2,045 / 132,724 = 1.54%, printed 1.6). The paper does not print the HIV-tested denominator for each category, so the rows are reported as inconclusive and not sealed. The printed circumcision-status counts in the Table 2 circumcision rows (6,257 with 3.4%, and 8,440 with 8.4%) and the text figures (3.5% and 8.6%) use different denominators, as described under the alternatives. The column-1 blocks for education, wealth, marital status, family relatedness, sexual partners, STI, transactional sex and VMMC programme do not sum to 344,832. Their printed percentages reproduce on each block's own sum, and the shortfalls (3 to 165,892 men) are not explained in the paper. Those rows are listed as inconclusive.

Table 1 survey rows were tested against their printed sample sizes. Of 96 printed percentages (48 surveys, HIV and circumcision), 51 reproduce on the printed N and 45 do not. For example, Cameroon 2011 prints 759 HIV-positive men at 3.9%, while 759 / 6,948 is 10.9%. The per-survey denominators are not printed, so these rows are inconclusive. The Table 1 N column sums to 279,441 across the 48 surveys, which is 90 more than the 279,351 men the text gives as having both statuses recorded. The survey rows therefore match neither printed sample.

Abstract survey-level statistics were recomputed from the 48 printed survey values. The mean circumcision prevalence is 65.92% (printed 65.9), the median 84.5 (printed 84.5), the mean HIV prevalence 5.57% (printed 5.6) and the median 2.5 (printed 2.5). The HIV interquartile range is 1.2 to 10.2 (printed 1.2 to 10.2). The circumcision interquartile range is 28.8 to 96.9 by the standard linear method. The abstract prints 28.8 to 68.1. That upper quartile is below the median of 84.5 printed in the same sentence, which is not possible for any set of values, and no printed survey value or method tested gives 68.1. No kernel check tests quantiles, so this difference is reported and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The table-level counts were tested as printed. The counterfactual values follow from the stated denominators. If the Table 1 HIV-positive total were 15,952, the difference of 300 men would close and the printed 4.7% would reproduce. If the Table 1 circumcised total were 183,460, the printed 64.7% would reproduce on the 283,548 base. Neither change touches the main risk ratio, which is printed directly in Table 3 and was not derived from these summary cells.

Two text figures for circumcision-stratified HIV prevalence use different bases. On the circumcision-status base in Table 2 (183,460 and 100,088), the circumcised and uncircumcised prevalences are 3.41% and 8.43%, which print as 3.4 and 8.4. On the HIV-tested subgroups implied by the text, they are 3.45% (6,257 / 181,261) and 8.60% (8,440 / 98,090, where 98,090 is the printed 279,351 minus 181,261), which print as 3.5 and 8.6. The paper does not state which base the text uses. The difference between the two printed pairs is therefore not sealed as a finding.

The main model's printed CI (0.73 to 0.89) implies a standard error of about 0.051 on the log scale and a Wald p-value of about 0.00003. The printed p-value of below 0.001 is consistent with that. For the 'No education' row (aRR 1.06, CI 0.94 to 1.21, printed p = 0.309), the Wald p-value at the printed estimate is 0.366. Across all rounding corners of the printed estimate and CI the p-value lies between 0.310 and 0.423. The printed 0.309 sits 0.0003 below the lowest value in that range. The kernel does not test p-value magnitudes for this row, so it is reported as inconclusive.

## Falsification Checks & Alternative Explanations

For each sealed mismatch, the following alternatives were tested. First, a narrower population. The Table 1 row and the text sentence both describe the sample of 344,832 men, and no footnote or subgroup label gives a different population for either value. Second, a different denominator. For the HIV count, a base of 338,746 reproduces the printed 4.7% only with 15,952. For the circumcised count, only a base of 280,818 reproduces the printed 64.7% from 181,696, and no such base appears in the paper. Third, a transcription slip. The HIV difference is a single digit (6 against 9). The circumcised difference was not reducible to a single digit change, and the paper does not state which value is correct.

For the column sums, the alternative is that the survey rows cover only men with both statuses recorded while the summary row covers the full sample. The table does not say so, and the sum is 90 above the 279,351 men with both statuses. For the two regional minimums, a weighted estimate was considered, but both the text and the Table 1 title state unweighted values, and the upper ends of the same ranges match the table.

Alternatives for the sealed passes were not needed, because each printed percentage reproduces at the printed precision on the printed sample size.

The findings are provisional. They concern printed table cells and do not change the reported risk ratio, the confidence interval or the regional estimates.

## Limitations & Scope of Verdict

The audit covered the printed main text and Tables 1 to 3 of the cached JATS XML. The supplementary files were not parsed, so the sensitivity, discordant-sample, subgroup and representativeness analyses were not examined. No standard error or test statistic is printed for the main household fixed-effects model, so the aRR and its CI could not be refit. The per-survey and per-category denominators for the HIV and circumcision percentages are not printed, which limits the tests of the Table 1 survey rows and the Table 2 prevalence columns.

The text also contains two further statements that differ from Table 1. These are a Western Africa HIV minimum of 0.5% (Table 1 minimum 0.4%, Senegal 2005, a gap equal to the rounding allowance) and Malawi listed among 10 to 15% HIV prevalence countries (Table 1 prints 8.1% and 7.2%). The text places the Cote d'Ivoire 19,650-man survey in 2015-16, while Table 1 labels it 2005. No kernel check tests country categories or year labels, so these are reported and not sealed.

The verdict covers only the five sealed mismatches and the three passing blocks. It does not assess the causal design, the choice of covariates or the household fixed-effects estimator.
