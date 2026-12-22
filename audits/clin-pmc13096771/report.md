# Audit Report: clin-pmc13096771 (TRAC-Pain Protocol)

Audit timestamp: 2026-12-22T06:28:00-06:00 (Central Time, America/Chicago) / 2026-12-22T12:28:00Z (UTC).
Overall verdict: FINDING_CONFIRMED (REGISTERED_ENDPOINT_DIVERGENCE; secondary check REPRODUCED_CLEAN).

## Target Work & Canonical Source Anchors

This audit examines Targeted Real-Time Assessment of Chronic Pain (TRAC-Pain) in Youth: Protocol for a Digital Biosignature Development Through a Prospective Observational Cohort Study, published in JMIR Research Protocols on 2026-04-06 (DOI: 10.2196/84781, PMCID: PMC13096771, PMID: 41942112, OpenAlex: W7116919700). The article is a stratified-random entry in the clinical-trials track and carries a Creative Commons Attribution 4.0 (CC BY 4.0) open-access license.

The 14 authors represent Stanford University, Stanford Medicine, Children's Hospital Los Angeles, Wake Forest University, US Pain Foundation, and patient advocacy partners, led by Anna H. Bailes (ORCID 0000-0001-8659-2729, corresponding author) and senior author Laura E. Simons (ORCID 0000-0002-3395-9483). Editorial metadata in the canonical JATS XML lists one handling editor, Javad Sarvestan, under an explicit contrib-type="editor" element at /pmc-articleset/article/front/article-meta/contrib-group[1]/contrib rather than an author entry with an editorial job title. The journal received the manuscript on 2025-09-29, requested revisions on 2025-11-04, received revisions on 2025-12-22, and accepted the manuscript on 2025-12-23, yielding a review turnaround of 85 days.

Two canonical public sources are pinned by SHA-256 in source_snapshot.json:
- PMC13096771 JATS XML retrieved from NCBI E-utilities (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13096771&retmode=xml), 134,645 bytes, SHA-256 ca788d4891562274f7cf6320811e48ef7f9d9abda1653f02d2ccb9a4b335eee3.
- ClinicalTrials.gov API v2 JSON for NCT06867757 (https://clinicaltrials.gov/api/v2/studies/NCT06867757), 24,133 bytes, SHA-256 af1535dec340ca32da12fa5e7bf3441fceb5b5906ebc7830e7f55ed3585ae8d9.

Cross-audit context from priority_profile.json records three prior confirmed findings sharing NIH institute funders rather than shared authors, editors, or institutions: appl-pmc5358512 (NINDS NIH HHS, NUCLEOTIDE_REAGENT_MISMATCH), ml-pmc7799216 (NINDS NIH HHS, CONTINGENCY_MARGIN_IMPOSSIBILITY and UNDECLARED_SUBSET_DEPENDENCE), and psyc-pmc8939766 (NICHD NIH HHS, UNDECLARED_SUBSET_DEPENDENCE). None of those prior discrepancy classes recur in this protocol article. The priority profile also links two catalog works sharing senior author Laura E. Simons (psyc-pmc12643753 and psyc-pmc13286880), neither of which has a completed audit bundle in this repository.

## Audited Claims & Verbatim Quotes

In Methods, Analysis Plan, Outcome Measures (/pmc-articleset/article/body/sec[2]/sec[7]/sec[1]/p), the published protocol defines its primary and secondary outcomes as follows:

> "The primary outcome used to validate the biosignature (ground truth) will be the participant’s self-reported onset of a pain flare. Additional models will be explored to predict secondary outcomes such as a clinically relevant change in pain interference, namely, 2 units on the Pain, Enjoyment of Life, and General Activity (PEG 3-item) scale or the onset of pain flares lasting for more than 2 days only."

In Methods, Participants and Setting (/pmc-articleset/article/body/sec[2]/sec[2]/p[1]), the manuscript cites both registries:

> "This study is listed at ClinicalTrials.gov ( NCT06867757 ) and preregistered on Open Science Framework (10.17605/OSF.IO/EN69C)."

In Future Directions (Phase 2) (/pmc-articleset/article/body/sec[4]/sec[2]/p[2]), the protocol repeats that self-reported pain flare onset serves as the primary outcome in Phase 1 and Phase 2. By contrast, ClinicalTrials.gov NCT06867757 (outcomesModule.primaryOutcomes) registers one sole primary outcome:

> "measure": "Pain, Enjoyment of Life, and General Activity (PEG) Scale"

That registered primary outcome carries the timeFrame "Daily from baseline to discharge, for a duration of 12 weeks". In NCT06867757, "Pain Flare" is neither a primary outcome nor a secondary outcome; it appears inside outcomesModule.otherOutcomes with the timeFrame "As needed, from baseline to discharge, for a duration of 12 weeks".

For the competing-interest check, the back matter (/pmc-articleset/article/back/fn-group/fn/p) states:

> "Conflicts of Interest: None declared."

The back-matter funding notes (/pmc-articleset/article/back/notes[1]/sec/p) report three federal NIH awards: NINDS 1UG3NS139943, NIAMS K24AR078945 (to LES), and NICHD T90HD118400 (to AHB), with no industry funding declared.

## Deterministic Forensic Verification

Two deterministic kernel checks were executed against the pinned sources in proof.json.

First, registry_diff compared the published primary outcome claim ("self-reported onset of a pain flare"), 12-week timeframe, and 500-participant target enrollment against NCT06867757. Target enrollment matches (500 published vs. 500 registered, ratio 1.0), and the 12-week timeframe aligns. However, the token Jaccard overlap between the published primary outcome and the registered primary outcome is 0.0909 (only 1 shared token, "pain", out of 11 unique normalized tokens), falling below the 0.25 kernel threshold. With disclosed_in_paper set to false, the kernel records primary_outcome_switch and emits REGISTERED_ENDPOINT_DIVERGENCE.

![Outcome hierarchy comparison between ClinicalTrials.gov NCT06867757 and PMC13096771](diagrams/mechanism.svg)

Second, funding_coi ran in intra_xml_industry_funder_omission mode on PMC13096771_fullText.xml. The "Conflicts of Interest: None declared." quote anchors cleanly, the XML contains zero funding-group elements, and no tobacco or food-beverage industry FundRef parent identifiers appear. OpenAlex award records corroborate all three NIH grant IDs (UG3NS139943, K24AR078945, T90HD118400). The kernel emits REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

The discrepancy represents an exact role inversion between the two clinical instruments. In the published protocol, self-reported pain flare onset is the primary validation ground truth and a 2-unit change on the PEG 3-item scale is a secondary outcome. In ClinicalTrials.gov NCT06867757, the PEG Scale is the sole primary outcome, five daily NRS ratings occupy secondaryOutcomes, and Pain Flare sits in otherOutcomes.

Testing sensitivity to wording does not alter the kernel outcome. Substituting the full sentence from Outcome Measures ("The primary outcome used to validate the biosignature (ground truth) will be the participant's self-reported onset of a pain flare.") reduces token Jaccard overlap from 0.0909 to 0.0556, still well below 0.25. Only adding a textual disclosure acknowledging an un-updated registry record would flip disclosed_in_paper and suppress REGISTERED_ENDPOINT_DIVERGENCE.

## Falsification Checks & Alternative Explanations

Full-text JATS XML searches across front matter, body, tables, footnotes, and notes returned 0 hits for "amend", "switch", "deviat", "revis", and "protocol version". ClinicalTrials.gov and NCT06867757 appear once each, without stating that the registry lists PEG as the sole primary outcome.

Inspection of the referenced Open Science Framework registration (10.17605/OSF.IO/EN69C, API endpoint https://api.osf.io/v2/registrations/en69c/) clarifies the timeline. OSF EN69C was registered on 2025-12-22T18:55:57Z, the same day the journal received the manuscript revision and one day before acceptance. OSF field q17 matches the published paper verbatim in substance, naming self-reported onset of a pain flare as the primary outcome and PEG interference as secondary. (As a minor secondary note outside the kernel check, OSF field q10 states ages 12 to 24 years while OSF field q2, NCT06867757, and PMC13096771 state ages 14 to 24 years.)

Could ClinicalTrials.gov simply represent an outdated early record superseded by OSF before publication? NCT06867757 was first submitted on 2025-03-04 (posted 2025-03-10), updated on 2026-08-17, and posted on 2026-08-20 with status ACTIVE_NOT_RECRUITING. That post-publication update occurred more than four months after the 2026-04-06 publication date and nearly eight months after the OSF registration, yet the ClinicalTrials.gov record still lists PEG Scale as the sole primary outcome and Pain Flare under otherOutcomes. The two public records remain inconsistent with each other without disclosure in the manuscript.

As an additional factual observation on funding metadata, JMIR places NIH grant text inside back-matter notes rather than JATS funding-group tags, explaining why funding_group_found is empty. The Acknowledgments section thanks CareEvolution and MyDataHelps for providing the study platform and discloses ChatGPT-4 and ChatGPT-5 assistance for wording refinement and literature suggestions. Neither item constitutes an industry FundRef parent conflict under the kernel rules.

## Limitations & Scope of Verdict

This audit evaluates documentary alignment between PMC13096771 and its cited ClinicalTrials.gov registration NCT06867757. Because the target article is a study protocol reporting interim enrollment (190 participants as of 2025-12-15 toward a target of up to 500) and zero empirical outcome data, statistical consistency checks (GRIM, GRIMMER, SPRITE, NHST, contingency conservation, regression consistency, and Carlisle-Stouffer baseline tests) do not apply. The ClinicalTrials.gov internal version-history endpoint returned HTTP 403 Forbidden, so intermediate edits between 2025-03-04 and 2026-08-17 could not be inspected.

The verdict REGISTERED_ENDPOINT_DIVERGENCE records an objective, undisclosed divergence between the published protocol and the active ClinicalTrials.gov primary outcome definition. It makes no claim about author intent, study validity, or future trial results. Updating NCT06867757 or publishing a protocol addendum reconciling the primary outcome hierarchy across ClinicalTrials.gov, OSF EN69C, and the published paper would resolve the discrepancy.

## License & AI-Assistance Disclosure

Audit records, prose, structured JSON payloads, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any verification and reproduction scripts in this repository are licensed under Apache-2.0. This audit was prepared with AI assistance from model identifier antigravity-hourly, which fetched the canonical sources, executed the deterministic kernel checks under tools/forensics/, checked the OpenAlex and OSF contextual records, drafted this report, and generated the local SVG diagram. All quantitative claims and verdict codes derive solely from the pinned canonical files and deterministic script outputs.
