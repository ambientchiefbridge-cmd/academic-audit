# Audit Report: A randomized, double-blind, placebo-controlled trial of IL-7 in critically ill patients with COVID-19.

- Work ID: `clin-pmc11949036`
- Track: `clinical-trials`
- DOI: `10.1172/jci.insight.189150`
- PMCID: `PMC11949036`
- Journal: JCI insight

## Target Work & Canonical Source Anchors

The target is a randomized, double-blind, placebo-controlled phase IIb trial of CYT107 (recombinant human IL-7) in critically ill patients with COVID-19, published in JCI insight in 2025. The canonical source is the PMC JATS XML (`pmc_pmc11949036`, SHA-256 `6312eb116ea0c69ad47d633e1a26510569123b3dba854b921d391db405cda6a7`). Five ClinicalTrials.gov records are pinned in `source_snapshot.json` (NCT04379076, NCT04407689, NCT04426201, NCT04442178, NCT04927169).

The Results text reports 109 enrolled patients, 55 on CYT107 and 54 on placebo, in the all-cause mortality and secondary infection analyses. The audited numbers are all taken from that text. The five tables are image-only in the XML: each `table-wrap` holds a label, a caption and a graphic reference, with no table-wrap-foot element and no cell text. The table bodies were not read in this pass. The supplements (three S3-hosted files) were not downloaded.

## Audited Claims & Verbatim Quotes

Secondary infections. The Results report that 28 of 55 (50.9%) CYT107-treated patients and 49 of 54 (90.7%) placebo-treated patients developed secondary infections, with a printed P of 0.013. The source sentence reads, in part: "Data show that 28 of 55 (50.9%) versus 49 of 54 (90.7%) of CYT107-treated and placebo-treated patients, respectively, developed secondary infections, ( P = 0.013) ( Table 4 )."

Antiviral subgroup mortality. The Results report 39.4% (13/33) for CYT107 with antiviral nucleoside inhibitors and 32.3% (10/31) for placebo with antiviral nucleoside inhibitors, with a printed P of 0.94 described as not significant. The source sentence reads, in part: "The mortality rate for patients being treated with both antiviral nucleoside inhibitors and CYT107 or placebo were respectively 39.4% ( n = 13/33) and 32.3% (10/31) ( P = 0.94; not significant)."

All-cause mortality. The Results report 32.7% (n = 55) on CYT107 and 38.9% (n = 54) on placebo, with a printed P of 0.59. The source sentence reads, in part: "The all-cause mortality was 32.7% in CYT107-treated patients ( n = 55) versus 38.9% in placebo-treated patients ( n = 54)."

No-antiviral mortality. The Results report 22.7% (n = 5/22) on CYT107 and 47.8% (n = 11/23) on placebo, with a printed P of 0.17. The source sentence reads, in part: "All-cause mortality in these patients was 22.7% ( n = 5/22) and 47.8% ( n = 11/23) for CYT107 and placebo groups respectively ( P = 0.17)."

The Methods state: "Categorical outcomes were evaluated using Fisher's exact test," and "The ratio of the death rates with associated P value is based on Poisson distribution." Printed values are labelled P in the text; derived values are labelled as derived below.

## Deterministic Forensic Verification

Rows run: 4 contingency rows (secondary infections; antiviral mortality; all-cause mortality; no-antiviral mortality). Rows sealed: 2, both FINDING_CONFIRMED (secondary infections; antiviral mortality). Rows not sealed: the all-cause and no-antiviral mortality rows, whose percentages reproduce but whose stratum counts are not printed as cells, and whose printed P-values depend on a test the paper does not pin down (see below).

Printed values used: the counts, denominators and percentages in the Results text, and the printed P-values. Derived values: every recomputed P-value, chi-square statistic and Poisson-type variant, computed by the kernel (Fisher, chi-square, Yates) or by hand (conditional binomial, Wald log rate-ratio, mid-P, rate-difference z). No values were read off a figure image.

Reproduced by hand, not sealed as kernel checks: the printed percentages in all four rows reproduce from the counts (50.9, 90.7, 39.4, 32.3, 32.7, 38.9, 22.7, 47.8). The row totals reconcile to the 109 enrolled patients (55+54, 22+23, 33+31), and the stratum deaths sum to the overall deaths (5+13=18; 11+10=21). Those sums are count-only and are not counted as substantive checks.

FINDING_CONFIRMED, secondary infections (`chk-secondary-infection-p-fisher`): the printed P of 0.013 does not reproduce. Fisher's exact test, which the Methods name for categorical outcomes, gives 0.0000055. Uncorrected chi-square gives 0.0000050 and Yates-corrected chi-square gives 0.0000133. All three are far below 0.013, and the printed value is about 2,350 times the Fisher value. Under the Poisson-type variants computed for comparison, the values are 0.0162 (conditional), 0.0147 (Wald), 0.0135 (mid-P) and 0.0136 (rate-difference z). A pooled-variance rate comparison gives 0.0134, which prints as 0.013. The abstract prints P = 0.014 for the same comparison, and the unpooled rate comparison (0.0136) prints as 0.014. The printed values are therefore consistent with a Poisson rate test and not with Fisher's exact test. The Methods name Fisher's test for categorical outcomes and mention the Poisson distribution only for death rates, so the finding is that the printed P does not follow from the stated test. The significance decision does not change under any variant.

FINDING_CONFIRMED, antiviral-subgroup mortality (`chk-antiviral-mortality-p-fisher`): the printed P of 0.94 does not reproduce. Fisher gives 0.6091, uncorrected chi-square 0.5521, Yates-corrected chi-square 0.7384, conditional Poisson 0.6811 and Wald log rate-ratio 0.6347. The largest value computed is 0.74, so the printed value is at least 0.20 higher than every variant. The text itself describes the comparison as not significant, and that decision holds under every variant.

Not sealed, all-cause mortality P = 0.59 and no-antiviral mortality P = 0.17. The Wald log rate-ratio Poisson variant reproduces both (0.5912 and 0.1678). The rate-difference forms also reproduce 0.59 (0.5911 and 0.5908) but give 0.15 and 0.16 for the second. Fisher does not (0.5524 and 0.1205), and neither do the chi-square or conditional Poisson variants (conditional: 0.6333 and 0.2119). The Methods state Fisher for categorical outcomes and Poisson for death-rate ratios, and mortality is both. The paper does not state which Poisson form was used, so these two P-values depend on an unstated test and are not sealed as findings. The percentages in those two rows were reproduced by hand and are not sealed.

Other printed statistics that were not run: ICU and hospital length-of-stay P-values (Kaplan-Meier and log-rank; no kernel mode), the last-ALC comparison (P = 0.067; the sample sizes are not printed, so no test can be run), and the TEAE comparison (P < 0.0001 on 195 versus 396 events; no denominators are printed in the text). The 43% ALC difference is derived: 1,624 divided by 1,136 is 1.4296, which is consistent with the printed 43%. That is a derived check and was not sealed.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the pipeline from the printed counts to the recomputed P-values. For secondary infections, the counts 28/55 and 49/54 reproduce the printed percentages. Fisher's exact test on the implied 2x2 table gives 0.0000055, and the printed P is 0.013. For the antiviral subgroup, the counts 13/33 and 10/31 reproduce 39.4% and 32.3%; Fisher's test gives 0.61, and the printed P is 0.94.

Rounding sensitivity: the kernel's half-unit tolerance at three decimals for the secondary infection P is 0.0005, so any reproduction would have to fall between 0.0125 and 0.0135. At two decimals for the antiviral P it is 0.005, so a reproduction would have to fall between 0.935 and 0.945. The pooled Poisson rate comparison (0.0134) is the only computed variant inside the first window, and it is not the stated test. No computed variant falls inside the second window. No single-count change was tested, because the percentages reproduce and the mismatch sits in the P-value rather than in a count. For the secondary infection P to match Fisher's test at 0.013, the table would need to differ materially from 28/55 and 49/54; that cannot be checked here because the table body is image-only.

## Falsification Checks & Alternative Explanations

Each FINDING_CONFIRMED row was rerun under every benign alternative the Methods leave open: uncorrected and Yates-corrected chi-square, and the Poisson-type forms. For secondary infections, the paper states Fisher's exact test for categorical outcomes, and the infection outcome is categorical, so the Poisson forms are alternatives the paper does not state for this outcome. One of them, the pooled-variance rate comparison, gives 0.0134 and does reproduce the printed 0.013. It identifies a likely source for the printed value. It does not clear the check, because the paper states Fisher's test for this type of outcome and Fisher's test gives 0.0000055. For the antiviral subgroup, no alternative reproduces 0.94.

Alternative explanations considered: a different denominator (the 55 and 54 totals match the ITT count of 109 and the percentages, so a different denominator would not reproduce the printed 50.9% or 90.7%); a different outcome window (the paper states day 30 or discharge for mortality and does not state a different window for infections); a transcription slip in the printed P-value (the paper does not say which value is correct, and this audit cannot determine that). None of these was adopted in the verdict.

Footnote and missing-data check: the JATS XML carries no table footnotes, and the Results text states that 75 patients on CYT107 or placebo were discontinued because of hospital discharge or death, with the 55 and 54 ITT denominators unchanged. No footnote-explained subgroup denominator was found in the text. Table images were not read, so a footnote on an image cannot be ruled out. That gap is stated in each FINDING_CONFIRMED check.

Registry leads: the precheck flagged registry-timing leads (for example, a post-completion registry update about 38 days after completion for NCT04379076). Those were not run as `registry_diff` checks in this pass and are not part of the verdict.

## Limitations & Scope of Verdict

Scope: two contingency findings on the printed Results text. No clean check is sealed. The verdict is FINDING_CONFIRMED on the basis of two printed P-values that do not reproduce under the Methods' stated Fisher test. The first matches a Poisson rate comparison the paper does not state for infections. The second matches no variant computed. It makes no statement about the trial's clinical conclusions, which rest on outcomes this audit did not recompute.

Not read: the five table bodies (image-only in the XML), the three supplements (S3 PDF and XLSX files, not downloaded), and the figures. Consequently no value from Tables 1 to 5 is used. The findings rest only on numbers printed in the Results text.

Not run: Kaplan-Meier and log-rank tests for ICU and hospital length of stay, the ALC t-test (no sample sizes printed), the TEAE comparison (no denominators printed), and registry comparisons.

Limits of the kernel: the kernel tests Fisher and chi-square variants only. The Poisson forms were computed by hand, and their results are reported as derived values. The mortality P-values that reproduce only under one Poisson form are reported but not sealed.
