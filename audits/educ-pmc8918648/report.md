# Audit Report: The Impact of Entrepreneurship Competitions on Entrepreneurial Competence of Chinese College Students

- Work ID: `educ-pmc8918648`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.784225`
- PMCID: `PMC8918648`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8918648` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8918648&retmode=xml` (SHA-256: `c4a55340d8933e37cb9c9326fa19bc7b5f7d466b75bd996ceb77e3059d811998`)

The target is a 2022 survey study in Frontiers in Psychology. It uses 170,764 valid questionnaires from students at 1,231 Chinese higher education institutions, collected between September 2018 and January 2019. It tests whether entrepreneurship competitions are related to entrepreneurial competence, whether entrepreneurial spirit mediates that relation, and whether entrepreneurial practice moderates it. The source is the PMC JATS full text with Tables 1 to 7. No supplement is linked, and the three figures were not read for values.

## Audited Claims & Verbatim Quotes

- Table 1: "Gender Male 63,030 36.90 Female 107,734 63.10 Household registration Urban 58,186 34.10 Rural 112,578 65.90", with the footnote "N = 170764."
- Reliability text: "the combined reliability (CR) value of each factor exceeded 0.60, ranging from 0.619 to 0.900".
- Reliability text: "values of all variables were greater than 0.75, indicating good reliability of the scale".
- Table 5: "Total effect 0.670 0.002 0.639 0.646 Direct effect 0.649 0.002 0.621 0.629 96.81% Indirect effect 0.021 0.001 0.016 0.019 3.18%".
- Moderation text: "entrepreneurial competence: β = 0.416, t = 35.7046, p < 0.001".
- Table 6, Int_1 row, competence model: "0.0416 0.0012 35.7046".

## Deterministic Forensic Verification

Twenty-four kernel checks were sealed. Fourteen record a discrepancy and ten pass.

**Table 5 intervals (three checks).** Each printed estimate lies outside its own bootstrap 95% interval. The total effect is 0.670 with an interval of 0.639 to 0.646. The direct effect is 0.649 with 0.621 to 0.629. The mediating effect is 0.021 with 0.016 to 0.019. The column headed "Upper" holds the smaller limit, so the limits were taken in ascending order; the estimates are outside either way.

**Interaction coefficient (one check).** The text gives 0.416 for the competition by practice term on competence. Table 6 prints 0.0416 for the same term with the same t of 35.7046.

**Reliability text against Table 2 (three checks).** The text gives composite reliability from 0.619 to 0.900, while Table 2 prints 0.847 to 0.969. The text also says every alpha is above 0.75, while Table 2 and the preceding sentence give 0.725 for entrepreneurial spirit.

**Table 1 percentages (seven checks).** The counts give these shares of 170,764:

| Row | Count | Printed | From counts |
| --- | ---: | ---: | ---: |
| Male | 63,030 | 36.90 | 36.91 |
| Female | 107,734 | 63.10 | 63.09 |
| Urban | 58,186 | 34.10 | 34.07 |
| Rural | 112,578 | 65.90 | 65.93 |
| Double first-class | 12,269 | 7.20 | 7.18 |
| Ordinary undergraduate | 82,609 | 48.40 | 48.38 |
| Higher vocational | 49,753 | 29.10 | 29.14 |

**Table 6 coefficients (ten passing checks).** Coefficient divided by standard error reproduces the printed t, within rounding, in all ten sealed rows. The other six coefficient rows of the table were also run and pass.

Hand recomputation also agrees for the response rate (90.87%), the grade and major blocks of Table 1, and the F values in Table 4 and in the spirit model of Table 6.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 5, a 95% interval built from the printed estimate and bootstrap standard error would be about 0.666 to 0.674 for the total effect, 0.645 to 0.653 for the direct effect and 0.019 to 0.023 for the mediating effect (derived). The product of the two printed paths, 0.412 × 0.052, is 0.0214, which supports the estimate of 0.021 and not the interval. All printed limits are above zero, so the reported direction of the mediation does not change.

For the interaction, a coefficient of 0.416 with t = 35.7046 would need a standard error near 0.0117, while the table prints 0.0012. The table value fits its own standard error.

For Table 1, the seven shares all match if they were rounded to one decimal and a zero was added. The grade and major blocks are given to a true second decimal. This accounts for the size of the gaps, which are at most 0.04 points, but the second decimal as printed is still incorrect.

## Falsification Checks & Alternative Explanations

Bias-corrected bootstrap intervals need not be centred on the estimate. An interval of this kind could be shifted slightly, but the total-effect estimate is 12 printed standard errors above the nearer limit in a sample of 170,764. Table 5 has no footnote naming another scale or sample.

For composite reliability, other columns of Table 2 were compared with the text range. Neither alpha (0.725 to 0.952) nor average variance extracted (0.649 to 0.913) matches it. Recomputing composite reliability from the printed loadings gives the Table 2 values.

For alpha, 0.725 cannot round to 0.75. It is above the common 0.70 cut-off, so the finding concerns the sentence and not the quality of the scale.

Items left unsealed, with reasons:

- **Simple slopes.** The text gives 0.2311 and 0.1477, and Table 7 gives direct effects of 0.2275 and 0.1444. Adding the mediated effects in the same table (0.0036 and 0.0034) gives 0.2311 and 0.1478. The text values can therefore be total conditional effects, which are a different quantity.
- **A t value.** The text gives 325.872 and Table 4 gives 326.531 for a coefficient of 0.649. The text describes a bootstrap test and the table a regression, so they are not shown to be the same statistic.
- **F in the Table 6 competence model.** The printed 30,697 fits seven predictors with R squared of 0.5572, while the table lists eight, which would give about 26,859 (derived). The degrees of freedom are not printed and no kernel check can test this relation.
- **Contrast sign in Table 7.** The row "eff1-eff2" is printed as 0.0001 although eff1 is smaller than eff2. No kernel check can test a contrast label.
- **Repeated values in Table 3.** Competence and practice share a mean of 3.522 and an SD of 0.874. Equal values are possible, and raw scores are not available to check them.

## Limitations & Scope of Verdict

The verdict covers numbers printed in the article text and Tables 1 to 7. Individual answers were not available, so the regressions and the bootstrap could not be rerun, and the audit cannot say which printed Table 5 numbers are correct. The impact on the headline is recorded as unclear for that reason: the mediation estimate and its interval disagree, yet both are above zero. The Table 1, Table 2 and interaction discrepancies do not change the direction of any reported result. The survey is cross-sectional, and the audit does not assess whether its design supports a causal reading. Citations and figures were not examined.
