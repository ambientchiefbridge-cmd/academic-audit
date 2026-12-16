# Visibility, synchrony and perceived body location

## Target Work & Canonical Source Anchors

Salomon and colleagues, Cognition 166 (2017), 174–183, DOI 10.1016/j.cognition.2017.05.028, report four experiments about multisensory cues and bodily experience. I used the [journal article hosted by the Noël lab](https://noel-lab.org/wp-content/uploads/2024/05/salomon_cognition.pdf). Its first page gives the requested DOI and journal pagination. The article is distinct from the earlier bioRxiv manuscript. PDF pages 4–7 correspond to journal pages 177–180. The snapshot records the hash of the entire article.

The audit asks whether the printed statistics, degrees of freedom and probability statements agree. It also distinguishes the overall effect of seeing the stimulus from the effect of synchronizing it with touch. Those comparisons address different questions.

## Audited Claims & Verbatim Quotes

Section 2.3 describes “repeated measures ANOVA” for two questions. The first measures identification with a virtual body. The second asks where touch seems to originate. Visibility and synchrony are both varied within participants. For the second question, the right column of page 179 gives “F(1,19) = 0.2, p = 0.87” for visibility. The figure printed beside the probability for partial eta squared is 0.001.

The surrounding rows concern synchrony and its interaction with visibility. Confusing those rows would change the interpretation. The eleventh comparison checks the central point of the fitted peripersonal boundary on page 180, where the article gives “t(20) = 2.452, p = 0.024”. The proof records each numerical passage and links it to the corresponding method.

## Deterministic Forensic Verification

I computed the upper tail of the F distribution with the two printed degrees of freedom. For a t statistic I doubled the upper tail at its absolute value. I retained the less-than signs in the first two experiments. I also allowed half a unit at the final printed digit of each statistic and of each probability given as an equality.

In Experiment 1, the direction test and the two looming-slope tests all give probabilities below 0.0001. The direction test in Experiment 2 is below 0.001. For Experiment 3, in order of synchrony, visibility and interaction, the self-identification tests give 0.00008956, 0.010411 and 0.013527. The illusory-touch tests give 0.0001022, 0.659777 and 0.002411. Only the middle probability in this second group fails the precision check. Experiment 4 gives 0.023517, which rounds to 0.024. Screening flags for 0.014, 0.002 and 0.024 thus resolve at the printed precision.

![The range compatible with the printed F statistic and the separate reported probability](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

If the underlying F rounded to 0.2, its value could range from 0.15 to 0.25. The corresponding probabilities range from approximately 0.623 to 0.703. Even the nearest endpoint falls well below 0.865, the lower rounding boundary for 0.87. At the displayed statistic the difference is about 0.2102 probability units.

Alternatively, an F near 0.0275 would yield a probability near 0.87. For one numerator degree of freedom the usual partial eta squared is F divided by F plus 19. That gives about 0.00145 under the alternative and 0.01042 at the printed statistic. The alternative fits both accompanying rounded values. Original output would establish which entry needs correction. Both possibilities leave the visibility comparison above the decision threshold.

## Falsification Checks & Alternative Explanations

The article describes one-tailed, Holm-adjusted Wilcoxon follow-ups when interactions occur. The disputed value belongs to the preceding omnibus F analysis. Applying an adjustment intended for the follow-ups would mix different tests. The visible and invisible paired comparisons require ranks, ties and the adjustment family for independent verification. The audit leaves those comparisons open.

Some effect sizes also merit clarification. The same conventional conversion gives about 0.298 and 0.557 for F values 8.08 and 23.89, printed with effect sizes 0.29 and 0.55. Truncation could produce both. For the location contrast the usual paired-test conversion gives about 0.231 against a reported 0.198. Alternative denominators and the underlying model output require inspection. These are separate from the tail-probability calculation.

## Limitations & Scope of Verdict

The findings leave the headline interpretation unchanged on the checked evidence. The mismatch concerns the average effect of visibility on illusory touch. The synchrony and interaction tests retain their reported significance, as does the fitted location contrast. The omnibus results alone cannot establish the response within invisible trials.

The paper reports 98 starting participants across four experiments. Fitted observations and starting counts cannot be equated without exclusion records. Trial rejection rules on page 177 include several awareness criteria, while one passage on page 179 describes only seeing the stimulus. The different percentages need a common denominator before comparison. I did not reconstruct trial selection, individual curves, Bayesian analyses or the supplementary controls. No verified participant-level data or analysis script entered this audit.
