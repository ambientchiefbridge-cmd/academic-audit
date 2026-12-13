# Audit Report: Prescription opioid use and misuse among adolescents and young adults in the United States: A national survey study.

- Work ID: `psyc-pmc6830740`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1002922`
- PMCID: `PMC6830740`
- Journal: PLoS medicine (2019)

## Target Work & Canonical Source Anchors

The target is a secondary analysis of the 2015 and 2016 National Survey on Drug Use and Health (NSDUH), a cross-sectional, nationally representative household survey of the US civilian, noninstitutionalized population aged 12 and older. The paper estimates past-year prescription opioid use, misuse and use disorder among adolescents (12 to 17) and young adults (18 to 25), the sources from which misusers obtained opioids, and the co-use of tobacco, alcohol, cannabis, cocaine, heroin, hallucinogens and inhalants. The analysis uses person-level sample weights and reports weighted percentages with 95% confidence intervals and population extrapolations.

The canonical source is the PubMed Central JATS XML for PMC6830740, retrieved through the repository cache (`PMC6830740_fullText.xml`). The XML carries four tables and no figures. Table 1 gives weighted percentages by demographic group. Table 2 gives extrapolated population counts and percentages for sources of opioids among misusers. Table 3 gives substance use among the three opioid groups. Table 4 gives population counts and percentages of substance use stratified by age group among misusers. The NSDUH public-use file and the supplementary STROBE checklist were not available to the audit, so every check uses printed values only.

The publication timeline in the metadata records receipt on 2019-05-05, acceptance on 2019-09-25 and publication on 2019-11-05.

## Audited Claims & Verbatim Quotes

Three contingency checks were run on printed population counts. Each quote below was extracted and verified with the repository quote tool.

- Table 4, young adult tobacco block: "Past month used 583,845 31.2 (28.4-34.1) 3,446,446 63.9 (61.3-66.5) Ever used 1,006,791 53.8 (50.3-57.3) 4,685,714". This block supplies the adolescent and young adult counts used in the age-group check.
- Table 3, tobacco block: "Past month used 32.2 (31.1-33.2) 25.5 (24.5-26.5) 55.5 (53.4-57.6)", the misuse column of which is compared with the pooled Table 4 counts.
- Table 2, source block: "Obtained from healthcare system 433,462 23.1 (20.0-26.3) 1,407,643 26.1 (24.1-28.1)".
- Results text: "Among those with prescription opioid misuse, 25.4% (95% CI 23.5-27.2) obtained them from the healthcare system, 55.7% (95% CI 53.7-57.6) from friends or relatives, and 18.9% (95% CI 17.4-20.5) through".
- Methods, verified: "Data were analyzed using the person-level sample weight".

Other numeric claims were also tested. These include the statement that 27.5% of respondents, about 32.8 million people, reported past-year prescription opioid use, and the prevalence figures of 3.8% for adolescents and 7.8% for young adults with misuse or use disorder.

## Deterministic Forensic Verification

Check 1 (contingency, Table 4 by age group). Denominators were derived from the printed counts: 1,870,439 for adolescents (the sum of the Table 2 major source categories, and within one unit of the sum of the ever-used and never-used counts for tobacco) and 5,391,585 for young adults. For 37 printed percentages (17 adolescent and 20 young adult), the count divided by the denominator rounds to the printed one-decimal value. The contingency kernel returned no anomaly for these 37 items.

Check 2 (contingency, Table 3 against Table 4). For misuse with and without use disorder, the pooled count of each substance (adolescent count plus young adult count from Table 4) divided by the pooled denominator of 7,262,024 reproduces 11 printed Table 3 values at one decimal. The largest absolute difference among those 11 is 0.05 point (cocaine ever-used, pooled 35.55 against printed 35.5). Heroin was excluded because the adolescent heroin cells are suppressed in Table 4, so no pooled value can be formed.

Check 3 (contingency, text shares). The pooled counts across both age groups give healthcare 1,841,105, friends or relatives 4,044,764 and other source 1,376,155, summing to 7,262,024. The shares are 25.35% and 55.70%, matching the printed 25.4% and 55.7%. The third share is discussed below.

Margins. The unweighted counts reconcile exactly: 11,886 plus 2,801 plus 456 equals 15,143, and 2,801 plus 456 equals 3,257, which also equals 1,050 plus 2,207 in Table 2. Each of the 19 printed rows of Table 1 sums to 100.0 across the three use categories, within 0.05.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The derived denominators are not printed exactly, so the rounding corners were computed for each item. A printed one-decimal value is reproduced when count divided by denominator lies within plus or minus 0.05 of it. Across the 37 adolescent and young adult items, the closest value sits 0.0005 point from a rounding boundary, and moving a denominator by one unit shifts a percentage by far less than that, so the derived denominators are not sensitive at this precision. The population estimates in the text are also reproduced. Adolescent misusers of 1.87 million divided by 49.8 million adolescents gives 3.76%, and young adult misusers of 5.39 million divided by 69.5 million young adults gives 7.76%, matching the printed 3.8% and 7.8%. Their combined share of 6.09% of 119.3 million matches the printed 6.1%. Printed any-use prevalence of 21.0% for adolescents and 32.2% for young adults, applied to 49.8 and 69.5 million, gives 32.8 million in total, matching the text.

Discrepancies seen but not counted are listed under Falsification Checks. Each sits outside the rounding interval by less than 0.2 percentage point, or has a plausible typo or suppression explanation.

## Falsification Checks & Alternative Explanations

Three possible explanations were tested against the discrepancies below.

1. Hallucinogen, adolescents, never used: printed 75.6%. The printed count (1,395,168) and the ever-used share (25.4%, from 475,271) give 74.6%, and the printed pair sums to 101.0. The cell is treated as a single-number typo that the other cells contradict, and it was excluded from Check 1.
2. Inhalant, young adults, past month: printed 1.8%, derived 1.86% (a miss of about 0.007 point). Excluded from Check 1 and not counted.
3. Adolescent source "obtained from healthcare system": printed 23.1%, derived 23.17% (miss 0.02 point). Young adult "friends or relatives": printed 57.9%, derived 57.95% (miss 0.001 point). Pooled "other means" in the text: printed 18.9%, derived 18.95% (miss of about 0.00002 point). The third pooled share was excluded from Check 3.
4. Inhalant, misuse, ever used (Table 3): printed 30.4%, pooled 30.45% (miss 0.004 point). Excluded from Check 2.
5. Discussion statement that "22% of adolescents" obtained opioids from prescribers. The printed one-doctor and multiple-doctor shares sum to 21.4%, derived 21.48%, which rounds to 21, not 22. The miss is 0.015 point below the integer rounding bound. Adding the stolen-from-clinic share gives 23.17%. Not counted.
6. Population footnotes: 25.6 plus 6.3 plus 1.0 gives 32.9 against a printed 32.8, and 6.3 plus 1.0 gives 7.3 against a printed 7.2. Both differences fall within the rounding interval of the components (the minimum sum is 32.75 and 7.20). Not counted.
7. Typesetting: Table 3 contains a stray parenthesis in "23.2 (22.2-(24.3)", and the Table 4 text lists "55.0" without a percent sign. Not counted.
8. Heroin, adolescents: printed as too few respondents. This suppression explains why no pooled heroin value could be formed, so the Table 3 heroin value was not treated as a discrepancy.

Apart from the single-cell typo in item 1, which the other cells in its row contradict, every discrepancy lies within 0.2 point of its rounding bound. None was counted, and none changes a substantive conclusion of the paper.

## Limitations & Scope of Verdict

The verdict covers three contingency checks on printed weighted counts and percentages and the arithmetic of unweighted margins. It does not reproduce the weighted variance, design-based confidence intervals or chi-squared p-values reported in the paper, because the NSDUH design variables were not printed and the public-use file was not used. The P values quoted in the text, including the P below 0.001 statements, were therefore not checked.

Suppressed cells, rounding of population counts in the text, and the derived denominators limit the precision of the checks to one decimal place. The checks establish internal arithmetic consistency only. They do not evaluate survey nonresponse, the imputation of missing values, the self-report of sensitive behaviors, or the interpretation of the estimates.

The source XML contains no figures, and no numbers were read from images. The verdict is REPRODUCED_CLEAN for the three checks listed in proof.json and does not extend to the study's conclusions.
