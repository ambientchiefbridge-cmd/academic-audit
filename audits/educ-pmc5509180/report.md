# Audit Report: A specialist peer mentoring program for university students on the autism spectrum: A pilot study

- Work ID: `educ-pmc5509180`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0180854`
- PMCID: `PMC5509180`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5509180` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5509180&retmode=xml` (SHA-256: `3e6f9864fd2858480dd61f0dbdc978a19371c49f4054011d0c4211b86869069a`)

The article reports a single-group pre-test and post-test pilot of a peer mentoring program for university students with autism spectrum disorder, published in 2017. The analysed sample is ten young adults aged 17 to 20 years, measured before the program and about five months later. Outcomes are five questionnaire measures (anxiety, social support, state and general communication apprehension, perceived communication competence), analysed with generalised linear mixed models in SPSS 21.0. The paper also reports a ten-item satisfaction survey, academic grades, and re-enrolment, and it describes interview themes. Table 1 gives participant demographics and Table 2 gives pre- and post-test means, standard deviations, p values and Cohen's d.

The cached JATS XML is the only source used. The article states that the underlying data are not publicly available, so the raw data were not retrieved. No supplementary files were present in the cached source, and the thematic map in Figure 1 was not checked because it contains no numbers.

## Audited Claims & Verbatim Quotes

The claims tested were the two F statistics reported in the results text and the demographic statistics in the Methods. The verbatim passages used in the bundle are:

- Social support: "F (1,18) = 4.62, p = .045, d = .68" in the results paragraph on well-being and communication.
- General communication apprehension: "F (1, 18) = 7.66, p = .013 (< .025), d = .88" in the same paragraph.
- Age: "Participants ranged in age from 17- to 20-years ( M = 18.0, SD = 5.60)" in the Methods, Participants section, which also states "10 (seven males and three females)" and "n = 7" first-year students.
- Sample size: "Table 2 ... (N = 10)" and the ten rows of Table 1.
- Satisfaction: "Overall mean satisfaction score was 4.30 (SD = 0.50)" in the social validity paragraph.

## Deterministic Forensic Verification

The following rows were run through the kernel, and three checks were sealed:

- `nhst` on the social support F statistic (F(1,18) = 4.62, printed p = .045): recomputed p = 0.04545, which rounds to .045. Verdict REPRODUCED_CLEAN.
- `nhst` on the communication apprehension F statistic (F(1, 18) = 7.66, printed p = .013): recomputed p = 0.01268, which rounds to .013. Verdict REPRODUCED_CLEAN.
- `sprite_milp` on the age description (n = 10, range 17 to 20, M = 18.0, SD = 5.60): the largest sample SD the range allows at that mean is 1.49. Verdict BOUNDED_DISTRIBUTION_INFEASIBLE, sealed as a finding.

Rows checked by hand and not sealed: the ten Table 2 means, with n = 10, were tested for integer totals (GRIM). Eight pass as integer totals over ten people. The two SPCC means (53.66 and 59.15) pass only if each is the mean of twelve integer ratings summed over ten people (totals 6439 and 7098 over 120 ratings). The five Cohen's d values equal t divided by the square root of ten, and the printed p values lie within rounding of the t distribution with 18 degrees of freedom (for example, d = .58 gives p between 0.0808 and 0.0857, which includes .084). The age mean in the text (18.0) differs from the mean of the ten Table 1 ages (18.4). The satisfaction mean of 4.30 with SD 0.50 was tested under the assumption of a single integer item; see the falsification section.

Counts for this bundle: 3 checks run through the kernel and sealed, of which 2 are clean recomputations and 1 is a finding. Rows checked by hand and not sealed: 17 (10 Table 2 means, 5 d-to-p comparisons, 1 satisfaction SD test, and 1 age mean comparison).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The finding follows from a bound on variance. For ten values on the interval from 17 to 20 with a mean of 18.0, the sample variance cannot exceed (18.0 - 17) x (20 - 18.0) x 10/9 = 2.22 (derived). The largest sample SD is therefore about 1.49 (derived). The printed SD of 5.60 is about 3.76 times that value (derived). Rounding of the printed mean and SD (half a unit at one and two decimals) does not close the gap.

The two F tests depend on the denominator degrees of freedom. The text prints df2 = 18, which equals 2 x 10 minus 2 and corresponds to treating the twenty repeated measurements as independent observations. The Methods name a GLMM in SPSS but do not state how the denominator df were computed. If the analysis instead used one residual degree of freedom per participant (df2 = 9), the social support p would be 0.0601 (range 0.05998 to 0.06021, derived) instead of .045, and the communication apprehension p would be 0.0218 (derived) instead of .013. This sensitivity is not a recomputation mismatch, because the printed df2 reproduces the printed p. It is recorded here and not sealed as a finding, since the df method is not stated.

For the Table 1 ages, the mean is 18.4 and the sample SD is 0.97 (both derived from the printed ages). Neither value matches the text's 18.0 and 5.60. The difference in the mean is 0.4 years (derived).

## Falsification Checks & Alternative Explanations

Age mean. The text gives M = 18.0, while the ten ages printed in Table 1 (19, 18, 19, 19, 18, 17, 18, 19, 17, 20) have a mean of 18.4 (derived). Table 1 prints ages in whole years, so its mean is known only to within rounding: if ages were rounded to the nearest year, the true mean lies between 17.9 and 18.9 (derived), which includes 18.0. If ages were given in completed years, the true mean would be at least 18.4 and the two would conflict. The paper does not state which applies, so this difference is unsealed. The SD bound above is sealed because it does not depend on Table 1.

Satisfaction score. The text reports a mean of 4.30 with SD 0.50 on a five-point scale for ten participants. If each participant gave one integer rating, the sample SD for a sum of 43 takes values from 0.483 upward, and none rounds to 0.50 (derived by enumeration). The survey, however, has multiple items, and the article does not state whether the overall score is one item or an average over several. Because the number of items is not stated, the check is not deterministic and the finding is not sealed.

Percentages without denominators. The academic results (93.9%, 62.9% and 2.9%) give no counts or unit totals, so no denominator can be tested. The 62.9% figure refers to units taken, whose total is not printed.

Retention. The results state that all study participants re-enrolled in Semester 2 and, in the same sentence, that one participant withdrew from university. The sentence may refer to different groups (the study sample and the overall program), but the article does not say so. It is reported as an unresolved statement, not as a numerical finding.

Table 2 p values. Each printed p value is consistent with its d under the df of 18 (derived). Because no test statistic is printed per row, the row p values were not tested by the kernel.

Sample counts. The participant counts agree across the text and tables: 12 enrolled mentees, 10 consenting participants, seven males and three females, and seven first-year students. Ten rows appear in Table 1 and N = 10 in Table 2.

## Limitations & Scope of Verdict

The verdict rests on the reported age statistics and the two F tests in the text. Table 2 rows were tested for internal consistency by hand, not by sealed checks. The raw data are not public, so no recomputation from participant-level data was possible. The article itself describes the design as a single-group pilot without a control group, and the findings are described in the paper as preliminary. This audit tests arithmetic consistency of the printed numbers; it does not assess whether the program caused the changes.

Items not sealed are listed with their reasons in the falsification section: the age mean relative to Table 1, the satisfaction SD, the denominator method behind the F tests, the percentages without counts, and the retention sentence. The finding is confined to the age description: the printed SD of 5.60 cannot occur for ages between 17 and 20 with a mean of 18.0, whatever the distribution.
