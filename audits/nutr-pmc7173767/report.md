# Audit Report: The global and national burden of chronic kidney disease attributable to ambient fine particulate matter air pollution: a modelling study.

- Work ID: `nutr-pmc7173767`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjgh-2019-002063`
- PMCID: `PMC7173767`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

The target is a 2020 modelling study by Bowe and colleagues in BMJ global health. It builds an integrated non-linear exposure-response model of ambient PM2.5 and chronic kidney disease (CKD) from six PM2.5 studies, then applies that model to 2017 Global Burden of Disease inputs for 194 countries and territories. The primary model deweights cross-sectional studies and uses PM2.5 data only. The canonical source is the PubMed Central JATS XML record, retrieved as a single document and hashed in the snapshot file.

- `pmc_pmc7173767` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7173767&retmode=xml` (SHA-256: `593cc3bebe7c49e35ad97de53526bb0ed4db694b46c7e20e6371e041f71f5a79`)

The cached XML contains four tables (Table 1 study inputs, Table 2 global burden by model variant, Table 3 burden by World Bank income group, Table 4 burden above the 10 micrograms per cubic metre WHO guideline) and three figures. The precheck counts for fabrication, fragility, figure clones, correlation matrices, retracted references, and non-psd correlation matrices were all zero. Figure curves were not read for any value in this audit, and no supplementary tables were available in the cache, so every number used here is printed in the main text or in a table.

## Audited Claims & Verbatim Quotes

The audit covered the printed percentages that compare one model variant or exceedance subgroup with another. Each percentage was recomputed from two printed counts. The abstract states that 72.8% of prevalent cases and 74.2% of DALYs were due to concentrations above 10 micrograms per cubic metre. The Results text states that prevalent cases and DALYs under the model without cross-sectional deweighting were 88.8% and 89.1% of the primary model, and that the proxy-inclusive models gave 33.5% and 33.7%, and 31.5% and 31.8%, of the primary model.

Verbatim quotes used as source locators, each produced by `desk.py quote`:

- Abstract: "Globally, 72.8% of prevalent cases of CKD attributable to PM 2.5 and 74.2% of DALYs due to CKD attributable to PM 2.5 were due to concentrations above 10 µg/m 3 , the WHO air quality guidelines."
- Results: "absolute number of prevalent cases of CKD and DALYs due to CKD attributable to PM 2.5 were 88.8% and 89.1% of those of the primary model ( table 2 )."
- Results: "estimating 33.5% and 33.7% as many prevalent cases of CKD and DALYs due to CKD attributable to PM 2.5 as the primary model."
- Results: "when cross-sectional studies were deweighted, the model estimated 31.5% and 31.8% as many prevalent cases of CKD and DALYs due to CKD attributed to PM 2.5 as the primary model, respectively."

The Table 2 counts used as numerators and denominators are: primary prevalence 122 409 460.2 and DALYs 6 593 134.6; above-guideline prevalence 89 111 428.8 and DALYs 4 894 988.1 (Table 4); prevalence and DALYs for the rows with cross-sectional studies not deweighted and no proxy (108 679 458.9 and 5 873 622.6), with deweighting and proxy (41 023 348.8 and 2 223 125.6), and without deweighting and with proxy (38 602 132.4 and 2 093 387.4).

## Deterministic Forensic Verification

Eight checks were run with the `contingency` kernel in `reported_percentages` mode. Each check takes a printed count and a printed denominator, computes the exact share, and tests whether the printed one-decimal percentage is a rounding of that share. The kernel accepts integers only, so each printed count was truncated to its integer part and the complement (denominator minus count) was derived. The truncation changes each share by less than 0.00002 percentage points. Row totals were set to the printed denominators, so the margin check is trivial and the substantive content is the percentage.

Printed values (P), derived values (D), and values read off a figure image (F, none used):

- Prevalence above 10 micrograms per cubic metre, 89 111 428 of 122 409 460: derived share 72.7978% (D). Printed 72.8 (P). Rounding bounds from plus or minus 0.05 on each printed value: 72.79783 to 72.79783 percent. Reproduces.
- DALYs above 10 micrograms per cubic metre, 4 894 988 of 6 593 134: derived share 74.2437% (D). Printed 74.2 (P). Bounds 74.24371 to 74.24372. Reproduces.
- Prevalence, cross-sectional studies not deweighted and no proxy, 108 679 458 of 122 409 460: derived 88.7835% (D). Printed 88.8 (P). Reproduces.
- DALYs for the same comparison, 5 873 622 of 6 593 134: derived 89.0870% (D). Printed 89.1 (P). Reproduces.
- Prevalence, proxy-inclusive with deweighting, 41 023 348 of 122 409 460: derived 33.5132% (D). Printed 33.5 (P). Reproduces.
- DALYs for the same model, 2 223 125 of 6 593 134: derived 33.7188% (D). Printed 33.7 (P). Reproduces.
- Prevalence, proxy-inclusive without deweighting, 38 602 132 of 122 409 460: derived 31.5353% (D). Printed 31.5 (P). Reproduces.
- DALYs for the same model, 2 093 387 of 6 593 134: derived 31.7510% (D). Printed 31.8 (P). Reproduces.

Eight checks reproduce, and each is recorded as REPRODUCED_CLEAN. The methods quote states that global and income-group burden were calculated by summation across the 194 countries and territories, which is the stated basis for the global rows of Table 2.

Two arithmetic checks were not possible. Table 3 reports age-standardised rates by income group, but the population or case counts per group are not printed, so no weighted-mean conservation could be tested. Table 2 reports both counts and rates per 100 000, which implies a population denominator for each measure; that is discussed under the discrepancies below rather than tested as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain from printed Table 2 and Table 4 counts to the printed percentages. Each percentage is a ratio of two printed counts. Because the counts are printed to one decimal place, the rounding bound on each share is far smaller than the one-decimal rounding of the printed percentage, so the rounding of the percentage is the only tolerance that matters.

Under the runbook tolerance, a row flags only when the derived and printed values differ by more than twice the half-unit of the printed decimal, which here is more than 0.10 percentage points. The largest absolute difference among the eight checks is 0.0490 percentage points, for the 31.8% DALY value (derived 31.7510%). Every difference is below the flag threshold, so no sensitivity threshold was crossed.

No counterfactual value was needed to reproduce a printed figure, because all eight printed percentages reproduce from their printed inputs. The sensitivity question that remains is which row of Table 2 the text is describing for the 31.5% and 31.8% values, which is a labelling question rather than an arithmetic one. Under the column labels, that pair matches the row where cross-sectional deweighting is not applied and proxy exposures are included, while the Results sentence attaches the same pair to deweighting. The arithmetic does not change under either reading, but the attribution does.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote, which is the summation sentence described above. No check was raised to FINDING_CONFIRMED, so the falsification fields required for that verdict were not run.

Several discrepancies were observed and are reported here as discrepancies, not as findings. They were left out of the checks list for the reasons stated in the runbook.

- Abstract and Discussion versus Table 2 and Results. The abstract and the first paragraph of the Discussion both give the global DALY uncertainty interval as 5 705 180.4 to 7 479 818.4. Table 2 and the Results text give the upper bound as 7 436 870.1. The point estimate and lower bound agree in all four places. The two summary passages carry the same sentence, so the conflict is one upper-bound value repeated in two places. The interval comes from bootstrap simulation and cannot be recomputed from printed values, so the audit cannot tell which value is correct. It is recorded as a discrepancy and not counted.
- Attribution of the 31.5% and 31.8% values. As described under the counterfactual section, the Results sentence describes these values as the cross-sectional deweighted case, while the Table 2 row labelled for deweighting = No and proxy = Yes carries them. The arithmetic reproduces under both readings. A labelling conflict is not counted.
- Implied population denominator in Table 2. Dividing each printed count by its printed rate gives an implied population for each measure in the primary row. The incidence row implies about 7.372 to 7.389 billion, while the prevalence row implies about 7.328 to 7.329 billion and the DALY row about 7.330 to 7.338 billion, at one-decimal rounding of the rate. These ranges do not overlap. The paper does not state the population denominator, and a different denominator per measure could explain the difference, so the mismatch is not counted.
- Table 1 Hippisley-Cox row. The printed comparison "<10 cigarettes/day versus no smoking in women" gives 1.30 with a 95% CI of 1.15 to 1.23, so the point estimate lies outside its printed interval. The other printed rows of that study contain their point estimates inside their intervals. This is a single-cell inconsistency that the other cells appear to contradict, so it is not counted. This row belongs to the active-smoking proxy data, not to the PM2.5 studies that define the primary model.
- Table 1 Ejerblad row. The printed estimate for 1 to 10 cigarettes per day is 0.89 with a CI of 0.66 to 2.11, which is asymmetric on the log scale. A case-control design can produce such asymmetry when an exact interval method is used, and the paper does not state the interval method. Because a method the paper does not rule out can explain the asymmetry, it is not counted.

## Limitations & Scope of Verdict

The verdict covers only the eight printed percentages listed above. It does not assess the integrated exposure-response meta-regression, the choice of TMREL, the GBD inputs, the bootstrap uncertainty intervals, or the age-standardised rates. Table 3 and the country-level supplementary tables (online supplementary tables S1 to S4) were not available in the cache, so income-group and country-level sums could not be recomputed. Figure 1 curves were not read. The supplementary methods, which the paper refers to for further detail, were not available.

The reproduction of the eight percentages shows that the printed shares agree with the printed counts to one decimal place. It does not show that the underlying model, the input data, or the uncertainty intervals are correct. The population denominator question in Table 2 remains open, and the attribution of the 31.5% and 31.8% values to a model setting remains a labelling question for the authors to resolve.
