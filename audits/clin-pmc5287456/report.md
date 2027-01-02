# Audit Report: A Randomized Controlled Pilot Trial of Different Mobile Messaging Interventions for Problem Drinking Compared to Weekly Drink Tracking.

- Work ID: `clin-pmc5287456`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0167900`
- PMCID: `PMC5287456`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5287456` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5287456&retmode=xml` (SHA-256: `0c9c01eca6ceb4953346a46efccc312dc54da20ec7f579f66831d7c117f3eb5c`)
- `ctgov_nct01885312` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01885312` (SHA-256: `877a70f9e2b59ab99086172ac3d4336cc7dc95718a220ec2a40b878d3de7ef5a`)

The target is a 2017 PLoS ONE report of a pilot randomized trial of daily alcohol-reduction text messages (loss-framed, gain-framed, statically tailored and adaptively tailored) compared with a weekly self-tracking text control. The paper reports 152 active randomized participants at baseline and 145 at week 12, with 19 further participants in a non-alcohol-content group that is analysed descriptively. The registry record NCT01885312 lists two primary outcomes (days of heavy drinking and average drinks per week, both at 12 weeks) and was last updated on 2016-10-12. Both sources were read from the cached copies listed above. Supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 header and participant flow, the Discussion retention figure, and the Table 3 regression estimates and their footnotes. Verbatim quotes used by the kernel checks are:

- Participant flow (Results, Participants and Procedures): "The final randomized sample included 152 participants at baseline and 145 participants at week 12. Of the 19 participants force-randomized into the no-alcohol content group, 17 completed their week 12 assessment."
- Baseline count and exclusions: "176 completed the consent form and baseline assessment. 19 participants were force-randomized", and "the remaining 152 participants who completed the baseline assessment and were not withdrawn, seven were lost to contact prior to the week 12 assessment."
- Table 1 header: "Demographics ... Variable Answer N = 172%", with the gender row "Female 128 (74.9%)".
- Discussion (retention): "the remarkably high rate of participant retention from baseline to week 12 (94%)".
- Table 3 footnotes: "a N = 146. b N = 145."

Each quote above was located in the cached article XML by the verified quote tool and carries its XML path in the corresponding check.

## Deterministic Forensic Verification

Two kernel checks were run and sealed. One fails and is recorded as a finding with tier 2 (table arithmetic) and no effect on the headline findings. One reproduces.

1. `chk-t1-header-n-vs-flow` (claim_consistency, flow mode). The flow counts are 152 active participants and 19 NA participants, which sum to 171 (derived). The Table 1 header prints N = 172. The tolerance is exact for counts, so the mismatch is a difference of one. The verdict is CLAIM_CONSISTENCY_MISMATCH.
2. `chk-flow-19-157-176` (claim_consistency, flow mode). The Results give 19 force-randomized participants and 157 randomized ones, which sum to the printed 176. The verdict is REPRODUCED_CLEAN. Removing the five withdrawn participants leaves 171 (derived), which agrees with 152 + 19.

Hand-recomputed checks that passed (not kernel checks, recorded in the inventory): all 12 printed rate ratios equal exp(b) within the rounding of b (12 of 12 run, 12 passed); all 12 Poisson p values and all 4 OLS p values for consequences reproduce from the printed b and SE within rounding (16 of 16 run, 16 passed); the three printed intercepts for drinks, heavy days and days without drinking reproduce within rounding (3 of 3 run, 3 passed). Rows close to a threshold are listed here: the GF drinks p (printed 0.09; derived range 0.052 to 0.096), the LF days p (printed 0.08; derived range 0.080 to 0.094), the TA heavy-day p (printed 0.00; derived range 0.0013 to 0.0023).

Table 1 count blocks were tested by hand. The race block sums to 168, the plan block to 170 and the text-volume block to 170, and each printed percentage reproduces on its own block sum. The kernel could not bind these blocks, because they have three or four categories and the binding takes two operands, so they were not sealed. The gender row (128, 74.9%) reproduces on 171 but not on 172; a GRIM test at n = 172 passes, because a base of 171 is at most the printed n, so it is explained by unanswered items and not sealed.

Table 2 percentages (17.9, 34.6, 41.9, 46.7, 51.6 and 31.3) are printed without counts or group sizes. Each is reproduced by at least one whole-number base no larger than 145, so no test can fail on them. The group n values are not printed, so the n-weighted mean of the group baseline means could not be compared with the overall 24.9 (8.4).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The header mismatch changes by one participant under a single digit change (172 to 171), and the flow total would close on that change. No combination of the paper's stated counts gives 172: 152 + 19 = 171, 176 minus the five withdrawn participants = 171, and the paper states that the five were excluded from the final sample. The printed gender percentage reproduces on 171 (74.85%, derived) and not on 172 (74.42%, derived). This is consistent with the flow total rather than the header.

For the retention figure, the printed 94% is unsealed because the sentence states no base. It is reproduced by 162 of 172 (94.2%, derived), where 162 is the 145 active and 17 non-alcohol-group completers and 172 is the Table 1 header. On the flow totals it is not reproduced: 145 of 152 is 95.4% and 162 of 171 is 94.7% (derived). If the authors used 172 here, the header count carried into this sentence, but the paper does not say so.

The rounding sensitivity of the Table 3 checks is small. Each printed rate ratio is within the rounding interval of its printed b at two decimals, and each p value is within the interval derived from the printed b and SE at their printed decimals. Because the SEs are printed to two decimals, a half-unit change in an SE can move a p value by about 0.01 or more. The largest movement is for the LF heavy-day effect, whose derived p range is 0.043 to 0.060. That range straddles .05, so the printed p = 0.05 is consistent with both a significant and a non-significant decision at the rounding bounds. The other printed significance decisions at .05 do not change within the rounding bounds.


## Falsification Checks & Alternative Explanations

Benign alternatives were considered before sealing the header discrepancy. They were (a) that one of the five withdrawn participants is included in Table 1, and (b) that the gender row uses a base of 171. Alternative (a) contradicts the text, which says the five were excluded from the final sample. Alternative (b) explains the gender row but not the header, because the table note says all participants, including the non-alcohol group, are represented, and the flow gives 171 for them.

The text claims that could not be tested are listed here, with the reason for each:

- "p < .0001" for the TA heavy-day effect (Results). Table 3 prints p = 0.00 and SE = 0.23 for b = -0.72. The derived two-sided p is 0.0013 to 0.0023. The kernel has no inequality mode for regression p values, so the claim is reported and not sealed.
- The post-hoc F = 5.16, p = .024, and the partial correlation r = .49, p < .0001. Neither gives a denominator degrees of freedom in the paper, so the p values cannot be recomputed.
- 135 participants (79.9%) with one phone. The percentage reproduces on a base of 169 (79.88%), not on 171 (78.9%). No base is printed for this item.
- The abstract's statement that only the TA and GF groups differed from the control on drinking days. Table 3 prints p = 0.04 for the statically tailored group on days without drinking, which reproduces from b = 0.70 and SE = 0.34, and the Results say every group except LF increased days without drinking. The abstract leaves that group out. No kernel check compares a worded list of groups with a p value, so this is unsealed.
- The 64.4% who enrolled in a new program. The Results give the base as the total sample, and the Discussion gives it as participants who completed week 12. No count is printed, and no whole number out of 145, 152, 162, 171 or 172 gives 64.4% (derived).
- The 94% retention figure, for the reason given in the section above.
- The footnote N = 146 for the drinks column against 145 at week 12 in the text and in footnote b. The gap is one count, and the kernel's matched-claim tolerance accepts it, so no check fails.
- The registry comparison. The two registered primary outcomes match the reported heavy drinking days and weekly standard drinks. The registered secondary outcome "Goal Commitment" is not reported. "Days without drinking", which the paper calls a secondary outcome, is not in the registry lists. These are outcome-list observations read by hand, not a conflict in a reported primary result.

Table 1 percentage blocks that could be skipped (race, plan, text volume, and gender) are explained by unanswered items. The paper prints no block totals and does not state that the data are complete, so the shortfalls are not sealed.

## Limitations & Scope of Verdict

The verdict covers the article XML and the ClinicalTrials.gov record retrieved for this audit. Supplementary files, including the S1 Fig IRB approval figure, were not retrieved. The registry record is the current version, and no archived pre-completion snapshot was obtained, so changes made before the 2016 registry updates could not be compared.

Only the printed statistics were recomputed. No individual-level data were available, so the Table 2 means and SDs, the per-group n values and the weighted means could not be tested. The kernel's binding rules do not accept worded or multi-category count blocks, so several Table 1 blocks were checked by hand and not sealed. The inequality form of the reported p values could not be tested with the available kernel modes.

The sealed finding is a difference of one participant in a table header. It does not affect the regression estimates, which reproduce within rounding. The verdict is FINDING_CONFIRMED with headline impact recorded as does_not_affect_headline.
