# Audit Report: Seroprevalence of anti-SARS-CoV-2 IgG antibodies in Geneva, Switzerland (SEROCoV-POP): a population-based study

- Work ID: `nutr-pmc7289564`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31304-0`
- PMCID: `PMC7289564`
- Journal: The Lancet
- Cited by: 1061

## Target Work & Canonical Source Anchors

The target is the SEROCoV-POP population-based SARS-CoV-2 IgG seroprevalence report from Geneva, Switzerland, published in The Lancet in June 2020 (DOI 10.1016/s0140-6736(20)31304-0, PMCID PMC7289564, 1,061 citations in the catalog). The canonical anchor is the JATS XML full text (`pmc_pmc7289564`) recorded with its SHA-256 hash in `source_snapshot.json`.

The JATS XML includes two tables (Table 1 by age group and sex, and Table 2 by survey week), one figure, and one supplementary appendix link, as well as a public GitHub code link (`HopkinsIDD/serocovpop`). This study is an observational serosurvey approved by the Cantonal Research Ethics Commission of Geneva (`CER16-363`) and is not a clinical trial. No figure image was digitized.

## Audited Claims & Verbatim Quotes

Audited claims cover the full contingency tables in Table 1 and Table 2 across `N = 2,766` participants with complete data, plus three relative risk estimates with 95% intervals in Table 1. In Table 1 (`tbl1`), the row for children aged 5-9 years reads: "5-9 (n=123) 1 (0·8%) 114 (92·7%) 8 (6·5%) 0·32 (0·11-0·63) 0·0008". The sex section reads: "Female (n=1454) 101 (6·9%) 1333 (91·7%) 20 (1·4%) 1 (ref) .. Male (n=1312) 118 (9·0%) 1166 (88·9%) 28 (2·1%) 1·26 (1·00-1·58) 0·054". Table 2 (`tbl2`) begins: "Week 1 (n=341) 12 (3·5%) 322 (94·4%) 7 (2·1%) 4·8% (2·4-8·0) 0·043". The Statistical analysis section (`cesec60`) specifies the interval definition: "All estimates are means of the posterior samples with the 2·5th and 97·5th percentiles of this distribution reported as the 95% CI."

## Deterministic Forensic Verification

Six deterministic checks were run and all six returned REPRODUCED_CLEAN.

1. `chk-t1-age-serology` (`contingency`). Across the five age groups (123, 332, 1,096, 846, and 369 participants), all row counts sum to their printed denominators and to the overall total of 2,766 (219 positive, 2,499 negative, 48 indeterminate). All 15 printed percentages reproduce exactly at 1 decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-serology` (`contingency`). Female (1,454) and male (1,312) counts sum to 2,766 with identical column totals (219, 2,499, 48), and all 6 printed percentages reproduce at 1 decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-weekly-serology` (`contingency`). Across survey weeks 1 through 5 (341, 469, 577, 604, and 775 participants), all row sums match printed denominators, column totals sum to 219, 2,499, and 48 (grand total 2,766), and all 15 printed percentages reproduce at 1 decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-rr-age-5-9` (`table_ratio_and_subgroup`). For ages 5-9 years (`RR 0.32, 95% CI 0.11-0.63, p = 0.0008`), `asymmetric_method_disclosed` is true because the Methods specify Bayesian posterior means and 2.5th-97.5th percentile credible intervals from a Stan logistic regression model. Verdict: REPRODUCED_CLEAN.
5. `chk-rr-age-65plus` (`table_ratio_and_subgroup`). For ages 65 years and older (`RR 0.50, 95% CI 0.28-0.78, p = 0.0020`), the Bayesian credible interval excludes 1.0 consistent with Bayesian p = 0.0020. Verdict: REPRODUCED_CLEAN.
6. `chk-rr-sex-male` (`table_ratio_and_subgroup`). For male sex (`RR 1.26, 95% CI 1.00-1.58, p = 0.054`), the interval is log-symmetric (geometric midpoint 1.257) and its lower bound of 1.00 aligns with Bayesian p = 0.054. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A naive frequentist log-midpoint check on `RR 0.32 (0.11-0.63)` yields a geometric midpoint of 0.263, below the reported 0.32. Similarly, a crude unadjusted positive-rate ratio between ages 5-9 (`1/123 = 0.81%`) and ages 20-49 (`108/1096 = 9.85%`) is 0.082 rather than 0.32. Both differences are explained by the disclosed statistical model: the authors fitted a Bayesian hierarchical logistic regression in Stan with a household random effect (`intracluster correlation coefficient 67.6%`), integrated a binomial validation model for ELISA sensitivity (93%) and specificity (100%), and computed relative risks by integrating posterior draws across household random effects and reporting posterior means with 95% credible intervals.

## Falsification Checks & Alternative Explanations

We checked whether any table count or percentage failed rounding tolerance across all 36 cells in Tables 1 and 2; none did. We also verified the prose proportions in Results (`1,454/2,766 = 52.6%` women; `1,919/5,492 = 34.9%` invitation acceptance; `1,360/1,919 = 70.9%` participated), all of which match standard rounding. We verified from `cesec60` and the table footnotes ("p values are Bayesian p values following Gelman and colleagues") that Bayesian credible intervals and posterior p values are explicitly disclosed throughout.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to all printed counts and percentages in Tables 1 and 2 and the disclosed Bayesian interval structure of the three audited Table 1 relative risks. This audit did not re-execute the Stan model in the external GitHub repository or audit the supplementary appendix PDF.
