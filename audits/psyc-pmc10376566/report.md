# Computational audit of PMC10376566 (Behavioral Sciences)

## Target Work & Canonical Source Anchors

This audit evaluates the open-access consumer psychology article "A Study and Analysis of the Relationship between Visual-Auditory Logos and Consumer Behavior" published in Behavioral Sciences (DOI `10.3390/bs13070613`, PMCID `PMC10376566`, accepted July 14, 2023 after a 50-day turnaround; JATS Academic Editor `Jiaming Fang`). All text comparisons are anchored byte-for-byte to two canonical public sources recorded by SHA-256 in `source_snapshot.json`: the NCBI PubMed Central JATS full-text XML for `PMC10376566`, and the immutable OpenAlex canonical bibliographic and abstract snapshot for Wang et al. (CHI 2021, DOI `10.1145/3411764.3445547`, "Revamp: Enhancing Accessible Information Seeking Experience of Online Shopping for Blind or Low Vision Users").

## Audited Claims & Verbatim Quotes

In the literature review of `PMC10376566` (`//body`), a six-sentence block discusses an accessibility tool for blind and low-vision ("BLV") shoppers even though the surrounding article studies visual-auditory brand logos for general consumers. The passage reads verbatim: "insufficient picture depictions and the powerlessness to channel a lot of data utilizing screen perusers. As a solution to those problems, Redo was proposed as a framework for intuitive data recovery that relies on client surveys. An analysis-based solution and communication can be facilitated via Redesign on a rebuilt product page. From our meeting, we distinguished four fundamental perspectives that are essential for BLV clients to grasp the ocular exterior of an item. We developed annotated procedures to retrieve code extracts depending on the findings. These rules generated image descriptions and user queries. An evaluation was conducted on eight BLV users to determine whether Revamp helped them locate key information efficiently". Elsewhere in the body, the article also substitutes "shopper conduct" for "consumer behavior".

## Deterministic Forensic Verification

Executing `tools/forensics/plagiarism_and_mills.py::verify_spinbot_plagiarism` against the canonical OpenAlex abstract of Wang et al. (2021) and the anchored body passage of `PMC10376566` (2023) confirms `DISGUISED_PLAGIARISM_SPINBOT`:

- Temporal priority and author disjointness: Wang et al. was published in May 2021 (two years before `PMC10376566` was received in May 2023) with zero shared authors between the two papers.
- Verified synonym-substitution pairs (7 of 7 present in parallel positions): `"inadequate image descriptions"` mapped to `"insufficient picture depictions"`, `"screen readers"` mapped to `"screen perusers"`, `"customer reviews"` mapped to `"client surveys"`, `"interactive information retrieval"` mapped to `"intuitive data recovery"`, `"reconstructed product page"` mapped to `"rebuilt product page"`, `"visual appearance of a product"` mapped to `"ocular exterior of an item"`, and `"Revamp"` substituted inconsistently as `"Redo"` in sentence 2, `"Redesign"` in sentence 3, and left unchanged as `"Revamp"` in sentence 6.
- Retained rare structural anchors (6 of 6 preserved in strict order, concordance `1.0`): `"BLV"`, `"product page"`, `"image descriptions"`, `"eight"`, `"Revamp"`, and `"locate key information efficiently"`.
- First-person appropriation: `PMC10376566` preserves first-person plural pronouns from Wang et al.'s abstract (`"From our meeting, we distinguished"` and `"We developed annotated procedures"`), attributing the prior CHI 2021 interview study and rule engine to the 2023 authors.

![Sentence-parallel synonym-spinbot alignment between CHI 2021 Revamp and PMC10376566](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Automated thesaurus paraphrasing (a spinbot) explains every lexical anomaly in the six-sentence block simultaneously. Blind synonym replacement converts technical nouns without domain context ("screen readers" becomes "screen perusers", "visual appearance of a product" becomes "ocular exterior of an item", "review snippets" becomes "code extracts") and replaces the capitalized proper tool name "Revamp" with two different English synonyms ("Redo" and "Redesign") before failing to substitute the third occurrence ("Revamp"). Although citation `[8]` appears at the final sentence, the first five sentences copy the structure of Wang et al.'s abstract in first-person voice without quotation marks or attribution.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested before confirming the verdict:

1. Shared authorship or prior preprint reuse: Author lists of `10.1145/3411764.3445547` (Wang, Chen, Zhang, Li, Liu, Dang, Yu, Chen) and `PMC10376566` have zero overlapping authors.
2. Legitimate non-native English translation: Translation from another language cannot explain replacing a proper software name ("Revamp") with two English synonyms ("Redo", "Redesign") in sentences 2 and 3 while leaving "Revamp" in sentence 6, nor reproducing the exact six-sentence ordering and first-person claims ("From our meeting, we distinguished") of an unrelated 2021 CHI accessibility abstract.
3. Quoted citation block: No quotation marks or block-quote tags appear around the passage in the canonical JATS XML.

## Limitations & Scope of Verdict

This audit establishes deterministic lexical and structural alignment between the six-sentence passage in `PMC10376566` and the earlier CHI 2021 abstract of Wang et al. (`10.1145/3411764.3445547`). It does not audit the raw questionnaire dataset underlying the survey tables in `PMC10376566` and makes no claim about personal intent. Authors or editors may submit a `[REBUTTAL]` pull request with a published correction or retraction notice via `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Candidate screening and drafting were assisted by an autonomous coding agent, and every quote anchor, OpenAlex SHA-256 digest, and lexical alignment check was verified deterministically by `tools/verify_audit.py`.
