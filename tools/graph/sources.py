"""Who said it: publisher, perspective and primary status of a source URL (framework 4.0.0).

A writer gives only the URL; the graph fills the publisher and the perspective from the domain, so no source is ever
stored without them:
  - publisher: the feed name in sources/harvest/feeds.csv for a known domain, else the registered domain itself;
  - perspective, relative to the parties of the fact (the actors and tiles it is about): A when the outlet's country is
    one of the parties, W when the outlet is Western (CLAUDE.md §4), T otherwise; empty when the country is unknown;
  - primary: an official, intergovernmental or reference source (sources/refine/primary_domains.txt, and feeds with
    role "official"): one primary source is enough evidence for a fact (methodology v2.0 §5.2).
A value the writer gives explicitly is kept.
"""
import csv
import os
from urllib.parse import urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FEEDS = os.path.join(ROOT, 'sources', 'harvest', 'feeds.csv')
PRIMARY = os.path.join(ROOT, 'sources', 'refine', 'primary_domains.txt')
NO_REPUBLISH = os.path.join(ROOT, 'sources', 'harvest', 'no_republish.txt')

EU27 = {'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU',
        'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE'}
WESTERN = EU27 | {'US', 'CA', 'GB', 'NO', 'IS', 'CH', 'AU', 'NZ', 'EU'}
# Country-code top-level domains that differ from the ISO 3166 alpha-2 code
TLD_FIX = {'uk': 'GB', 'eu': 'EU'}
GENERIC_TLD = {'com', 'org', 'net', 'info', 'io', 'co', 'news', 'media', 'tv', 'int', 'gov', 'mil', 'edu', 'online',
               'press', 'world', 'global', 'eu'}

_feeds = None
_primary = None
_blocked = None


def domain(url):
    host = (urlparse(url).hostname or '').lower()
    return host[4:] if host.startswith('www.') else host


def _load_feeds():
    global _feeds
    if _feeds is None:
        _feeds = {}
        if os.path.exists(FEEDS):
            with open(FEEDS, encoding='utf-8-sig', newline='') as f:
                for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter=';'):
                    d = domain(r.get('url') or '')
                    if d and d not in _feeds:
                        _feeds[d] = {'publisher': r.get('name', ''), 'country': (r.get('country') or '').upper(),
                                     'role': r.get('role', '')}
    return _feeds


def _load_primary():
    global _primary
    if _primary is None:
        _primary = []
        if os.path.exists(PRIMARY):
            with open(PRIMARY, encoding='utf-8') as f:
                for line in f:
                    line = line.split('#', 1)[0].strip().lower()
                    if line:
                        _primary.append(line)
    return _primary


def not_linkable(url):
    """True for outlets that are never linked in public outputs (sources/harvest/no_republish.txt, CLAUDE.md §6):
    the graph is public, so they may be leads but never the source of a record."""
    global _blocked
    if _blocked is None:
        _blocked = []
        if os.path.exists(NO_REPUBLISH):
            with open(NO_REPUBLISH, encoding='utf-8') as f:
                for line in f:
                    line = line.split('#', 1)[0].strip().lower()
                    if line:
                        _blocked.append(line[4:] if line.startswith('www.') else line)
    d = domain(url)
    return any(d == b or d.endswith('.' + b) for b in _blocked)


def _feed(d):
    feeds = _load_feeds()
    parts = d.split('.')
    for i in range(len(parts) - 1):  # news.example.com -> example.com
        hit = feeds.get('.'.join(parts[i:]))
        if hit:
            return hit
    return None


def is_primary(url):
    d = domain(url)
    if not d:
        return False
    f = _feed(d)
    if f and f['role'] == 'official':
        return True
    for p in _load_primary():
        if p.startswith('.'):
            if d.endswith(p) or d == p[1:]:
                return True
        elif d == p or d.endswith('.' + p):
            return True
    return False


def country(url):
    """ISO alpha-2 country of the outlet (feeds.csv, else the country-code TLD), or ''."""
    d = domain(url)
    f = _feed(d)
    if f and f['country']:
        return f['country']
    tld = d.rsplit('.', 1)[-1] if '.' in d else ''
    if tld in TLD_FIX:
        return TLD_FIX[tld]
    if len(tld) == 2 and tld not in GENERIC_TLD:
        return tld.upper()
    return ''


def publisher(url):
    d = domain(url)
    f = _feed(d)
    if f and f['publisher']:
        return f['publisher']
    return d


def perspective(url, parties):
    """W / A / T relative to `parties` (ISO alpha-2 codes of the states the fact is about); '' if unknown."""
    c = country(url)
    if not c:
        return ''
    if c in parties or (c == 'EU' and parties & EU27) or (c in EU27 and 'EU' in parties):
        return 'A'
    return 'W' if c in WESTERN else 'T'


def complete(srcs, parties=frozenset()):
    """Fill publisher and perspective where the writer left them out; mark primary sources."""
    out = []
    for s in srcs or []:
        s = dict(s)
        url = s.get('url', '')
        if not s.get('publisher'):
            s['publisher'] = publisher(url)
        if not s.get('perspective'):
            s['perspective'] = perspective(url, set(parties))
        s.setdefault('rating', '')
        if is_primary(url):
            s['primary'] = True
        out.append(s)
    return out


def meets_standard(srcs):
    """Evidence standard (methodology v2.0 §5.2): a primary source, or two independent sources (different publishers)
    from different sides (different perspectives, when both are known). Returns (ok, reason)."""
    srcs = srcs or []
    if any(s.get('primary') or is_primary(s.get('url', '')) for s in srcs):
        return True, 'primary source'
    for i, a in enumerate(srcs):
        for b in srcs[i + 1:]:
            if domain(a.get('url', '')) == domain(b.get('url', '')) or a.get('publisher') == b.get('publisher'):
                continue
            pa, pb = a.get('perspective', ''), b.get('perspective', '')
            if pa and pb and pa == pb:
                continue
            return True, 'two independent sources from different sides'
    return False, 'needs a primary source, or two sources from different publishers and different sides'
