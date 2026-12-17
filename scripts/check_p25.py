"""Validate curated opportunities and optionally build the private lab's static dataset."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'opportunities/P25'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def index(path, key):
    items = rows(path)
    result = {r[key]: r for r in items}
    assert len(items) == len(result), path
    return result


def build():
    behaviors = index(ROOT / 'data/behaviors.csv', 'behavior_id')
    audited = index(ROOT / 'data/P24-reviewed.csv', 'behavior_id')
    sources = index(ROOT / 'data/sources.csv', 'source_id')
    terms = index(ROOT / 'opportunities/P06-culture-keyword-screen.csv', 'keyword')
    ideas = index(BASE / 'ideas.csv', 'id')
    focus = index(BASE / 'shortlist.csv', 'id')
    evidence = rows(BASE / 'evidence.csv')
    assert list(ideas) == [f'T{i:03}' for i in range(1, 101)]
    assert len({x['tool'] for x in ideas.values()}) == 100
    assert list(focus) == list(ideas)[:10]
    assert {e['id'] for e in evidence} == set(focus)
    assert len(set(e['url'] for e in evidence)) == len(evidence)
    for e in evidence:
        assert urlparse(e['url']).scheme == 'https' and e['note'] and e['label']
    data = []
    used = set()
    for i, (key, item) in enumerate(ideas.items()):
        assert item['stage'] == ('试用' if i < 3 else '已初查' if i < 10 else '待验证')
        assert all(item[k] for k in ('category', 'tool', 'problem', 'mvp', 'seed_query', 'model', 'experiment'))
        assert not any(item[k] for k in ('paid_orders', 'revenue', 'willingness_to_pay'))
        ids = item['behavior_ids'].split(',')
        used.update(ids)
        assert item['p24_ids'] == ','.join(k for k in ids if k in audited)
        refs = list(dict.fromkeys(s.strip() for k in ids for s in behaviors[k]['sources'].split(',')))
        assert refs == item['source_ids'].split(',')
        assert all(sources[s]['url'].startswith(('http://', 'https://')) for s in refs)
        kw = terms.get(item['seed_query'], {})
        for field, original in [('monthly_estimate', 'monthly_volume_estimate'), ('kd', 'KD'),
                                ('keyword_date', 'retrieved_date'), ('keyword_market', 'market'),
                                ('intent', 'intent_class')]:
            assert item[field] == kw.get(original, ''), key
        links = [e for e in evidence if e['id'] == key]
        if key in focus:
            assert any(e['kind'] == '讨论' for e in links)
            assert any(e['kind'] in ['竞品', '标价'] for e in links)
        facts = [dict(key=k, text=behaviors[k]['fact'], name=behaviors[k]['local_name'],
                      urls=[[s, sources[s]['url']] for s in behaviors[k]['sources'].split(',')])
                 for k in ids]
        data.append(dict(**item, detail=focus.get(key), evidence=links, facts=facts))
    print(len(behaviors), len(used), len(used & set(audited)), len(evidence),
          Counter(d['stage'] for d in data), Counter(d['category'] for d in data))
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--json', type=Path, help='optional export for a separate static UI')
    args = parser.parse_args()
    output = build()
    if args.json:
        args.json.write_text(json.dumps(output, ensure_ascii=False), encoding='utf-8')
