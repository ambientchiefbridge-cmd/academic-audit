# Audit Report: University students' metacognitive awareness of reading strategies (MARS) in online reading and MARS' role in their English reading comprehension

- Work ID: `educ-pmc11548785`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0313254`
- PMCID: `PMC11548785`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc11548785` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11548785&retmode=xml` (SHA-256: `006ec17da45e0aab0c0f056242fe2b81273c7c765142f7af2859bbe0a4a19a00`)

The study is a cross-sectional survey of 1,412 university students from thirteen Indonesian universities, sampled as 33 classes. It uses the 38-item online survey of reading strategies (OSORS, five-point scale, global, support and problem-solving subscales), a 20-item English reading comprehension test, a one-way MANOVA across gender, reading-media preference and English proficiency level (EPL), Pearson correlations (Table 4) and a multiple regression of comprehension on the three subscales (Table 6). The JATS record gives received 2024-06-17, accepted 2024-10-22 and published 2024-11-08. Every statistic checked here comes from the JATS full text, including the six tables, which are present as table markup and not only as images. Figure 1 (a pirate plot) was not read for values, and the supplementary spreadsheet (pone.0313254.s001.xls) was neither downloaded nor examined. Precheck found no retraction notice, no linked code repository and no trial registration. The reference-integrity lookup returned HTTP 429, so no reference was checked.

## Audited Claims & Verbatim Quotes

1. Section 5.3 reports the support-strategy coefficient as "support strategy t (2) = -1.648, p = 0.100". Table 6 gives residual df 1408 for the same model.
2. Section 5.1 reports five correlations with the label "r(1412)", for example "r(1412) = 0.046, p > 0.001" and "r(1412) = 0.203, p < 0.001". The Methods give N = 1412 and Pearson correlation.
3. Section 5.2 gives "Wilk’s = 0.988" for reading media preference. Table 5 prints 0.012 in the Wilks' lambda column for the same row, and F = 2.823 with df 6 and 2814 in the same row.
4. Section 5.2 gives "F (4, 1404)" as the test label for all three MANOVA factors. Table 5 prints hypothesis and error df of (3, 1408) for gender, (6, 2814) for media preference and (12, 3709.635) for EPL.
5. Table 2 prints "C1 55 3.7" for English proficiency level C1 out of 1412.
6. Section 5.3 gives "F (1411) = 30.136" with R2 = 0.060. Table 6 prints R2 0.060, F = 30.136 with df 3 and 1408.
7. Table 6 coefficients (for example "Global -0.095 0.019 -0.387 -5.011 0.000" and "Problem-solving 0.237 0.029 0.642 8.313 0.000") and the Table 4 correlation matrix, which was used to reconstruct the regression.

## Deterministic Forensic Verification

Rows run: 24 kernel checks, all 24 sealed in proof.json. Of these, 14 return a defect verdict and are sealed as FINDING_CONFIRMED with a severity tier and a headline-impact field. Ten return REPRODUCED_CLEAN.

Defect checks. Five correlation labels and the support-coefficient label return DF_SAMPLE_SIZE_MISMATCH, because each printed df does not equal N minus the number of estimated parameters (1410 for a correlation, 1408 for the regression). Six MANOVA df pairs in the text return CLAIM_CONSISTENCY_MISMATCH when matched against Table 5. The Wilks' lambda for media preference returns CLAIM_CONSISTENCY_MISMATCH (0.988 in the text against 0.012 in Table 5). The EPL percentage for C1 returns CONTINGENCY_MARGIN_IMPOSSIBILITY (3.7 printed; 55 of 1412 is 3.895 percent).

Clean checks, all substantive. The Global and Problem-solving t ratios reproduce from their printed B and SE (regression_consistency). The Table 6 standardized betas and R-squared reconstruct from the Table 4 correlations within rounding (correlation_matrix_forensics, ols_reconstruction). The seven-variable Table 4 matrix is positive semi-definite (psd_feasibility). The F tests for gender, media preference, EPL and the regression reproduce their printed p-values (nhst). The gender and reading-media counts and percentages in Table 2 reproduce (contingency).

Rows near a threshold or at a boundary. The support coefficient has p = 0.100, above the 0.05 threshold; the printed value reproduces at df 1408. The correlation of reading media with problem-solving strategies (r = 0.050) gives p = 0.060, just above 0.05. The blended-reading share prints as "60", which is 60.13 percent (849 of 1412, derived); it reproduces at zero decimal places. Star marks in Table 4 for r = 0.065 (derived p = 0.0146) and r = 0.074 (derived p = 0.0054) follow the one-star and two-star convention.

Values used. Each number in this report is either printed in the JATS text or tables, or derived by me from printed numbers; derived values are marked as such. No figure image was read for values.

Observations not sealed, with the reason for each.
- The EPL error df in Table 5 (3709.635) does not fit N = 1412. Rao's approximation for Wilks' lambda reproduces the gender (3, 1408) and media (6, 2814) error df exactly at N = 1412 (derived). The same approximation gives 3717.6 for EPL at N = 1412 and 3709.6 at N = 1409 (derived). The EPL analysis therefore appears to have used 1409 cases, and the text df of 1404 is 1409 minus 5. The kernel has no multivariate Wilks mode, so this is recorded here and not sealed.
- The text label "F (1411)" for the regression cannot be bound to an F test with one df. Table 6 prints F(3, 1408) = 30.136, and that test is sealed as a clean check.
- Table 3 gives RMSEA = 0.083. From chi-square 7124.520, df 662 and N 1412, RMSEA is 0.0832 (derived). No kernel mode checks RMSEA. CFI and TLI need the baseline model chi-square, which is not printed.
- The non-significant correlations are described as "p > 0.001". That inequality is true, but it is not the 0.05 threshold the text uses for significance. No kernel check tests the wording.
- The Discussion and Conclusion describe support strategies as negatively influencing comprehension. Table 6 reports that coefficient as -0.052 with p = 0.100, which is not significant at 0.05. This is an interpretation and no kernel check covers it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Support coefficient. The printed p = 0.100 is reproduced by t = -1.648 at df 1408 (derived p = 0.09958). At the printed df 2 the derived p is 0.2411 (derived). The df that reproduces the printed p is 1408, which is the Table 6 residual df.

Correlation labels. Under df 1410 and df 1412 the derived p-values differ by less than 0.0003 at each reported correlation (0.08400 against 0.08379 for r = 0.046; 0.06033 against 0.06015 for r = 0.050). The inequalities in the text hold under either df. The defect is the printed df, which equals N and not N minus 2.

Wilks' lambda. With lambda = 0.988 and df (6, 2814), Rao's approximation gives F = 2.84 (derived). Over the rounding range of lambda (0.9875 to 0.9885) the derived F runs from 2.72 to 2.96, which contains the printed 2.823. Lambda = 0.012 gives F near 3812 (derived), which matches no printed value. The printed p = 0.010 corresponds to F = 2.823 with df (6, 2814) (derived p = 0.00966).

EPL, C1. The printed 3.7 percent implies a count of 52 at N = 1412 (derived: 3.65 to 3.75 percent of 1412 spans 51.5 to 53.0 counts, and 52 is the only integer whose share rounds to 3.7). A count of 52 would make the five EPL counts sum to 1409, not 1412. Using the EPL sample size implied by Table 5 (1409) gives 55 of 1409 = 3.90 percent (derived), which still does not reproduce 3.7.

Coefficient rounding envelopes. For global strategies (B = -0.095, SE = 0.019), B/SE ranges from -4.85 to -5.16 over the half-unit bounds (derived), which contains the printed t = -5.011. For problem-solving (B = 0.237, SE = 0.029), B/SE ranges from 8.02 to 8.33 (derived), which contains 8.313. The reconstructed R-squared interval from the Table 4 correlations is 0.0585 to 0.0615 (derived), which contains 0.060.

## Falsification Checks & Alternative Explanations

Residual df. The two readings of the support-coefficient label are a typo in the df or a wrong p. The printed p and the Table 6 t (B/SE for support, derived envelope -1.585 to -1.667) agree with df 1408 and not with df 2, so the df label is the value that differs. The decision is not significant under either df.

Correlation df. An alternative is that the authors used N for the df by convention. Under that convention the inferential result is identical at three decimals, but the label still differs from the N minus 2 that a Pearson test uses. A pairwise-N alternative is not supported, because the Methods report one sample of 1412 and Table 2 counts sum to 1412.

Wilks' lambda. A 1 minus lambda convention would print 0.012 in that cell. The printed F = 2.823 is inconsistent with lambda = 0.012 under Rao's approximation (derived F near 3812), so this alternative does not fit the table row. The text value 0.988 is the one that matches the printed F and p.

C1 percentage. Dividing by 1409 or 1404 valid responses does not reach 3.7 (derived 3.90 and 3.92 percent). Reaching 3.7 requires a denominator between 1467 and 1507 (derived), which conflicts with the 1412 total in Table 2 and in the Methods. The EPL N of 1409 explains the EPL error df only; it does not explain the text label of 1404 for all three factors.

MANOVA approximation. The paper does not name the Wilks approximation. The check uses Rao's approximation because it reproduces the gender and media error df exactly at N = 1412 (derived). A different approximation would change the df pairs, and that possibility is the reason the six df checks compare the text against Table 5 and do not assert the Table 5 values as correct in isolation.

## Limitations & Scope of Verdict

The verdict covers the printed text and tables of PMC11548785 as they appear in the JATS record. It does not cover Figure 1, the supplementary spreadsheet, item-level data (not published), the baseline model chi-square needed for CFI and TLI, the Cronbach alpha values (no item data), or the reference list (lookup not completed). The verdict of FINDING_CONFIRMED rests on label and cell mismatches. None of them changes a printed significance decision, and the report makes no claim about how any of them arose. The regression, the correlation matrix and the F tests reproduce, which supports the main inference that the three MARS subscales and comprehension are associated in this sample. The study is cross-sectional, as the authors state, so the regression coefficients describe association only.
