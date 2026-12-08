"""World graph, schema 4 (framework 4.0.0): validation at write time, end vs retract, observed vs valid_from, moves,
measures, claims and the evidence standard, named queries, source attribution, lead matching, index."""
import json
import os
import shutil
import sqlite3
import tempfile
import time
import unittest

from tools.graph import __main__ as gcli
from tools.graph import claims, queries, sources, store

SRC = [{'url': 'https://example.invalid/a', 'publisher': 'X', 'perspective': 'W', 'rating': 'A1'}]


class GraphTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self._g, self._i, self._s = store.GRAPH, gcli.INDEX, claims.STAGING
        store.GRAPH = os.path.join(self.d, 'g')
        gcli.INDEX = os.path.join(self.d, 'index.sqlite')
        claims.STAGING = os.path.join(self.d, 'staging')
        g = store.Graph()
        g.add_nodes([{'id': f'ACT:{c}', 'type': 'actor', 'kind': 'state', 'name': c, 'props': {'iso2': c[:2]}}
                     for c in ('USA', 'POL', 'RUS', 'MLI', 'FRA', 'UKR')]
                    + [{'id': 'INS:NATO', 'type': 'instrument', 'kind': 'defence_treaty', 'name': 'NATO'}], 't')

    def tearDown(self):
        store.GRAPH, gcli.INDEX, claims.STAGING = self._g, self._i, self._s
        shutil.rmtree(self.d)

    def edge(self, **kw):
        r = {'type': 'MEMBER_OF', 'from': 'ACT:POL', 'to': 'INS:NATO', 'observed': '2026-12-04', 'sources': SRC}
        r.update(kw)
        return r

    def test_refusals_at_write_time(self):
        g = store.Graph()
        for bad, msg in ((self.edge(to='ACT:POL'), 'itself'), (self.edge(to='INS:XXX'), 'does not exist'),
                         (self.edge(sources=[]), 'source'), (self.edge(type='FRIENDSHIP'), 'unknown edge type'),
                         (self.edge(sources=[{'url': 'https://x.invalid'}]), 'publisher'),
                         (self.edge(observed=''), 'observed'), (self.edge(valid_from='1999'), 'valid_from'),
                         (self.edge(valid_from='2027-01-01'), 'after observed'),
                         (self.edge(type='FORCES_PRESENCE', to='INS:NATO'), 'must be a'),
                         (self.edge(type='ARMED_CONFLICT', **{'from': 'ACT:RUS', 'to': 'ACT:UKR'}), 'intensity'),
                         (self.edge(type='SANCTIONS', **{'from': 'ACT:USA', 'to': 'ACT:RUS'}, props={'scope': 'mild'}), 'scope'),
                         (self.edge(type='OWNS', **{'from': 'ACT:USA', 'to': 'ACT:RUS'}, props={'share': 2}), 'share')):
            with self.assertRaises(store.GraphError) as cm:
                g.assert_edges([bad], 't')
            self.assertIn(msg, str(cm.exception))
        self.assertEqual(store.load('edges.jsonl'), [])  # nothing refused was written
        with self.assertRaises(store.GraphError):  # a government node needs a source
            g.add_nodes([{'id': 'ACT:GOV_POL', 'type': 'actor', 'kind': 'government', 'name': 'Government of Poland'}], 't')
        with self.assertRaises(store.GraphError):  # ids carry their type
            g.add_nodes([{'id': 'ACT:CRIMEA', 'type': 'territory', 'kind': 'occupied', 'name': 'Crimea',
                          'props': {'source': 'https://x.invalid', 'state': 'ACT:UKR'}}], 't')

    def test_observed_valid_from_end_retract_and_time(self):
        g = store.Graph()
        g.assert_edges([self.edge(type='FORCES_PRESENCE', **{'from': 'ACT:FRA', 'to': 'ACT:MLI'}, observed='2020-06-01',
                                  valid_from='2013-01-11')], 't')
        key = 'E:FORCES_PRESENCE:ACT:FRA:ACT:MLI'
        g.assert_edges([{'op': 'end', 'key': key, 'valid_to': '2022-08-15', 'sources': SRC}], 't')
        self.assertEqual(len(g.state_at('2015-01-01')), 1)        # from its sourced start
        self.assertEqual(len(g.state_at('2026-12-01')), 0)        # ended in reality
        g.assert_edges([self.edge()], 't')                        # no valid_from: counts from observed
        self.assertEqual(len(g.state_at('2026-12-03')), 0)
        self.assertEqual(len(g.state_at('2026-12-04')), 1)
        before = g.edges_log[-1]['recorded_at']
        time.sleep(1.1)
        g.assert_edges([{'op': 'retract', 'key': 'E:MEMBER_OF:ACT:POL:INS:NATO', 'notes': 'wrong record'}], 't')
        self.assertEqual(len(g.state_at('2026-12-05')), 0)        # retracted: never counted
        self.assertEqual(len(g.state_at('2026-12-05', recorded_by=before)), 1)  # as known back then
        self.assertEqual(store.Graph().check(), [])

    def test_moves_carry_responses_and_no_words(self):
        g = store.Graph()
        mv = {'id': 'MV-20261205-01', 'date': '2026-12-04', 'actor': 'ACT:RUS', 'targets': ['ACT:UKR'], 'type': 'Force used',
              'dimension': 'security', 'status': 'executed', 'sources': SRC}
        for bad, msg in ((dict(mv, type='Signal'), 'words are not moves'), (dict(mv, targets=[]), 'at least one target'),
                         (dict(mv, targets=['ACT:RUS']), 'itself'), (dict(mv, id='MV-1'), 'id must look'),
                         (dict(mv, responds_to=['MV-20261201-01']), 'not a recorded move'), (dict(mv, status='planned'), 'status')):
            with self.assertRaises(store.GraphError) as cm:
                g.record_moves([bad])
            self.assertIn(msg, str(cm.exception))
        g.record_moves([mv])
        g.record_moves([dict(mv, id='MV-20261206-01', actor='ACT:USA', targets=['ACT:RUS'], type='Trade measure',
                             dimension='economic', status='in force', responds_to=['MV-20261205-01'])])
        with self.assertRaises(store.GraphError):
            g.record_moves([mv])                                  # ids are unique
        with self.assertRaises(store.GraphError):
            g.assert_edges([self.edge(by='MV-20261207-01')], 't')  # the move must be recorded first
        g.assert_edges([self.edge(by='MV-20261205-01')], 't')
        out = '\n'.join(queries.responses('MV-20261205-01', store.Graph()))
        self.assertIn('answered by:', out)
        self.assertIn('MV-20261206-01', out)
        g.record_moves([{'op': 'retract', 'id': 'MV-20261206-01', 'notes': 'not in force yet'}])
        self.assertNotIn('MV-20261206-01', store.Graph().moves())
        self.assertEqual(store.Graph().check(), [])

    def test_measures_raw_flows_and_ranges(self):
        from tools.graph.reads import arms_shares_at, strength_at, trade_flows_at
        g = store.Graph()
        m = lambda **kw: dict({'metric': 'gdp_usd', 'subject': 'ACT:POL', 'period': '2024', 'value': 9e11, 'sources': SRC}, **kw)
        for bad, msg in ((m(metric='trade_exposure'), 'unknown metric'), (m(subject='ACT:XXX'), 'not an actor'),
                         (m(period='24'), 'YYYY'), (m(value=-1), '>= 0'), (m(sources=[]), 'source'),
                         (m(metric='trade_value_usd', object='ACT:USA', channel='energy', value=5), 'flow'),
                         (m(metric='arms_import_share', object='ACT:USA', period='2021-2025', value=1.5), '[0, 1]'),
                         (m(metric='arms_import_share', object='ACT:USA', period='2025', value=0.5), 'YYYY-YYYY')):
            with self.assertRaises(store.GraphError) as cm:
                g.record_measures([bad], 't')
            self.assertIn(msg, str(cm.exception))
        g.record_measures([m(), m(period='2025', value=9.5e11)], 't')
        self.assertEqual(g.record_measures([m()], 't'), [])                    # unchanged: not written again
        before = g.measures_log[-1]['recorded_at']
        time.sleep(1.1)
        g.record_measures([m(period='2025', value=9.7e11)], 't')               # a revised figure is a new record
        self.assertEqual(strength_at('2026-12-01', g)['POL']['gdp_usd'], 9.7e11)
        self.assertEqual(strength_at('2024-06-30', g)['POL']['gdp_usd'], 9e11)
        self.assertEqual(strength_at('2026-12-01', g, recorded_by=before)['POL']['gdp_usd'], 9.5e11)
        g.record_measures([m(metric='arms_import_share', subject='ACT:USA', object='ACT:POL', period='2021-2025', value=0.44)], 't')
        self.assertEqual(arms_shares_at('2025-06-01', g), {('USA', 'POL'): 0.44})  # a range counts from its last year
        self.assertEqual(arms_shares_at('2024-06-01', g), {})
        t = lambda a, v, y: {'metric': 'trade_value_usd', 'subject': f'ACT:{a}', 'object': 'ACT:MLI', 'channel': 'market',
                             'period': y, 'value': v, 'props': {'flow': 'X'}, 'sources': SRC}
        g.record_measures([t('FRA', 4e8, '2022'), t('RUS', 1e8, '2022'), t('RUS', 3e8, '2023')], 't')
        self.assertEqual([(r['partner'], r['value']) for r in trade_flows_at('2026-12-01', g)], [('RUS', 3e8)])  # one year
        self.assertEqual(store.Graph().check(), [])

    def test_claims_evidence_standard_and_promote(self):
        g = store.Graph()
        weak = [{'url': 'https://onepaper.example.com/a'}]
        two = [{'url': 'https://onepaper.example.com/a'}, {'url': 'https://another.example.org/b'}]
        primary = [{'url': 'https://www.nato.int/cps/en/natohq/topics_52044.htm'}]
        cid1 = claims.file_claim('record-move', {'id': 'MV-20261205-01', 'date': '2026-12-04', 'actor': 'ACT:RUS',
                                                 'targets': ['ACT:MLI'], 'type': 'Presence', 'dimension': 'security',
                                                 'status': 'executed', 'sources': two}, items=['abc123'], run='G-T', graph=g)
        cid2 = claims.file_claim('assert-edge', {'type': 'FORCES_PRESENCE', 'from': 'ACT:RUS', 'to': 'ACT:MLI',
                                                 'observed': '2026-12-05', 'sources': two, 'by': 'MV-20261205-01'},
                                 run='G-T', graph=g)  # refers to a move that is still only a claim
        cid3 = claims.file_claim('assert-edge', self.edge(sources=weak), run='G-T', graph=g)
        cid4 = claims.file_claim('assert-edge', self.edge(**{'from': 'ACT:FRA'}, sources=primary), run='G-T', graph=g)
        cid5 = claims.file_claim('assert-edge', self.edge(**{'from': 'ACT:USA'}, sources=[{'url': 'https://www.rt.com/x'}] + two),
                                 run='G-T', graph=g)
        claims.file_claim('checked', {'node': 'ACT:UKR', 'date': '2026-12-05'}, run='G-T', graph=g)
        with self.assertRaises(store.GraphError):  # structure is checked when a claim is filed
            claims.file_claim('assert-edge', self.edge(type='LIKES'), run='G-T', graph=g)
        done, rejected = claims.promote('G-T', store.Graph(), check_links=False)
        self.assertEqual({c for c, _r in done}, {cid1, cid2, cid4, 'C-000006'})
        self.assertEqual({c for c, _w in rejected}, {cid3, cid5})
        self.assertIn('primary source', dict(rejected)[cid3])
        self.assertIn('no_republish', dict(rejected)[cid5])
        g = store.Graph()
        mv = g.moves()['MV-20261205-01']
        self.assertEqual(mv['items'], ['abc123'])                       # provenance down to the harvest item
        self.assertTrue(all(s['publisher'] for s in mv['sources']))    # publisher filled from the domain
        self.assertEqual(claims.pending(), [])
        self.assertEqual(claims.last_checked()['ACT:UKR'], '2026-12-05')
        self.assertEqual(g.check(), [])

    def test_dead_links_are_rejected_and_outages_wait(self):
        g = store.Graph()
        two = [{'url': 'https://a.example.com/x'}, {'url': 'https://b.example.org/y'}]
        claims.file_claim('assert-edge', self.edge(sources=two), run='L', graph=g)
        orig = claims.link_status
        try:
            def outage(url, timeout=15):
                raise claims.Unreachable('offline')
            claims.link_status = outage
            self.assertEqual(claims.promote('L', store.Graph()), ([], []))
            self.assertEqual(len(claims.pending()), 1)              # still pending, not rejected
            claims.link_status = lambda url, timeout=15: 404 if 'b.example' in url else 200
            done, rejected = claims.promote('L', store.Graph())
            self.assertIn('dead source link', rejected[0][1])
        finally:
            claims.link_status = orig

    def test_sources_perspective_and_primary(self):
        self.assertTrue(sources.is_primary('https://www.state.gov/x'))
        self.assertTrue(sources.is_primary('https://eur-lex.europa.eu/x'))
        self.assertFalse(sources.is_primary('https://www.bbc.com/news/x'))
        self.assertEqual(sources.perspective('https://www.kremlin.ru/x', {'RU', 'UA'}), 'A')
        self.assertEqual(sources.perspective('https://www.lemonde.fr/x', {'RU', 'UA'}), 'W')
        self.assertEqual(sources.perspective('https://www.thehindu.co.in/x', {'RU', 'UA'}), 'T')
        ok, _ = sources.meets_standard(sources.complete([{'url': 'https://a.example.com'}, {'url': 'https://a.example.com/2'}]))
        self.assertFalse(ok)                                            # one outlet twice is one source

    def test_queries_card_levers_changes_coverage(self):
        g = store.Graph()
        g.assert_edges([self.edge(), self.edge(**{'from': 'ACT:USA'}),
                        self.edge(type='ARMED_CONFLICT', **{'from': 'ACT:RUS', 'to': 'ACT:UKR'}, props={'intensity': 'war'})], 't')
        card = '\n'.join(queries.tile_card('ACT:UKR', '2026-12-05', store.Graph()))
        self.assertIn('ARMED_CONFLICT', card)
        self.assertIn('government', card.split('topics with nothing recorded:')[1])
        lv = '\n'.join(queries.levers('ACT:POL', 'ACT:USA', '2026-12-05', store.Graph()))
        self.assertIn('INS:NATO', lv)
        self.assertIn('ARMED_CONFLICT', '\n'.join(queries.changes('2026-01-01', store.Graph())))
        rows = {r['node']: r for r in queries.coverage('2026-12-05', store.Graph())}
        self.assertEqual(rows['ACT:UKR']['topics'], {'conflict': 1})
        self.assertIn('government', rows['ACT:POL']['empty'])

    def test_index_and_sql(self):
        g = store.Graph()
        g.assert_edges([self.edge()], 't')
        gcli.build_index(store.Graph())
        rows = list(sqlite3.connect(gcli.INDEX).execute("SELECT frm, too, family FROM edges_now"))
        self.assertEqual(rows, [('ACT:POL', 'INS:NATO', 'membership')])


class CompletenessTest(GraphTest):
    def test_absence_is_unclear_until_the_topic_is_reviewed(self):
        from tools.refine import completeness as cm
        ref = os.path.join(self.d, 'world.csv')
        with open(ref, 'w', encoding='utf-8') as f:
            f.write('node;iso2;name;status;region;source\nACT:POL;PL;Poland;un_member;Europe;x\nACT:MLI;ML;Mali;un_member;Africa;x\n'
                    'ACT:XXX;XX;Nowhere;un_member;;x\n')
        old = cm.REF
        cm.REF = ref
        try:
            g = store.Graph()
            g.assert_edges([self.edge()], 't')
            rows = {r['node']: r for r in cm.audit('2026-12-05', 0, store.Graph())}
            self.assertEqual(rows['ACT:XXX']['entity'], 'no')
            self.assertEqual(rows['ACT:POL']['security_ties'], 'minimal')
            self.assertEqual(rows['ACT:POL']['security_ties_trust'], 'single source')  # one non-primary source
            self.assertEqual(rows['ACT:MLI']['conflict_coercion'], 'unclear')
            claims.file_claim('checked', {'node': 'ACT:MLI', 'date': '2026-12-05'}, run='t', graph=store.Graph())
            claims.file_claim('checked', {'node': 'ACT:MLI', 'date': '2026-12-05', 'topics': ['conflict']}, run='t', graph=store.Graph())
            claims.promote('t', store.Graph(), check_links=False)
            rows = {r['node']: r for r in cm.audit('2026-12-05', 0, store.Graph())}
            self.assertEqual(rows['ACT:MLI']['conflict_coercion'], 'no')          # reviewed in full: none exists
            self.assertEqual(rows['ACT:MLI']['security_ties'], 'unclear')         # a leads review says nothing about it
        finally:
            cm.REF = old


class IngestParsingTest(unittest.TestCase):
    def test_ucdp_government_names(self):
        from tools.ingest.ucdp import _govs
        self.assertEqual(_govs('Government of Russia (Soviet Union), Government of Belarus'), ['Russia', 'Belarus'])
        self.assertEqual(_govs('Government of DR Congo (Zaire)'), ['DR Congo'])
        self.assertEqual(_govs('IS'), [])

    def test_eu_sanctions_scope(self):
        from tools.ingest.eu_sanctions import scope
        m = lambda *t: {'measures': {'data': [{'type': {'data': {'title': x}}} for x in t]}}
        self.assertEqual(scope(m('Asset freeze and prohibition to make funds available', 'Restrictions on admission')), 'individuals')
        self.assertEqual(scope(m('Arms export', 'Asset freeze and prohibition to make funds available')), 'arms_embargo')
        self.assertEqual(scope(m('Telecommunications equipment')), 'export_controls')
        self.assertEqual(scope(m('Arms export', 'Crude oil', 'Financial measures')), 'sectoral')

    def test_wikidata_dates_only_to_the_day(self):
        from tools.ingest.wikidata import _day
        self.assertEqual(_day({'start': '2024-06-01T00:00:00Z', 'startPrec': '11'}, 'start'), '2024-06-01')
        self.assertEqual(_day({'start': '2024-01-01T00:00:00Z', 'startPrec': '9'}, 'start'), '')   # year only: unknown


class LeadsTest(unittest.TestCase):
    def test_names_match_whole_words_and_the_longest_wins(self):
        from tools.refine import leads
        nodes = {'ACT:NER': {'id': 'ACT:NER', 'type': 'actor', 'kind': 'state', 'name': 'Niger', 'props': {}},
                 'ACT:NGA': {'id': 'ACT:NGA', 'type': 'actor', 'kind': 'state', 'name': 'Nigeria', 'props': {}},
                 'ACT:MLI': {'id': 'ACT:MLI', 'type': 'actor', 'kind': 'state', 'name': 'Mali', 'props': {}},
                 'ACT:RUS': {'id': 'ACT:RUS', 'type': 'actor', 'kind': 'state', 'name': 'Russia', 'props': {'aliases': ['Росси']}},
                 'ACT:GRP': {'id': 'ACT:GRP', 'type': 'actor', 'kind': 'armed_group', 'name': 'Wagner',
                             'props': {'state': 'ACT:RUS'}}}
        ms = leads.Matchers([(a, nid) for nid, n in nodes.items() for a in [n['name']] + n['props'].get('aliases', [])])
        self.assertEqual(leads.tiles_of('Nigerian troops deployed', ms, nodes), {'ACT:NGA'})
        self.assertEqual(leads.tiles_of('Malian junta signs deal; malicious code', ms, nodes), {'ACT:MLI'})
        self.assertEqual(leads.tiles_of('Войска России вошли', ms, nodes), {'ACT:RUS'})
        self.assertEqual(leads.tiles_of('Wagner fighters leave', ms, nodes), {'ACT:RUS'})  # a group counts for its state
        self.assertTrue(leads.act_pattern().search('the treaty was ratified on Monday'))
        self.assertFalse(leads.act_pattern().search('the minister said he hopes for talks'))


class GuardTest(unittest.TestCase):
    def test_schema_move_is_allowed_only_into_the_frozen_copy(self):
        from tools import registry_guard as rg
        files = {}
        orig = rg.load
        rg.load = lambda ref, name: files.get((ref, name))
        try:
            old = '{"rid": "A-000001"}\n'
            files[('base', 'world_graph/edges.jsonl')] = old
            files[(None, 'world_graph/VERSION')] = '4\n'
            files[(None, 'world_graph/edges.jsonl')] = '{"rid": "A-000001", "type": "MEMBER_OF"}\n'
            files[(None, 'world_graph/legacy/v3/edges.jsonl')] = old
            self.assertEqual([p for p in rg.check('base') if 'edges' in p], [])
            files[(None, 'world_graph/legacy/v3/edges.jsonl')] = '{"rid": "A-000002"}\n'
            self.assertTrue([p for p in rg.check('base') if 'legacy/v3' in p])
        finally:
            rg.load = orig


if __name__ == '__main__':
    unittest.main()
