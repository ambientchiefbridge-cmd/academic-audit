# Audit Report: Students Are Rarely Independent: When, Why, and How to Use Random Effects in Discipline-Based Education Research

- Work ID: `educ-pmc6234830`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-12-0280`
- PMCID: `PMC6234830`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The target paper, Theobald (2018), is a research methods tutorial in *CBE—Life Sciences Education* explaining when and how to fit multilevel linear models in discipline-based education research (DBER). Its extended empirical illustration analyzes `1,300` posttest observations collected across `684` unique undergraduate students (`StudentID`) enrolled in two course sections (`Section` A and `Section` B) on three separate days covering three topics (`Topic` Q, R, and S), using an unbalanced crossover design in which Section A received the control twice and the treatment once while Section B received the treatment twice and the control once. The JATS XML peer-review record lists submission on `2017-12-26`, revision on `2018-06-08`, acceptance on `2018-06-14` (`170` days turnaround), and online release on `2018-09-01`, under monitoring editor Erin L. Dolan.

Canonical source anchor in `source_snapshot.json`:

- `pmc_pmc6234830` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6234830&retmode=xml` (SHA-256: `117c40659d2b93887d19d5709f0ca4b4fcd19d265b44403a816f147087cc97eb`).

Additional published supplements examined in the local PMC S3 cache (not added to `source_snapshot.json` under the three-file edit scope) include the R script `cbe-17-rm2-s002.txt` (Appendix 3) and the comma-separated dataset `cbe-17-rm2-s003.csv` (Appendix 4, identical to `RepeatedStudents.csv`), as well as Figure 6 (`cbe-17-rm2-g006.jpg`) and Figure 7 (`cbe-17-rm2-g007.jpg`).

## Audited Claims & Verbatim Quotes

Six verifiable claims were anchored directly to `pmc_pmc6234830` via `desk.py quote` and cross-checked against Figure 7 and the deposited dataset:

1. Fixed-effects-only treatment test (`nhst`, `regression_consistency`):
   > "effect of treatment is masked at conventional significance levels, p < 0.05 ( Figure 7B , p = 0.09 for Treatment). Only when controlling for the student repeated measures with a student random effect does"
   Figure 7B reports the corresponding `lm(PostScore ~ PreScore + Treatment + Topic)` coefficients for `Treatment`: `Estimate = 0.15645`, `Std. Error = 0.09309`, `t value = 1.681`, `Pr(>|t|) = 0.093083`, on `1295` residual degrees of freedom (`N = 1,300` with `5` fixed-effect parameters).

2. Random-intercept treatment estimate (`regression_consistency`):
   > "question, the researchers conclude that students who received the treatment performed, on average, 0.186 points better than students who received the control, all else being equal ( Figure 7C ). This inference"
   Figure 7C reports the corresponding `lmer(PostScore ~ PreScore + Treatment + Topic + (1 | StudentID))` output: `Estimate = 0.18555`, `Std. Error = 0.08662`, `t value = 2.142`, random-intercept variance `0.7174` (`SD = 0.847`), residual variance `2.1080` (`SD = 1.452`), `Number of obs: 1300`, `groups: StudentID, 684`.

3. Fixed-effects parameter correlation matrix (`correlation_matrix_forensics`):
   > "StudentID as a random effect. Finally, the other fixed effects in the model (PreScore and Topic R and Topic S, both of which are being compared with Topic Q) indicate that treatment is not the only factor"
   Figure 7C prints the lower-triangular `5 x 5` Correlation of Fixed Effects matrix across `(Intercept)`, `PreScore`, `Treatment`, `TopicR`, and `TopicS`.

4. Review chronology (`editorial_and_cartel_forensics`):
   > "*Address correspondence to: Elli Theobald ( ellij@uw.edu ). Fall 2018 17 3 323966 rm2 26 12 2017 08 6 2018 14 6 2018 01 09 2018 16 11 2018 14 02 2026 © 2018 E. Theobald. CBE—Life Sciences Education © 2018 The"

5. Manuscript text integrity (`llm_and_reference_forensics`):
   > "PMC6234830.1 6234830 6234830 30142053 10.1187/cbe.17-12-0280 CBE.17-12-0280 1 Research Methods Students Are Rarely Independent: When, Why, and How to Use Random Effects in Discipline-Based Education Research Theobald"

## Deterministic Forensic Verification

All six forensic checks in `proof.json` pass Gate A and Gate B with `REPRODUCED_CLEAN`:

- `chk_ols_treatment_nhst` (`nhst`): Recomputing the two-tailed Student t p-value from `t = 1.681` and `df = 1295` gives `p = 0.09300405`, which rounds to `0.09` at two decimal places (`abs_p_delta = 0.00300405`, no decision flip at `alpha = 0.05`) and matches `df = 1300 - 5 = 1295`.
- `chk_ols_treatment_regression` (`regression_consistency`): In the fixed-effects OLS model, `beta / se = 0.15645 / 0.09309 = 1.68063`, consistent with reported `t = 1.681` and `p = 0.093083` (`R^2 = 0.3078`, `F(4, 1295) = 144`).
- `chk_lmm_treatment_regression` (`regression_consistency`): In the REML student random-intercept model, `beta / se = 0.18555 / 0.08662 = 2.142115`, matching `t = 2.142` and rounding to `0.186` in the prose.
- `chk_lmm_fixed_effects_corr_psd` (`correlation_matrix_forensics`): Evaluating the `5 x 5` fixed-effects correlation matrix at 3-decimal precision (`half_ulp = 0.0005`) yields a minimum eigenvalue of `0.077601 > 0` (`min_linf_perturbation_to_psd = 0.0`), confirming positive definiteness.
- `chk_editorial_review_timeline` (`editorial_and_cartel_forensics`): JATS editorial dates (`2017-12-26` -> `2018-06-08` -> `2018-06-14`) satisfy strict chronological ordering over a `170`-day empirical turnaround.
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`): Full-text screening of `PMC6234830_fullText.xml` detects `0` unquoted assistant prompt or refusal artifacts.

Independent Python re-estimation on the `1,300` rows (`684` students: `202` with `1` observation, `348` with `2`, `134` with `3`; integer `PreScore` and `PostScore` in `0..8`) also exactly reproduced every reported coefficient in Figure 7B and Figure 7C, the REML criterion (`5006.1`), the random-intercept variance (`0.7174`), the residual variance (`2.1080`), the student null ICC (`0.45466`, rounded to `0.455`), and the section null ICC (`< 1e-13`, reported as `1.9e-14`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Section A received two control sessions (`n = 230` Topic Q, `n = 219` Topic S) and one treatment session (`n = 221` Topic R), whereas Section B received two treatment sessions (`n = 201` Topic Q, `n = 217` Topic S) and one control session (`n = 212` Topic R), omitting the student random intercept attributes between-student baseline variation across repeated assessments to the residual error (`Var = 2.8070`), widening the treatment standard error from `0.08662` to `0.09309` and lowering the point estimate from `0.18555` to `0.15645` (`p = 0.0931`). Accounting for within-student correlation (`ICC = 0.4547`) isolates `0.7174` variance at the student level and reduces residual variance to `2.1080`.

A technical sensitivity note concerns R's `AIC(mod1, mod2, mod3, mod4)` in Figure 7A: when `mod1` is a REML-fitted `lmerMod`, R evaluates `AIC` at the REML log-likelihood (`5020.082` for `(1|StudentID)`) alongside `lm`'s ML AIC (`5037.969`). Refitting `(1|StudentID)` under maximum likelihood gives `AIC = 5001.819`, preserving the same model ranking (`delta AIC = 36.15` over OLS) so the selection conclusion is insensitive to the REML-vs-ML AIC discrepancy.

## Falsification Checks & Alternative Explanations

Before classifying all audited statistical and structural claims as clean, three potential anomalies were tested and resolved:

1. **Multivariable `R^2` vs. single-predictor `t^2 / (t^2 + df)`**: Applying a bivariate `R^2` consistency check to `Treatment` (`t = 1.681`, `N = 1,300`) against the overall model `R^2 = 0.3078` would falsely flag an incompatibility because the `lm` model contains four predictors (`PreScore`, `Treatment`, `TopicR`, `TopicS`), where `R^2 = (4 * 143.96) / (4 * 143.96 + 1295) = 0.3078` reflects the joint F-statistic (`F = 144`), primarily driven by `PreScore` (`t = 23.193`).
2. **Rounding on `TopicS` (`t = -0.500`)**: The reported `p = 0.616829` differs by `0.000331` from `2 * sf(0.500, 1295) = 0.617160` solely because `t` is printed to three decimal places (unrounded `t = -0.50045` reproduces `p = 0.616829`).
3. **Model-numbering and caption labels**: The paper labels the four candidate models differently across the prose (`mod2 = StudentID`, `mod3 = Section`), Figure 6/Appendix 3 (`mod2 = StudentID + Section`, `mod3 = StudentID`), and Figure 7A (`mod1 = StudentID + Section` df `8`, `mod2 = StudentID` df `7`, `mod3 = Section` df `7`, `mod4 = lm` df `6`), and Figure 7's caption cites "Figure 3" instead of Figure 6. Matching each model by its formula and residual degrees of freedom confirms the underlying estimates are unaffected.

## Limitations & Scope of Verdict

This bundle's formal verdict (`REPRODUCED_CLEAN`) covers the six deterministic checks anchored to `pmc_pmc6234830` without modifying `source_snapshot.json` or adding auxiliary code files inside `audits/educ-pmc6234830/`. Two non-statistical discrepancies observed during source inspection remain outside the automated `proof.json` kernel checks: (a) the internal `mod1`–`mod4` label swaps and Figure 7 caption cross-reference typo noted above, and (b) bibliography entry `B2` (`Bates, D. M. (2010). lme4: Mixed-effects modeling with R. New York: Springer.`), which prints DOI `10.1177/009286150103500418` in both the JATS XML and published PDF; querying OpenAlex shows that DOI resolves to Mallinckrodt, Clark, and David (2001) in *Drug Information Journal* rather than Bates (2010). Because adding an external `openalex_canonical_json` entry to `source_snapshot.json` was outside the allowed three-file edit scope, that DOI mismatch is documented here rather than encoded in `proof.json`.
