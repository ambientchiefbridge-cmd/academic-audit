# Audit Report: Delivering guideline-directed medical therapy for heart failure with reduced ejection fraction as an over-encapsulated polypill: rationale and protocol for the COMBO-HF-X pilot crossover randomised clinical trial.

- Work ID: `clin-pmc11950958`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2024-093663`
- PMCID: `PMC11950958`
- Journal: BMJ Open

## Target Work & Canonical Source Anchors

- `pmc_pmc11950958` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11950958&retmode=xml` (SHA-256: `e2aa385b4a0e3ac89b27f73a8756eb2a44d3d057b8f9b3525e71569eab15587c`)
- `ctgov_nct06029712` (`clinicaltrials_json`): the pilot's registration, `https://clinicaltrials.gov/api/v2/studies/NCT06029712` (SHA-256: `9e47e0f167087a80266bfb3c5b5ba03a68bab426083fa5025b9fabcd1806b8c6`)

The target is a protocol for the COMBO-HF-X pilot crossover randomised trial, which would give heart-failure patients a customised over-encapsulated polypill or individual tablets for guideline-directed medical therapy. The paper reports no trial results. The JATS metadata gives receipt on 2024-09-12, acceptance on 2025-02-24 and publication on 2025-03-21. The paper states that recruitment began in February 2024, that primary-outcome data collection ended in September 2024 and that all additional data collection ended in January 2025. The pilot registration NCT06029712 is the only registry record checked against this paper. The second registration cited in the text, NCT04633005, describes a different trial and was not audited here. The citation-integrity lookup returned HTTP 429 and did not complete.

## Audited Claims & Verbatim Quotes

The paper makes three checkable kinds of statement. First, the primary outcome is described as adherence to GDMT by pill count, averaged across drug classes. Second, the sample size is given as 20 participants (10 per arm) for 80% power, two-sided alpha 5%, a 20% absolute change and an SD of 30%, with 30 to 40 to be recruited under up to 50% dropout. Third, a worked example states that 20 of 30 pills gives an adherence ratio of 66%, and that 35 of 60 doses gives 58%. The verbatim locators for the primary outcome and the worked example are stored in `proof.json`.

## Deterministic Forensic Verification

Two checks were run and both were sealed. One reproduces (`REPRODUCED_CLEAN`). One fails (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).

| Check | Claim | Result |
|---|---|---|
| chk-1 | Registered primary outcome of NCT06029712 against the protocol's outcome wording | No divergence (`REPRODUCED_CLEAN`). The outcome token overlap is 0.5, so the match rests on the shared wording (pill count, averaged across classes), not on exact text. |
| chk-2 | Worked example, 20 of 30 printed as 66% | Printed 66%, nearest-rounded value 67% (66.67% exactly) (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). |

Rows run: two. Rows sealed: two. The table in the worked example is a single printed count, so no tertile or subgroup conservation check was run.

Rows near a threshold: the 35/60 example (58.33%) rounds to 58% under either nearest or truncated rounding, and so does not discriminate between conventions.

Computed by hand and not sealed: the mean of the printed example values (66, 66, 66, 58) is 64, which matches the printed 64%. The mean of the exact ratios (66.67, 66.67, 66.67, 58.33) is 64.58%, which would print as 65%.

Enrollment comparison: the registry records 35 enrolled participants (actual). This lies inside the protocol's 30 to 40 target. The paper reports no analyzed sample size, so no kernel comparison of analyzed N was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the worked-example counts (20, 30, 35, 60), the printed percentages (66, 58, 64), the protocol's sample-size inputs (80% power, two-sided alpha 5%, 20% absolute change, SD 30%) and the registry enrollment (35). Derived values are the exact ratios (66.67%, 58.33%), the exact mean (64.58%) and the sample-size calculations below. No value was read from a figure image.

For the worked example, the exact ratio 20/30 is 66.67%. Under nearest-whole-percent rounding the printed value would be 67%. The gap is 0.67 points, which is outside the 0.5-point half-unit used by the kernel. Under truncation the printed value would be 66%, so the discrepancy depends on the rounding rule. The paper does not state a rule.

Sample-size readings. The protocol does not state its formula, so I computed three readings of the printed inputs. A paired t-based calculation with 30% as the SD of the within-person difference gives power 0.807 at 20 participants, 0.785 at 19 and 0.760 at 18, so the printed 20 matches this reading. A normal-approximation paired calculation with the same 30% difference SD gives 17.66, or 18 participants. A normal-approximation calculation with 30% as the per-measurement SD (difference SD of 30% times the square root of 2) gives 35.3, or 36 participants. The paper describes 30% as the SD of repeated measurements within a person, which corresponds to the third reading and not the first. Because the formula is not stated, this is not a deterministic check and is not sealed.

Dropout. With 20 completers and up to 50% dropout, the recruitment requirement is 20 divided by 0.5, which is 40. The protocol's 30 to 40 range is not derived in the text, so the lower bound is a planning choice rather than a computed value.

Effect on the paper. The finding concerns a worked example of the scoring formula. The paper reports no outcome results, so the rounding issue does not change any reported result. The headline impact is recorded as `does_not_affect_headline`.

## Falsification Checks & Alternative Explanations

Rounding rule. The worked example would match if the paper truncated rather than rounded the ratios. The paper's own figures are consistent with that reading: 58.33% becomes 58%, 66.67% becomes 66%, and the mean of the printed values is 64%. The paper's figures are also consistent with a nearest-rounding reading, except for the 66% value. Because the paper states no rule, the rerun under truncation clears the arithmetic. Truncation is not a listed genuine non-finding, so the check remains sealed with this dependence recorded. A reader who takes truncation as the paper's convention should discount the finding.

Registry matching. The registry check reports outcome token overlap 0.5. The registered outcome is "Measured Adherence to GDMT by Pill Count", and the paper's outcome is adherence by pill count averaged across classes. The overlap is low because of wording, not because the outcome differs. The check reports no endpoint divergence.

Registry updates. The registry record was last updated on 2025-12-31, and its results were first posted on the same date. That is after the paper's receipt and publication dates. The kernel recorded the update as post-receipt and found no outcome divergence. No earlier snapshot of the registry record was available, so changes before 2025-12-31 were not compared.

Timing. The registry's first posting (2023-09-08) precedes the start date (2024-02-27), so the registration was prospective. The protocol was published after its primary-outcome data collection had ended. That timing is stated in the paper and was not a kernel check.

Other registration. The precheck flags for NCT04633005 concern a different trial named in the introduction. They were not evaluated as part of this paper's claims.

## Limitations & Scope of Verdict

This verdict covers the registry comparison for the primary outcome, and one worked example of percentage arithmetic. It does not cover any trial result, because the paper reports none. The sample-size calculation is not a deterministic check, because its formula is not stated. The visit schedule in Table 1 contains no counts or statistics. The supplement files were not opened. The citation-integrity lookup returned HTTP 429 and did not complete.

The single finding is a rounding issue in a worked example. It depends on a nearest-rounding convention that the paper does not state, and it does not affect any reported outcome. The verdict is scoped to that example and to the registry match, and it makes no statement about the trial's design, feasibility or outcomes.
