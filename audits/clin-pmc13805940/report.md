# Audit Report: Time of Day of Aerobic Exercise Training Alters the Metabolome in Adults with Overweight or Obesity: A Secondary Analysis.

- Work ID: `clin-pmc13805940`
- Track: `clinical-trials`
- DOI: `10.3390/metabo16110872`
- PMCID: `PMC13805940`
- Journal: Metabolites

## Target Work & Canonical Source Anchors

- `pmc_pmc13805940` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13805940&retmode=xml` (SHA-256: `1b045042a886ae47ab6f9e373b9323459dd6101e956374636d72957ab5c4a89d`)
- `ctgov_nct04262115` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04262115` (SHA-256: `521a849940c831694aa8b74db334f5e15e9b18aac3a14f0275b498e2461106ad`)

The article is a secondary analysis of a 15-week supervised aerobic exercise trial in adults with overweight or obesity (NCT04262115). Participants were randomized to a morning arm (06:00-10:00) or an afternoon arm (15:00-19:00). The abstract reports 33 randomized participants, of whom 28 (16 morning, 12 afternoon) completed the intervention and provided fasting blood for untargeted plasma metabolomics. The two printed tables, Table 1 (baseline characteristics) and Table 2 (change over 15 weeks), are the numerical content checked here. They were read from the cached JATS XML. The figures (Figures 1 to 3), the supplementary tables S1 to S9, the supplementary figures S1 to S3, and the raw metabolomics deposit at Metabolomics Workbench were not downloaded, so no value was read from an image. The ClinicalTrials.gov record was cached and read at the level of its primary outcomes, which are feasibility and adherence measures.

## Audited Claims & Verbatim Quotes

The audited statements are the Table 1 race/ethnicity block and female row, the Table 2 weight-change row, and the Results paragraph that states the same weight changes. The verbatim sources are as follows.

- Table 1 (race/ethnicity block): "Hispanic 3 (19%) 6 (50%) Non-Hispanic black 1 (6.3%) 1 (8.3%) Non-Hispanic White 12 (75%) 4 (33%) Other 0 (0%) 1 (8.3%)", with the group sizes printed as "AM n = 16 PM n = 12".
- Table 1 (female row): "Female 12 (75%) 7 (58%)".
- Table 2 (weight change): "∆ Weight (kg) -0.7 ± 2.8 -1.2 ± 2.2".
- Results paragraph: "(AM -0.7 ± 2.8, PM -1.2 ± 2.2 kg)".
- Correlation statements (not sealed, see below): "(r = -0.61, p = 0.01)", "(R = 0.59, p = 0.02)" and "(R = 0.73, p = 0.01)", with the method stated in Methods as "Spearman's correlation".

## Deterministic Forensic Verification

Four checks were sealed, all with the verdict REPRODUCED_CLEAN, and all four passed the recomputation. The rows run were: the four race/ethnicity rows (eight cells, four per group), the female row (two cells), and the two weight-change values (AM and PM). Each count was divided by the printed group size and rounded to the printed decimals.

- `chk-race-block` (contingency): the race/ethnicity counts add to 16 for AM (3 + 1 + 12 + 0) and to 12 for PM (6 + 1 + 4 + 1), which equal the printed group sizes. All eight printed percentages reproduce: 3/16 = 18.75 (printed 19), 1/16 = 6.25 (printed 6.3), 12/16 = 75, 0/16 = 0, 6/12 = 50, 1/12 = 8.33 (printed 8.3), 4/12 = 33.3 (printed 33), and 1/12 = 8.33 (printed 8.3). The value 6.25 sits on the rounding boundary; the printed 6.3 agrees with half-up rounding, and the difference of 0.05 equals the half unit at one decimal, so it is inside tolerance.
- `chk-female-row` (contingency): 12/16 = 75 (printed 75%) and 7/12 = 58.3 (printed 58%). Both reproduce at zero decimals.
- `chk-weight-am` and `chk-weight-pm` (claim_consistency, matched): the Results paragraph and Table 2 print the same mean change in body weight for each arm (AM -0.7 kg, PM -1.2 kg, each with one decimal). Both sides match on endpoint, time, population, arm, adjustment (none), scale and unit.

Denominator alternatives were tested. If the percentages had used the total of 28 instead of the group size, 3/28 would give 10.7% (printed 19%) and 12/28 would give 42.9% (printed 75%). The printed percentages therefore use the group sizes of 16 and 12. The printed row counts were not altered to reach a match.

Correlations were recomputed but not sealed. The Methods state Spearman's correlation. The t approximation with df = n - 2 used here is the one that scipy.stats.spearmanr applies to its p value. For r = -0.61 with n = 16, the two-tailed p is 0.0121 (one-tailed 0.0061), and across the rounding bounds of r (-0.605 to -0.615) the two-tailed p lies between 0.0112 and 0.0130, which rounds to the printed 0.01. For R = 0.59 with n = 16, the two-tailed p is 0.0161, which rounds to the printed 0.02; the one-tailed p is 0.0081, which rounds to 0.01 and not to the printed 0.02. For R = 0.73 with n = 12, the two-tailed p is 0.0070 (one-tailed 0.0035), which rounds to the printed 0.01. The paper prints no number of participants for any correlation. The values 16 and 12 are the morning and afternoon group sizes from Table 1, and a correlation computed on fewer participants would give a different p. Because that N is not printed for the correlation, these three rows were not sealed as nhst checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed value is printed and derived. The printed values are the counts, group sizes, percentages and mean changes in Table 1 and Table 2 and the Results paragraph. The derived values are the percentages computed as count divided by group size, and the p values computed from the printed correlations (printed r, derived df = n - 2 from group size, derived two-tailed and one-tailed p). No value was read from a figure image.

The sensitivity bounds for the percentages come from the printed precision. Each sealed cell was compared with the half unit of its printed decimals. For 18.75 against the printed 19, the gap is 0.25 of a 0.5 half unit. For 8.33 against 8.3 the gap is 0.03 of a 0.05 half unit, and for 33.3 against 33 and 58.3 against 58 it is 0.33 of a 0.5 half unit. For 6.25 against 6.3 the gap is 0.05 of a 0.05 half unit, which places that cell on the boundary of the tolerance. No cell was adjusted to reach a match.

The counterfactual for the correlations is the group size. Moving n by one changes the rounded two-tailed p in some cases. For r = -0.61 the p is 0.0157 at n = 15 (rounds to 0.02) and 0.0093 at n = 17 (rounds to 0.01). For R = 0.59 it is 0.0127 at n = 17 (rounds to 0.01). For R = 0.73 with n = 12 it is 0.0108 at n = 11 and 0.0046 at n = 13 (rounds to 0.00). The printed p values therefore depend on the group size used for each correlation. The paper does not state that size, which is why no conclusion was sealed on them.

The internal arithmetic of Table 2 was also examined. The change in fat mass plus the change in lean mass equals the change in weight in both arms (AM -0.9 + 0.2 = -0.7; PM -1.2 + 0.0 = -1.2). Table 1 weight minus fat mass minus lean mass leaves residuals of 0.9 kg (AM) and 1.1 kg (PM). The Methods define fat-free mass as lean tissue plus bone, while the table prints total lean mass, so the paper does not state an identity that would close these residuals, and no check was sealed on them.

## Falsification Checks & Alternative Explanations

Rows run: 12 cells or values across the four sealed checks (eight race cells, two female cells, two weight values). Rows sealed: 4 checks, all passing. Rows that were examined but not sealed are the three within-group correlations, the abstract count of 33 against 28, the body-composition residuals in Table 1, the fat-plus-lean identity in Table 2, and the per-metabolite p values in the Results.

The abstract reports 33 randomized participants and 28 with metabolomics. The Methods explain that only participants who completed baseline and post-intervention fasting blood samples were included and are described in Table 1. The printed group sizes 16 and 12 sum to 28, matching the abstract. The gap of five participants is explained by the Methods sentence, so it is not a discrepancy.

The metabolomic p values in the Results (for example 3-methoxytyramine p = 0.047, uridine p = 0.046, indole-3-acetic acid p < 0.001) are not testable from the printed content. The text prints no test statistic, fold change or per-metabolite sample size, and the Methods state that the false discovery rate was not applied. The counts of six targeted metabolites in the Results and six in the Discussion agree with each other, but no count of untargeted metabolites was reconciled against a table, because the untargeted results appear only in supplementary material that was not downloaded.

The Methods and Discussion state that the interval since the last exercise bout, sleep timing and the final meal before the 12-hour fasting blood collection were not standardized. These limitations are stated in the paper and bear on the metabolite comparisons, not on the printed counts checked here.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the four sealed checks: the race/ethnicity block of Table 1, the female row of Table 1, and the printed weight changes in Table 2 against the Results text. Those checks confirm that the printed counts and percentages are internally consistent and that the two printed weight values match between the table and the text. The verdict does not evaluate the metabolomic findings, the untargeted analyses, the correlations, or the linear regressions described in the Methods and reported only in supplementary tables.

The three within-group correlations are the principal unsealed items. Each p value reproduces at the group size, but the number of participants per correlation is not printed. The volcano-plot p values, the regression results and the supplementary tables could not be checked because they were not downloaded. The raw metabolomics data were not retrieved from Metabolomics Workbench. The registry record was read at the level of its primary outcomes; those are feasibility and adherence measures, and the metabolomic analyses are described by the authors as exploratory and hypothesis-generating. No registry comparison was sealed.
