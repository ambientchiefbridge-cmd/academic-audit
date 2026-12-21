# Audit Report: Adaptation and Validation of the Perception of Anomie Scale in Chilean University Students

- Work ID: `educ-pmc10968331`
- Track: `education-policy`
- DOI: `10.3390/bs14030172`
- PMCID: `PMC10968331`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The target is a 2024 psychometric validation of a Chilean adaptation of the Perception of Anomie Scale, using a cross-sectional study of university students. The canonical source is the PMC JATS XML for PMC10968331, recorded in `source_snapshot.json` with its SHA-256 hash. The paper describes a non-probability convenience sample of 383 students (Section 2.1). It fits a one-factor confirmatory model (M1), a two-factor confirmatory model (M2), and two two-factor ESEM models with 12 items (M3) and 7 items (M4), estimated with WLSMV. Table 5 reports reliability for the seven-item solution. Precheck found six tables, one figure, no retraction flag, no trial registration number, and no supplement files. The editorial metadata gives no data deposit URL, so the audit relied on the printed tables only.

## Audited Claims & Verbatim Quotes

The sample size is stated in Section 2.1 as "a non-probability convenience sample of 383 students". Table 4 repeats the figure as "ESEM n = 383". The goodness-of-fit values in Table 3 include "M1: AFC One-factor 650.058 (54) * 0.669 0.596 0.170 (0.158-0.182) 0.092", "M2: AFC Two-factor 350.251 (53) * 0.835 0.795 0.121 (0.109-0.133) 0.066", "M3: ESEM Two-factor 12 item 222.351 (43) * 0.900 0.847 0.104 (0.091-0.118) 0.045", and "M4: ESEM Two-factor 7 item 33.377 (8) * 0.982 0.953 0.091 (0.060-0.124) 0.020". The reliability row in Table 5 reads "Breakdown in social fabric 0.566 0.566 0.246 Breakdown of leadership 0.800 0.785 0.549", with the note "r ij = average inter-item correlation". The Methods section states that the average inter-item correlation (r ij > 0.20) "was implemented as a complement" to alpha. Table 4 lists the seven-item solution with items 1, 2, 5 and 6 loading on F1 and items 10, 11 and 12 loading on F2.

## Deterministic Forensic Verification

Six kernel rows were run and six were sealed. Four rows are RMSEA recomputations from printed chi-square, printed degrees of freedom and N = 383, using RMSEA = sqrt(max(chi2 - df, 0) / (df x (N - 1))), with the N form also shown. Values below are derived. The printed values are the RMSEA entries of Table 3.

- M1: 0.16999 with N - 1 and 0.16976 with N; printed 0.170. Reproduces.
- M2: 0.12117 with N - 1 and 0.12101 with N; printed 0.121. Reproduces.
- M3: 0.10449 with N - 1 and 0.10436 with N; printed 0.104. Reproduces, near threshold.
- M4: 0.09113 with N - 1 and 0.09101 with N; printed 0.091. Reproduces.

Two rows recompute Cronbach's alpha from the printed average inter-item correlation and an item count, using alpha = k x r / (1 + (k - 1) x r). The item counts are derived, not printed per factor. The Table 5 title gives seven items in total. Inverting the printed alpha and r values gives k = 3.997 for F1 and k = 2.999 for F2, and the seven-item loadings in Table 4 identify four items on F1 and three on F2.

- F1 (social fabric): k = 4 and r = 0.246 give 0.5662; printed 0.566. Reproduces.
- F2 (leadership): k = 3 and r = 0.549 give 0.7850; printed 0.785. Reproduces.

The Table 6 change values (delta CFI, delta TLI, delta RMSEA, delta SRMR) were also recomputed as differences between adjacent rows. All twelve printed change values (four per row, for the weak, strong and strict steps) reproduce to three decimals. These differences are recorded here as derived consistency because the kernel has no delta-fit mode.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the alpha rows, the printed value is reproduced only at the derived item counts. With k = 3 the F1 inputs give 0.4946, a difference of about -0.071 from the printed 0.566. With k = 4 the F2 inputs give 0.8296, a difference of about +0.045 from the printed 0.785. The item-count assumption therefore matters, and the seven-item loading pattern in Table 4 is the basis for it.

For the RMSEA rows, the choice between N and N - 1 moves the recomputed value by less than 0.0003 in every row. The M3 row is the closest to a rounding boundary: the N - 1 value 0.10449 lies about 0.00001 below the 0.1045 boundary that would have changed the printed third decimal. The M3 row is counted because it reproduces under both denominators. No value in this paper was adjusted or assumed to make a row pass.

## Falsification Checks & Alternative Explanations

The text and tables disagree on several values. These are listed side by side for reviewer decision. The Introduction gives Cronbach's alphas of 0.88 for the entire scale, 0.81 for perceived breakdown in the social fabric, and 0.87 for the other factor. Table 5 gives 0.566 and 0.785 for the two factors of the seven-item solution. The text does not say which item set or model these values refer to, and the gap for the social-fabric factor is far larger than rounding, so this is flagged for reviewer decision.

The Introduction also gives RMSEA = 0.06, CFI = 0.96 and TLI = 0.95. No cell in Table 3 matches these values; the closest row, M4, prints 0.091, 0.982 and 0.953. The abstract gives RMSEA = 0.09, CFI = 0.98 and TLI = 0.95, which match M4 at printed precision. This is flagged for reviewer decision.

Table 2 reports factor totals of 4.72 for F1 and 4.67 for F2. These match the means of items 1 to 6 (4.723) and items 7 to 12 (4.665). The grouping is not printed, and the 12-item loadings in Table 4 do not identify a contiguous split, so no kernel check was run on this total.

The alternative explanation that the CFA models used a different sample size is addressed by the RMSEA rows themselves. The M1 and M2 sample size is not printed, and N = 383 was used for all four rows. The printed RMSEA values reproduce under that single N for all four models, which is consistent with a shared sample.

## Limitations & Scope of Verdict

The verdict covers six kernel rows: four RMSEA values and two alpha values. The CFI and TLI values were not recomputed because the baseline model chi-square is not printed. The RMSEA confidence intervals were not recomputed. The printed chi-square values were used as the test statistic as printed, without any adjustment for the WLSMV estimator. The N = 383 value for models M1 and M2 is taken from the Methods and the Table 4 note and is not separately printed for those models. No raw response data, correlation matrix or item-level data were available, so the item counts per factor are derived from the loading pattern. The verdict is limited to the printed tables and text of this paper.
