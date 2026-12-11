# Audit Report: Compromised SARS-CoV-2-specific placental antibody transfer.

- Work ID: `prec-pmc7755577`
- Track: `preclinical-bio`
- DOI: `10.1016/j.cell.2020.12.027`
- PMCID: `PMC7755577`
- Journal: Cell

## Target Work & Canonical Source Anchors

- `pmc_pmc7755577` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7755577&retmode=xml` (SHA-256: `f3380670cdae5cc741bfa628311aef121bef6a5395b3096126b9175112deafd6`)

The target is a Cell article (2021) on SARS-CoV-2-specific antibody transfer across the placenta. It compares 22 mother-cord dyads with SARS-CoV-2 infection during pregnancy with 33 uninfected mothers (34 dyads, including one set of twins, per the Table 1 footnote). The canonical source is the PMC JATS XML record pinned by the SHA-256 hash above. Only Table 1, which reports maternal demographics, carries printed counts and test results that can be recomputed from the article. The antibody titres, glycan profiles, Fc-receptor binding and transfer ratios are shown only in figures, and no individual-level data were opened.

## Audited Claims & Verbatim Quotes

Table 1 states its test methods in footnote c: "Significant differences between groups were determined using Pearson’s chi-square test for categorical variables, and Mann-Whitney U test or Student’s t test for continuous variables (median, IQR and mean, SD, respectively)." The race block reads "Race 0.02 Asian 2 (6%) 0 (0%) Black/African American 0 (0%) 2 (9%) White 26 (79%) 10 (45%) Other 4 (12%) 4 (18%) More than one race 0 (0%) 2 (9%) Unknown/not reported 1 (3%) 4 (18%)". The ethnicity block reads "Ethnicity 0.02 Hispanic or Latino 7 (21%) 13 (59%) Not Hispanic or Latino 24 (73%) 8 (36%) Unknown/Not Reported 2 (6%) 1 (5%)". The gestational-age row, reported but not counted, reads "Gestational age (mean, SD) 39.2 (1.5) 38.0 (4.1) 0.16". The group headers read "COVID Negative (n = 33)" and "COVID Positive (n = 22)". All values in this paragraph are printed.

## Deterministic Forensic Verification

Check chk-1 (contingency) ran a Pearson chi-square test without continuity correction on the 2 x 6 race table. The row sums are 33 and 22 (derived), equal to the printed group sizes. The statistic is 13.24 on 5 degrees of freedom and p = 0.0212 (derived), which rounds to the printed 0.02. Each of the twelve printed whole-number percentages reproduces from its count and group size, for example 26 of 33 = 78.8% printed as 79% and 10 of 22 = 45.5% printed as 45%. The kernel verdict is REPRODUCED_CLEAN.

Check chk-2 (contingency) ran the same test on the 2 x 3 ethnicity table. The row sums are 33 and 22 (derived). The statistic is 8.26 on 2 degrees of freedom and p = 0.0161 (derived), which rounds to the printed 0.02. The six printed percentages reproduce, including 1 of 22 = 4.55% printed as 5%. The kernel verdict is REPRODUCED_CLEAN.

One further comparison was computed and is reported without being counted. Footnote c names Student's t test for mean and SD rows. Taking the printed gestational-age values at face value (39.2, SD 1.5, n = 33 against 38.0, SD 4.1, n = 22), the pooled-variance t test gives p = 0.130 and the Welch test gives p = 0.200 (both derived). Neither equals the printed 0.16 at face value. Over the rounding bands of the four printed summary values (plus or minus 0.05), the pooled-variance p ranges from 0.096 to 0.171 and the Welch p from 0.161 to 0.246 (derived). The printed 0.16 lies inside the pooled-variance range, so the difference is explained by rounding of the printed means and SDs and is not a reproducibility failure. Because this check depends on a derived t statistic rather than a printed one, it was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two counted checks are arithmetic on integer counts, so they have no rounding freedom on the input side. The only tolerance is the two-decimal rounding of the printed p-values. For race, the printed 0.02 covers derived p-values from 0.015 to 0.025, and the derived 0.0212 falls inside. For ethnicity, the derived 0.0161 also falls inside. The derived values sit near the middle of that band, so the agreement does not depend on a boundary case.

The gestational-age comparison is sensitive to rounding because the group difference (1.2 weeks) is small relative to the COVID-positive SD (4.1). Changing the SDs by plus or minus 0.05 and the means by plus or minus 0.05 moves the pooled-variance p across a range of about 0.08, which is wide enough to contain the printed value. That is why the face-value mismatch was not treated as a defect.

## Falsification Checks & Alternative Explanations

The methods quote required by the contingency schema is the Table 1 footnote naming Pearson's chi-square test. A continuity correction does not apply to tables larger than 2 x 2, so the uncorrected test is the standard reading. An alternative is that an exact test was used for these sparse tables; ten of twelve expected cell counts in the race table and two of six in the ethnicity table are below 5 (derived), so an exact test could give a different p. The printed values agree with the named Pearson test, so no alternative is needed.

For gestational age, the alternatives are a Welch correction, a different sample (for example the 34 neonates in the negative group rather than 33 mothers), or rounding of the printed summaries. Using 34 in place of 33 gives a pooled p of 0.125 (derived), which does not explain the gap. Rounding of the printed summaries does explain it, as shown above. No conclusion in the article depends on the gestational-age p-value, which is above 0.05 under every variant computed here.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers two checks on the maternal demographics table: the race and ethnicity chi-square p-values and their percentages. These checks establish that the printed demographic comparisons are internally consistent. They do not test the article's main findings on antibody transfer, Fc-receptor binding or glycosylation, which are reported in figures and supplementary data that were not used. The median-based comparisons (maternal age, parity, vaccination timing) were not recomputed because Mann-Whitney U tests cannot be reproduced from medians and interquartile ranges. No figure image was read. Values are labelled as printed (taken from the article) or derived (computed in this audit from printed values).
