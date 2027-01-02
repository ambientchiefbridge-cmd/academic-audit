# Audit Report: The effect of transcutaneous auricular vagus nerve stimulation on HRV in healthy young people.

- Work ID: `psyc-pmc8830655`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0263833`
- PMCID: `PMC8830655`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc8830655` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8830655&retmode=xml` (SHA-256: `dfe0ec63006b362940206cebfdd3ecad5507438f41a781251a2202e7273ad466`)

The paper reports two studies on transcutaneous auricular vagus nerve stimulation (taVNS) and heart rate variability (HRV). Study 1 is a two-stage crossover in 14 young adults, comparing taVNS at the tragus with sham stimulation at the earlobe. Study 2 compares four taVNS parameter settings in 20 young adults. The cached source is the JATS XML of the published article (four tables, eight figures). The supplement is not present in the cached source, and the data deposit linked in the article was not downloaded.

## Audited Claims & Verbatim Quotes

The abstract states that taVNS "significantly increased" RMSSD, pRR50, SDRR and HF, and that HF and pRR50 persisted into recovery. The Results give the condition main effects as two-way repeated-measures ANOVA statistics, for example "(main effect of condition: HF power, F (1,13) = 9.732, p = 0.001, η p 2 = 0.178; RMSSD, F (0.901,11.635) = 3.928, p = 0.026, η p 2 = 0.082; pRR50, F (1,13) = 3.816; p = 0.027, η p 2 = 0.139)". The same three condition effects (RMSSD, pRR50, SDRR) are the basis of the abstract's claim that taVNS increased those indices relative to sham.

Study 2 reports Friedman tests, for example "χ2 (3) = 16.879, p = 0.0012" for stimulation intensity, and a Spearman correlation "rs = 0.102, p = 0.77" between HF power and stimulation intensity, with n = 20 given in the Discussion. The Study 1 respiration comparison reports "z = -1.389, p = 0.165". The Statistical analysis section states "Two-tailed statistical tests were used in all instances with an alpha level of 0.05", and the Study 1 section states that Greenhouse-Geisser correction was applied when sphericity failed.

## Deterministic Forensic Verification

Every statistic below was recomputed with the F, chi-square, t and z distributions from the printed statistic and the printed degrees of freedom. Where a design df was not printed, the uncorrected df were derived from the printed sample sizes and factor levels, and Greenhouse-Geisser-type corrections were tested by scaling both df by an epsilon from 1/df1 to 1.

Counts: 31 statistics were run. These are 21 rows of Table 3 (Study 1), three Study 2 F tests from the text, four Friedman tests, one Spearman correlation, one Wilcoxon z test, and one text-against-table partial eta-squared comparison. Of the 31, 2 reproduce within printed precision (Table 3 RMSSD time, and the Study 1 Wilcoxon test). Thirteen are sealed as checks in proof.json: 11 failing nhst checks, one passing nhst check, and one failing claim_consistency check. Twelve of the thirteen sealed checks fail.

Sealed failures, printed value against recomputed value at the printed df:

- RMSSD condition, F(0.901,11.635) = 3.928: printed p 0.026, recomputed 0.07445. Decision changes. Degrees of freedom are as printed.
- pRR50 condition, F(1,13) = 3.816: printed p 0.027, recomputed 0.07263. Decision changes.
- SDRR condition, F(1,13) = 3.629: printed p 0.037, recomputed 0.07914. Decision changes.
- HF condition, F(1,13) = 9.732: printed p 0.001, recomputed 0.00813. The significance decision is unchanged.
- pRR50 time, F(1.662,24.623) = 3.758: printed p 0.031, recomputed 0.04476. Unchanged decision.
- Study 2 condition, F(3,57) = 1.332: printed p 0.48, recomputed 0.27296. Unchanged decision.
- Study 2 time by condition, F(7.387,136.854) = 1.016: printed p 0.56, recomputed 0.42450. Unchanged decision.
- Friedman, stimulation intensity, chi-square(3) = 16.879: printed p 0.0012, recomputed 0.00075.
- Friedman, pain ratings, chi-square(3) = 2.641: printed p 0.053, recomputed 0.45035.
- Friedman, tension ratings, chi-square(3) = 1.584: printed p 0.062, recomputed 0.66302.
- Spearman, rs = 0.102 with 18 df (N = 20): printed p 0.77, recomputed 0.6687.
- Partial eta-squared for the RMSSD condition effect: text 0.082, Table 3 0.726. The two printed values differ by 0.644 at a tolerance of 0.001.

The Wilcoxon test z = -1.389 gives two-tailed p = 0.16483, which rounds to the printed 0.165, so it reproduces.

Table 3 rows without a printed df were treated as follows. Five rows (pRR50 time, and the condition rows for HF, RMSSD, pRR50 and SDRR) match the df printed in the text, and are sealed above. Three time-by-condition rows are listed unsealed under the sphericity rule. Two of them have df in the text: HF, F(1.889,25.314) = 5.794, printed p 0.019, recomputed 0.0094 at the printed df; and RMSSD, F(1.476,22.179) = 5.942, printed p 0.017, recomputed 0.0140. Scaling the uncorrected df (2,26) by an epsilon of about 0.69 (HF) or 0.70 (RMSSD) gives the printed p, and in both cases the two printed df do not share one epsilon. The third, LF/HF (F = 1.37, printed p 0.26), prints no df and is matched at an epsilon of about 0.5. The significance decision is the same either way for all three. The remaining twelve rows (SDRR, HF, LF, LF/HF and TP time; LF, LF/HF and TP condition; pRR50, SDRR, LF and TP time-by-condition) print no degrees of freedom, and the kernel cannot bind a derived df (2,26) or (1,13) to a printed token. Their recomputed p values at uncorrected df are listed in the scope section below and are unsealed.

Study 2 time effect, F(2.616,47.961) = 6.982, printed p 0.009: recomputed 0.00090 at the printed df; an epsilon between about 0.43 and 0.45 reproduces the printed p. It is listed unsealed under the sphericity rule, because the printed df imply an epsilon of about 0.87 and the two printed df do not share one epsilon.

Partial eta-squared and F are related by an identity for one-df effects, eta = F x df1 / (F x df1 + df2). For the condition effects this gives 0.428 for HF (printed 0.178), 0.227 for pRR50 (printed 0.139), 0.218 for SDRR (printed 0.025) and 0.233 for RMSSD (printed 0.082 in the text). No kernel mode binds partial eta-squared to F, so these are reported here as derived values and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The three condition effects named in the abstract recompute to p between 0.073 and 0.079 at their printed df. To give the printed p values, the F statistics would need to be about 6.76 (RMSSD), 6.21 (pRR50) and 5.40 (SDRR), against printed values of 3.928, 3.816 and 3.629. Rounding the printed F to its last printed decimal moves the recomputed p by less than 0.0001 in each case, so rounding does not account for the gap. For a one-df effect the F test is the square of a two-tailed t test, so half of each recomputed p is the one-tailed value. Those halves are 0.0372 (RMSSD), 0.0363 (pRR50) and 0.0396 (SDRR), which do not match the printed 0.026, 0.027 and 0.037.

Sensitivity to the df. Table 3 prints the same condition statistics as F = 3.92, 3.81 and 3.62 at (1,13) df, giving p = 0.069, 0.073 and 0.080. Using the condition df of (1,13) for the RMSSD text value gives p = 0.069 rather than 0.074. No df choice consistent with the design gives p below 0.05 for any of the three effects.

Sphericity sensitivity for the time-based statistics. For the pRR50 time effect, epsilon from 0.5 to 1 gives p from 0.0368 to 0.0746, and the printed 0.031 is not reached. For the Study 2 time-by-condition interaction and condition effect, no epsilon from 1/df1 to 1 reproduces the printed p values.

Spearman sensitivity. With N = 20, the recomputed p is 0.6687 (0.6672 to 0.6703 for rs within its printed rounding). Treating the correlation as 80 observations gives p = 0.368. A Monte Carlo exact permutation test at n = 20, with 400,000 permutations, gives 0.667. No alternative reproduces 0.77.

Friedman sensitivity. The Friedman statistics use 3 df (four conditions). The p values for chi-square(3) = 2.641 and 1.584 would require statistics of about 7.69 and 7.33. No df between 1 and 3 reproduces 0.053 at 2.641 (df 1 gives 0.104 and df 2 gives 0.267).

## Falsification Checks & Alternative Explanations

For each failing check, the required falsification fields were completed: the methods quote (Greenhouse-Geisser and two-way ANOVA for Study 1, two-way ANOVA with Bonferroni correction for Study 2, the Friedman and Spearman methods sentences), the model adjustment check (no covariates are reported for any test), and the tailedness check (the paper states two-tailed tests throughout; F tests are upper-tail by construction).

Alternatives considered. For the three headline condition effects, the paper's design (14 participants, two conditions, three recordings) fixes the error df at 13 for a one-df condition effect. The only printed df that differ are those of the RMSSD condition row (0.901 and 11.635); they are reported as printed and the conclusion holds under the one-df alternative as well.

Unsealed rows and items, with the reason for each:

- Table 3 rows with no printed df, listed with their recomputed p at uncorrected df: SDRR time (0.389, printed 0.57), HF time (0.072, printed 0.13), LF time (0.668, printed 0.88), LF/HF time (0.094, printed 0.08), TP time (0.112, printed 0.22), LF condition at (1,13) (0.309, printed 0.49), LF/HF condition (0.116, printed 0.07), TP condition (0.343, printed 0.46), pRR50 time-by-condition (0.201, printed 0.26), SDRR time-by-condition (0.295, printed 0.46), LF time-by-condition (0.378, printed 0.58), TP time-by-condition (0.351, printed 0.10). The paper prints no df for these rows, so they are recorded as unstated model df and no verdict is drawn from them.
- Table 3 rows matched by a sphericity epsilon: RMSSD time-by-condition, HF time-by-condition and LF/HF time-by-condition (see above).
- Study 2 HF time effect (sphericity epsilon about 0.43 to 0.45).
- Friedman respiration, chi-square(3) = 1.139, printed p "0. 67" with a space inside the decimal. The printed token cannot be bound. Recomputed p = 0.76767.
- Study 1 regression of change on baseline indices (R2 = 0.691, p = 0.0001; R2 = 0.459, p = 0.004). No F or t is printed. Converting R2 to F(1,12) under n = 14 and one predictor gives p = 0.00023 and p = 0.00776. The sample size and model for these regressions are not stated in the results, so these values are derived and not sealed.
- Study 1 paired t-tests (p = 0.44, 0.46, 0.812) and the one-way tension ANOVAs (p = 0.017, 0.029). No t statistic, F statistic, or within-subject correlation is printed.
- Post hoc p values and d values (for example d = 0.441 for pRR50 stimulation versus baseline). The Table 2 label is ambiguous: the Statistical analysis section reads "mean ±0.01 standard deviation". If the dispersion is a standard error, the implied d changes, so d cannot be recomputed deterministically.
- Text and Table 4 medians. Table 4 prints means, and the text prints medians, so the two are not the same quantity.

Wording issue noted, not sealed. The Study 2 text gives "p = 0002" for the 5 Hz 250 microsecond comparison. This is a typographical omission and has no statistic to recompute.

## Limitations & Scope of Verdict

The verdict rests on the printed statistics, their printed df and sample sizes, and the cached JATS text. Table contents were read from the flattened XML. The PDF layout and any supplement were not checked. The data deposit was not retrieved, so no raw-data recomputation was possible. Where a design df was not printed, the df were derived from the stated sample sizes, and those derived values were not bound to printed tokens.

Two of the sealed checks depend on choices the paper does not state in full: the Spearman check assumes N = 20 and the t transform, and the RMSSD condition check uses the printed 0.901 df as printed. Both checks were rerun under the alternatives listed above, and each remained a failure.

The verdict is FINDING_CONFIRMED with the severity and headline notes in proof.json. Three headline condition effects recompute to p of 0.07 to 0.08 at printed df, so the abstract statement that taVNS significantly increased RMSSD, pRR50 and SDRR is not reproduced by these statistics. The rest of the sealed discrepancies do not change a significance decision. The results do not establish whether taVNS affects HRV; they establish only that the printed statistics for these three effects do not reproduce.
