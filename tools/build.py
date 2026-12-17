"""Rebuild the publication lists and bibliography. Requires only Python 3.9+."""
from html import escape
from itertools import groupby
import json, re
from pathlib import Path

folder = Path(__file__).resolve().parent
root = folder.parent
papers = json.loads((folder / 'publications.json').read_text(encoding='utf-8'))
preprints = json.loads((folder / 'preprints.json').read_text(encoding='utf-8'))
entries = papers + preprints
ids = [p['id'] for p in entries]
assert len(ids) == len(set(ids)), "Each record needs its own id."
assert all(re.fullmatch(r'[a-z0-9-]+', i) for i in ids)
def identifier(p):
    if 'arxiv' in p: return p['arxiv']
    link = p.get('preprint', p.get('url', ''))
    if link.startswith('https://arxiv.org/abs/'): return link.rsplit('/',1)[-1]
    return None
numbers = [identifier(p) for p in entries if identifier(p)]
assert len(numbers) == len(set(numbers)), "An arXiv record appears twice."
assert all(re.fullmatch(r'\d{4}\.\d{4,5}', n) for n in numbers)
for p in entries:
    for field in ['url','preprint','code']:
        if field in p: assert p[field].startswith('https://'), p['id']

def selected(records):
    return sorted([p for p in records if p.get('selected')], key=lambda p:p['selected'])

def link(url, label):
    return f'<a href="{escape(url)}">{escape(label)}</a>'

def record(p):
    num = identifier(p)
    title = p['title']
    authors = escape(p['authors']).replace('Chengkai Huang','<strong>Chengkai Huang</strong>')
    authors = authors.replace('*','<sup>*</sup>').replace('†','<sup>†</sup>')
    resources = []
    extra = ''
    if 'arxiv' in p:
        url = 'https://arxiv.org/abs/' + num
        venue = link(url, 'arXiv:' + num) + ', 20' + num[:2]
        extra = ' data-kind="Preprint"'
    else:
        url = p['url']
        name = escape(p['venue'])
        venue = f'<em>{name}</em> ' + str(p['year']).replace('Accepted','(accepted)')
        if p.get('oral'): venue += ' <span class="oral">(Oral)</span>'
        if url.startswith('https://doi.org/'):
            resources.append(link(url,'DOI'))
        elif url.startswith('https://aclanthology.org/'):
            resources.append(link(url,'ACL Anthology'))
        elif not url.startswith('https://arxiv.org/') and not url.endswith('.pdf'):
            resources.append(link(url,'Proceedings'))
        if num: resources.append(link('https://arxiv.org/abs/'+num,'arXiv'))
    if url.startswith('https://aclanthology.org/'): pdf = url.rstrip('/')+'.pdf'
    elif num: pdf = 'https://arxiv.org/pdf/'+num
    elif url.endswith('.pdf'): pdf=url
    else: pdf=None
    if pdf: resources.append(link(pdf,'PDF'))
    if p.get('code'): resources.append(link(p['code'],'Code'))
    res=' '.join(f'<span class="resource">[{l}]</span>' for l in resources)
    return f'''    <article class="paper" id="{p['id']}" data-topic="{escape(p['area'])}"{extra}>
      <h3>{link(url,title)}</h3>
      <p class="authors">{authors}</p>
      <p class="source">{venue} &nbsp;{res}</p>
    </article>'''

def block(records):
    return '\n'.join(record(p) for p in records)

def insert(filename, key, markup):
    file = root / filename
    old = file.read_text(encoding='utf-8')
    start,end = f'<!-- {key}:start -->',f'<!-- {key}:end -->'
    assert old.count(start) == old.count(end) == 1
    file.write_text(old.split(start)[0]+start+'\n'+markup+'\n  '+end+old.split(end)[1],encoding='utf-8')

def bibliography():
    out=[]
    for rec in preprints:
        names = rec['authors'].replace('†','').replace('*','').replace(', ',' and ')
        aid = rec['arxiv']
        key = rec['id'].replace('-','')+aid[:4]
        out.append(f"""@misc{{{key},
  title = {{{{{rec['title']}}}}},
  author = {{{names}}},
  year = {{20{aid[:2]}}},
  archivePrefix = {{arXiv}},
  eprint = {{{aid}}},
  url = {{https://arxiv.org/abs/{aid}}}
}}""")
    (root / 'assets/files/preprints.bib').write_text('\n\n'.join(out)+'\n',encoding='utf-8')

if __name__ == '__main__':
    imgs = [f for f in (root/'assets/img').glob('portrait.*') if f.suffix.lower() in ('.jpg','.jpeg','.png','.webp')]
    assert len(imgs)<=1, "Keep only one portrait in assets/img."
    photo = f'  <div class="portrait"><img src="assets/img/{escape(imgs[0].name)}" alt="Chengkai Huang" fetchpriority="high"></div>' if imgs else ''
    insert('index.html','portrait',photo)
    insert('index.html','papers' ,block(selected(papers)))
    insert('index.html','preprints',block(selected(preprints)))
    sections=[]
    for year,group in groupby(papers, lambda p: str(p['year'])):
        tag = 'accepted' if year=='Accepted' else 'year-'+year
        sections.append(f'  <section id="{tag}" class="year-group">\n    <h2>{escape(year)}</h2>\n{block(group)}\n  </section>')
    insert('publications.html','papers','\n'.join(sections))
    insert('publications.html','preprints',block(preprints))
    bibliography()
    print(f'{len(papers)} papers and tutorial entries, {len(preprints)} preprints, {len(numbers)} arXiv links.')
