"""Build a dated research note and a flat, citable cross-tab from the published records."""
import csv
import html
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'data/ai-crawler-benchmark-summary.json'
SLUGS = {
    'AI & LLM Platforms':'ai',
    'B2B SaaS & Marketing':'saas',
    'Developer Docs & Cloud Infra':'docs',
    'E-commerce & Marketplaces':'commerce',
    'News, Media & Publishing':'news',
}
STATES = [(False, 'Not detected'), (True, 'Detected'), (None, 'Unknown')]


def counts(rows):
    return tuple(sum(r['allows_ai_search'] is s for r in rows) for s in (True,False,None))


def build():
    obj = json.loads(SOURCE.read_text())
    if obj['updatedAt'] != '2026-12-12':
        raise ValueError('Review the narrative against the new snapshot before updating this edition.')
    rows = [r for r in obj['domains'] if r['sector'] != '_canary_verification']
    if len(rows) != 500 or {r['sector'] for r in rows} != set(SLUGS):
        raise ValueError('Unexpected cohort')
    buf = io.StringIO(newline='')
    writer = csv.writer(buf,lineterminator='\n')
    writer.writerow(['snapshot','sector','llms_txt','oai_searchbot_allowed','oai_searchbot_blocked','oai_searchbot_unknown','domains'])
    groups = {}
    for sector in [*SLUGS, 'All sectors']:
        for flag, label in STATES:
            sample = [r for r in rows if (sector == 'All sectors' or sector == r['sector']) and r['has_llms_txt'] is flag]
            triple = counts(sample)
            if sum(triple) != len(sample):
                raise ValueError('Unexpected rule value')
            groups[sector,flag] = triple
            writer.writerow([obj['updatedAt'],sector,label,*triple,len(sample)])
    if [groups['All sectors',s] for s,_ in STATES] != [(185,30,16),(198,0,1),(26,3,41)]:
        raise ValueError('Recheck every claim before publishing')
    def line(label, triple, href):
        a,b,u = triple
        total = a+b+u
        bars = ''.join(f'<span style="width:{100*n/total:.5f}%"></span>' for n in triple)
        return f'<tr><th scope="row"><a href="{href}">{html.escape(label)}</a></th><td><div class="bars" aria-hidden="true">{bars}</div></td><td>{a}</td><td>{b}</td><td>{u}</td><td>{total}</td></tr>'
    overall = ''.join(line(label, groups['All sectors',flag], './#policy='+key)
                      for (flag,label),key in zip(STATES,['missing','llms','unmeasured']))
    breakdown = ''.join(line(name,groups[name,False],'./#policy=missing&amp;sector='+slug)
                        for name,slug in SLUGS.items())
    template = (ROOT / 'note.template.html').read_text()
    return {'search-access.html':template.replace('<!-- ALL -->',overall).replace('<!-- BY_SECTOR -->',breakdown),
            'search-access.csv':buf.getvalue()}


if __name__ == '__main__':
    for name, body in build().items():
        (ROOT / 'docs' / name).write_text(body)
