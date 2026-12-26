# Audit Report: Semantic inhibition impairment in college students with depressive states as evidenced by EEG and pupillometry during the Hayling task

- Work ID: `educ-pmc11480467`
- DOI: `10.1038/s41598-024-75511-0`
- PMCID: `PMC11480467`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

The target is a 2024 report of a Hayling-type sentence-completion task in which participants completed sentences either with a word that fits the context (INIT) or with a word that agrees in gender and number but does not fit (INHIB). The study compares a depressed group (DEP) with a control group (CTL) on error percentage, response time, frontal and parieto-occipital ERP components (N450 and a late positivity), source estimates and pupil dilation. The source is the PubMed Central JATS XML record (`pmc_pmc11480467`), retrieved from the NCBI efetch endpoint with SHA-256 `6f257262cc06415d6664329500957005ef22772084462f2bd461ddd8a4b9335f`.

The paper states that 50 participants were recruited (24 CTL and 26 DEP). The EEG section reports that four participants were discarded, "being the final sample formed with 21 participants in the CTL group and 25 in the DEP group", which is 46. The eye-tracking section reports that six participants were discarded for device failure, leaving 22 CTL and 22 DEP, which is 44. The sample used for the behavioural analysis is not stated. Supplementary Tables S2 and S3 were not downloaded and were not retrieved. The examined material is the participant description, the inferential statistics in the text, and Tables 1 and 2.

## Audited Claims & Verbatim Quotes

The Methods state: "The participants aged 18–26 years, with a mean age for the depressive group of 23.55 years (SD = 7.50), while the control group had a mean age of 20.21 years (SD = 3.97)."

The Results state: "The ANOVA on the percentage of errors showed significant main effects of Group (F (1, 47) = 6.72, p < 0.01; η2 = 0.125)" and "a main effect of Condition (F (1, 47) = 11.53, p < 0.001; η2 = 0.197)". The N450 analysis states: "the interaction Group by Condition did not reach significance (F (1, 45) = 1.62, p = 0.208; η2 = 0.034)". The within-group tests are given "for both CTL (t (24) = -5.309, p < 0.0001; η2 = 0.232) and DEP (t (21) = -3.68; p < 0.01, η2 = 0.092) participants". The parieto-occipital analysis states: "neither the main effect of Group (F (1, 45) = 1,21, p = 0.27) nor the Group x Condition interaction (F(1,45) = 0.25, p = 0.61) produced any significant effect."

The Methods name the model: "a Condition x Group mixed ANOVA was performed, followed by Tukey post-hoc tests when necessary."

## Deterministic Forensic Verification

The audit ran 31 checks: 23 on test statistics, 6 on the Table 1 means and 2 on the age distribution. Eighteen are sealed as findings and 13 reproduce.

**Degrees of freedom in the EEG analyses (11 findings, tier 2).** With 46 participants in two groups, the error degrees of freedom are 44, and no two-group t-test, pooled or Welch, can exceed 44. The paper prints 45 for seven F tests: N450 condition (39.71), N450 group (4.87), N450 interaction (1.62), the 600–800 ms condition effect (32.58), group by hemisphere (4.079), parieto-occipital condition (73.56) and parieto-occipital interaction (0.25). It prints 44.9 and 44.8 for the two hemisphere t-tests. A within-group test on 21 CTL participants has 20 degrees of freedom, and the paper prints 24. A within-group test on 25 DEP participants has 24, and the paper prints 21. The between-group t(44) = -2.479 does match 46 participants.

**Age spread (2 findings, tier 2).** For values between 18 and 26, the largest possible standard deviation is 3.76 for 26 people with mean 23.55, and 3.66 for 24 people with mean 20.21. The paper prints 7.50 and 3.97.

**p values (3 findings on their own, 2 more inside the tests above).** F(1, 47) = 6.72 gives p = 0.01267, and the printed limit is p < 0.01 (tier 2). F(1, 47) = 11.53 gives p = 0.00140, and the printed limit is p < 0.001 (tier 2). t(43.5) = -1.452 gives p = 0.1537, printed 0.153 (tier 3). Two of the F tests with 45 degrees of freedom also have a p value that does not reproduce: F = 1.62 gives 0.2096, printed 0.208, and F = 0.25 gives 0.6195, printed 0.61.

**Table 1 means (2 findings, tier 3).** Scale totals are whole numbers, so the mean of 24 people is a whole number divided by 24. The CTL means for BDI (3.87) and anhedonia (51.70) cannot be reached: the nearest values are 3.88 and 51.71. The other four means in Table 1 reproduce.

The parieto-occipital group effect is printed as F (1, 45) = 1,21 with a comma as the decimal mark, so it cannot be bound as a numeric input. It is recorded here without a sealed check. Its recomputed p is 0.277, printed 0.27, and its degrees of freedom have the same mismatch as the other tests in that section.

The 13 checks that reproduce are the t values for age, BDI, rumination and anhedonia, the between-group N450 test, the error-rate interaction, the two reaction-time F tests, the pupil-dilation group effect (F(1, 42) matches the 44 eye-tracking participants), and four Table 1 means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed EEG degrees of freedom agree with each other if 47 participants were analysed: 47 minus 2 is 45, and the paired tests imply groups of 25 and 22, which also sum to 47. That sample differs from the stated 21 CTL and 25 DEP, and a CTL group of 25 is larger than the 24 controls recruited. The paper does not show which figures are correct. Using the stated sample leaves every decision unchanged: at 44 degrees of freedom the N450 group effect has p = 0.033 and the group by hemisphere interaction has p = 0.0495, and the paired tests stay below their printed limits.

Several of the last-digit differences fit one pattern, in which digits were cut off and not rounded. Cutting gives 0.61 from 0.6195, 0.153 from 0.1537, 0.27 from 0.277, 3.87 from 3.875 and 51.70 from 51.708. The N450 interaction fits only if F was close to 1.625, where p is 0.2089. This is a possible explanation, and the printed values still differ from the correctly rounded ones.

For the two error-rate F tests, no error degrees of freedom from 41 to 50 bring p below the printed limit. Half of each p value would be below it (0.0063 and 0.0007), but an F test is not one-sided and the paper states no one-sided test.

For age, the DEP value is out of reach for any group size. Ages recorded with decimals up to 26.99 would raise the limit to about 4.5 for DEP. The same reading would raise the CTL limit to about 3.96, just under the printed 3.97, so the CTL finding is the narrower of the two. The paper gives no other age range.

## Falsification Checks & Alternative Explanations

Further exclusions cannot explain the EEG findings on the F tests, the hemisphere t-tests or the CTL test, because they would lower the degrees of freedom and the printed values are higher. For the DEP test, the paper reports 22 DEP participants only for eye tracking, and no text applies that subset to the N450. A Tukey adjustment can only raise a p value, so it cannot explain a printed value that is too small. Each F test has one numerator degree of freedom, so no sphericity correction applies.

For the Table 1 means, 24 controls is confirmed by the text and by t(48). No smaller control group from 5 to 24 fits all three CTL means.

Some items remain open. The behavioural F tests have 47 error degrees of freedom, which needs 49 participants, and the age test has 41, which needs 43; the paper does not state the sample for either. The rumination t of 13.49 matches the unequal-variance formula applied to Table 1 (13.50) and not the pooled formula (13.20), although its printed 48 degrees of freedom are the pooled ones; p stays below 0.0001 in both cases.

The paper does not state the sample size of each correlation. At 46 participants, r = 0.402 gives p = 0.0056 (printed p < 0.005), r = -0.373 gives 0.0107 (printed p < 0.01) and r = 0.302 gives 0.0414 (printed p < 0.04). At 48 to 50 participants all three limits hold, so these are inconclusive. The paper also does not say whether r = 0.91 and r = 0.71 use the whole sample or one group; both p values hold for the whole sample.

## Limitations & Scope of Verdict

The verdict covers the numbers printed in the JATS text and its two tables. Participant-level data were not available, so the ANOVA models, the source estimates and the pupil-dilation models could not be rerun. Supplementary Tables S2 and S3 were not retrieved. Table 2 prints only means and standard deviations, so its cells were not tested.

The verdict is FINDING_CONFIRMED on 18 of 31 checks. None changes a decision at alpha 0.05, so all are rated as not affecting the headline. The degrees-of-freedom findings show that the stated and analysed EEG samples differ, and this audit cannot tell which one is right. It makes no judgment on the choice of analysis or on the interpretation in the Discussion.
