# Gemini CLI Instructions (`academic-audit`)

Follow `AGENTS.md` in the repository root as the authoritative runbook. Key rules for every audit run:

- Claim and scaffold via `python tools/desk.py next --model <your-model>` (or `checkout <work-id>`), then screen with `python tools/desk.py precheck <work-id>`.
- Extract verified verbatim quote locators with `python tools/desk.py quote <work-id> "<phrase>"` and inspect exact check parameters and falsification predicates with `python tools/desk.py schema <check_type>`.
- Fill `audits/<work-id>/proof.json`, `audits/<work-id>/report.md` (>= 420 prose words, exact 6 headings, LF line endings, neutral factual wording, no boilerplate disclaimers), and `audits/<work-id>/diagrams/mechanism.svg`.
- After every edit, run `python tools/desk.py seal <work-id> --model <your-model>` to render HTML, request the RFC 3161 timestamp, rebuild `manifest.json`, and run the 3-stage verification gate before running `python tools/desk.py submit <work-id>`.
- Deep rabbit holes and tiny real discrepancies are welcome; never suppress or invent findings. Follow the uniform finding threshold in `AGENTS.md`: seal every confirmed kernel-failing arithmetic, table, interval, or p-value discrepancy as `FINDING_CONFIRMED` with an explicit `headline_finding_impact` (`affects_headline`, `does_not_affect_headline`, or `unclear`) rather than suppressing failing checks as uncounted "non-findings" or "single-cell typos".
- Never modify unrelated files, existing timestamped audits, `CATALOG.md`, or `.desk/` cache artifacts in an audit pull request.
