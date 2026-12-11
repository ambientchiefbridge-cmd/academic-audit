# Audit Report: Participant versus informant reports of changes in social, emotional, and financial functioning after an exercise intervention with older adults: an actor-partner interdependence model analysis.

- Work ID: `clin-pmc13269092`
- Track: `clinical-trials`
- DOI: `10.3389/fpsyg.2026.1823279`
- PMCID: `PMC13269092`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a 2026 Frontiers in Psychology article that applies an actor-partner interdependence model (APIM) to self-reports and informant reports of life satisfaction, financial capacity, and problems with daily functioning. The data come from a randomized exercise trial in older adults registered as NCT02068612. The article's editorial metadata records receipt on 2026-03-04, acceptance on 2026-05-13, and publication on 2026-06-02.

Two canonical sources are anchored for this bundle. The first is the PMC JATS XML record `pmc_pmc13269092` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13269092&retmode=xml`, with SHA-256 `5ee997dcc2de2b59029e846b29863a861f69d32f54e2875bccbc3b00a37be591`. The second is the ClinicalTrials.gov record `ctgov_nct02068612` (`clinicaltrials_json`), retrieved from `https://clinicaltrials.gov/api/v2/studies/NCT02068612`, with SHA-256 `30d21e0862c37d6e40973c4355c31f55691f3d97b2792861dff832905bf7fd3b`.

The article reports participant flow counts. At baseline, 273 participants provided consent. A subset of 212 completed the self-report questions at the second baseline appointment, and 117 informant baseline surveys were administered. The article reports that 197 participants were randomly assigned, with 101 to the low-intensity continuous training arm and 96 to the moderate-intensity arm. The 101 and 96 values sum to the reported 197 (derived).

The track label `clinical-trials` is inherited from the checkout scaffold. The models include baseline and follow-up observations nested within persons and dyads, with questionnaire outcomes.

## Audited Claims & Verbatim Quotes

The one printed table, Table 1, reports mixed-effect model coefficients (B), standard errors (SE), and P values for three outcomes: life satisfaction, financial capacity, and problems with daily functioning. Four coefficient rows were audited. Their printed values are quoted verbatim from the JATS source: "Time -0.13 0.44 0.78 -0.55 0.19 <0.01 0.01 0.06 0.86 Group -0.05 0.12 0.68 0.13 0.02 <0.001 0.24 0.06 <0.001". The Time x group row for financial capacity is quoted as "Time × group 0.19 0.58 0.74 1.10 0.20 <0.001 -0.11 0.10 0.28".

The estimation method is quoted as: "Models were estimated using restricted maximum likelihood (REML)". The article does not state how degrees of freedom were obtained for the Wald or t-based P values, and it does not name a test statistic distribution.

The statistical analysis section is quoted as: "Primary analyses were conducted to explore differences in informant and participant ratings of participant life satisfaction, financial capacity,". This wording is recorded here because it bears on the registry comparison described under Falsification Checks.

## Deterministic Forensic Verification

Values are labelled as printed (taken directly from Table 1), derived (computed here from printed values), or figure-read (none; the article has no figures). No value was read from an image.

Each of the four checks used the `nhst` kernel in `z` mode, with stat equal to the printed B divided by the printed SE (derived). Under that reference, the two-sided p value is the normal tail probability. Because the methods do not name a degrees-of-freedom rule, each check was also recomputed under t distributions with 50 and 200 degrees of freedom, as a sensitivity bound (derived).

Check 1 covers Time for financial capacity, with printed B = -0.55, SE = 0.19, and printed P < 0.01. Derived: z = -2.8947; normal p = 0.00379; t(50) p = 0.00561; t(200) p = 0.00422. Rounding bounds on the printed B and SE (each shifted by half of its last printed digit) give z between 2.795 and 3.000 and p between 0.0027 and 0.0052 (derived). All of these lie below 0.01, consistent with the printed bound. Verdict code: REPRODUCED_CLEAN.

Check 2 covers the Time x group interaction for financial capacity, with printed B = 1.10, SE = 0.20, and printed P < 0.001. Derived: z = 5.5000; normal p = 3.8 x 10^-8; t(50) p = 1.3 x 10^-6; t(200) p = 1.2 x 10^-7. Rounding bounds give p between about 1.5 x 10^-8 and 9.2 x 10^-8 (derived). Verdict code: REPRODUCED_CLEAN.

Check 3 covers the Group main effect for problems with daily functioning, with printed B = 0.24, SE = 0.06, and printed P < 0.001. Derived: z = 4.0000; normal p = 6.3 x 10^-5; t(50) p = 2.1 x 10^-4; t(200) p = 8.9 x 10^-5. Rounding bounds give p between about 8.4 x 10^-6 and 3.0 x 10^-4 (derived). All of these lie below 0.001. Verdict code: REPRODUCED_CLEAN.

Check 4 covers the Group main effect for life satisfaction, with printed B = -0.05, SE = 0.12, and printed P = 0.68. Derived: z = -0.4167; normal p = 0.6769, which rounds to the printed 0.68 with a difference of 0.0031 against a half-unit tolerance of 0.005. t(50) p = 0.6787 and t(200) p = 0.6774. Rounding bounds give z between 0.360 and 0.478 and p between 0.632 and 0.719 (derived). Verdict code: REPRODUCED_CLEAN.

Across the four rows, the significance decisions at alpha = 0.05 are unchanged between the normal and both t reference distributions. The largest difference between the normal and the t(50) p value is about 0.0018 (derived, Check 1), and none of the four rows lies near the 0.05 threshold. The remaining 17 coefficient rows were not counted in the verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three steps: printed coefficient and SE as inputs, the derived z statistic and p values, and the comparison with the printed P value within rounding bounds.

For Check 4, the printed P of 0.68 would be reproduced exactly by a |z| of 0.4125 (derived). The printed B and SE give |z| = 0.4167, a difference of 0.004 in z. For the printed upper bounds in Checks 1 to 3, any |z| above about 2.6 for Check 1 and above about 3.3 for Checks 2 and 3 would give the printed bound under the normal reference (derived from the normal tail). The printed values are therefore consistent with the normal reference, and also with t reference distributions at 50 and 200 degrees of freedom.

The rounding bounds on z are wide for Check 2 (about 5.34 to 5.67) and Check 3 (about 3.62 to 4.45), because SE is printed to two decimals (derived). Every value inside those bounds still lies below the printed P bound, so the reported significance statements are not sensitive to the rounding.

No printed p value in the four audited rows was shown to be inconsistent with its own coefficient and standard error.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the REML methods quote, as the schema requires.

The main alternative is that the printed P values were computed with a degrees-of-freedom rule that differs from both the normal and the t sensitivity bounds used here, for example a Satterthwaite or Kenward-Roger approximation. The article does not name either. The sensitivity bounds show that the printed decisions for the four audited rows hold under all three reference distributions, so this alternative does not change the verdict for those rows.

A second alternative concerns row selection. The four rows were chosen after a screen of all 21 coefficient rows under the same normal reference. Rows with printed upper bounds were preferred, because those bounds are insensitive to rounding, and only one row with a printed point value was counted. Some printed point values differ from the normal-reference value by more than half a unit of the printed precision but fall inside the rounding bounds. Examples are Actor for life satisfaction (printed 0.07, normal-reference 0.087, bounds about 0.055 to 0.125) and Group x Partner for problems with daily functioning (printed 0.09, normal-reference 0.074, bounds about 0.059 to 0.091), all derived. Those rows are not counted.

The registration comparison is not counted in the verdict. The ClinicalTrials.gov record `ctgov_nct02068612` lists "Cognitive Function" as the only primary outcome, measured by an MRI connectivity task and executive-function tasks at four months. The cached record has no secondary outcome entries. The article's statistical analysis section describes its "Primary analyses" as examining life satisfaction, financial capacity, and problems with daily functioning. The registry's brief summary names social, emotional, and economic functioning as the study hypothesis, which is a plausible benign explanation for the mismatch. This difference is recorded for human review and is not treated as a defect here.

The desk precheck also flagged the registration for timing. The cached record shows first submission on 2014-02-19, a study start of 2014-04, and a last update on 2020-03-27, roughly 16 months after the 2018 completion dates (derived). The first-submission and start dates indicate prospective registration (derived), so no retrospective registration is claimed. The late update is recorded and not counted.

The cached registry enrollment is 317 (type ACTUAL). The article reports 197 randomized participants and 273 baseline consenters. This difference was not analysed further.

## Limitations & Scope of Verdict

The verdict covers four Table 1 coefficient p values. It does not cover the other 17 coefficient rows, the descriptive statistics, the informant-report reliability values, or the APIM model specification beyond the REML statement. The article does not provide the software, the model formulas, or the degrees-of-freedom method, so the p-value recomputation uses reference distributions chosen here and disclosed above.

The printed coefficients and SEs are rounded to two decimals. The rounding bounds reported above are therefore wide for the smaller coefficients, and each check constrains the printed P value only within those bounds.

The registration comparison, the post-completion registry update, and the enrollment difference are outside the scope of the recomputed verdict and are recorded for review.

The verdict is REPRODUCED_CLEAN on the four checks listed. It does not state that the analyses are correct, that the outcomes were pre-specified, or that the findings are complete.
