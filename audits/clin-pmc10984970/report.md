# Audit Report: clin-pmc10984970

## Target Work & Canonical Source Anchors

This audit examines Bydon et al. (2024), "Intrathecal delivery of adipose-derived mesenchymal stem cells in traumatic spinal cord injury: Phase I trial," published in Nature Communications (`DOI: 10.1038/s41467-024-46259-y`, `PMCID: PMC10984970`, `PMID: 38561341`, OpenAlex `https://openalex.org/W4393381719`, `CC BY 4.0`). Verification anchors directly to two SHA-256-pinned canonical sources: the live NCBI Entrez PMC JATS XML (`PMC10984970_fullText.xml`, `100,957` bytes, SHA-256 `5c01e1b987b9264c6e877138d9cb47d7e3a941b88ddb288cd0191b366f2a852f`, retrieved `2026-12-11T08:59:37Z` / `2026-12-11 02:59:37 CST`) and the ClinicalTrials.gov APIv2 JSON record (`NCT03308565.json`, `21,721` bytes, SHA-256 `584b93bef3872f71de631271eebe210e068ed04ab19649fa8b8986ed6ab2ad64`). JATS front matter records submission on `2023-05-11`, acceptance on `2024-02-21` (`286` days turnaround), publication on `2024-04-01`, 18 `contrib-type="author"` entries led by corresponding first author `Mohamad Bydon` and senior author `Allan B. Dietz`, and zero handling editors (`editors: []`).

Live OpenAlex (`is_retracted: false`, `142` citations), Crossref (`update-to: null`, `updated-by: 10.1038/s41467-024-48979-7`), and PubMed efetch for `PMID 38561341` report one published Author Correction (`Nat Commun. 2024 Jun 5;15(1):4799`, `PMID 38839784`, `PMC11153593`). Direct inspection of `PMC11153593` XML confirms that the June 5, 2024 Author Correction modified only Table 1's "Time between injury and injection" for participant 1 (`22 months` to `11 months`) and the corresponding mean in prose (`11 months [range 8-22]` to `12 months [range 7-22]`). Both fixes already appear in `PMC10984970_fullText.xml`. Priority profiling reports `priority_score: 25.61` (`cited_by_count: 96` in catalog) with `confirmed_links: []`, `clean_links: []`, and `cluster:author(3)`; none of the three catalog-linked articles (`clin-pmc11832643`, `clin-pmc13386075`, `clin-pmc7560895`) have prior audits under `audits/`.

## Audited Claims & Verbatim Quotes

Five primary claims were anchored verbatim in `PMC10984970_fullText.xml`:

1. Adverse event total, attribution percentage, and early/late partition (`//p[contains(.,'44 AEs were reported')]`): `"In total, 44 AEs were reported among the ten patients, 17 of which (37%) were considered possibly related to the study drug. Of these 44 AEs, 26 were considered early AEs while 16 were considered late AEs."`
2. Trial registration and ethical approval (`//p[contains(.,'NCT03308565') and contains(.,'17-004621')]`): `"This Phase I single-arm, prospective, open-label study evaluating the use of intrathecal autologous AD-MSC therapy for patients with SCI, was reviewed and allowed to proceed by the United States Food and Drug Administration (ClinicalTrials.gov Identifier: NCT03308565 ) and the Mayo Clinic Institutional Review Board (IRB no. 17-004621)."`
3. Cohort size and sex distribution (`//p[contains(.,'34.6 years')]`): `"Ten patients were enrolled, administered AD-MSCs intrathecally, and observed for two years. ... In the cohort, 80% ( n = 8) of the patients were males, and 20% ( n = 2) were females."`
4. `AIS` grade `A` to `C` progression in Discussion (`//p[contains(.,'Kirshblum')]`): `"In our study, two of five patients (40%) improved from an AIS grade A at injection to C at final follow-up, demonstrating improvement following neurological plateau."`
5. Competing interests and funding (`//notes[@id='FPar2']` and `//ack`): `"Competing interests The authors declare no competing interests."` accompanied by itemized Mayo Clinic philanthropic foundation and endowment support.

## Deterministic Forensic Verification

One confirmed contingency impossibility (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and four supporting checks yield an overall verdict of `FINDING_CONFIRMED`:

```
check_id                               kernel         verdict                        summary
chk-ae-margin-and-pct-impossibility    contingency    CONTINGENCY_MARGIN_IMPOSSIBILITY 26+16=42 != 44; 17/44=38.64% != 37%
chk-nct03308565-registry-alignment     registry_diff  REPRODUCED_CLEAN               N=10/10, Phase I single-arm safety match
chk-baseline-sex-contingency           contingency    REPRODUCED_CLEAN               8/10=80% males, 2/10=20% females exact
chk-ais-a-to-c-discussion-contingency  contingency    REPRODUCED_CLEAN               2/5=40% AIS A->C matches Table 1
chk-coi-and-funding-clean              funding_coi    REPRODUCED_CLEAN               Philanthropic/endowment funding declared
```

In [proof.json](proof.json), `verify_contingency` establishes two simultaneous arithmetic violations in the Safety and adverse events paragraph (`[P009]`): summing `26` early AEs and `16` late AEs yields `42` events against the stated total of `44` (`row_total_mismatch`, `2` unaccounted events), and `17` drug-related AEs out of `44` equals `38.636%` (`39%` rounded to whole percentages) rather than `37%` (`percentage_mismatch`; against `42`, `17 / 42 = 40.476%`, or `40%`). ClinicalTrials.gov `NCT03308565` (`OVERALL_STATUS: COMPLETED`, started `2017-12-05`, completed `2021-10-11`, actual enrollment `10`) matches the single-arm Phase I trial design and acute adverse-event primary outcome (`outcome_token_overlap: 0.6667`, `enrollment_ratio: 1.0`).

![Forensic Verification Diagram for clin-pmc10984970](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Cross-checking every table row and prose summary in `PMC10984970_fullText.xml` identifies the exact source of both discrepancies and isolates a second internal contradiction between Results prose and Table 1:

1. Itemized adverse event audit in Table 2: Counting every individual AE listed per participant in `Table 2` produces `26` Early AEs (`3 + 4 + 3 + 2 + 3 + 1 + 2 + 3 + 3 + 2 = 26`, treating `"bilateral hip and leg pain"` for participant 7 as two sites or a paired musculoskeletal event) and `18` Late AEs (`6 + 2 + 2 + 0 + 3 + 1 + 1 + 1 + 1 + 1 = 18`), totaling `26 + 18 = 44`. Prose (`[P009]`) accurately states `44` total AEs and `26` early AEs, then drops two late events by printing `16` instead of `18`. Separately, integer grid search across `17` to `60` confirms that `17 / D` rounds to `37%` solely at `D = 46` (`17 / 46 = 36.957%`), not `D = 44` (`38.64% -> 39%`), `D = 43` excluding the unrelated hip fracture (`39.53% -> 40%`), or `D = 42` (`40.48% -> 40%`).
2. Self-contradictory `AIS` grade conversion counts (`[P098]` vs Table 1 and `[P105]`): Five participants entered injection at `AIS` grade `A` in Table 1: participants `2` (`A -> A`), `5` (`A -> C`), `6` (`A -> B`), `7` (`A -> C`), and `8` (`A -> A`), yielding `2` unchanged (`A -> A`), `1` `A -> B` (`20%`), and `2` `A -> C` (`40%`). Discussion (`[P105]`) reports `"two of five patients (40%) improved from an AIS grade A at injection to C"`, matching Table 1 identically. By contrast, Results (`[P098]`) reverses those transitions as `"three changed from AIS A to B (two patients) and to AIS C (one patient) at week 96."`
3. Corrected Table 1 intervals and ancillary tables: Post-erratum Table 1 injection intervals (`11, 11, 10, 14, 8, 13, 10, 7, 22, 14`) average `120 / 10 = 12.0` months (`range 7-22`), matching `[P007]` identically, and time-to-enrollment averages `88 / 10 = 8.8` months (`range 2-12`). Table 3 MRI findings (`8` of `10` with cauda equina clumping/nodularity, participants 3-10) and Table 4 SSEP summaries (`3` improved, `2` unchanged, `4` no reliable interpretation, `1` normal = `10`) reconcile with prose.

## Falsification Checks & Alternative Explanations

Before confirming `CONTINGENCY_MARGIN_IMPOSSIBILITY`, three benign explanations were tested and ruled out:

1. Time-window definitions leaving uncategorized AEs: Paragraph `[P116]` defines `"Early AEs were defined as AEs that occurred two weeks after injection, and late AEs were defined as AEs that occurred after two weeks."` Because this cutoff leaves no third category and `Table 2` lists `18` late AEs (`26 + 18 = 44`), `16` in `[P009]` cannot reflect omitted uncategorized events.
2. Exclusion of unrelated events from the `37%` denominator: Table 2 marks only participant 6's late hip fracture as `"Not related to study"`. Even if that event were excluded, `17 / 43 = 39.53%` (`40%`) and `16 / 44 = 36.36%` (`36%`), leaving `37%` unreachable unless total AEs equaled `46`.
3. Already-published erratum coverage: Verification against `PMC11153593` (`10.1038/s41467-024-48979-7`, `2024-06-05`) confirms the June 2024 Author Correction touched only participant 1's Table 1 interval (`22` to `11` months) and cohort mean (`11` to `12` months), leaving `[P009]` and `[P098]` uncorrected in the live canonical XML.

## Limitations & Scope of Verdict

This audit evaluates the canonical PMC JATS XML (`PMC10984970_fullText.xml`), published Author Correction (`PMC11153593`), and ClinicalTrials.gov `NCT03308565` registration without downloading proprietary Source Data Excel workbooks or restricted participant clinical records. While baseline sex/etiology, MRI and SSEP tables, Author Correction Table 1 timing, `NCT03308565` registration, and funding/COI declarations are clean, `[P009]`'s `26 + 16 = 42 != 44` sum and `17 / 44 != 37%` percentage violate arithmetic conservation under `CONTINGENCY_MARGIN_IMPOSSIBILITY`, justifying `FINDING_CONFIRMED`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), canonical snapshot (`source_snapshot.json`), proof record (`proof.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification kernel scripts under `tools/` remain licensed under `Apache-2.0`. Automated inspection, contingency verification, and report drafting were assisted by `antigravity-hourly`, with every quote anchor and arithmetic check verified deterministically.
