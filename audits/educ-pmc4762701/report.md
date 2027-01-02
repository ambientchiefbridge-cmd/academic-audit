# Audit Report: Insomnia and Relationship with Anxiety in University Students: A Cross-Sectional Designed Study

- Work ID: `educ-pmc4762701`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0149643`
- PMCID: `PMC4762701`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4762701` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4762701&retmode=xml` (SHA-256: `3005ca473cc40adac3ec829dd3bf49f226b272e2f8a4b42b9dcf6a0bb9c47ee2`)

The target is a cross-sectional questionnaire survey of students in the medicine, dentistry and pharmacy faculties of Saint-Joseph University in Beirut, conducted from September 2013 to May 2014. Of 515 students approached, 462 consented. The study used the Insomnia Severity Index (ISI), the Pittsburgh Sleep Quality Index (PSQI), the Epworth Sleepiness Scale (ESS) and the Generalized Anxiety Disorder 7-item scale (GAD-7). The canonical source is the JATS XML record. It contains five tables (Tables 1 to 5) and no figures. No supplementary files are listed in the cached record, so no supplement was examined. Table 1 and Table 3 state N = 462 and N = 436 in their captions; Table 4 states N = 436; Table 2 states N = 456 with a missing-values footnote; Table 5 prints column totals of 311 and 125 (ISI and ESS) and 304 and 122 (PSQI).

## Audited Claims & Verbatim Quotes

The Results text makes the following quantitative claims, each checked against the tables and against its own counts:

- Sex split: "Our study population comprised 140 (31.3%) male and 322 (69.7%) female students."
- Anxiety severity: "Our study showed that 37.1% of the participants do not suffer from anxiety, 33.7% have mild anxiety, 21.6% moderate and 7.1% severe anxiety."
- Daytime sleepiness: "Of all participants, 23.9% scored above 10 on the ESS and were considered to have excessive daytime sleepiness."
- Anxiety and sleepiness: "50.8% of the participants with clinically significant anxiety presented excessive daytime sleepiness, versus 30.9% of those with no clinically significant anxiety."
- Insomnia prevalence: "Prevalence of clinical insomnia was 10.6% with a 95% confidence interval ranging between 7.8 and 13.4%."
- Good sleepers: "287 (62.9%) participants were good sleepers."

The association p values quoted in the text (ISI p = 0.006, PSQI p = 0.003, ESS p < 0.0001) match the p values printed in Table 5. The text claims for sleep duration and sleep disturbance differing by faculty (Table 2) were also examined, as recorded in the inventory.

## Deterministic Forensic Verification

Nine checks were run with the kernel, in three groups. Six are passing checks on printed tables and are recorded as REPRODUCED_CLEAN: Table 1 (7 rows, 35 percentages and 7 row totals), Table 3 (7 rows, 28 percentages and 7 row totals), Table 4 (8 rows, 32 percentages and 8 row totals), Table 5 ISI column percentages and totals (8 percentages and 2 column totals), the Table 5 PSQI 2 x 2 table (4 percentages, 2 totals and p = 0.003) and the Table 5 ESS 2 x 2 table (4 percentages, 2 totals and p < 0.0001). The three remaining checks are discrepancies recorded as FINDING_CONFIRMED.

The discrepancies are as follows. First, the text's male share is 31.3%, while 140 of 462 students gives 30.3% (exact 30.30%). Second, the text's no-anxiety share of 37.1% cannot be produced by any whole count out of N = 436, and the four printed severity shares total 99.5%. Third, the text's 23.9% for excessive daytime sleepiness among all participants cannot be reconciled with the 159 students counted in Table 5 (96 + 63), whose share of 436 is 36.5%.

Several other values were recomputed but not sealed, because no kernel mode takes their inputs. The ISI association p = 0.006 in Table 5 depends on the test used: the Pearson chi-square gives 0.0103, the likelihood-ratio form gives 0.0092, and the exact Freeman-Halton test, computed by enumeration of the tables with the same margins, gives 0.0063. The paper does not assign a test to this table, so the result is recorded as inconclusive. The faculty one-way comparisons in Table 2 were recomputed from the printed means, SDs and group sizes. The duration, efficiency and daytime dysfunction p values (printed .014, .319 and .274) lie outside their rounding ranges (recomputed 0.128, 0.731 and 0.864). The Faculty of Dentistry and Faculty of Pharmacy rows of Table 2 are identical in every column although their group sizes differ (107 and 196). The correlations in the last Table 2 row reproduce at n = 436, but the paper does not state the n for these correlations.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the male share, the printed pair 31.3% and 69.7% sums to 101.0%. The female share reproduces exactly from 322 of 462 (69.70%), so 462 is the denominator the paper uses. The male count of 140 gives 30.30%. No whole count gives 31.3% of 462: 144 gives 31.17% and 145 gives 31.39%. Using 456 (the Table 2 N) gives 30.70%, and using 436 gives 32.11%. The single-digit change from 31.3 to 30.3 is the value that makes the printed shares total 100.0%.

For the no-anxiety share, the printed shares with N = 436 imply whole counts of 147 (33.7%), 94 (21.6%) and 31 (7.1%), each unique at one decimal. The clinically significant group of 94 + 31 = 125 gives the printed 28.7% (28.67%), and the 311 participants classed as not clinically significant in Table 5 give 71.33%. Subtracting the three counts from 436 leaves 164, which is 37.61% and rounds to 37.6%. Base 456 would give 169/456 = 37.06% for 37.1%, but it would also give 125/456 = 27.4% for the printed 28.7%, so 456 is not the base of this paragraph. The counts implied by the printed shares therefore give 37.6% where 37.1% is printed.

For the daytime sleepiness share, 159 of 436 is 36.47%, 159 of 435 (the ESS total in Table 5) is 36.55%, and 159 of 462 is 34.42%. None of these rounds to 23.9%. For 23.9% to be true with 159 cases the denominator would need to be about 665, which is larger than the 462 students in the sample. The paper's own cut-off (ESS above 10) and Table 5's row labels describe the same quantity, so the text figure and the table counts cannot both describe the full sample. The association figures that depend on the same table (50.8% and 30.9%, p < 0.0001) reproduce from its counts.

## Falsification Checks & Alternative Explanations

For each discrepancy, the alternative denominators that the paper could plausibly use were rerun. For the male share, 456 and 436 were tried and fail. For the no-anxiety share, 456, 462 and 435 were tried; 456 is excluded by the printed 28.7% as shown above; 462 gives 37.0% (171 of 462) or 37.2% (172 of 462), and 435 gives 37.0% (161 of 435) or 37.2% (162 of 435), so neither base reproduces 37.1%. For the daytime sleepiness share, denominators 462, 436 and 435 were tried and all fail.

The passing checks were rerun with the test the paper names in general terms ('chi-square test or Fisher exact test'). The PSQI table reproduces under the uncorrected Pearson chi-square (0.00307, printed 0.003); the Yates-corrected (0.00458) and Fisher exact (0.00387) forms do not round to 0.003. The ESS table reproduces under the uncorrected Pearson chi-square (0.0000969, printed < 0.0001); the Yates-corrected form (0.00015) does not. Because the ISI table reproduces only under the exact test, its p value was not sealed.

The three sealed text discrepancies are descriptive percentages, and they do not bear on any p value reported in the text. The Table 2 faculty recomputations are the one case where a recomputed p value would fall on the other side of 0.05, and they are discussed below. The discrepancies have been recorded as found without deciding which printed number is intended. The faculty ANOVA discrepancies are not sealed, and they are the only recomputed statistics that could bear on a claim of a faculty difference in the text; they depend on summary statistics only and the F statistic is not printed.

## Limitations & Scope of Verdict

The verdict covers the printed tables and Results text of the cached JATS record. Figures do not exist in this record. No supplementary file was available. The GAD-7 severity percentages are printed without counts; the counts were inferred from the printed percentages and N = 436, which is stated in the table captions and is consistent with Table 5. The ESS 23.9% figure has no printed count; the comparison uses the 159 students in Table 5, and the conclusion holds for any denominator up to 462. Summary-statistic recomputations (Table 2 ANOVA, t-tests and correlations) are reported as inconclusive rather than sealed, because the paper does not print the F statistic, the t statistic or the n used for the correlations. The exact Freeman-Halton p value was computed by enumeration and is reported for information only.

Nothing in this verdict addresses whether the survey design, sampling or measurement instruments were appropriate, or whether the conclusions about anxiety and sleep are supported by the data beyond the arithmetic checked here. The arithmetic discrepancies in the text do not touch any reported p value. The faculty comparisons in Table 2 are the exception: the printed p = .014 for sleep duration would be 0.128 from the printed summaries, which is on the other side of 0.05. That comparison is recorded as inconclusive and is not sealed, because the F statistic is not printed and no kernel mode takes summary statistics.
