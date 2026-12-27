# Audit Report: Social Identity, Social Media Use, and Mental Health in Adults: Investigating the Mediating Role of Cyberbullying Experiences and the Moderating Effects of Gender and Age

- Work ID: `psyc-pmc11590641`
- Track: `psychology`
- DOI: `10.2147/PRBM.S466965`
- PMCID: `PMC11590641`
- Journal: Psychology Research and Behavior Management

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML of the article (PMC11590641, PMC copy 1). The article reports a cross-sectional online survey of 502 US adults recruited through Prolific, and moderated mediation models (PROCESS Model 8, 50,000 bootstrap samples) of social media use, cyberbullying victimization, depression, anxiety and substance use. Gender was analysed in cisgender men and women only (n = 459); age in 499 participants (3 did not report age). The article has four tables (demographics, descriptives and correlations, gender-moderated indirect effects, age-moderated indirect effects) and no figures in the cached record. No supplement is listed. The source snapshot is recorded in the bundle's source_snapshot.json.

## Audited Claims & Verbatim Quotes

The audit covered every count and percentage in Table 1, the sample sizes stated in the Methods and Table notes, the regression statistics quoted in the Results text (a and b paths, with t or z, degrees of freedom and p), and the indirect-effect and index-of-moderated-mediation values in Tables 3 and 4. Quotations are short and come from the cached XML, for example "t (454) = 6.00, p < 0.0001" and "n = 291, 58%".

## Deterministic Forensic Verification

Sixteen checks were run and sealed. Fifteen reproduce; one is a sealed discrepancy. The sealed discrepancy is the age-moderated substance-use a-path. The article prints "a = 0.15, SE = 0.02, t (454) = 6.00, p < 0.0001" with N = 499 and four mediator-equation parameters (intercept, predictor, moderator and their product). That gives an expected df of 495 (derived). The depression and anxiety age models print the identical a-path (a = 0.15, SE = 0.02, t (495) = 6.00), so the same regression yields two different df in one article. The two-sided p is below 0.0001 at either df (derived), so the discrepancy changes no p-value.

The fifteen clean checks are: Table 1 gender (227, 232, 2, 3, 18, 8, 12 sum to 502), sexual orientation (sum 502 with the missing row), education (sum 502), household income (sum 502 with the missing row), and the age-missing row (3 of 502 = 0.6%). Race percentages reproduce on 502 row by row. The substance-use sentence "n = 291, 58%" reproduces (291/502 = 57.97%). The eight regression statistics that reproduce are the gender and age depression and anxiety paths and b paths (t (455) = 6.11; t (454) = 3.50; t (454) = 6.91; t (495) = 6.00; t (494) = 2.78; t (494) = 4.91), and the logistic b paths for substance use (z = 3.49, p = 0.0005; z = 4.18, p < 0.0001). The gender a-path is tested once, because the depression and anxiety gender models print the same a-path statistic. Two-sided p values were recomputed from each printed statistic and df.

Rows that sit near a threshold: the 2.78 b-path has p = 0.0056 at the printed value, which rounds to 0.006 with a margin of 0.0004. The printed 0.6% for 3 of 502 and 0.6% for the race entries both reproduce.

Sample sizes: gender analyses N = 459 equals 227 + 232 (derived, matches). Age analyses N = 499 equals 502 - 3 (derived, matches Table 4's note).

Table 2 correlations: the cached XML places the printed values in cells that do not map to variable pairs, so correlations were not paired with variables and no kernel check was run. Stars were recomputed by hand on the printed magnitudes at N = 502: every printed starred value is significant at its printed level, and the unstarred 0.02 values are not. The single star at 0.09 is p = 0.044 at the printed value, but the rounding range (0.085 to 0.095) gives p between 0.033 and 0.057, so the star holds only for part of that range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the age-moderated substance a-path were estimated on the same N = 499 as its depression and anxiety counterparts, its df would be 495, and the printed statistic would be the same as theirs (t = 6.00). The printed 454 implies N = 458 with four parameters (derived). The text does not state a separate sample for the substance models. No rerun on a plausible alternative denominator makes 454 consistent with N = 499: at most 10 respondents lack a substance response (502 - 492, derived), so the sample could not fall below 489, which gives a df of at least 485.

## Falsification Checks & Alternative Explanations

Benign alternatives tested for the sealed df finding: a different number of model parameters (five instead of four gives 494, still not 454); a different analysis sample from listwise deletion (bounded at 489 as above); and a different test (the printed p is below 0.0001 at both df, so a test change does not alter the conclusion). None reproduces 454.

The gender substance a-path reports t (454) = 6.07 against an expected 455 at N = 459. This is not sealed. The a-path coefficient for the same gender model is 0.15 (SE 0.03) in the substance model and 0.16 (SE 0.03) in the depression and anxiety models, which indicates a different analysis sample for substance. The text does not state that sample, so the df is not deterministically testable.

Other discrepancies seen and not sealed, with the reason for each:

- Gender index of moderated mediation for depression: Table 3 prints the conditional indirect effects as 0.19 (women) and 0.12 (men), but the index of moderated mediation (IMM) as 0.00 (SE 0.01, CI -0.01 to 0.03). In the stated model, Model 8 leaves the b path unmoderated, so the IMM equals the difference between the conditional indirect effects, here -0.07 (feasible range -0.08 to -0.06, derived). The printed IMM does not match. No kernel mode tests this identity on dependent estimates from one model, so it was not sealed. The same identity holds for the substance row (0.12 - 0.10 = 0.02, matching the printed 0.02) and is within rounding for the anxiety row (0.00 against 0.01).
- Depression indirect effects in Table 3: 0.19 (women) and 0.12 (men) are much larger than the product of the printed average paths (0.16 x 0.23 = 0.04, derived). The conditional a-path for each gender is not printed, so the product cannot be tested for either group and the row is not sealed.
- Substance-use dichotomy: 291 with no use plus 201 with any use totals 492 against N = 502. The text does not state the other 10 responses, so the sum cannot be tested as a partition.
- Race block: the categories sum to 550 for N = 502. The text does not say whether race was multi-select, so the counts were not tested as a partition. Percentages reproduce on 502.
- Table 4 IMM for substance (-0.0022, SE 0.0011, starred p < .05): rounding bounds give p between about 0.03 and 0.06, so the star is not determined. The anxiety IMM (-0.0007, SE 0.0003, starred) gives p between about 0.003 and 0.063, which also does not determine the star.
- Indirect-effect confidence intervals in Tables 3 and 4 come from percentile bootstrap samples and are asymmetric. Every printed estimate lies inside its printed interval; no symmetric test applies.
- The estimate-versus-CI leads from the screening tool (printed numbers 0.05, 0.09, 0.29; 0.04, 0.05, 0.21; 0.04, 0.07, 0.24; 0.04, 0.07, 0.21; 0.03, 0.04, 0.15; 0.05, 0.09, 0.29; 0.04, 0.05, 0.21; 0.04, 0.07, 0.24) arise because the tool reads the two-column cells of Tables 3 and 4 in the same row and takes a women-column value for men. Read within their own column, each estimate (for example ab = 0.19, CI 0.09 to 0.29; ab = 0.12, CI 0.02 to 0.22; ab = 0.14, CI 0.07 to 0.24) lies inside its printed interval, so these leads are not tested further.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed counts, percentages, test statistics and degrees of freedom, read from the article text and tables. It does not evaluate the measures, the sampling through the panel provider, the causal interpretation of a cross-sectional mediation model, or the substantive conclusions about gender and age.

No figures were present in the cached record and none were examined. No supplement is listed in the PMC record. Bootstrap indirect effects cannot be recomputed from printed values. Table 2 could not be mapped to variable pairs from the cached XML, so its correlations were checked only by star level. The overall verdict is FINDING_CONFIRMED on the basis of one sealed degrees-of-freedom discrepancy whose printed p-value is unchanged.
