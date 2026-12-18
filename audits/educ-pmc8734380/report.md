# Audit Report: Science Identity among Latinx Students in the Biomedical Sciences: The Role of a Critical Race Theory-Informed Undergraduate Research Experience

- Work ID: `educ-pmc8734380`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-06-0124`
- PMCID: `PMC8734380`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

Two numerical inconsistencies appear in the reported statistical analyses of Camacho et al. (2021), while the primary senior-year omnibus ANOVA F-tests and career-intention contrasts reproduce cleanly. Published in *CBE-Life Sciences Education* (volume 20, article 23, Summer 2021; online release June 1, 2021) by seven California State University, Northridge (CSUN; ROR `https://ror.org/005f5hv41`) authors led by Tissyana C. Camacho (`0000-0002-4229-5199`) and senior author Crist Khachikian (`0000-0003-3024-3727`), under Monitoring Editor Graham F. Hatfull (`contrib-type="editor"`, confirmed not a co-author and cited in 0 of 71 references), the study compares graduating senior Latinx biomedical undergraduates (N = 102) across three groups: 2-year BUILD PODER participants (BP, n = 42), mentored non-BUILD PODER peers (NonBP+M, n = 21), and unmentored non-BUILD PODER peers (NonBP-M, n = 39).

All deterministic checks anchor to the canonical Europe PMC / NCBI JATS XML (`pmc_pmc8734380`, SHA-256 `ffbb1403a3e9c5883e122ad608e97a4394b18d784d962ce84d7efea987abaf04`). Supporting inspection covered the 10-page publisher archival PDF (`PMC8734380.1.pdf`), the 4-page supplemental file (`cbe-20-ar23-s001.pdf`), Figure 1 (`cbe-20-ar23-g001.jpg`), Figure 2 (`cbe-20-ar23-g002.jpg`), OpenAlex work `W3158172640` (providing verified ORCIDs for all seven co-authors and zero retraction notices), Crossref updates (`update-to: None`), PubMed `PMID 33938764` (`RL5 GM118975`, `TL4 GM118977`, and `UL1 GM118976` under `NIGMS NIH HHS`), and NIH RePORTER records matching BUILD PODER II at CSUN (PIs Chavira, Khachikian, and Saetermoe).

Prior-audit context in `priority_profile.json` lists two confirmed same-journal findings in *CBE-Life Sciences Education*, `educ-pmc11235102` (Busch et al., 2024; `CLAIM_CONSISTENCY_MISMATCH` and `UNDECLARED_SUBSET_DEPENDENCE`) and `educ-pmc11974520` (Limeri, 2025; `UNDECLARED_SUBSET_DEPENDENCE`), alongside six clean audits sharing NIGMS funding (`clean_links`) and seven unaudited related articles sharing co-authors or team links (`educ-pmc12124812`, `educ-pmc13166146`, `educ-pmc13472190`, `educ-pmc12574686`, `educ-pmc9355493`, `psyc-pmc12644310`, and `psyc-pmc13533419`). Both prior *CBE-Life Sciences Education* findings arose from deposited R analysis scripts filtering subsets or swapping correlation indices in raw data, whereas Camacho et al. (2021) deposited no raw survey microdata or analysis scripts, and its discrepancies appear directly in the published degrees of freedom and pairwise p-value.

## Audited Claims & Verbatim Quotes

In Method -> Participants (`/pmc-articleset/article/body/sec[2]/sec[1]/p`), the study fixes group sizes and aggregate age:

> A total of 102 college seniors (79 women, 23 men) who self-identified as Latinx participated in the current survey study. All participants were currently enrolled at CSUN, a large public 4-year university in Southern California. The participants completed an exit survey based on their designations as graduating seniors in majors related to the biomedical sciences. The graduating seniors were, on average, 23.44 years old (SD = 2.10). Seventy-eight percent received a federal Pell Grant (a standard proxy for low-income status), and 83.3% reported being the first in their immediate families to attend college (i.e., first-generation college students). Within the 102 participants, we examined three student groups: 1) students who spent at least 2 years in BUILD PODER (a faculty-mentored research experience, n = 42), 2) students not in BUILD PODER who reported having a faculty mentor (n = 21), and 3) students not in BUILD PODER who reported no faculty mentorship (n = 39).

Table 2 (`/pmc-articleset/article/body/sec[3]/table-wrap[2]`) tabulates group demographics:

> TABLE 2. Demographics by student group BP NonBP+M NonBP–M N 42 21 39 M age (SD) 24.21 (3.03) 23.00 (0.78) 22.85 (0.63) % Pell Grant recipients 76% 81% 80% % first-generation students 81% 95% 80% % Female 79% 81% 74%

Analysis Strategy (`/pmc-articleset/article/body/sec[2]/sec[4]/p`) specifies SPSS one-way ANOVAs and Bonferroni post hoc tests:

> Data were analyzed in SPSS using one-way analyses of variances (ANOVA) using eta-squared (η2) to measure effect sizes. Each ANOVA model included Bonferroni correction post hoc tests to examine significant mean differences among the three student groups (corrected to an alpha level of 0.05 in SPSS).

Results -> Preliminary Analyses (`/pmc-articleset/article/body/sec[3]/sec[1]/p[2]`) reports the baseline Freshman Survey ANOVA:

> Responses to items investigating science (social) identity in the Freshman Survey were analyzed to account for the possibility of initial differences in science (social) identity. All participants in the comparison groups (NonBP+M and NonBP–M) had the Freshman Survey data, as that was a criterion for inclusion in the study. Of the 42 BUILD PODER participants, 20 had the Freshman Survey data (as they began as first-time first-year students). A comparison of the three groups through a one-way ANOVA revealed that no significant differences were found in science social-identity as first-time first-year students, F(2, 74) = 0.83, p = 0.441, η2 = 0.02 (see Figure 1).

Results -> Science Social-Identity (`/pmc-articleset/article/body/sec[3]/sec[3]/p[1]`) reports senior means, SEs, and post hoc Bonferroni p-values:

> At the end of college, a statistically significant difference in science social-identity emerged among the three groups as determined by a one-way ANOVA, F(2, 99) = 9.30, p < 0.001, η2 = 0.16. Post hoc tests using the Bonferroni correction revealed that students in the BP group (M = 2.99, SE = 0.12) reported a significantly greater science social-identity than students in the NonBP–M group (M = 2.31, SE = 0.12, p < 0.001), but not students in the NonBP+M group (M = 2.81, SE = 0.15, p = 1.00). Additionally, a statistically significant difference emerged between the non-BUILD PODER groups. Students in the NonBP+M group reported greater social science identity than students in the NonBP–M group (p = 0.004; see Figure 1).

Results -> Science Personal-Identity (`/pmc-articleset/article/body/sec[3]/sec[2]/p`) and Science Career Intention (`/pmc-articleset/article/body/sec[3]/sec[4]/p`) report the remaining primary outcomes (`F(2, 99) = 23.06, p < 0.001, η2 = 0.32` and `F(2, 99) = 17.02, p < 0.001, η2 = 0.26`).

## Deterministic Forensic Verification

Nine anchored checks in `proof.json` test the published ANOVA models, pairwise comparisons, transfer t-tests, demographic subgroup conservation, psychometric reliability bounds, and editorial chronology. Two checks establish discrepancies (`DF_SAMPLE_SIZE_MISMATCH` and `CLAIM_CONSISTENCY_MISMATCH`), while seven return `REPRODUCED_CLEAN`.

In `c1_first_year_anova_df` (`nhst`), adding the 20 BP participants with Freshman Survey data to the complete NonBP+M (n = 21) and NonBP-M (n = 39) comparison cohorts yields N = 80 students entering college. A three-group one-way ANOVA on N = 80 has denominator degrees of freedom df2 = 80 - 3 = 77. The published analysis reports F(2, 74) = 0.83, p = 0.441 (`recomputed_p = 0.440067`), corresponding to N = 77 analyzed observations and leaving 3 participants omitted without explanation (`implied_undeclared_df_delta = 3.0`).

In `c2_social_identity_posthoc_mismatch` (`claim_consistency`, mode `interaction`), comparing independent senior Science Social-Identity estimates for NonBP+M (M = 2.81, SE = 0.15, n = 21) and NonBP-M (M = 2.31, SE = 0.12, n = 39) yields an unadjusted normal z-statistic of `(2.81 - 2.31) / sqrt(0.15^2 + 0.12^2) = 2.6029` and two-sided `p = 0.00924`, above the reported `p = 0.004` (`tol = 0.0005`). Under the article's actual SPSS one-way ANOVA model (F(2, 99) = 9.30, implying `MS_within = 0.5211`), the Student t-statistic on df = 99 is `2.5590` (unadjusted two-sided `p = 0.01201`), which after the SPSS Bonferroni multiplier of 3 equals `p = 0.03604`.

All seven clean checks pass exact bounds. Senior omnibus F-tests (`c3_personal_identity_anova`: `F(2, 99) = 23.06`, `p = 6.0e-9`; `c4_social_identity_anova`: `F(2, 99) = 9.30`, `p = 0.000199`; `c5_career_intention_anova`: `F(2, 99) = 17.02`, `p = 4.4e-7`) match df2 = 102 - 3 = 99 and `< 0.001` bounds. Within-BP comparisons between transfer (n = 22) and non-transfer (n = 20) trainees match `df = 40` and reported p-values (`t = -0.03, p = 0.976`; `t = -0.34, p = 0.736`; and `c6_transfer_career_t_test`: `t(40) = -1.66, p = 0.106` inside `[0.10373, 0.10575] +/- 0.0005`). In `c7_age_subgroup_conservation` (`table_ratio_and_subgroup`), subgroup means and SDs in Table 2 reconstruct pooled `M = 23.441` (reported `23.44`) and feasible pooled SD `[2.0965, 2.1073]` (reported `2.10`). Three-item Cronbach's alphas (`0.93`, `0.67`, `0.78`; `c8_social_identity_cronbach_senior`) satisfy `[0, 1]` bounds, and editorial chronology (`c9_editorial_timeline_clean`, 2019-07-09 to 2021-03-04, 604 days) shows zero timeline anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the senior Science Social-Identity ANOVA (`c2`), enumerating all `[+-0.005]` rounding corners of group means, group SEs, and F(2, 99) = 9.30 yields unadjusted pooled `p_raw` in `[0.0102, 0.0141]` and SPSS Bonferroni `p` in `[0.0305, 0.0422]` (`MS_within` anchored by `F = 9.30`, `eta2 = 0.16`), or `[0.0305, 0.0668]` when propagating reported `SE`s (`p_bonf = 0.0462` at central values). Notice that `p_raw / 3 = 0.01201 / 3 = 0.00400`, matching the printed `p = 0.004` to three decimals (or reflecting a missing decimal zero from `0.04`). Figure 1 (`cbe-20-ar23-g001.jpg`) further marks the NonBP+M vs NonBP-M bracket with two asterisks (p < 0.01), even though even unadjusted `p_raw >= 0.0102` exceeds `0.01`.

Because SPSS's exact `MS_within = 0.5211` produces Bonferroni `p = 0.0360 < 0.05` (and `[0.0305, 0.0422]` stays below the `0.05` threshold declared in Analysis Strategy), the directional conclusion that mentored non-BUILD PODER students exceed unmentored peers in social identity at `alpha = 0.05` holds under the model ANOVA, though reported `SE` intervals alone widen to `0.0668`. All primary BUILD PODER comparisons on personal identity and career intention remain `< 0.001` across all rounding corners (`p_bonf <= 0.0009`).

## Falsification Checks & Alternative Explanations

Full-text inspection of the JATS XML, 10-page PDF, Table 2 footnotes, Figure 1-2 captions, and 4-page supplement (`cbe-20-ar23-s001.pdf`) found no mention of 3 students lacking Freshman Survey responses (`F(2, 74)` vs expected `df2 = 77`). An item-level skipped question in the Freshman Survey could explain N = 77 complete baseline cases out of 80, but without disclosure this remains an undeclared 3-case df shortfall; pixel digitization of Figure 1's First-Year bars (`2.733`, `2.517`, `2.448`; SEs `~0.16-0.19`) reproduces `F ~ 0.64-0.72` and `eta2 ~ 0.017-0.019`, confirming the baseline null contrast itself is insensitive to the 3 cases.

For `c2_social_identity_posthoc_mismatch`, alternative post hoc tests were evaluated at `N = (42, 21, 39)` and reported moments: Tukey HSD gives `0.032` (`[0.0273, 0.0573]`), Games-Howell gives `0.0329`, Tamhane T2 gives `0.0371`, Welch unadjusted `t(44.25)` gives `0.01253`, and even the unadjusted normal z-test lower bound reaches only `0.00924` (worst-case rounding corner `0.00586`). No standard equal- or unequal-variance test produces `p = 0.004` or `p < 0.01`. Notice all other five Bonferroni pairwise p-values across the three ANOVAs match SPSS Bonferroni (`NonBP+M` vs `NonBP-M` Personal-Identity: `0.436` printed vs `0.4349` from `F = 23.06`; Career-Intention: `1.00` printed vs `1.00`; BP contrasts all `< 0.001`).

Pixel measurements of Figure 1 and Figure 2 match every published senior mean within `0.01` (`2.991`, `2.810`, `2.310`; `4.259`, `3.060`, `2.621`; `4.452`, `3.241`, `3.028`) and upper error bars match `SE` within `~0.02` (`1 px`). Table 2 counts (`n = 42, 21, 39`) reconstruct female totals cleanly (`33 + 17 + 29 = 79 / 102`), whereas NonBP-M (`n = 39`) prints `80%` for both Pell Grant and first-generation proportions even though `31 / 39 = 79.49%` rounds to `79%` and `32 / 39 = 82.05%` rounds to `82%` (overall first-generation `83.3% = 85 / 102` leaves `85 - 34 - 20 = 31` in NonBP-M, a 0.51 percentage-point discrepancy on both NonBP-M rows). All 25 PMID-linked references show zero retractions in PubMed, and all 34 reference DOIs resolve cleanly in Crossref with matching author surnames and zero retraction updates.

## Limitations & Scope of Verdict

Participant-level Qualtrics survey responses, HERI CIRP Freshman Survey records, and SPSS output logs were not deposited publicly, preventing raw-data refitting of the baseline N = 77 vs 80 discrepancy (`c1`) and exact unrounded variance inspection (`c2`). Under the published JATS XML, archival PDF figures, and supplemental files, `c1` (`DF_SAMPLE_SIZE_MISMATCH`) and `c2` (`CLAIM_CONSISTENCY_MISMATCH`) establish localized reporting discrepancies in the baseline df and one secondary senior post hoc comparison while leaving the headline senior-year findings intact, yielding verdict `FINDING_CONFIRMED`, severity `tier2_table_arithmetic`, and headline impact `does_not_affect_headline`.

## Audit Attribution & License

Audited by `antigravity-hourly` under `CC0-1.0` (audit data) and `Apache-2.0` (audit code).
