"""Regenerate the static publication lists with Python 3.9+. No packages required."""
from pathlib import Path
import json
import re
from html import escape
from itertools import groupby

root = Path(__file__).resolve().parents[1]
papers = json.loads((root / 'tools/publications.json').read_text(encoding='utf-8'))
ids = [p['id'] for p in papers]
if len(set(ids)) != len(ids) or any(not re.fullmatch('[a-z0-9-]+', i) for i in ids):
    raise ValueError('Use unique lowercase IDs containing letters, numbers and hyphens only.')
for p in papers:
    for k in ['url', 'code', 'preprint']:
        if k in p and not p[k].startswith('https://'):
            raise ValueError('Links should start with https://')

def record(p, featured=False):
    venue = escape(p['venue'])
    year = str(p['year'])
    oral = '<span class="oral">Oral</span>' if p.get('oral') else ''
    title = escape(p['title'])
    authors = escape(p['authors']).replace('Chengkai Huang', '<strong>Chengkai Huang</strong>')
    url = escape(p['url'])
    links = []
    for key, label in [('url', 'arXiv' if 'arxiv.org' in url else 'Paper'), ('preprint', 'arXiv'), ('code', 'Code')]:
        if key in p:
            links.append(f'<a href="{escape(p[key])}" aria-label="{label} for {title}">{label}</a>')
    summary = '<p class="summary">' + escape(p['summary']) + '</p>' if featured else ''
    return f'''    <article class="paper" id="{p['id']}" data-topic="{escape(p['area'])}">
      <div class="venue">{venue}<span class="year">{year}</span>{oral}</div>
      <div class="info">
        <h3><a href="{url}">{title}</a></h3>
        <p class="authors">{authors}</p>
        {summary}
        <div class="resources">{' '.join(links)}</div>
      </div>
    </article>'''

def replace(filename, text):
    target = root / filename
    old = target.read_text(encoding='utf-8')
    a, b = '<!-- papers:start -->', '<!-- papers:end -->'
    assert old.count(a) == old.count(b) == 1
    new = old.split(a)[0] + a + '\n' + text + '\n  ' + b + old.split(b)[1]
    target.write_text(new, encoding='utf-8')

if __name__ == '__main__':
    sections = []
    for year, group in groupby(papers, lambda p: str(p['year'])):
        items = '\n'.join(record(p) for p in group)
        sections.append(f'  <section class="year-group"><h2>{escape(year)}</h2>\n{items}\n  </section>')
    replace('publications.html', '\n'.join(sections))
    replace('index.html', '\n'.join(record(p, True) for p in papers if p.get('summary')))
    print(f'Built the archive and homepage from {len(papers)} entries.')
