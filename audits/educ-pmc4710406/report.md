# Audit Report: Caution, Student Experience May Vary: Social Identities Impact a Student's Experience in Peer Discussions

- Work ID: `educ-pmc4710406`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-05-0108`
- PMCID: `PMC4710406`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4710406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4710406&retmode=xml` (SHA-256: `68fc01f89d104dc9dbdd74533c5abd117d383856c91de217f6ed0c5aad59c100`)

Eddy, Brownell, Thummaphan, Lan, and Wenderoth (2015) analyze student survey responses across three offerings of an introductory molecular, cellular, and developmental biology course (`n = 95` in term A, `n = 260` in term B, `n = 705` in term C). The paper conducts four observational studies using model selection and model averaging in R (`MuMIn`) across four outcomes: preferred discussion roles in Study I (`n = 297` complete cases from 313 responses in terms A and B), perceptions of groupmates limiting participation in Study II (`n = 278` open-ended; `n = 308` Likert-scale dominator prompt in terms A and B), classroom anxiety factors in Study III (`n = 623` complete cases in term C), and perceived value of peer discussions in Study IV (`n = 276` in terms A and B). The JATS XML record lists receipt on 2015-05-06, acceptance on 2015-09-14 (131-day turnaround), and publication on 2015-12-01. Supplemental tables (Tables 1 through 18) were also inspected from the PMC Open Access supplemental PDF (`supp_14.4.ar45_CombinedSupMats.pdf`) for cross-verification.

## Audited Claims & Verbatim Quotes

Methods define model-averaged coefficients and standard errors as the inferential basis across Studies I through IV:

> "summing the Akaike weights across all the models that include a particular explanatory variable. Model-selection analyses were implemented in R using the MuMIn package ( Barton, 2015 ). Even though one method may show that the models are statistically equivalent,"

> "model averaging ( Anderson, 2008 ; Garamszegi, 2011 ). Similar to any regression coefficient, model-averaged regression coefficients inform us of the magnitude of the effect of each predictor variable and, combined with their standard"

In Study IV (`Value of Peer Discussions`), the main text reports the following model-averaged estimates for the `gender x friend in group` interaction, `relative biology competency`, `female (no friend)`, and `term`:

> "However, this pattern disappeared when female students were working with at least one friend: females reported seeing equal value in peer discussions as their male peers (1.42 ± 0.248; p = 0.014). Conclusion Study 4. Both students’ experiences in their peer groups"

> "group function scale would increase the value of peer discussion by a little more than 1 SD. Relative biology competency demonstrated the inverse relationship: as competency increased, students saw less value in group work (-0.50 ± 0.140; p = 0.0004)."

> "these main effects, there was a significant interaction between gender and friend in group. Female students without a friend reported perceiving less value in peer discussions than their male peers (-1.05 ± 0.579; p = 0.068; Figure 4B ). However,"

> "less value in group work (-0.50 ± 0.140; p = 0.0004). In addition, there seems to be some term by term variation in the value of peer discussions (0.71 ± 0.293; p = 0.015). Figure 4. The impact of group function (A) and friend in group"

In Study III (`Comfort Being Oneself` and `Social Comparison Concern`) and Study II (`Dominator in Group` and open-ended responses), the main text reports:

> "such a small proportion of our sample (68 students or 5.8% of the students in the study). Overall, international students were more positive about their experiences in whole-class discussions, reporting 1.44 ± 0.485 ( p = 0.003) more positively, which is more than half an SD increase"

> "a significant interaction term between Asian-American and female status. In both contexts, Asian-American female students were more likely to report a lower level of comfort than Asian-American male students (-0.70 ± 0.293; p = 0.017), whereas there was no difference"

> "participation context led to international students responding similarly to white American students on this factor for whole-class discussions (β = 1.44 ± 0.485; p = 0.001). Conclusion Study III. In this study we explored whether students"

> "51% chance. Race/ethnicity/nationality also predicted student responses on this question. International students were 4.8 times more likely to report a dominator in their group than white American students (β = -1.48 ± 0.499; p = 0.00005). In addition,"

> "overall rate of reporting that groupmates limited participation was low; however, we found that relative biology competency impacted this rate relative to other concerns (β = -0.38 ± 0.182; p = 0.037; Supplemental Material Table 8). All else being equal, students"

## Deterministic Forensic Verification

Nine `nhst` checks were executed against `pmc_pmc4710406` using two-sided Wald `z = beta / SE` tests matching `MuMIn::model.avg` output:

1. `chk_study4_female_friend_nhst_drift` (`nhst`, `MINOR_NHST_DRIFT`): For Study IV `Female x Friend in group`, `beta = 1.42` and `SE = 0.248` produce `z = 5.725806` and two-sided `p = 1.03e-8` (absolute difference `0.0140` from reported `p = 0.014`, a 1.36-million-fold ratio). Supplemental Table 18 prints the identical tuple `1.42 ± 0.248` with `p = 0.014*`. Because both `1.03e-8` and `0.014` lie below `alpha = 0.05`, the `0.05` significance decision does not flip, though Supplemental Table 18 annotates `0.014*` (`< 0.05`) rather than `***` (`< 0.001`).
2. `chk_study4_rbc_clean` (`nhst`, `REPRODUCED_CLEAN`): `-0.50 / 0.140 = -3.571429`, `p = 0.000355` vs reported `0.0004` (`delta = 0.000045`).
3. `chk_study4_female_no_friend_clean` (`nhst`, `REPRODUCED_CLEAN`): `-1.05 / 0.579 = -1.813472`, `p = 0.06976` vs reported `0.068` (`delta = 0.00176`; Supplemental Table 18 prints `0.0684`).
4. `chk_study4_term_clean` (`nhst`, `REPRODUCED_CLEAN`): `0.71 / 0.293 = 2.423208`, `p = 0.01538` vs reported `0.015` (`delta = 0.00038`).
5. `chk_study3_comfort_intl_context_clean` (`nhst`, `REPRODUCED_CLEAN`): `1.44 / 0.485 = 2.969072`, `p = 0.00299` vs reported `0.003` (`delta = 0.00001`).
6. `chk_study3_comfort_asian_female_clean` (`nhst`, `REPRODUCED_CLEAN`): `-0.70 / 0.293 = -2.389078`, `p = 0.01689` vs reported `0.017` (`delta = 0.00011`).
7. `chk_study3_scc_intl_context_clean` (`nhst`, `REPRODUCED_CLEAN`): Using the main-text `1.44 ± 0.485` yields `p = 0.00299` vs reported `0.001` (`delta = 0.00199`, below the `0.005` kernel drift threshold). Cross-checking Supplemental Table 12 shows the actual Factor 2 (`Social Comparison Concern`) coefficient is `1.62 ± 0.502**` (`z = 3.227`, `p = 0.00125`), indicating `1.44 ± 0.485` was carried over from Factor 1 (`Comfort Being Oneself`).
8. `chk_study2_dominator_intl_clean` (`nhst`, `REPRODUCED_CLEAN`): `-1.48 / 0.499 = -2.965932` yields `p = 0.00302` vs reported `0.00005` (`delta = 0.00297`, below the `0.005` kernel drift threshold at `alpha = 0.05`, though a 60-fold ratio; Supplemental Table 8 marks this row `**` for `p < 0.01`).
9. `chk_study2_open_resp_rbc_clean` (`nhst`, `REPRODUCED_CLEAN`): `-0.38 / 0.182 = -2.087912`, `p = 0.03681` vs reported `0.037` (`delta = 0.00019`).

Inspection also identified three secondary cross-table transcription mismatches not classified as separate NHST kernel defects: in Study III (`Social Comparison Concern`), the text reports `1.27 ± 0.009` for relative biology competency where Supplemental Table 12 prints `1.27 ± 0.099***`; in Study I, Asian-American vs. white odds ratios for Leader and Collaborator vs. Listener are written as `2.3` and `2.4` where `exp(1.20) = 3.32` and `exp(1.13) = 3.10` in Supplemental Table 4; and in Study II open-ended coding, the seven prose category percentages sum to `109.5%` (`24.1 + 12.5 + 12.5 + 9.9 + 9.9 + 6.8 + 33.8`), whereas Supplemental Table 5 lists six mutually exclusive categories summing to `100.0%` (`24.1 + 12.5 + 12.6 + 9.9 + 7.1 + 33.8`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In `MuMIn` model averaging for Study IV (`n = 276`), two-sided p-values follow `p = 2 * Phi(-|beta| / SE)`. For `p = 0.014`, the exact critical quantile is `|z| = 2.45726`. At `beta = 1.42`, reproducing `p = 0.014` requires `SE = 1.42 / 2.45726 = 0.578`. Notably, the two constituent main effects in Supplemental Table 18 have `SE = 0.579` (`Female`) and `SE = 0.580` (`Friend in Group`), whereas `0.248` is less than half of either main-effect SE. In linear regression with two binary indicators and an interaction term, the interaction SE is typically equal to or larger than the constituent main-effect SEs, consistent with every other `Gender x Friend` interaction in the supplement (Supplemental Table 8: `0.467` and `0.500` vs interaction `0.890`; `0.293` and `0.308` vs `0.536`; Supplemental Table 15: `0.199` and `0.190` vs `0.271`; `0.159` and `0.156` vs `0.266`). Under the alternative counterfactual holding `SE = 0.248` fixed, reproducing `p = 0.014` would require `beta = 0.609` rather than `1.42`, which would halve the reported interaction magnitude plotted in Figure 4B (`~1.4` unit increase for female students with a friend).

## Falsification Checks & Alternative Explanations

We tested benign explanations for the Study IV `Female x Friend` discrepancy (`1.42 ± 0.248; p = 0.014`):

1. **T-distribution vs. normal z-distribution**: With `n = 276` and 10 predictors (`df_resid = 265`), `t = 5.725806` gives two-sided `p = 2.76e-8` (one-sided `1.38e-8`), still incompatible with `p = 0.014`.
2. **Rounding bounds**: Across worst-case 2- and 3-decimal rounding intervals (`beta` in `[1.415, 1.425]`, `SE` in `[0.2475, 0.2485]`), minimum `|z| = 5.6942` yields maximum two-sided `p = 1.24e-8` (and maximum `t(265)` `p = 3.24e-8`).
3. **Multiplicity correction or alternative test**: Methods declares no Bonferroni, Holm, or FDR p-value adjustment, and every other coefficient in Supplemental Table 18 (`Group Function`, `Comfort`, `RBC`, `Friend`, `Female`, `Class A`, `Asian`, `International`) reproduces unadjusted two-sided `z = beta / SE` directly. Even a 10-test Bonferroni correction of `1.03e-8` would be `1.03e-7`, not `0.014`.
4. **Full vs. conditional model averaging**: `MuMIn` outputs separate estimates and adjusted SEs under full and conditional averaging, and computes `Pr(>|z|)` directly from the reported estimate and adjusted SE in that same table row.

## Limitations & Scope of Verdict

This audit relies on the canonical JATS XML article (`PMC4710406`) and the publisher-hosted supplemental PDF (`supp_14.4.ar45_CombinedSupMats.pdf`). Raw student-level survey microdata and R scripts were not deposited, so individual AICc model fits, exact R `MuMIn` unrounded outputs, and the raw `n = 278` open-ended coding counts could not be re-executed. Because both the reported (`0.014`) and recomputed (`1.03e-8`) p-values for Study IV `Female x Friend` fall below `alpha = 0.05`, the confirmed finding establishes a severe numerical inconsistency (`MINOR_NHST_DRIFT`) in the reported `(beta, SE, p)` tuple rather than a reversal of the `alpha = 0.05` statistical significance conclusion.
