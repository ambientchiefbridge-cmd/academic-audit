# Audit Report: Quantifying cerebral contributions to pain beyond nociception.

- Work ID: `psyc-pmc5316889`
- Track: `psych-behavior`
- DOI: `10.1038/ncomms14211`
- PMCID: `PMC5316889`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc5316889` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5316889&retmode=xml` (SHA-256: `c2be67d7d8338dbebc66121528efd55ed61f9e10a8540c59f3dcf4a4c8f3dcd1`)

The paper reports six fMRI studies of contact-heat pain (183 healthy participants; training Studies 1-4 with N=137, test Studies 5-6 with N=17 and N=29) and develops a multivariate signature, the SIIPS1. The article text and figure legends were examined from the cached JATS XML. The article has no tables. Its statistics appear in the Results text, the Methods and the figure legends. The Supplementary Tables and Supplementary Figures were not retrieved, and the article states that the data are available only on request. Inline images in the markup were not retrieved, so any symbol that is stored as an image is not available to this audit.

## Audited Claims & Verbatim Quotes

Six statistics were recomputed and sealed. Three are paired t-tests that the Results text names, and three are t statistics from the Study 6 multi-level general linear model. The quotations below are verbatim from the cached XML.

- Study 5, medium-intensity trials: "ratings for low-pain cue=3.42±0.24 (mean±s.e.m.) and for high-pain cue=5.08±0.14, =-1.73, t (16)=-10.2, P <0.0001, paired t-test, N =17". The symbol before -1.73 is stored as an inline image and is not readable in the text (see the unsealed list).
- SIIPS1 versus univariate map: "(mean difference=11.1%, t (5)=15.04, P <0.0001, paired t -test, N =6 studies)".
- SIIPS1 above NPS versus univariate map: "(mean difference=4.1%, t (5)=4.5, P <0.01, paired t -test, N =6 studies)".
- Study 6, multi-level general linear model, N = 29: t(28) = -4.94, P < 0.0001 for expectancy; t(28) = -3.08, P = 0.005 for perceived control; t(28) = 1.02, P = 0.32 for their interaction.

## Deterministic Forensic Verification

Six printed t statistics in the text were recomputed from their degrees of freedom with a two-tailed t distribution. All six are sealed as nhst checks (chk-1 to chk-6) and all six pass at the printed precision. The following results are printed values and derived values, with the derived values computed from them:

- t(16) = -10.2, two-tailed p = 2.1e-08, consistent with P < 0.0001 (printed).
- t(5) = 15.04, two-tailed p = 2.35e-05, consistent with P < 0.0001 (printed).
- t(5) = 4.5, two-tailed p = 0.0064, consistent with P < 0.01 (printed).
- t(28) = -3.08, two-tailed p = 0.00460 (rounding interval 0.00455 to 0.00466), consistent with P = 0.005 at three decimals (printed). An automated screen flagged this row because it assumed two decimals. The printed P has three decimals, so the row matches.
- t(28) = 1.02, two-tailed p = 0.3165 (rounding interval 0.3141 to 0.3188), consistent with P = 0.32 at two decimals (printed). The automated screen flagged it for the same reason.
- t(28) = -4.94, two-tailed p = 3.27e-05, consistent with P < 0.0001 (printed).

The Study 5 statistic needs a separate note. The printed means 3.42 and 5.08 have a difference of -1.66, with rounding bounds of -1.67 to -1.65. If the printed value -1.73 is the mean paired difference, it differs from that difference by 0.07, which is well outside the half-unit rounding tolerance (0.01 in total). The symbol in front of -1.73 is an inline image in the source markup and cannot be read in the text. Because the estimated quantity is therefore not stated in the text, this row is not sealed.

Additional arithmetic checks that passed:

- Sample sizes: 137 + 46 = 183. Studies 5 and 6 are 17 + 29 = 46. Study 6 has 64 trials, which equals 4 conditions x 16 trials.
- Images per participant: 6,740 images across 137 participants is 49.2 per person, which the text rounds to about 50. The 8,224 images before exclusion is 60.0 per person.
- Bonferroni threshold: 0.05 / 44 = 0.00114, printed as 0.0011.
- Univariate comparisons: the printed means 17.4% and 6.4% give a difference of 11.0, and the printed mean difference is 11.1. The rounding interval allows the difference to fall between 10.90 and 11.10, so 11.1 sits on the edge of the allowed range and is consistent. The second comparison (8.7% minus 4.7% = 4.0, printed 4.1) is consistent in the same way. Neither is sealed because both fall inside the rounding tolerance.

The study's correlations and classification figures were not sealed. Each is described under the unsealed list below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the check path used for the sealed rows. The printed t statistic and its degrees of freedom give a two-tailed p value, which is compared with the printed P at the printed precision. The three paired t-test statements have a wide margin. For P < 0.0001 at 16 degrees of freedom, the statement holds for |t| above 5.13 (printed |t| = 10.2). For P < 0.0001 at 5 degrees of freedom, it holds for |t| above 11.18 (printed |t| = 15.04). For P < 0.01 at 5 degrees of freedom, it holds for |t| above 4.03 (printed |t| = 4.5). These P statements therefore do not depend on rounding of the t statistics. For the two Study 6 rows printed with an equals sign, the rounding intervals listed above stay within the printed precision.

The one printed value with a counterfactual that changes the outcome is the Study 5 statistic -1.73. The printed means 3.42 and 5.08 give a mean difference of -1.66. If the printed -1.73 were that mean paired difference, it would need to be -1.66 instead, a change of 0.07, which is well outside the rounding tolerance. If the symbol in front of the value denotes a different quantity, the printed means imply no discrepancy. The value that would reproduce the printed statistic under the mean-difference reading is -1.66 (rounding bounds -1.67 to -1.65).

## Falsification Checks & Alternative Explanations

For each sealed row, the falsification field is the Methods or Results sentence that names the test. The t-distribution p values were computed with two tails at the printed degrees of freedom.

Alternative explanations were considered for the rows that were not sealed:

- Study 5 symbol. The symbol in front of -1.73 is an inline image. The cached source holds only the image file name (ncomms14211-m5.jpg), with no alternative text. The paper uses the same kind of image symbol (m1 to m4) for values it calls regression coefficients, and for the Study 6 model coefficients, so a regression coefficient is a plausible reading. It is not stated. If it is the mean paired difference, the printed means imply -1.66, a gap of 0.07. If it is a different quantity, the row has no discrepancy. The text names the test as a paired t-test, but the symbol is not readable, so the row is unsealed.
- Study 6 multilevel coefficients. The Methods state that the multilevel general linear model entered stimulus intensity as a covariate. The marginal cell means therefore do not give the coefficients. From the printed cell means, the expectancy contrast is -3.00 against a printed coefficient of -2.53, the perceived control contrast is -3.30 against -3.13, and the interaction contrast is 1.20 against 1.03. These gaps (0.47, 0.17 and 0.17) are explained by the covariate and the multilevel weighting, and the paper does not print the adjusted cell means, so they are not testable.
- Study 6 t(28) statistics. The Results attribute these to the multi-level general linear model. The bootstrap tests in the Methods apply to the mediation effects. A t distribution on 28 degrees of freedom (N = 29) reproduces all three printed P values, so they are sealed.
- Region correlations. The Results report r = 0.08 (P < 0.001), 0.13 (P < 0.001), 0.003 (P = 0.77) and -0.017 (P = 0.18) with N = 183. The Methods describe a one-sample t-test on Fisher z-transformed within-participant correlations. The standard deviation of those z values is not printed, so the t statistic cannot be recomputed. For comparison only, treating r = 0.08 as a single Pearson correlation over 183 participants gives p = 0.28, which is not the test the paper reports, so that comparison is not a finding.
- Mediation z values. Five z statistics with P thresholds (z = -1.79, -2.11, -2.08, -2.16 and -2.81) are described as multilevel mediation analyses with bootstrap tests. A normal-theory p cannot be recomputed from the printed z, so these rows are not tested.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN with six sealed checks. Each check is a recomputation of a printed p value from a printed t statistic and its degrees of freedom. The verdict covers only those six rows. It does not cover the Study 5 row with the image-stored symbol, the size of the Study 6 multilevel coefficients, the correlation t-tests, the mediation z values, or the variance and classification figures. Those depend on model outputs, covariates, bootstrap distributions, or supplementary material that was not retrieved. The verdict makes no statement about whether the signature is valid, about the underlying data, or about the conclusions of the paper. The unsealed Study 5 value would be a discrepancy only if its symbol denotes the mean paired difference, which the cached source does not say.
