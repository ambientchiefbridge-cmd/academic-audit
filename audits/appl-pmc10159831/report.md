# Computational audit of PMC10159831 (Journal of Consumer Policy)

## Target Work & Canonical Source Anchors

This audit evaluates the consumer-policy and health-economics modeling study "The Potential Impact of E-cigarettes on the Life-Years Lost from Conventional Smoking in the Russian Federation" published in the Journal of Consumer Policy (DOI `10.1007/s10603-023-09540-z`, PMCID `PMC10159831`, received July 4, 2022, accepted April 4, 2023, published May 5, 2023 after a 274-day editorial turnaround). Every documentary assertion is anchored byte-for-byte to two canonical NCBI PubMed Central JATS XML records pinned by SHA-256 in `source_snapshot.json`: the target article `PMC10159831` and a comparator nicotine-surveillance study `PMC13094793` ("Global Heated Tobacco Product User Estimates, 2014-2024: Descriptive Surveillance Study Using Manufacturer Disclosures", JMIR Public Health and Surveillance, 2026) co-authored by the same ORCID-verified researcher (`0000-0002-0336-311X`, Giorgi Mzhavanadze).

## Audited Claims & Verbatim Quotes

Three documentary elements across the two canonical XML files were verified by the base-branch forensic kernel:

1. Target `Conflict of Interest` declaration (`PMC10159831`, `//body | //back`): states verbatim under `Declarations / Conflict of Interest`: "The authors declare no competing interests."
2. Target JATS `<funding-group>` metadata (`PMC10159831`, `//funding-group`): records FundRef identifier `http://dx.doi.org/10.13039/100019021`, institution `Foundation for a Smoke-Free World`, and award number `P-0062`. A full-text search of `PMC10159831` returns zero occurrences of "Philip Morris" (the sole corporate funder that endowed the Foundation for a Smoke-Free World).
3. Comparator `Conflicts of Interest` disclosure (`PMC13094793`, sharing exact author ORCID `0000-0002-0336-311X`): states verbatim that the author "had a service agreement as a data scientist with KAC" on a project funded "within a grant from Global Action to End Smoking (formerly known as the Foundation for a Smoke-Free World)".

## Deterministic Forensic Verification

Executing `tools/forensics/funding_and_coi.py::verify_undisclosed_coi` across both SHA-256-verified canonical JATS XML records confirms `UNDISCLOSED_FUNDING_OR_COI`:

- `no_coi_quote_anchored = True`: `PMC10159831` explicitly declares "The authors declare no competing interests." on an e-cigarette policy simulation projecting millions of life-years saved from e-cigarette uptake.
- `fundref_matched = True` and `parent_corporate_source_omitted = True`: `PMC10159831`'s XML `<funding-group>` carries Crossref FundRef `10.13039/100019021` (`Foundation for a Smoke-Free World`, grant `P-0062`), yet neither the `Conflict of Interest` section nor any paragraph of `PMC10159831` discloses that Philip Morris International was the sole corporate funder of the Foundation for a Smoke-Free World (`parent_terms_mentioned_in_target = []`).
- `comparator_orcid_coi_verified = True`: ORCID `0000-0002-0336-311X` appears in `<contrib contrib-type="author">` of both `PMC10159831` and `PMC13094793`, linking the target study's "no competing interests" declaration directly to ongoing nicotine-sector consultancy and Foundation for a Smoke-Free World / Global Action to End Smoking grant support.

![Documentary provenance graph linking FundRef 10.13039/100019021, PMC10159831, and ORCID comparator PMC13094793](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under standard medical, public-health, and consumer-policy journal disclosure norms (ICMJE and COPE), funding from a single-donor foundation capitalized by a multinational tobacco and nicotine-product manufacturer (Philip Morris International, FundRef `10.13039/100019021`) constitutes a material financial competing interest on a paper modeling population health benefits of e-cigarettes. Placing `Foundation for a Smoke-Free World` (`P-0062`) strictly in JATS funding metadata without disclosing its tobacco-industry funding origin inside the `Conflict of Interest` section allows readers skimming the Declarations ("The authors declare no competing interests.") to miss the commercial provenance of the grant entirely.

## Falsification Checks & Alternative Explanations

Two alternative explanations were checked against the canonical XML before confirming the verdict:

1. Full-text corporate-source search: Case-insensitive full-text scan of `PMC10159831_fullText.xml` confirmed zero occurrences of "Philip Morris" or "PMI" anywhere in the front matter, body, acknowledgments, or declarations.
2. Author identity disambiguation: Linkage between `PMC10159831` and `PMC13094793` relies on exact author ORCID `0000-0002-0336-311X` parsed from JATS `<contrib-id>` tags in both XML documents rather than name matching.

## Limitations & Scope of Verdict

This audit establishes a verifiable documentary omission between `PMC10159831`'s "no competing interests" statement, its JATS `<funding-group>` FundRef record (`10.13039/100019021`), and same-ORCID comparator disclosure `PMC13094793`. It does not audit the demographic mortality equations in `PMC10159831` and makes no assertion about personal intent. Authors or journal editors may submit a published correction or expanded disclosure via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and every XML hash, FundRef identifier, ORCID match, and verbatim quote was verified deterministically by `tools/verify_audit.py`.
