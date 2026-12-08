"""Wikidata query service client: one polite, cached SPARQL GET (stdlib only)."""
import hashlib
import json
import os
import time
import urllib.parse
import urllib.request

from .fetch import raw_path

ENDPOINT = 'https://query.wikidata.org/sparql'
UA = 'worldstate-forecast/4.2 (open research; https://github.com/pstepien-labs/worldstate-forecast)'


def query(q, cache_tag, refresh=False):
    """Bindings of a SPARQL query as a list of {var: value}; cached under data/board_raw/wikidata/."""
    from datetime import date
    h = hashlib.sha1(q.encode()).hexdigest()[:12]
    cache = raw_path('wikidata', date.today().strftime('%G-W%V'), f'{cache_tag}_{h}.json')  # fresh every week
    if os.path.exists(cache) and not refresh:
        data = json.load(open(cache, encoding='utf-8'))
    else:
        url = ENDPOINT + '?' + urllib.parse.urlencode({'query': q, 'format': 'json'})
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/sparql-results+json'})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.loads(r.read().decode('utf-8'))
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(10 * (attempt + 1))
        with open(cache, 'w', encoding='utf-8') as f:
            json.dump(data, f)
    return [{k: v['value'] for k, v in b.items()} for b in data['results']['bindings']]


def qid(uri):
    return uri.rsplit('/', 1)[-1]
