# Audit Report: Prevalence, patterns, and predictors of diarrhea: a spatial-temporal comprehensive evaluation in India

- Work ID: `appl-pmc6251155`
- Track: `applied-econ`
- DOI: `10.1186/s12889-018-6213-z`
- PMCID: `PMC6251155`
- Journal: BMC Public Health (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6251155` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6251155&retmode=xml` (SHA-256: `ca36d9b4b17479f95e40de96c51387ab01a87f728b16153ee9f65f201c65f0ac`)

The article is an ecological study of district-level prevalence of diarrhea among children under five in India. It uses two survey rounds: DLHS-3 (2007-2008), analysed for 237 districts, and NFHS-4 (2015-2016), analysed for 599 districts. The authors report global Moran's I, LISA cluster maps, OLS, spatial lag and spatial error regressions, and a bivariate LISA map. The canonical source is the JATS XML of the open-access article. The XML contains three tables (Tables 1 to 3) and five figures. The additional file with Tables S1 and S2 is cited but was not retrieved, and the district-level dataset is available only on request, so it was not downloaded. The article's title and authors match the work record.

## Audited Claims & Verbatim Quotes

The central claims are the spatial autocorrelation values, the regression coefficients and p-values in Table 2, the sanitation associations in the abstract, and the descriptive ranges in the text. The abstract states that "the presence of spatial autocorrelation in DLHS-3 and NFHS-4 (Moron's I = 0.577 and 0.369 respectively)". The Results section states that the global Moran's I "is observed to decrease significantly over time from 0.579 to 0.369" when the data from DLHS-3 and NFHS-4 are used. Table 2 prints, for the 2007-2008 spatial error model, a BPL coefficient of 0.013 with standard error 0.054 and a p-value of "< 0.001*". For the 2007-2008 spatial lag model, the constant is 4.671 with standard error 2.093 and p-value 0.025*. The methods paragraph states that "the analysis mentioned above were performed using GeoDA software".

## Deterministic Forensic Verification

Rows run: 31 coefficient, rho and lambda rows of Table 2, under a normal reference, with the printed p-values checked against the printed coefficient and SE. Rows printed as below 0.001 were checked for consistency with that bound. One text-against-abstract matched pair (Moran's I, 0.577 and 0.579). Text coefficients for the 2007-2008 spatial lag model were compared with Table 2, and the 2015-2016 sanitation coefficient was compared with its text value. The Table 1 and Table 3 intervals were compared with their estimates. Sealed: 3 checks. Two are regression checks (one row each) and one is the matched Moran's I pair. Both regression checks are findings.

Rows that miss: two of 31 Table 2 rows. The 2007-2008 spatial error BPL row (coefficient 0.013, SE 0.054) is printed as below 0.001, while the printed values give a two-sided p of about 0.81. The 2007-2008 spatial lag constant (4.671, SE 2.093) is printed as 0.025, while the printed values give at least 0.0256. The Moran's I values differ by 0.002 between the abstract and the Results section, which is above the 0.001 tolerance of two half-units at three decimals.

Rows near a threshold: the 2015-2016 spatial lag sanitation coefficient is printed as -0.030 in Table 2, and the text reports a decrease of 0.031. The gap of 0.001 equals the combined half-unit tolerance, so it passes and is not sealed. The 2015-2016 spatial lag constant (p printed 0.010) reproduces under a normal reference only at its upper edge; a t reference would give a value slightly above 0.0105, and the reference is not stated. The 2015-2016 spatial error sanitation p (0.016) and the 2007-2008 spatial lag sanitation p (0.023, normal range 0.0180 to 0.0272) reproduce. Each reproducing row's range is listed in the Falsification section.

Rows that cannot be tested: the Table 1 prevalence intervals. The 2015-2016 interval (0.0818, 0.09331) has its midpoint at 0.0876 and the 2007-2008 interval (0.1111, 0.1303) at 0.1207, and these round to the printed 0.088 and 0.121. The district counts and spreads behind the intervals are not printed, so their widths cannot be tested and the rows are recorded as inconclusive. The Table 3 means reproduce within rounding: the interval midpoints are 47.9665 and 30.3145 against printed means of 47.97 and 30.31.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the BPL row, the printed coefficient and SE imply z = 0.013 / 0.054 = 0.2407. The two-sided normal p is 0.8098, between 0.8008 and 0.8153 across the rounding of both values, and 0.8100 with a t reference on 230 df. A printed p below 0.001 would require |z| of at least 3.2905, which needs a coefficient of at least 0.1777 with SE 0.054, or an SE of at most 0.0040 with coefficient 0.013. Neither value is printed. The BPL row's SE is identical to the Lambda SE printed in the same column. The Lambda row (0.604, SE 0.054, p below 0.001) is consistent with its own values. The mechanism that produced the BPL row cannot be determined from the article.

For the 2007-2008 spatial lag constant, z = 4.671 / 2.093 = 2.2317. The two-sided normal p lies between 0.02558 and 0.02568 across rounding, and 0.02660 with a t reference on 230 df. A printed 0.025 requires a p of at most 0.0255, which needs |z| of at least 2.2337, a coefficient of at least 4.675 with SE 2.093, or an SE of at most 2.091 with coefficient 4.671. Under the printed values, the p is at least 0.0256 under any df. The value is a small difference, about 0.0001 beyond the rounding of p, and the kernel treats it as a sealed mismatch.

For the Moran's I pair, the two printed values cannot both be the rounded value of one statistic. The intervals [0.5765, 0.5775) for 0.577 and [0.5785, 0.5795) for 0.579 do not overlap. The Moran's I for NFHS-4 (0.369) is printed identically in both places, so the disagreement is confined to the DLHS-3 value.

For the sanitation claims, the abstract's p-values of 0.023 and 0.011 match the 2007-2008 and 2015-2016 spatial lag rows of Table 2. The 2015-2016 text coefficient of 0.031 differs from the printed -0.030 by exactly the combined half-unit tolerance, so the sensitivity of this claim is at the edge of the kernel's tolerance.

## Falsification Checks & Alternative Explanations

For the BPL row, the alternatives considered are a different df, a different reference distribution and a multiple-test correction. A t reference on any df from 1 upward gives a p at or above 0.80 at the printed values, and a correction for multiple tests can only raise a p. None of these reproduces a p below 0.001, so the row is sealed. The article does not mention any robust or alternative variance for the spatial error model.

For the lag constant, the alternatives are a t reference on 230 df, which the printed district count and predictor list imply, a normal reference, and a one-sided test. The normal reference gives the smallest p the printed values allow, and the one-sided value is about 0.013, which does not round to 0.025. The article does not state its test, and every reference tried places the printed value below the computed range. The mismatch is therefore sealed.

For the Moran's I pair, the alternatives are a different weights matrix or a different subset of districts. The methods name one weights matrix (Queen first-order contiguity), and the article states no subset for either sentence, so neither alternative is available from the text.

Unsealed observations. The Discussion lists the BPL card among significant factors for 2007-2008. In the OLS row BPL has p = 0.046, which reproduces. In the spatial lag row, which the article prefers, BPL has p = 0.134, which reproduces, and in the flagged error row the printed p is inconsistent with its SE. The significance claim for BPL therefore rests on one row, and it does not follow from the preferred model. The Akaike and Schwarz criteria cannot be recomputed without the log-likelihoods, but the gap between them depends only on the sample size and the parameter count. With 237 districts the gaps give 7 and 8 parameters for the 2007-2008 error and lag models, as Table 2 shows. With 599 districts they give 4 and 5 for 2015-2016, more than the rows printed, which fits the Table 2 note that only factors significant in at least one model are reported. The Robust LM statistics are printed as p-values only. The Introduction also states a decline of 52.73% in under-five mortality with 55 and 29 deaths per 1000 live births; a fall from 55 to 29 is 47.27%, while 52.73% is 29 divided by 55, the share that remained. That row is a cited background rate, not a count of people, and no kernel tests a percentage change between two rates, so it is listed here and unsealed.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS XML: Table 2 coefficients, SEs and p-values, Table 1 and Table 3 intervals, the Moran's I values and the sanitation values in the text. It does not test the spatial models themselves, the weights matrix, the LISA maps or the hotspot counts, which are not printed as numbers that can be recomputed from the article. The district-level dataset and the additional file were not retrieved, so the sample sizes and the parameter degrees of freedom used here follow from the article's own text (237 and 599 districts, six predictors in the 2007-2008 model). The reference distribution for the spatial models is not stated, so the checks use a normal reference, which gives the smallest p the printed values allow, and a t reference on 230 df for the lag constant.

The defects found are a table row that contradicts its own SE, a p-value that falls just outside the rounding range, and a Moran's I value printed differently in two places. The sanitation associations that the abstract reports reproduce under the printed values, and the headline impact is recorded as not affecting the headline.

