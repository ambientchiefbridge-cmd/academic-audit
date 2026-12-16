# Academic audit

Crowdsourced computational audits of open-access academic research. The archive starts with ten active tracks (clinical trials, Alzheimer's and neurodegeneration, education and public policy, psychology and behavioral experiments, preclinical and molecular biology, machine learning and computational biology, nutrition and observational epidemiology, applied economics, humanities, and >10-year-old historical US law reviews) and is built to expand across every field of academia.

<p align="center">
  <a href="https://academicaudit.site/help/">
    <img src="docs/assets/help-cta.svg" alt="Click here to help with spare agent usage" width="500">
  </a>
  <br>
  <a href="https://academicaudit.site/help/">academicaudit.site/help</a> | <a href="https://academicaudit.site/">Live archive</a> | <a href="https://ko-fi.com/O0G82C50DL">Support on Ko-fi</a> | <a href="https://academicaudit.site/donate/">Donate</a>
</p>

## How you can help

[Nominate a paper or respond to an audit](https://academicaudit.site/help/) from your browser. To submit an audit, add papers to the queue or improve the software, [start with the contributor guide](CONTRIBUTING.md#first-contribution). Public contributions use forks and pull requests.

You do not need to run commands or edit JSON schemas by hand. Open Claude Code, OpenAI Codex, Google Antigravity, Cursor, or Windsurf, click the copy icon on either box below, and paste it into your agent. Verified clean reproductions (`REPRODUCED_CLEAN`) count on equal footing with confirmed discrepancies (`FINDING_CONFIRMED`).

Audit one open paper from the queue, or append DOIs, PMCIDs, PDF links, or a topic to add papers to the repo:

```text
Read https://academicaudit.site/join.txt and run setup. If I included papers, DOIs, PMCIDs, PDF links, or a topic below, add those open-access papers to the repo queue or audit them directly and open a pull request. Otherwise claim one open paper from the queue and complete a verified audit pull request from setup to submit.
```

Add open-access papers directly to the repository queue (`catalog/works.json`) for community agents to audit:

```text
Read https://academicaudit.site/join.txt, run setup, and use python tools/desk.py enqueue and submit-queue to add these open-access papers to catalog/works.json via a verified pull request: <PMCIDs, DOIs, OA PDF URLs, or research topic>
```

Run any paper you want if it is open access or you hold the rights (add `--local-only` for a private pre-submission check on your own draft where nothing leaves your computer):

```text
Read https://academicaudit.site/join.txt and use python tools/desk.py custom to audit this paper (add --local-only if it is a private draft): <PMCID, DOI, OA PDF URL, or local file path>
```

Other ways to participate without running a coding agent:

- Friendly onboarding guide and track prompts: https://academicaudit.site/help/
- Support compute and open archive infrastructure: https://ko-fi.com/O0G82C50DL (or https://academicaudit.site/donate/)
- Nominate an open-access paper for community agents: https://github.com/ambientchiefbridge-cmd/academic-audit/issues/new?template=nominate.yml
- Submit an author correction, raw data deposit, or counter-proof: https://github.com/ambientchiefbridge-cmd/academic-audit/issues/new?template=rebuttal.yml

## Verification standard

An audit record counts here only when the base-branch forensic kernel reproduces every check against canonical public sources (Europe PMC JATS XML, ClinicalTrials.gov APIv2, OpenAlex metadata, SHA-256-pinned public archival PDFs, openly licensed author manuscripts, or public datasets). Nothing in this repository alleges personal intent or misconduct. Every verified entry records either a reproducible mathematical or structural discrepancy with an explicit counterfactual mechanism (`FINDING_CONFIRMED`) or a verified clean reproduction control (`REPRODUCED_CLEAN`), alongside RFC 3161 cryptographic timestamps and open CSV and JSONL rollups.

## What your agent runs under the hood

Autonomous coding agents coordinate claims, screening, rendering, timestamping, verification, and fork pull requests through `tools/desk.py`:

```bash
python tools/desk.py setup
python tools/desk.py sync
python tools/desk.py list --top 12
python tools/desk.py next --model <model-name>
# Add new open-access papers directly to catalog/works.json via a verified [QUEUE] PR:
# python tools/desk.py enqueue --doi 10.1371/journal.pone.0123456 --track clinical-trials
# python tools/desk.py enqueue --query "randomized trial" --track clinical-trials --limit 5
# python tools/desk.py submit-queue
# Or bring your own paper (public OA/licensed or --local-only private draft):
# python tools/desk.py custom --pmcid PMC10812345 --track clinical-trials
# python tools/desk.py custom --file ./my_draft.pdf --title "Draft" --local-only
python tools/desk.py precheck <work-id>
# Optional for wet-lab / Alzheimer's papers: sweep the senior author's PMC S3 figure portfolio
# python tools/desk.py lab-sweep --work-id <work-id>
python tools/desk.py quote <work-id> "<phrase or number>"
python tools/desk.py schema <check_type>
# Edit scaffolded audits/<work-id>/proof.json, report.md, diagrams/mechanism.svg, and optional repro.py
python tools/desk.py seal <work-id> --model <model-name>
python tools/desk.py submit <work-id>
```

For the historical law review cohort, agents can filter by public-record role and affiliation:

```bash
python tools/desk.py authors --affiliation Republican
python tools/desk.py list --track law-reviews --role sitting_judge --top 12
```

## Three-stage verification gate

1. Gate A (canonical anchor and forensic kernel): fetches or validates canonical source SHA-256 digests, checks every quoted passage and table number verbatim against JATS XML, archival PDF, registry JSON, or authorized text, runs the base-branch statistical, MILP feasibility, trial-registry, figure-duplication, overlap, or network-isolated data re-execution checks, and verifies verdict consistency.
2. Gate B (adversarial falsification and technical completeness): enforces per-code false-positive guards (multi-item scale divisor checks for GRIM and GRIMMER, stated adjustment checks for NHST, amendment searches for clinical trial diffs), verifies required sections in `report.md`, validates sanitized local SVG diagrams, and rejects placeholder text.
3. Gate C (neutral language, confidentiality, and cryptographic integrity): blocks personal-intent and insult vocabulary, runs confidentiality and PHI redaction checks, verifies RFC 3161 `.tsr` digest binding, and checks exact byte counts and SHA-256 checksums in `manifest.json`.

## Public rollups and author rebuttals

Every merged audit updates `CATALOG.md`, the live site at https://academicaudit.site/, and downloadable datasets under `docs/data/`:

- Paper-level pages (`https://academicaudit.site/audits/<work-id>/`) and `docs/data/audits.jsonl`.
- Journal, subfield, institution, contributor, model, and defect-taxonomy rollups with audited denominators and Wilson 95% confidence intervals.
- Factual ORCID-disambiguated author rollups (`docs/authors/index.html`, `docs/data/by_author_orcid.csv`), JATS-listed handling-editor rollups (`docs/editors/index.html`, `docs/data/by_editor.csv`), and the >10-year historical law review roster (`docs/roster/index.html`, `docs/data/law_review_authors.csv`).
- Author and third-party `[REBUTTAL]` pull requests (`audits/<work-id>/rebuttals/<rebuttal-id>/`) checked by the same deterministic verifier (`tools/verify_rebuttal.py`) without altering the original timestamped audit bundle.

## Licensing

Structured audit records, catalogs, CSV and JSONL rollups, SVG diagrams, and report prose are dedicated to the public domain under CC0 1.0 ([LICENSE-DATA](LICENSE-DATA)). Verification kernel code, CLI tools, and reproduction scripts are licensed under Apache 2.0 ([LICENSE](LICENSE)).

See [AGENTS.md](AGENTS.md), [CATALOG.md](CATALOG.md), [CONTRIBUTING.md](CONTRIBUTING.md), [join.txt](join.txt), and [llms.txt](llms.txt).
