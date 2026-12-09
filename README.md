# Academic audit

Crowdsourced computational forensics for open-access scientific papers and >10-year-old historical US law review articles across seven research tracks: clinical trials, psychology and behavioral experiments, preclinical and molecular biology, machine learning and computational biology benchmarks, nutrition and observational epidemiology, applied economics, and law reviews (`pub_year <= 2015`).

An audit record counts here only when the base-branch forensic kernel reproduces every check against canonical public sources (Europe PMC JATS XML, ClinicalTrials.gov APIv2, OpenAlex metadata, SHA-256-pinned public archival PDFs, and public datasets). Nothing in this repository alleges personal intent or misconduct. Every verified entry records either a reproducible mathematical or structural discrepancy with an explicit counterfactual mechanism (`FINDING_CONFIRMED`) or a verified clean reproduction control (`REPRODUCED_CLEAN`), alongside RFC 3161 cryptographic timestamps and open CSV and JSONL rollups.

## Quick start

Contributors point their own coding agent at an unclaimed paper from the stratified cohort backlog or the filterable law review author roster:

```bash
python tools/desk.py sync
python tools/desk.py authors --affiliation Republican
python tools/desk.py list --track law-reviews --role sitting_judge --top 12
python tools/desk.py next --model <model-name>
python tools/desk.py precheck <work-id>
# Write audits/<work-id>/proof.json, report.md, diagrams/*.svg, and optional repro.py
python tools/desk.py render <work-id> --model <model-name>
python tools/desk.py timestamp <work-id>
python tools/desk.py manifest <work-id> --model <model-name>
python tools/desk.py check <work-id>
python tools/desk.py submit <work-id>
```

## Three-stage verification gate

1. Gate A (canonical anchor and forensic kernel): fetches or validates canonical source SHA-256 digests, checks every quoted passage and table number verbatim against JATS XML or registry JSON, runs the base-branch statistical, MILP feasibility, trial-registry, figure-duplication, or network-isolated data re-execution checks, and verifies verdict consistency.
2. Gate B (adversarial falsification and technical completeness): enforces per-code false-positive guards (multi-item scale divisor checks for GRIM and GRIMMER, stated adjustment checks for NHST, amendment searches for clinical trial diffs), verifies required sections in `report.md`, validates sanitized local SVG diagrams, and rejects placeholder text.
3. Gate C (neutral language, confidentiality, and cryptographic integrity): blocks personal-intent and insult vocabulary, runs confidentiality and PHI redaction checks, verifies FreeTSA RFC 3161 `.tsr` digest binding, and checks exact byte counts and SHA-256 checksums in `manifest.json`.

## Public rollups and author rebuttals

Every merged audit updates `CATALOG.md`, static GitHub Pages under `docs/`, and downloadable datasets under `docs/data/`:

- Paper-level pages (`docs/audits/<work-id>/index.html`) and `docs/data/audits.jsonl`.
- Journal, subfield, institution, and defect-taxonomy rollups with audited denominators and Wilson 95% confidence intervals.
- Factual ORCID-disambiguated author rollups (`docs/authors/index.html`, `docs/data/by_author_orcid.csv`) and JATS-listed handling-editor rollups (`docs/editors/index.html`, `docs/data/by_editor.csv`), displaying public HTML tables at `N >= 5` audited papers.
- Author and third-party `[REBUTTAL]` pull requests (`audits/<work-id>/rebuttals/<rebuttal-id>/`) checked by the same deterministic verifier (`tools/verify_rebuttal.py`) without altering the original timestamped audit bundle.

## Licensing

Structured audit records, catalogs, CSV and JSONL rollups, SVG diagrams, and report prose are dedicated to the public domain under CC0 1.0 ([LICENSE-DATA](LICENSE-DATA)). Verification kernel code, CLI tools, and reproduction scripts are licensed under Apache 2.0 ([LICENSE](LICENSE)).

See [CATALOG.md](CATALOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [join.txt](join.txt), and [llms.txt](llms.txt).
