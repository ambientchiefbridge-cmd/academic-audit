# Audit Report: CAVE-Onc: Graph-constrained agentic validation for cross-domain contradictions in CDISC oncology submissions

- Work ID: `psyc-pmc13475866`
- Track: `psych-behavior` (as scaffolded)
- PMCID: `PMC13475866`

## Target Work & Canonical Source Anchors

- `pmc_pmc13475866` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13475866&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The paper describes CAVE-Onc, a validation engine for CDISC SDTM oncology datasets. It combines 111 SHACL shapes (85 ported from CORE rules, 8 RECIST 1.1 derivation shapes and 18 archetype-specific SHACL-SPARQL shapes) with a LangGraph agent for the RECIST Table 7 decision matrix. Evaluation uses 20 injected contradiction archetypes, two real Project Data Sphere oncology trials (325 and 227 subjects), a 52-subject clean reference set and a three-expert rating panel. The cached JATS XML contains the article text, six tables, and editorial and reviewer material that follows the article. The reviewer material was read but was not used as evidence for any check. The cached source lists two supplements, and neither was in the cache. The article's data and code repository and its OSF pre-registration were not downloaded.

## Audited Claims & Verbatim Quotes

1. Port success: "85/122 rules (69.7%) ported with zero expressiveness compromise". Sealed as a substantive check (`chk-port-success-85-of-122`), passing.
2. Port-kind split: "De Morgan expansion (50/85, 58.8%), polarity flip (30/85, 35.3%), no change (5/85, 5.9%)". Sealed as `chk-port-kind-partition`, passing.
3. Synta invariant: "held in 760/815 (93%) of Synta visits (the 55 exceptions ...)". Sealed as `chk-sld-invariant-synta`, passing.
4. Track B detection: CAVE 20/20, CORE 8/20, Pinnacle 21 FDA 6/20, L1-only 19/20, with exact 95% intervals. Recomputed by hand; see the examination inventory.
5. McNemar p values (0.002 and below 0.001) and the overhead ratio of 1.06. Recomputed by hand.

## Deterministic Forensic Verification

Substantive checks run as contingency checks on printed counts with printed percentages: 3. Passed: 3. Failed: 0. Each passes at the printed precision.

Recomputed by hand, without a kernel mode:

- Exact 95% intervals, all four configurations. Each printed bound matches at one decimal. Full-precision values: CAVE 20/20 lower 83.16; CORE 8/20 from 19.12 to 63.95 (63.946); Pinnacle 21 FDA 6/20 from 11.89 to 54.28 (54.279); L1-only 19/20 from 75.13 to 99.87 (99.874).
- McNemar exact two-sided p values: 10 discordant pairs in one direction gives 0.00195 (printed 0.002); 12 gives 0.00049 and 14 gives 0.00012 (both below 0.001, as printed).
- Fleiss kappa: a rating pattern consistent with the printed Table 5 gives kappa = 0.7054 (printed 0.705). Individual ratings are not printed, so this shows consistency only.
- Runtime: 110.032 + 0.025 = 110.057 s, and 110.057 / 103.390 = 1.0645, which rounds to the printed 1.06.
- Speedup: 48.6 / 1.4 = 34.71 (printed 34.7).
- Track B counts: CAVE misses 0 of the 20, CORE detects 8 so CAVE-only is 12, and the FDA engine detects 6 so its misses are 14. Each is consistent with the printed McNemar statements.
- Sums: 85 + 8 + 18 = 111 shapes; 85 + 37 = 122 rules; 31 + 6 = 37; 50 + 30 + 5 = 85; 74 + 5 + 4 + 2 = 85; 5,108 + 591 + 104 = 5,803; 343 + 598 = 941.

Rows checked by contingency: 3. Passed: 3. Sealed failures: 0. The rows above recomputed by hand were also checked against the printed values and all reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The three sealed rows reproduce at their printed precision, so no counterfactual value is needed for a verdict. The derived values are: 85/122 = 69.67%; 50/85 = 58.82%, 30/85 = 35.29% and 5/85 = 5.88%; 760/815 = 93.25%. Each rounds to the printed value, with no slack needed.

The unresolved subject count is the one item that could change a reported figure. If the Track B benchmark contains 6 subjects, the replicate sizes (918, 2,142 and 4,896) are multiples of 6, and the per-subject runtime would be 25 / 6 = 4.2 ms. If it contains 8, the replicate sizes 918 and 2,142 are not multiples of 8 and would need an unstated base. The paper does not say which base applies, so the two readings are reported and neither is sealed.

Values printed: every count and percentage quoted above. Values derived: the fractions, the intervals and p values recomputed, and the kappa under the stated rating pattern. Values read off a figure image: none. The figure files were not examined.

## Falsification Checks & Alternative Explanations

- Port success and port-kind percentages: the percentages are computed from the printed denominators 122 and 85. No other denominator is stated for these percentages. Under the paper's stated counts, the partitions sum exactly, so no rule is unaccounted for.
- Track B intervals: the paper does not name the interval method. The exact Clopper-Pearson method reproduces all four printed intervals at one decimal. Only the exact method was tested.
- McNemar p values: the paper does not name an exact or asymptotic form. The exact form reproduces the printed values at three decimals. The asymptotic form with continuity correction gives a different value for 10 discordant pairs in one direction (chi-square 8.1, p about 0.004), so the exact form is the one that reproduces the printed 0.002.
- Fleiss kappa: the per-rater ratings are not printed. The kappa reproduces under one rating pattern that the printed counts and text allow. Other patterns with the same unanimity counts could give a different kappa, so this is reported as consistency, not recomputation.
- Clean-data flags: the paper states 3 flags for A03 after hardening and 4 flags in total. The fourth flag's source is not named. This is not sealed because the paper does not say which shape produced it.
- Subject count: the Track A note describes the RECIST injection data as 6 subjects, and the runtime and scaling text describe 8. The paper does not say whether these are the same set, so the conflict is reported, not sealed.
- Directional and qualitative claims (for example that the SHACL approach is "more maintainable") are reported but have no kernel mode.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML, its six tables and its prose. It does not cover the supplementary tables S1 to S12 and figures S1 and S2, the benchmark repository, the OSF pre-registration, or the LLM transcripts, none of which are in the cached source or were retrieved. The per-archetype adjudications, the bootstrap intervals and the LLM agreement matrix therefore were not checked. The scaling fits, the E1 false-positive rates and the CORE rule recall values rest on data that are not printed, so they are marked untested.

The verdict is REPRODUCED_CLEAN. Three substantive checks pass at printed precision, which meets the two-check minimum. No kernel check fails. Two items are left unsealed: the subject count for the benchmark, and the source of the fourth clean-data flag. The paper's engineering claims, such as the runtime speedup and the maintainability comparison, are reproduced from printed figures only where stated above. They are not evaluated as engineering results.
