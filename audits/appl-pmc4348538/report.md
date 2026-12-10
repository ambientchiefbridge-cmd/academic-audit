# Audit Report: appl-pmc4348538

## Target Work & Canonical Source Anchors

This audit examines Fleming et al. (2015), "Risk factors for men's lifetime perpetration of physical violence against intimate partners: results from the international men and gender equality survey (IMAGES) in eight countries," in PLoS ONE (DOI 10.1371/journal.pone.0118639, PMCID PMC4348538). Verification used the cached PMC JATS XML (SHA-256 prefix 61ac46805906) and OpenAlex canonical JSON for 27 of 28 DOI-bearing references.

Cross-audit metadata links co-author Ruti Levtov to clin-pmc5884496 and PLoS ONE to clin-pmc5884496, psyc-pmc12857977, psyc-pmc13422854, and psyc-pmc7790395. These links informed triage only; every verdict derives solely from PMC4348538.

## Audited Claims & Verbatim Quotes

In the bibliography, ref[42] prints: "42 Cohan M . Adolescent heterosexual males talk about the role of male peer groups in the sexual decision making . Sex Cult . 2009 ; 13 : 152 - 177 . 10.4103/0972-5229.58541 20040813 PMC2823097", cited in Discussion paragraph 5. Reference 68 prints: "68 Solórzano I , Abaunza H , Molina C . Evaluación de impacto de la campaña contra las mujeres un desastre que los hombres si podemos evitar... Managua, Nicaragua : CANTERA ; 2000 10.1111/cobi.12122".

Control anchors include Results paragraph 1 ("Of the 7,806 men in our analytic sample, 2415 (30.9%) report ever having perpetrated physical violence against a partner"), pooled regression "AOR: 1.88, 95% CI: 1.47-2.41", and Reference 1 (Heise 1998, DOI 10.1177/1077801298004003002).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Deterministic citation forensics confirmed two mismatched reference DOIs. Reference 42's DOI 10.4103/0972-5229.58541 resolves in OpenAlex to Kumar, Ramesha, and Rao (2009), "Pattern and outcome of acute poisoning cases in a tertiary care hospital in Karnataka, India," with zero shared surnames and 0.0 title Jaccard against Cohan (2009). Reference 68's DOI 10.1111/cobi.12122 resolves to Cullingham and Moehrenschlager (2013), "Temporal Analysis of Genetic Structure to Assess Population Dynamics of Reintroduced Swift Foxes," also with zero shared surnames and 0.0 title Jaccard.

Control checks reproduced cleanly: IPV prevalence (2415/7806 = 30.938%, printed 30.9%), all five pooled adjusted odds ratios (including AOR 1.88, 95% CI 1.47 to 2.41), and the other 25 checked references including Heise (1998, Jaccard 1.0).

## Counterfactual Mechanism & Sensitivity Analysis

Neither mismatch reflects an adjacent typo or preprint redirect. Cohan (2009) appeared in Springer's Sexuality & Culture (prefix 10.1007), whereas 10.4103 is Medknow (Indian Journal of Critical Care Medicine) paired with that paper's PMID 20040813 and PMC2823097. Solorzano et al. (2000) is an unindexed Nicaraguan report unrelated to Wiley Conservation Biology (10.1111/cobi). Removing or correcting those pub-id tags restores citation integrity without altering empirical estimates.

## Falsification Checks & Alternative Explanations

XML inspection verified both DOIs appear verbatim inside JATS pub-id tags. Automated publisher or PMC reference-matching pipelines can attach incorrect identifiers during XML production, so these mismatches do not establish author-side error. Table 4's unadjusted OR columns also clip leading characters in XML (rendering "NA" as "A" and "1.00" as ".00"); this was ruled a JATS conversion artifact and excluded.

## Limitations & Scope of Verdict

This audit confirms two mismatched bibliographic identifiers while finding no arithmetic defects in pooled prevalence or Table 3 logistic regression estimates. Restricted individual-level IMAGES datasets were not re-analyzed.

License and provenance: report text released under CC0-1.0, verification code under Apache-2.0, generated in antigravity-batch50.
