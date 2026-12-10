# Forensic Audit Report: clin-pmc11441658

## Target Work & Canonical Source Anchors

This audit examines "LOTUS: Protocol for a double-blind placebo controlled randomized trial of hemp-derived cannabidiol for the treatment of cannabis use disorder" by L Cinnamon Bidwell, Renee Martin-Willett, Samantha N Melendez, Luiza Rosa, and Angela D Bryan in PLoS ONE (2024; DOI: 10.1371/journal.pone.0308262; PMCID: PMC11441658; received 2024-07-10, accepted 2024-07-12, published 2024-09-30; editor Vanessa Carels). Canonical sources include the NCBI PMC JATS XML (SHA-256: 87c68547b149a84fe08f75eadae8bb07e24307c4cb121f876aefc8d92814463f), ClinicalTrials.gov record NCT06107062 (SHA-256: 026c89c3b80645928bbd5a468e6a57fd89d32965d503a99e8b83700761257aa3), and OpenAlex metadata for cited DOIs. Funding is disclosed from NIDA R01DA059234 and NIAAA F31AA029632, and authors declare no competing interests.

Cross-audit links record L Cinnamon Bidwell, Angela D Bryan, and the University of Colorado Boulder on clin-pmc12066606, and PLoS ONE on clin-pmc5884496, psyc-pmc12857977, psyc-pmc13422854, and psyc-pmc7790395. These links guided priority screening only and imply no error in PMC11441658.

## Audited Claims & Verbatim Quotes

The Data Availability note states: "This protocol manuscript does not contain data." Table 1 lists inclusion and exclusion criteria rather than participant counts. In Power analyses, the protocol specifies: "Thus, we will recruit a total of 55 per medication group (n = 165) with a target of n = 150 complete participants." Aims 1 and 2 test 400 mg/day broad-spectrum CBD, 400 mg/day full-spectrum CBD, and placebo over eight weeks on THC use (self-report and HPLC-MS-MS biomarkers), CUD symptoms (CUDIT-R), and withdrawal symptoms (MWC).

Four verbatim DOI references were anchored: Ref. 1 (Volkow et al. 2014, 10.1056/NEJMra1402309), Ref. 2 (Bidwell et al. 2018, 10.1016/j.abrep.2018.08.004), Ref. 3 (Raber et al. 2015, 10.2131/jts.40.797), and Ref. 5 (Al-Zouabi et al. 2018, 10.2147/SAR.S135252).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Automated screening confirmed zero empirical statistical tables, confidence intervals, or NHST tests. The planned allocation check (protocol_arm_allocation_margin) confirmed 55 + 55 + 55 = 165 exactly. Comparison against NCT06107062 (RECRUITING; first submitted 2023-10-12; actual start 2024-07-26) verified alignment on double-blind parallel design, estimated enrollment of 165, and all four 8-week primary outcomes (self-reported cannabis use, metabolite biomarkers, CUDIT score, and MWC withdrawal score). Out of 36 DOI references, 34 were checked against OpenAlex with zero mismatches; all four anchored citation checks achieved title Jaccard 1.0.

## Counterfactual Mechanism & Sensitivity Analysis

Under a three-arm equal-allocation trial, any arm-size discrepancy would violate 3 x 55 = 165 or diverge from NCT06107062 enrollment. Anticipating 10% attrition from 165 yields 148.5 expected completers, matching the protocol's rounded target of 150 complete participants. Every anchored bibliographic check is sensitive to DOI transposition or title drift and reproduced cleanly.

## Falsification Checks & Alternative Explanations

Full-text review confirmed that the 16-week total study timeline reflects post-treatment telehealth visits at Weeks 12 and 16 rather than a conflict with the registered 8-week primary outcome timeframe. A minor arithmetic slip inside the registry's intervention description ("7.8mg THC (3.4mg BID)") lies outside primary endpoints and represents no endpoint divergence.

## Limitations & Scope of Verdict

Because PMC11441658 is a pre-results protocol, this clean verdict covers only protocol sample arithmetic, NCT06107062 concordance, disclosures, and audited reference DOIs. Trial efficacy outcomes cannot be audited until recruitment ends and results are published.

Disclosure: Audited under antigravity-batch50; report text is released under CC0-1.0 and supporting verification code under Apache-2.0.
