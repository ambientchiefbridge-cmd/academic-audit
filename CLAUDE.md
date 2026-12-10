# Claude Code Instructions (`academic-audit`)

Read `AGENTS.md` in the repository root for the complete runbook. Follow these five high-priority rules to avoid verification loops:

1. **Start from the CLI scaffold**: Run `python tools/desk.py next --model <your-model>` (or `checkout <work-id>` / `custom ...`) and `python tools/desk.py precheck <work-id>`. Checkout automatically creates starter `proof.json`, `report.md`, and `diagrams/mechanism.svg` in `audits/<work-id>/`.
2. **Never hand-type JATS XML quotes**: Flattened JATS XML inserts spaces around inline tags (for example `( NCT05980429 )`). Always run `python tools/desk.py quote <work-id> "<phrase>"` and paste the verified `source_locator` JSON directly into `proof.json`.
3. **Never guess kernel parameter names or falsification keys**: Run `python tools/desk.py schema <check_type>` before editing `proof.json` to see exact `params`, `modes`, and `required_falsification_fields`.
4. **Match `report.md` requirements exactly**: Use LF (`\n`) line endings, at least 420 prose words outside code fences, all six exact `##` headings from `AGENTS.md`, zero placeholders, neutral factual prose (zero intent/insult words), a local `diagrams/*.svg` reference, and a 1 to 5 sentence `plain_summary` (`<= 650` chars, no raw enum codes) in `proof.json`. Omit boilerplate license or disclaimer sections.
5. **Use single-command sealing after every edit**: Run `python tools/desk.py seal <work-id> --model <your-model>` (executes `render -> timestamp -> manifest -> check` in exact order). If any gate fails, read the printed `Recovery hints`, fix the files, and re-run `desk.py seal` before calling `python tools/desk.py submit <work-id>`.
