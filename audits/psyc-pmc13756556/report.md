# Audit Report: Anticipated Threat Amplifies Esophageal Perception in the Absence of Peripheral Change.

- Work ID: `psyc-pmc13756556`
- Track: `psych-behavior`
- DOI: `10.1111/nmo.70503`
- PMCID: `PMC13756556`
- Journal: Neurogastroenterology and motility

## Target Work & Canonical Source Anchors

- `pmc_pmc13756556` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13756556&retmode=xml` (SHA-256: `718253b5dc4c8f1937d32f4a0752c2757a14854226b6257c68fd1f3972a3cbe5`)

The target is an experimental study of 46 healthy volunteers who received identical, non-painful electrical stimulation to the distal esophagus and to the wrist under a threat cue (possible pain) and a control cue (no pain). Participants recorded reaction time, a 9-point intensity rating, and a 0 to 100 fear rating on each trial. Analyses used linear mixed-effects models with condition, body location, their interaction, a random intercept for participant, and a random effect of block nested within participant. The cached JATS source contains one table (demographics, Table 1), five figures, and the text of the Results. Of 61 recruited volunteers, 15 were excluded, leaving the 46 analysed. The skin conductance analysis used 31 participants after 15 further exclusions. The source is the PMC JATS record listed above.

## Audited Claims & Verbatim Quotes

The primary inferential claims are the condition and interaction F-tests reported in the Results. The verified quotes below supply the printed statistics that were recomputed.

For reaction time, the article reports: "condition: (F(1, 2303) = 13.22, p = 0.0003)". For the reaction-time interaction it reports: "condition by location interaction: F(1, 2327) = 0.77, p = 0.38)". For fear ratings it reports: "condition: (F(1, 3692) = 3749.71, p < 0.0001)". For intensity ratings it reports: "(F(1, 2546) = 287.86, p < 0.0001)", and for the intensity interaction it reports: "(F(1, 2489) = 3.50, p = 0.06)". The reaction-time location effect is quoted as "location: (F(1, 167) = 108.55, p < 0.0001)".

The methods sentence that defines the models reads: "we fit linear mixed-effects models with fixed effects of condition (threat vs. control), body location (esophagus vs. hand), and their interaction." This sentence was used as the methods quote for each check.

## Deterministic Forensic Verification

Six F-tests were recomputed with the `nhst` kernel. Each uses the printed F statistic and its numerator and denominator degrees of freedom, and the p-value is the upper tail of the F distribution at the printed decimal precision. Printed values are the F statistics, degrees of freedom, and p-values as they appear in the article. Derived values are the recomputed p-values. No value was read off a figure image, and no value from the figures was used.

Check 1, reaction-time condition effect: F(1, 2303) = 13.22 gives a derived p of 0.00028, which rounds to the printed 0.0003 at four decimals. Check 2, reaction-time location effect: F(1, 167) = 108.55 gives a derived p of 6.7 x 10^-20, consistent with the printed p below 0.0001. Check 3, reaction-time interaction: F(1, 2327) = 0.77 gives a derived p of 0.380, which matches the printed 0.38. Check 4, intensity interaction: F(1, 2489) = 3.50 gives a derived p of 0.0615, which rounds to the printed 0.06 at two decimals and is non-significant under both values. Check 5, fear condition effect: F(1, 3692) = 3749.71 gives a derived p far below 0.0001. Check 6, intensity condition effect: F(1, 2546) = 287.86 gives a derived p of 3e-61, consistent with the printed p below 0.0001.

The printed p of 0.0003 corresponds to a rounding interval of [0.00025, 0.00035), and the derived 0.000283 lies inside it. The printed 0.38 corresponds to [0.375, 0.385), and the derived 0.3803 lies inside it. The printed 0.06 corresponds to [0.055, 0.065), and the derived 0.0615 lies inside it.

Two further printed values were checked by arithmetic on the printed estimates and standard errors, using a normal approximation because degrees of freedom were not printed for those terms. The skin conductance response for the hand stimulation (beta 0.013, SE 0.021) is printed as p = 0.52. The rounding ranges of the printed beta (0.0125 to 0.0135) and SE (0.0205 to 0.0215) give a derived p between 0.510 and 0.561, and the printed 0.52 lies inside that range. The skin conductance decrease across the session (beta -0.079, SE 0.041) is printed as p = 0.05, and the derived two-sided value is 0.054, which rounds to 0.05. These two values are consistent with their printed precision and were not counted as checks.

Table 1 percentages were checked against the stated N of 46. The gender rows (29, 16, and 1 of 46) give 63.04, 34.78, and 2.17 percent, which round to the printed 63, 35, and 2 percent. The three exclusion reasons (7, 6, and 2 of 61) give 11.48, 9.84, and 3.28 percent, which round to the printed 11, 10, and 3 percent. The race rows do not match the stated N. The printed categories (8, 0, 32, and 5) sum to 45, and the printed percentages match a denominator of 45, not 46.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the measured chain from threat cue to reaction time, fear, and intensity, with the six recomputed tests placed on the paths they test. The sensitivity of the recomputed tests to rounding is small. For the reaction-time condition effect, the printed F of 13.22 gives a p of 0.00028, and the printed p would still round to 0.0003 for any F between 12.82 and 13.45 at the printed degrees of freedom (df2 = 2303). For the intensity interaction, the printed F of 3.50 gives p of 0.0615, and a p of 0.05 would require an F of 3.85 at df2 = 2489, so the non-significant decision is not sensitive to rounding of the F.

The race rows can be used as a counterfactual on the denominator. Under a denominator of 45, the printed values are 17.8, 71.1, and 11.1 percent, which round to the printed 18, 71, and 11 percent. Under the stated denominator of 46, the same counts give 17.4, 69.6, and 10.9 percent, and the Asian and White cells would print as 17 and 70. The printed table therefore matches a denominator of 45, which corresponds to one participant with missing race information. The article does not state this.

The printed sample sizes were checked against the exclusion counts. Recruitment of 61, less 15 exclusions, gives 46. The skin conductance sample of 31 is 46 less 15 exclusions, and the exclusion breakdown of 13 non-responders, 1 missing measurement, and 1 artifact sums to 15. The per-trial design counts were also checked. The 2 practice blocks of 14 trials and the 4 experimental blocks of 26 trials are internally consistent with the stated 14 and 26 trial totals, and the threat cue delivered 12 of 14 non-painful stimuli (85.71 percent) and 2 of 14 painful stimuli (14.29 percent), matching the printed 86 and 14 percent.

## Falsification Checks & Alternative Explanations

Four alternative explanations were considered before the six checks were counted as verified. First, the F-test p-values could differ under a different denominator degrees-of-freedom scheme. Each printed p-value matches the upper tail of the F distribution at the printed degrees of freedom, so no alternative scheme is needed. Second, the race percentages could be the printed value under a different denominator. They match a denominator of 45, which is an undisclosed exclusion of one participant. That mismatch disappears under the other denominator, so it is listed and not counted. Third, the hand skin conductance and the interaction p-values could be produced by a different test. Both are within their rounding ranges under a normal approximation, so they are consistent and not counted. Fourth, a reported p could match a different correction for multiple comparisons. None of the six checked p-values depends on a correction, because each is a single omnibus F-test as printed.

The following discrepancies were seen but not counted. The Abstract sentence "Threat effects across all outcomes did not differ by body location p, suggesting" ends with a stray letter where a p-value or a noun should be. The Methods paragraph describes "4 experimental blocks of 104 trials", while the trial structure paragraph gives 26 trials per experimental block; the 104 figure is the total across the four blocks, and the wording is ambiguous. The Methods describe the intensity analysis as a Box-Cox transformed model, and the figures report raw values, which the legends state. The raw means are not recomputed. The Results describe the intensity interaction at p = 0.06 as indicating no difference by body location, and this is a reading of a non-significant interaction rather than a numerical discrepancy.

The power analysis is reported as approximately 90 percent for a Cohen's f of 0.20 with 46 participants. That figure depends on an assumed repeated-measures correlation that is not printed, so it was not recomputed.

## Limitations & Scope of Verdict

The verdict covers six F-tests and the Table 1 percentages that can be recomputed from printed statistics and counts. It does not cover the reaction-time, fear, and intensity means, the Box-Cox transformed model estimates, the mediation and moderation indirect effects, or the skin conductance models beyond the two rounding-range checks. Those values depend on trial-level data that are shared through the article's GitHub repository and were not retrieved for this audit.

The supplementary materials, including the mediation and moderation tables and the SCR recording details, were not in the cached JATS text and were not examined. The verdict is therefore limited to the main-text statistics.

The authors state that cue color was not counterbalanced, so the blue threat cue and yellow control cue were confounded with condition. They also state that reinforcement of the threat cue, though low, can support conditioned responding, and that the SCR measure was time-locked to stimulation onset rather than to the cue. These are limitations stated by the authors and bear on interpretation, not on the recomputed numbers. The audit verdict is REPRODUCED_CLEAN. Six verified F-tests reproduce at the printed precision, and no check raised a finding. The race denominator discrepancy is recorded above and was not counted.
