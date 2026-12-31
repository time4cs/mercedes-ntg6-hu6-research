"""Validate the static Pages artifact before publishing."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
site = root / "_site"
base = "https://time4cs.github.io/mercedes-ntg6-hu6-research/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for attr in ("href", "src"):
            if attrs.get(attr):
                self.links.append((tag, attrs[attr]))


pages = {p.relative_to(site).as_posix(): Page(p) for p in site.rglob("*.html")}
urls = {e.text for e in ElementTree.parse(site / "sitemap.xml").iterfind(".//{*}loc")}
assert len(pages) >= 425 and urls == {base + name for name in pages}, "Sitemap mismatch"
seen = set()
queue = ["index.html"]
while queue:
    name = queue.pop()
    if name in seen:
        continue
    seen.add(name)
    for tag, link in pages[name].links:
        url = urljoin(base + name, link)
        if not url.startswith(base):
            continue
        parts = urlsplit(url[len(base):])
        dest = parts.path or "index.html"
        if dest.endswith("/"):
            dest += "index.html"
        assert (site / dest).is_file(), (name, link)
        if dest in pages:
            if parts.fragment:
                assert parts.fragment in pages[dest].ids, (name, link)
            if tag == "a":
                queue.append(dest)
assert seen == pages.keys(), pages.keys() - seen
assert {"backup","integrity","zipCheck","zipResults","elf","elfSelect","elfRows","elfCSV","elfJSON","metadata","metaRows","metaSave"} <= pages["configuration-explorer.html"].ids
assert {"inventory", "evidence", "credits", "revisions", "provenance", "fileQuery", "fileType"} <= pages["archive-review.html"].ids
assert {"run", "clusterFile", "clusterPlay", "clusterScale", "cluster", "clusterMode", "both", "pair", "route", "panel", "mode", "demo", "stats", "full"} <= pages["projection-renderer.html"].ids
files = list(site.rglob("llms.txt"))
assert len(files) >= 15
for path in files:
    source = root / "docs" / path.relative_to(site)
    assert path.stat().st_size and path.read_bytes() == source.read_bytes(), source
    suffix = "" if path.parent == site else "." + path.parent.name
    json.loads((site / f"status{suffix}.json").read_text())
assert (site / "archive-review.html").read_text().count("revisions/") >= 5
assert "v0.7" in (site / "configuration-explorer.html").read_text()
print(f"Verified {len(pages)} pages and {len(files)} language inventories.")

# The shared .bar class clips content to an 8px progress track.
explorer_html = (site / "configuration-explorer.html").read_text(encoding="utf-8")
assert 'class="explorer-row"' in explorer_html and 'class="bar"' not in explorer_html
assert "className='bar result'" not in explorer_html

# Wiki links are external to Pages, but the Markdown sources live here.
import re
wiki = root / 'docs/wiki'
repo = 'https://github.com/time4cs/mercedes-ntg6-hu6-research'
home = repo + '/wiki'
for name, page in pages.items():
    lang = name.split('/')[0] if '/' in name and not name.startswith('models/') else 'en'
    if Path(name).name in ('index.html', 'status.html'):
        assert 'milestone-1' in page.ids, name
        assert ('a', repo + '/milestone/1') in page.links, name
        assert ('a', 'https://github.com/CyberNinjaNo9/MBUX-NTG6-Toolkit') in page.links, name
    guide = f'{home}/NTG6-{lang}'
    assert ('a', guide) in page.links, f'Missing localized Wiki link on {name}'
    if Path(name).name != 'index.html':
        assert ('a', home) in page.links, f'Missing Wiki index on {name}'
    if Path(name).name in ('models.html', 'status.html'):
        assert 'compatibility' in page.ids, name
    assert (wiki / f'NTG6-{lang}.md').is_file(), guide
for path in [root / 'README.md', *wiki.glob('*.md')]:
    content = path.read_text(encoding='utf-8')
    for slug in re.findall(re.escape(home) + r'/([\w-]+)', content):
        assert (wiki / (slug + '.md')).is_file(), (path, slug)
    if path.parent == wiki:
        for local in re.findall(re.escape(repo) + r'/(?:blob|tree)/main/([^#)]+)', content):
            assert (root / local).exists(), (path, local)
        for target in re.findall(re.escape(base) + r'([^)]*)\)', content):
            name, _, anchor = target.partition('#')
            page = pages[name or 'index.html']
            assert not anchor or anchor in page.ids, (path, target)
for index in ['Home.md', '_Sidebar.md']:
    contents = (wiki / index).read_text(encoding='utf-8')
    for chapter in wiki.glob('*.md'):
        if not chapter.name.startswith('_') and chapter.name != index:
            assert f'({home}/{chapter.stem})' in contents, (index, chapter)
print('Verified Wiki navigation, source paths and project site links.')

assert {"records", "findRecord", "pickLevel", "pickPlatform", "clearFilters"} <= pages["firmware-registry.html"].ids
assert (site / 'hu6-registry.json').read_bytes() == (root / 'research/hu6-registry.json').read_bytes()
for name in ['community-research.html', 'firmware-registry.html']:
    assert ('a', repo + '/issues/new?template=measurement-report.yml') in pages[name].links

# Localized pages must preserve control IDs, language switching and the report form.
for tool in ("configuration-explorer", "projection-renderer", "firmware-registry", "community-research"):
    name = tool + ".html"
    ru = "ru/" + name
    assert pages[name].ids == pages[ru].ids, name
    content = (site / ru).read_text()
    assert f'href="/mercedes-ntg6-hu6-research/{name}" hreflang="en" lang="en"' in content, ru
    assert "template=measurement-report-ru.yml" in content, ru
assert "by('records').children" in (site / "ru/registry.js").read_text()
assert (root / ".github/ISSUE_TEMPLATE/measurement-report-ru.yml").is_file()
