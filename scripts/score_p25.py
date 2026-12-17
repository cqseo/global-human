"""P25 experiment scoring. Unknowns remain blank. Scores are analyst judgments."""
import csv
import sys
from pathlib import Path

WEIGHTS = dict(pain=20, search=15, payment=15, seo=15, build=10,
               repeat=10, sharing=10, localization=5)
BASE = Path(__file__).resolve().parents[1] / 'opportunities/P25'


def score(row):
    known = 0
    got = 0
    for key, weight in WEIGHTS.items():
        value = row[key].strip()
        if not value:
            continue
        if value not in ('0', '1', '2', '3', '4', '5') or not row[key + '_basis'].strip():
            raise ValueError(f'{row["id"]} {key} 需 0 至 5 整数与依据')
        known += weight
        got += weight * int(value) // 5
    return [row['id'], known, got if known == 100 else '']


if __name__ == '__main__':
    with (BASE / 'scorecard.csv').open(encoding='utf-8-sig', newline='') as file:
        rows = list(csv.DictReader(file))
    assert [r['id'] for r in rows] == [f'T{i:03}' for i in range(1, 101)]
    output = csv.writer(sys.stdout, lineterminator='\n')
    output.writerow(['id', 'rated_weight', 'total_if_complete'])
    output.writerows(map(score, rows))
