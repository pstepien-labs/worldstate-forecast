"""World graph (methodology v2.0 §15): validation at write time, end vs retract, bitemporal reads, moves, index."""
import os
import shutil
import sqlite3
import tempfile
import time
import unittest

from tools.graph import store
from tools.graph import __main__ as gcli

SRC = [{'url': 'https://example.invalid/a', 'publisher': 'X', 'perspective': 'W', 'rating': 'A1'}]


class GraphTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self._g, self._i = store.GRAPH, gcli.INDEX
        store.GRAPH = os.path.join(self.d, 'g')
        gcli.INDEX = os.path.join(self.d, 'index.sqlite')
        g = store.Graph()
        g.add_nodes([{'id': f'ACT:{c}', 'type': 'actor', 'kind': 'state', 'name': c} for c in ('USA', 'POL', 'RUS', 'MLI', 'FRA')]
                    + [{'id': 'INS:NATO', 'type': 'instrument', 'kind': 'defence_treaty', 'name': 'NATO', 'props': {'lead': 'ACT:USA'}}], 't')

    def tearDown(self):
        store.GRAPH, gcli.INDEX = self._g, self._i
        shutil.rmtree(self.d)

    def edge(self, **kw):
        r = {'type': 'DEFENCE_TREATY', 'from': 'ACT:USA', 'to': 'ACT:POL', 'valid_from': '1999-03-12', 'sources': SRC,
             'props': {'instrument': 'INS:NATO'}}
        r.update(kw)
        return r

    def test_refusals_at_write_time(self):
        g = store.Graph()
        for bad, msg in ((self.edge(to='ACT:USA'), 'itself'), (self.edge(to='ACT:XXX'), 'does not exist'),
                         (self.edge(sources=[]), 'source'), (self.edge(type='FRIENDSHIP'), 'unknown edge type'),
                         (self.edge(type='ARMS_SUPPLY', props={}), 'share'), (self.edge(valid_from='2021-2025'), 'YYYY-MM-DD'),
                         (self.edge(props={'instrument': 'ACT:RUS'}), 'instrument')):
            with self.assertRaises(store.GraphError) as cm:
                g.assert_edges([bad], 't')
            self.assertIn(msg, str(cm.exception))
        self.assertEqual(store.load('edges.jsonl'), [])  # nothing refused was written

    def test_end_and_retract_and_time(self):
        g = store.Graph()
        g.assert_edges([self.edge(type='FORCES_PRESENCE', **{'from': 'ACT:FRA', 'to': 'ACT:MLI'}, valid_from='2013-01-11', props={})], 't')
        key = 'E:FORCES_PRESENCE:ACT:FRA:ACT:MLI'
        g.assert_edges([{'op': 'end', 'key': key, 'valid_to': '2022-08-15', 'sources': SRC}], 't')
        self.assertEqual(len(g.state_at('2020-01-01')), 1)        # valid then
        self.assertEqual(len(g.state_at('2026-12-01')), 0)        # ended in reality
        before = g.edges_log[-1]['recorded_at']
        time.sleep(1.1)
        g.assert_edges([self.edge()], 't')
        g.assert_edges([{'op': 'retract', 'key': 'E:DEFENCE_TREATY:ACT:USA:ACT:POL', 'notes': 'wrong record'}], 't')
        self.assertEqual(len(g.state_at('2026-12-01')), 0)        # retracted: never counted
        with self.assertRaises(store.GraphError):
            g.assert_edges([{'op': 'retract', 'key': 'E:DEFENCE_TREATY:ACT:USA:ACT:POL', 'notes': 'again'}], 't')
        self.assertEqual(len(g.state_at('2020-01-01', recorded_by=before)), 1)  # as known back then
        self.assertEqual(store.Graph().check(), [])

    def test_moves(self):
        g = store.Graph()
        mv = {'id': 'MV-06-G3-01', 'edition': '06', 'date': '2026-12-10', 'actor': 'ACT:RUS', 'targets': ['ACT:MLI'],
              'type': 'Presence', 'dimension': 'security', 'status': 'executed', 'sources': SRC}
        with self.assertRaises(store.GraphError):
            g.record_moves([dict(mv, targets=['ACT:RUS'])])     # no move towards itself
        with self.assertRaises(store.GraphError):
            g.record_moves([dict(mv, targets=[])])             # a move needs a tile
        with self.assertRaises(store.GraphError):
            g.assert_edges([self.edge(by='MV-06-G3-01')], 't')  # the move must be recorded first
        g.record_moves([mv, dict(mv, id='MV-06-G3-02', type='Signal', targets=[])])
        g.assert_edges([self.edge(type='FORCES_PRESENCE', **{'from': 'ACT:RUS', 'to': 'ACT:MLI'}, props={}, by='MV-06-G3-01')], 't')
        with self.assertRaises(store.GraphError):
            g.record_moves([mv])                               # ids are unique

    def test_index_and_sql(self):
        g = store.Graph()
        g.assert_edges([self.edge()], 't')
        gcli.build_index(store.Graph())
        rows = list(sqlite3.connect(gcli.INDEX).execute("SELECT frm, too, indicator FROM edges_now"))
        self.assertEqual(rows, [('ACT:USA', 'ACT:POL', 'treaty')])


if __name__ == '__main__':
    unittest.main()
