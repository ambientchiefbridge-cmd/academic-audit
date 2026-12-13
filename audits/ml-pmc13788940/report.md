# Audit Report: Concomitant infective endocarditis in vertebral osteomyelitis and other spinal infections: a retrospective cohort study.

- Work ID: `ml-pmc13788940`
- Track: `ml-compbio`
- DOI: `10.5194/jbji-11-715-2026`
- PMCID: `PMC13788940`
- Journal: Journal of bone and joint infection

## Target Work & Canonical Source Anchors

This is a retrospective cohort study that used the MIMIC-IV version 3.1 electronic health record database to describe infective endocarditis (IE) recorded by diagnosis codes in 1002 adults hospitalized with vertebral osteomyelitis or other spinal infection. The canonical source is the PMC JATS XML record listed below. Its cached copy matches the recorded SHA-256 hash.

- `pmc_pmc13788940` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13788940&retmode=xml` (SHA-256: `cc6bbc994be124a08ac1e0368ace7ddd44cbd403f83eabb44fe2a57aef2417b1`)

The recomputable material is in the four printed tables. Table 1 gives IE proportions under four cohort definitions. Table 2 gives unadjusted characteristics by IE status, with n = 97 for IE and n = 905 for no IE. Table 3 gives the prespecified adjusted microbiologic model, and Table 4 gives the secondary model that adds septic pulmonary emboli. The primary cohort has 1002 patients and 97 coded IE cases.

Each value in this report is labelled as printed (it appears in the article text or a table), derived (computed here from printed counts or printed odds ratios), or read off a figure image. No value was read off a figure image. Figure 1 (cohort flow) was not used. Supplementary tables S3 to S8 are cited in the text but were not in the cached source, so no value from them is used in any check.

## Audited Claims & Verbatim Quotes

The audit covered these claims. Each quotation below is the verified source locator text used for the corresponding check.

1. Coded IE proportion in the primary cohort. Printed: "In this primary cohort, the proportion of patients with concomitant clinically recognized IE defined by the strict ICD code set was 9.68 % (97 of 1002)."
2. Subgroup percentages in Table 2. Printed counts are used with printed denominators n = 97 and n = 905. Quoted text: "Typical IE organisms were more common in the IE group, including Staphylococcus aureus (37.1 % versus 16.2 %)."
3. Adjusted odds ratios in Tables 3 and 4, with 95 % confidence intervals. Quoted text includes "Enterococcus spp. (adjusted OR 3.35, 95 % CI 1.30-8.68)", "Streptococcus spp. (OR 5.25, 95 % CI 2.53-10.90)", "repeated same-group positive blood cultures (OR 4.03, 95 % CI 2.17-7.51)", "association with Staphylococcus aureus was not significant (OR 1.47, 95 % CI 0.77-2.82)", and "adjusted OR 9.47, 95 % CI 3.89-23.07".

The methods statement used for the contingency checks is "Categorical variables were summarized as counts and percentages". The methods statement used for the ratio checks is that odds ratios and 95 % confidence intervals were obtained by exponentiating the regression coefficients and their confidence limits.

## Deterministic Forensic Verification

Seven checks were run and each reproduced at the printed precision. Two are contingency checks and five are log-scale confidence interval midpoint checks. All numbers below were computed in this audit.

- chk-1 (`contingency`): rows [97, 905], [81, 836] and [70, 591] with reported row totals 1002, 917 and 661, plus four printed proportions. The row sums match all three reported totals. The proportions recompute as 97/1002 = 9.6806 percent (printed 9.68), 104/1002 = 10.3792 percent (printed 10.38), 81/917 = 8.8332 percent (printed 8.83) and 70/661 = 10.5900 percent (printed 10.59). Verdict: REPRODUCED_CLEAN. The 81, 836, 70 and 591 counts are printed in Table 2, and the totals are printed in Table 1. The row sums are therefore derived from two printed tables.
- chk-2 (`contingency`): 13 characteristics by IE status, giving 26 printed percentages with denominators 97 and 905. Every printed percentage matches the exact count divided by its denominator at one decimal place. Verdict: REPRODUCED_CLEAN. The percentages are derived from printed counts and denominators.
- chk-3 (`table_ratio_and_subgroup`, Table 3 Enterococcus spp., printed OR 3.35, CI 1.30 to 8.68): the geometric midpoint of the printed limits is 3.3592, a difference of +0.0092 from the printed OR. Allowing half-unit rounding on each printed value, the midpoint lies in [3.3517, 3.3666] and the OR in [3.345, 3.355]. The ranges overlap. Verdict: REPRODUCED_CLEAN.
- chk-4 (Table 3 Streptococcus spp., OR 5.25, CI 2.53 to 10.90): midpoint 5.2514, difference +0.0014. Ranges overlap. Verdict: REPRODUCED_CLEAN.
- chk-5 (Table 3 repeated same-group positive blood cultures, OR 4.03, CI 2.17 to 7.51): midpoint 4.0369, difference +0.0069. Ranges overlap. Verdict: REPRODUCED_CLEAN.
- chk-6 (Table 3 Staphylococcus aureus, OR 1.47, CI 0.77 to 2.82): midpoint 1.4736, difference +0.0036. Ranges overlap. Verdict: REPRODUCED_CLEAN. The interval includes 1, which is consistent with the printed non-significance.
- chk-7 (Table 4 septic pulmonary emboli, OR 9.47, CI 3.89 to 23.07): midpoint 9.4732, difference +0.0032. Ranges overlap. Verdict: REPRODUCED_CLEAN.

The ratio checks test only whether the printed odds ratio and its limits are arithmetically consistent on the log scale. They do not test the model, the coding, or any p-value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path from printed counts and odds ratios to the seven checks. No change to any printed number is needed for the checks to pass.

As a sensitivity reference, one fewer IE case in the primary cohort would give 96/1002 = 9.58 percent, not the printed 9.68 percent. Each single case in the primary cohort therefore moves the proportion by about 0.100 percentage points, so the printed value is specific to the count of 97 at this denominator.

For the Enterococcus spp. odds ratio, the printed value 3.35 lies 0.0092 below the geometric midpoint of its printed limits. That gap is smaller than the rounding envelope of the midpoint, so the printed triple is consistent. For the other four ratio checks, the gap between printed odds ratio and midpoint is also within the rounding envelope.

Some values in the text are not in any check. Length-of-stay proportions of 53.6 percent and 32.3 percent for 14 days or more, and 38.1 percent and 16.8 percent for 21 days or more, are not printed as counts. Integer counts over the printed denominators 97 and 905 would produce them (for example 52/97 = 53.6 percent and 292/905 = 32.3 percent), but the counts were not printed, so these figures were not checked.

## Falsification Checks & Alternative Explanations

Each printed percentage in Tables 1 and 2 lies within the half-unit rounding interval of its exact value computed from the printed count and denominator. No alternative denominator was needed, because the printed denominators already reproduce every printed value. The totals in Table 1 also reconcile with the IE and no-IE counts in Table 2 for the primary, strict vertebral osteomyelitis, and ICD-10-only cohorts. This is consistent with the printed cohort sizes and is not evidence about how the cohorts were built.

The ratio checks can detect an internal arithmetic inconsistency between a printed estimate and its printed limits. They cannot detect an error that changes the estimate and both limits together, such as a different reference category or a different covariate set. Alternative explanations for the adjusted associations, including differential diagnostic evaluation and the authors' stated use of diagnosis codes, are outside what these checks test.

Several printed values were not counted as findings. The Enterococcus spp. odds ratio in Table 3 sits 0.0092 below the geometric midpoint of its printed limits, which is inside the rounding envelope. The post hoc odds ratios reported in the text (for example 3.68 with interval 2.26 to 5.97 and 6.46 with interval 3.18 to 13.12) were not added to the checks, because their supporting table, Table S3 Panel C, is not in the cached source. The text's length-of-stay percentages noted above are also not counted.

No printed p-value was available in the main text for the adjusted models; the p-values are in Table S3 and Table S4. The significance decisions in the text were compared only against the printed confidence intervals. For the Staphylococcus aureus odds ratio, the interval includes 1, and for the other four odds ratios the interval excludes 1, which matches the text.

## Limitations & Scope of Verdict

The verdict covers seven arithmetic checks on printed tables and printed odds ratios: two contingency checks and five log-scale midpoint checks. It does not cover a reanalysis of MIMIC-IV, because individual-level data were not available to this audit and cannot be redistributed. It also does not cover the supplementary tables S3 to S8, the sensitivity analyses that depend on them, or Figure 1, which was not read.

The verdict does not assess the coded-IE definition, the choice of covariates, the single-centre setting, or the interpretation of septic pulmonary emboli as an embolic and endovascular marker. These are described by the authors as limitations, and this audit does not change that description. The result is a statement about printed arithmetic only. It is not a statement about the study's validity, its clinical relevance, or the causal reading of the associations.
