# Audit Report: The impact of reward and punishment on skill learning depends on task demands.

- Work ID: `appl-pmc5081526`
- Track: `applied-econ`
- DOI: `10.1038/srep36056`
- PMCID: `PMC5081526`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

The target is a 2016 article on reward and punishment in two skill-learning tasks: a serial reaction time task (SRTT), which measures sequence learning, and a force-tracking task (FTT), which measures motor learning. The Figure 1 caption states that seventy-two participants were divided between the two tasks, with reward, punishment or control feedback within each task, which gives 36 per task. Sequence knowledge was probed early and late in training and again after one hour, one to two days and thirty days. The article prints no tables. Its statistics appear in the Results text and in the captions of Figures 2 and 3. The canonical sources are:

- `pmc_pmc5081526` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5081526&retmode=xml` (SHA-256: `303ba18d8cd2ffdcd40080c0eb2224a3b54a714553f983e561ba22634012fb2b`)
- `ctgov_nct00001360` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00001360` (SHA-256: `91970e0e739a2b4d8d6385c7e59f843703f25b495d063eba409e9ef04172fb07`)

The registry record is linked in the metadata, but it holds no statistics and was not used for any check.

## Audited Claims & Verbatim Quotes

The audited claims are the reported test statistics (F and t values, their degrees of freedom and their p-values) in the Results text and in the Figure 2 and Figure 3 captions, together with the abstract's headline dissociation. Each sealed check carries its verbatim source quote in the proof file. The abstract states that punishment improved serial reaction time task performance and impaired force-tracking task performance, and that neither reward nor punishment benefited retention. The dissociation is tested only through the inferential statistics the paper reports, because the underlying means and tracking errors are not printed. Retention claims are tested through the sequence-retention statistics, and the force-tracking retention contrast is left open.

## Deterministic Forensic Verification

Twenty-nine unique statistics were extracted: ten F tests and nineteen t tests. Two of the t tests appear only in the Figure 2 caption. Twenty-eight are sealed: five kernel findings and twenty-three reproduced. One, the force-tracking retention contrast t(35) = 9.030, is not sealed, because its degrees-of-freedom check needs a sample size of 30, which is a sum of three printed counts and cannot be bound with the two-operand schema. The kernel recomputes the two-tailed p-value from the printed statistic and degrees of freedom, using the printed decimals of the statistic and of the p-value. The five findings are listed below. Each has the verdict MINOR_NHST_DRIFT, and none changes a significance decision at alpha 0.05.

| Check | Test and location | Printed p | Recomputed p | Tier |
|---|---|---|---|---|
| chk-1 | Reward pre-to-post change, FTT: t(11) = 4.250 | p < 0.001 | 0.00137 | tier3 |
| chk-2 | Punishment versus control, FTT: t(35) = 1.206 | p = 0.241 | 0.236 | tier3 |
| chk-3 | Reward versus control, FTT: t(35) = 1.688 | p = 0.106 | 0.100 | tier3 |
| chk-4 | Group by block, FTT: F(10,165) = 1.186 | p = 0.156 | 0.304 | tier2 |
| chk-5 | Reward versus control, SRTT reaction time (Figure 2 caption): t(22) = 3.730 | p < 0.001 | 0.00116 | tier3 |

The twenty-three reproduced checks cover the three-way SRTT interaction, the SRTT early-probe and training contrasts, the Block and Group main effects in both tasks, the sequence-retention effects in both tasks, the FTT time-point and probe interactions, the FTT pre-to-post contrasts, and the two SRTT caption contrasts that are not significant after correction. The precheck scanner had flagged nine unique statistics. With their printed decimals supplied, five of them are the findings above and four reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-2 and chk-3, the printed p-values match the two-tailed p-values for t = 1.206 and t = 1.688 at 22 degrees of freedom, which are 0.241 and 0.106. At 22 degrees of freedom, the comparison of two groups of twelve, the printed values reproduce, and at the reported 35 degrees of freedom they do not. This points to the reported degrees of freedom, not to the printed p-values, as the source of the gap. The article does not name the test, so this cannot be confirmed from the text.

For chk-1 and chk-5, the printed bound of "p < 0.001" is reached only at 13 or more degrees of freedom for chk-1 (reported: 11) and at 25 or more for chk-5 (reported: 22). The recomputed values at the reported degrees of freedom, 0.00137 and 0.00116, sit just above 0.001. For chk-4, the printed p of 0.156 would require an F value of about 1.47 at 10 and 165 degrees of freedom, while the printed F of 1.186 gives 0.304. The conclusion in the text that feedback had no effect on learning rate in the FTT holds under both values.

Rounding of the printed statistic does not account for the gaps. The kernel's interval for each statistic, which spans its printed last decimal, is at most about 0.0007 wide in these findings, and in none of the five does it reach the printed p-value.

## Falsification Checks & Alternative Explanations

The benign explanations considered were rounding of the statistic, a different degrees-of-freedom convention, a one-tailed test, a sphericity correction, a Bonferroni-adjusted threshold, and a typographical slip. Rounding is ruled out for all five findings, as described above. A one-tailed p would fall below 0.001 for chk-1 (0.0007) and chk-5 (0.0006), but the other t tests reported beside them, such as t(11) = 2.292 with p = 0.043 and t(22) = 2.199 with p = 0.039, reproduce only as two-tailed, so this does not excuse them. For chk-4, a Huynh-Feldt correction was tested by scaling both degrees of freedom by every epsilon from 0.1 to 1. The p-value stays between 0.29 and 0.33 and never reaches 0.156. The degrees-of-freedom convention explains chk-2 and chk-3, and no simple convention explains chk-1, chk-4 or chk-5. Figure 2 states a Bonferroni-adjusted threshold of 0.05/3, about 0.0167, for three comparisons. The reported p = 0.039 for punishment versus control is described as not significant under that threshold, which is consistent with the recomputed value of 0.0387 and is reproduced as chk-27 at the ordinary alpha of 0.05. The corrected decision is not separately recomputed. A typographical slip in the printed degrees of freedom is the most likely explanation for chk-2 and chk-3, but the kernel cannot separate it from a test variant the paper does not describe.

Several text-level points were checked and not sealed. The same statistic, F(2,33) = 5.370, is described in the text as a three-way interaction and in the Figure 2 caption as a Group by Time-point interaction. The same statistic, t(22) = 2.884, is reported for two different contrasts, with p < 0.01 and p < 0.012, and both reproduce. The text says the control group gained more sequence knowledge than the reward group, while the Figure 2 caption says the reward group showed less sequence learning after training, so the direction of the same contrast is described in two ways. The SRTT Block effect is reported with 33 error degrees of freedom, but a six-level within-subject factor with 36 participants has 165; its p-value reproduces, so the question is limited to the degrees of freedom. The force-tracking retention exclusions are stated as five participants, but the three reported counts (10, 9 and 11) sum to 30, which leaves six of 36 excluded; the F(1,27) degrees of freedom agree with 30 remaining. The Methods state that a Huynh-Feldt correction was applied where sphericity was violated, but every degree of freedom is printed as a whole number, so the correction cannot be confirmed from the printed values. The force-tracking trial is 14 seconds long in the Methods and 12 seconds followed by a 2-second break in the Figure 1 caption. The two may describe the same 14-second cycle, so this is not sealed.

## Limitations & Scope of Verdict

The verdict covers only the statistics the article reports in its text and figure captions. Individual data, means, standard errors and trial-level performance are not printed, so the behavioural dissociation itself could not be recomputed. The supplementary material, which contains a trial-by-trial description of the force-tracking task, and the figure images were not retrieved. The Discussion's mechanistic accounts, such as motor noise and cerebellar learning, are not testable from the printed values. Group sizes and some degrees of freedom are inferred from the text: the twelve per group in the force-tracking task comes from the one-sample degrees of freedom of 11, not from a printed count.

The verdict is FINDING_CONFIRMED. Five statistics carry kernel findings, with printed p-values that differ from the recomputed values by amounts too small to change any significance decision and none of which bears on the headline dissociation. Eight further items are listed as inconclusive or untested, including the unsealed retention contrast, and are not scored against the article.
