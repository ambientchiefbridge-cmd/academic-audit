"""Shared navigation and resources for the directory, reports and reference tools."""
from html import escape
from pathlib import Path

PRIMARY = [
    ("audits", "Completed Audits", "Audits"),
    ("check", "Check References", "Check references"),
    ("queue", "Priority Queue", "Queue"),
    ("network", "Audit Map", "Audit Map"),
    ("methods", "Taxonomy", "Methods"),
]
DIRECTORIES = [
    ("journals", "Journals", "Journals"),
    ("institutions", "Institutions", "Institutions"),
    ("subfields", "Subfields", "Subfields"),
    ("authors", "Authors (ORCID)", "Authors"),
    ("editors", "Editors (JATS)", "Editors"),
    ("roster", "Law Review Roster", "Law reviews"),
]
PROJECT = [
    ("about", "About", "About the project"),
    ("contributors", "Contributors", "Contributors"),
    ("tipline", "Anonymous Tipline", "Tip a paper"),
    ("donate", "Donate", "Donate"),
]
DOWNLOADS = ("audits.jsonl", "by_journal.csv", "by_subfield.csv", "by_institution.csv", "by_taxonomy.csv",
             "by_contributor.csv", "by_model.csv", "by_author_orcid.csv", "by_editor.csv", "law_review_authors.csv",
             "priority_queue.csv", "network_graph.json", "network_clusters.csv", "citation_exposure.json", "notifications.csv")
REPO = "https://github.com/ambientchiefbridge-cmd/academic-audit"


def route(active):
    return next((slug for slug, name, _ in PRIMARY + DIRECTORIES + PROJECT if name == active),
                "home" if active == "Overview" else "help")


ASSETS = ("academic.css", "directory.css", "report.css", "navigation.js", "portico.svg")


def publish_assets(docs: Path) -> None:
    """Support both a standalone audit render and a full site rebuild."""
    target = docs / "assets"
    target.mkdir(parents=True, exist_ok=True)
    for name in ASSETS:
        data = (Path(__file__).parent / "site_assets" / name).read_bytes()
        output = target / name
        if not output.exists() or output.read_bytes() != data:
            output.write_bytes(data)


def assets(prefix):
    return (f'<link rel="stylesheet" href="{prefix}assets/academic.css">\n'
            f'<script defer src="{prefix}assets/navigation.js"></script>')


def header(prefix, active):
    current = route(active)
    def links(items):
        markup = []
        for slug, _, title in items:
            state = ' class="active" aria-current="page"' if current == slug else ""
            markup.append(f'<a href="{prefix}{slug}/index.html"{state}>{title}</a>')
        return "".join(markup)
    more = current not in {s for s, _, _ in PRIMARY} and current not in ("home","help")
    return f"""
<a href="#main" class="skip">Skip to content</a>
<header class="site-header" id="top">
  <div class="header-inner">
    <a class="brand" href="{prefix}index.html" aria-label="Academic Audit home"><svg width="34" height="34" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 8q8-2 16 3 8-5 16-3v21q-8-2-16 2-8-4-16-2Z M18 11v20"/><path d="m10 18 5 5 12-13" stroke="#70debd" stroke-width="3"/></svg>Academic Audit</a>
    <nav aria-label="Main">
      <div class="primary">{links(PRIMARY)}</div>
      <details class="directory">
        <summary class="{'active' if more else ''}"><span>Explore</span><span>Menu</span></summary>
        <div class="destinations">
          <div class="mobile-links"><strong>Browse</strong>{links(PRIMARY)}</div>
          <div><strong>Directories</strong>{links(DIRECTORIES)}</div>
          <div><strong>Project</strong>{links(PROJECT)}<a href="{REPO}">GitHub ↗</a></div>
        </div>
      </details>
    </nav>
    <a href="{prefix}help/index.html" class="nav-btn nav-btn-primary"{' aria-current="page"' if current == 'help' else ''}>Contribute</a>
  </div>
</header>"""


def footer(prefix, report_links=""):
    exports = "".join(f'<a href="{prefix}data/{name}">{name}</a>' for name in DOWNLOADS)
    return f"""
<footer class="site-footer">
  <div class="foot-row"><a class="foot-brand" href="{prefix}index.html">Academic Audit</a>
    <a href="{prefix}about/index.html">About &amp; licensing</a>
    <a href="{prefix}methods/index.html">Methods</a>
    <a href="{prefix}tipline/index.html">Tip a paper</a>
    <a href="{REPO}">GitHub ↗</a>
    <a href="#top">Back to top ↑</a>
  </div>
{"  " + report_links if report_links else ""}
  <details class="exports"><summary>Open data and contributor files</summary>
    <div>{exports}<a href="{prefix}join.txt">join.txt</a><a href="{prefix}llms.txt">llms.txt</a></div>
  </details>
</footer>"""


def breadcrumb(prefix, active):
    if active == "Overview":
        return ""
    label = next((label for _, name, label in PRIMARY + DIRECTORIES + PROJECT if name == active), "Contribute")
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{prefix}index.html">Home</a> / <span>{escape(label)}</span></nav>'


def article_nav(review, lab, exhibits):
    items = [("overview", "Summary")]
    if review:
        items.append(("headline-review", "Headline review"))
    items.append(("scope", "Evidence &amp; scope"))
    if lab:
        items.append(("explore-result", "Test the result"))
    if exhibits:
        items.append(("exhibits", "Exhibits"))
    items.extend([("report", "Original report"), ("verification", "Verification")])
    anchors = "".join(f'<a href="#{target}">{label}</a>' for target, label in items)
    return f"""<aside class="report-nav">
      <nav aria-label="Paper sections"><strong>On this page</strong>{anchors}</nav>
      <a class="return-archive" href="../index.html">← All audits</a>
    </aside>"""
