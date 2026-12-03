"""Shared paths, CSV helpers and parameters of the World Board."""
import csv
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
WB = os.path.join(ROOT, 'world_board')
RAW = os.path.join(ROOT, 'data', 'board_raw')


def wb_path(*p):
    return os.path.join(WB, *p)


def raw_path(*p):
    path = os.path.join(RAW, *p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8-sig', newline='') as f:
        return [r for r in csv.DictReader(f, delimiter=';') if not (next(iter(r.values()), '') or '').startswith('#')]


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(k, '') if isinstance(r, dict) else r[i] for i, k in enumerate(header)])
    os.replace(tmp, path)


def append_csv(path, header, rows):
    new = not os.path.exists(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'a', encoding='utf-8-sig' if new else 'utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';', quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
        if new:
            w.writerow(header)
        for r in rows:
            w.writerow([r.get(k, '') for k in header])


def read_json(path, default=None):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(tmp, path)


def params():
    """Parameters of the specification (world_board/weights.csv): name -> float."""
    out = {}
    for r in read_csv(wb_path('weights.csv')):
        try:
            out[r['name']] = float(r['value'])
        except (KeyError, ValueError):
            pass
    return out


# Economic channels (spec §3.2): HS codes of the dependence, and the default criticality.
CHANNELS = {
    'energy': {'hs': ['2709', '2710', '2711', '2716'], 'k': 1.0},
    'materials': {'hs': ['2805', '2846', '2844', '8105', '282520', '283691', '2504', '8112'], 'k': 0.9},
    'technology': {'hs': ['8541', '8542', '8517', '8486'], 'k': 0.9},
    'food': {'hs': ['1001', '1005', '1006', '3102', '3103', '3104', '3105'], 'k': 0.8},
    'market': {'hs': ['TOTAL'], 'k': 0.6},
}
