# Audit Report: The impact of physical activity on self-emotion management among university students in Western China: the mediating roles of self-rated health and life satisfaction

- Work ID: `educ-pmc12069269`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1567576`
- PMCID: `PMC12069269`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a 2025 article in *Frontiers in Psychology* (DOI 10.3389/fpsyg.2025.1567576; PMCID PMC12069269). It reports a cross-sectional questionnaire study of university students in western China and tests a chained mediation model linking physical activity to self-emotion management through self-rated health and life satisfaction. The canonical source is the PMC JATS XML record recorded in `source_snapshot.json`, with SHA-256 `c766d291d5d1f1171b655adf499d557a9d3173348e2aca248693d0f117c78728`.

The sample size is printed in the text as 10,300 valid questionnaires. Table 1 prints 4,749 male and 5,551 female participants, which sum to 10,300 (printed values; the sum is derived). The paper does not print a sample size for each correlation coefficient, so this audit treats 10,300 as the largest possible sample for every coefficient in Table 3. The audit uses printed values from the XML text and tables only. No figure image was used for any number reported here.

## Audited Claims & Verbatim Quotes

Table 3 is a correlation table. Three coefficients carry a single asterisk, which the table footnote defines as significance "at the 0.05 level (two-tailed)." The three starred coefficients are r = 0.005 (LPA block, SRH row), r = 0.006 (MPA block, SEM row) and r = 0.018 (VPA block, SEM row). The text also states that "VPA showed a significant positive correlation with SEM," which matches the star on the VPA-SEM cell.

The source locators used for these three cells are the table excerpts returned by `desk.py quote`. Each excerpt contains the starred cell as printed. The methods sentence that describes the test is "Pearson correlation analysis was conducted to examine the relationships between university students’ PA (LPA, MPA, VPA), SRH, LS, and SEM."

## Deterministic Forensic Verification

Each starred coefficient was tested with the `nhst` check in the r mode: Pearson r, two-tailed, alpha 0.05, df = N - 2 = 10,298, with the stated sample size of 10,300. The printed asterisk was encoded as a claim that p is below 0.05.

- r = 0.005: t = 0.507 and p = 0.612 (derived).
- r = 0.006: t = 0.609 and p = 0.543 (derived).
- r = 0.018: t = 1.827 and p = 0.068 (derived).

The coefficients are printed to three decimals, so each true value lies within 0.0005 of the printed value. Using that rounding range gives these p intervals (derived). For r = 0.005, p lies between 0.577 and 0.648. For r = 0.006, p lies between 0.510 and 0.577. For r = 0.018, p lies between 0.061 and 0.076. The lower end of every interval is above 0.05, so the printed star does not match the printed coefficient at the printed sample size under any rounding within the bounds.

The critical value at N = 10,300 is |r| = 0.0193 (derived by bisection on the t distribution). Because the critical value increases as the sample falls, no sample of 10,300 or fewer makes these three coefficients significant at two-tailed 0.05.

The three cells are recorded as DECISION_P_MISMATCH in `proof.json`. The verdict is provisional.

Discrepancies that were seen but not counted:

1. Table 2 population means do not equal the sample-size-weighted mean of the sex groups. For LPA, the population mean is printed as 6.080, while the weighted value from the printed male mean (6.770, n = 4,749) and female mean (5.720, n = 5,551) is 6.204 (derived). For VPA, the printed 62.910 compares with 61.642 (derived). These gaps would close only if the physical activity variables had undisclosed sex-differential missing data, so they are not counted.
2. Table 2 F values for the sex comparison do not match the values derived from the printed means, SDs and group sizes. For LPA, the printed F is 73.589, while the pooled-variance t squared is about 121.1 (derived). A covariate-adjusted model would explain this, but the paper does not describe one, so it is not counted.
3. In Table 5, the three PA pathway coefficients sum to 0.002 while the printed PA indirect effect is -0.001 (both printed). The gap is about 0.001 on a block whose values are all below 0.01, so it is recorded here and not counted.
4. Table 3 labels its first column "PARS level" in the caption but uses "RARS total score" as the column header. This is a labelling inconsistency with no numerical effect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how the printed coefficient and the printed sample size produce a derived p value, and how that p value is compared with the printed asterisk. The check finds that the asterisk and the coefficient cannot both be correct at the stated sample size.

The sample size that would be needed for each starred coefficient to reach two-tailed p below 0.05 is derived as follows. For r = 0.018 it is about 11,857; for r = 0.006 it is about 106,708; for r = 0.005 it is about 153,659. These sample sizes are about 14.9 times (r = 0.005), 10.4 times (r = 0.006) and 1.15 times (r = 0.018) the printed total. For the r = 0.018 coefficient, a one-tailed test at N = 10,300 gives p = 0.034 (derived), which would match the star. The table footnote states that the test is two-tailed, so this alternative is set aside on the paper's own statement and is tested in the falsification section.

The bundle cannot determine from the printed values whether the coefficient or the asterisk is the cell that was mistyped. The mismatch is between the two printed values and the stated sample size.

## Falsification Checks & Alternative Explanations

1. Larger sample for the correlations. The printed total is 10,300 and no per-coefficient N is printed. Significance for r = 0.018 requires N of about 11,857 and for r = 0.005 requires about 153,659 (derived). Neither is consistent with the printed total.
2. One-tailed test. The r = 0.018 coefficient reaches p = 0.034 one-tailed (derived). The footnote states two-tailed. The one-tailed explanation fails for r = 0.005 (one-tailed p = 0.306) and r = 0.006 (one-tailed p = 0.271) (derived).
3. Multiple-comparison correction. A correction for nine coefficients raises p values and cannot make a p of 0.068 significant. The paper does not describe a correction, and none would explain the stars.
4. Listwise deletion or missing data. Removing cases lowers N and therefore lowers the chance of significance. It cannot produce the stars at the printed coefficients.
5. Covariate adjustment. The methods describe a Pearson correlation, which has no covariates. The check therefore tested the bivariate form. A partial correlation would have a different coefficient, which would need its own printed value.
6. Transcription of the coefficient. If one of the printed coefficients is mistyped, the asterisk could be correct for the true value. The coefficients were checked against each other and against the text. The text states that VPA-SEM is significant, which agrees with the star but not with the printed coefficient at N = 10,300.

## Limitations & Scope of Verdict

The verdict covers three starred cells in Table 3 of this one paper. It rests on printed values and on the printed total sample of 10,300, which is the only sample size stated in the text. The per-coefficient sample size is not printed, so the audit uses the largest possible sample as the test condition. No raw data, analysis code or supplement was available to the audit.

Table 4 (regression) was read from the cached XML, where minus signs and some Greek symbols appear as question marks. Table 4 was not used for any finding. Table 5 was used only for internal arithmetic. The findings in Table 2 and Table 5 are recorded above as discrepancies and are not counted.

The verdict is FINDING_CONFIRMED and is provisional. It addresses only the printed significance markers in Table 3 and makes no statement about the paper's conclusions beyond those markers.
