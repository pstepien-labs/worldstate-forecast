"""World Board rules (methodology v2.0 §3, §14) on a small synthetic world, read from a schema-4 graph of facts."""
import os
import shutil
import tempfile
import unittest

from tools.board import build, common
from tools.board.common import write_csv
from tools.graph import store as gstore

INS_KIND = {'treaty': 'defence_treaty', 'fta': 'fta', 'customs_union': 'customs_union', 'mnna': 'partnership'}
DIRECT = {'bases': 'FORCES_PRESENCE', 'trainers': 'TRAINING_MISSION', 'exercises': 'JOINT_EXERCISE'}


class BoardTest(unittest.TestCase):
    SRC = [{'url': 'https://example.invalid', 'publisher': 'test', 'perspective': '', 'rating': ''}]

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self._wb = common.WB
        common.WB = self.d
        self._graph = gstore.GRAPH
        gstore.GRAPH = os.path.join(self.d, 'graph')
        w = lambda name, hdr, rows: write_csv(os.path.join(self.d, name), hdr, rows)
        tiles = ['USA', 'CHN', 'RUS', 'PAK', 'DEU', 'ISR', 'MLI', 'FRA', 'POL', 'KEN']
        w('countries.csv', ['iso3', 'name', 'tile'], [{'iso3': t, 'name': t, 'tile': 'Y'} for t in tiles])
        w('countries_base.csv', ['iso3', 'name'], [{'iso3': t, 'name': t} for t in tiles])
        spend = {'USA': 900, 'CHN': 300, 'RUS': 150, 'PAK': 10, 'DEU': 80, 'ISR': 30, 'MLI': 1, 'FRA': 60, 'POL': 40, 'KEN': 2}
        gdp = {'USA': 27000, 'CHN': 18000, 'RUS': 2000, 'PAK': 350, 'DEU': 4500, 'ISR': 500, 'MLI': 20, 'FRA': 3000, 'POL': 800, 'KEN': 110}
        # strength and raw trade flows are graph measures, written with the facts in _write_ties
        self.strength = [{'metric': m, 'subject': 'ACT:' + t, 'period': '2025', 'value': v, 'sources': self.SRC}
                         for t in tiles for m, v in (('gdp_usd', gdp[t] * 1e9), ('milex_usd', spend[t] * 1e9),
                                                     ('forces', spend[t] * 1000))]
        # Kenya's energy imports: 60% from China, 20% each from France and Germany (EU members, summed as the EU)
        self.flows = [{'metric': 'trade_value_usd', 'subject': 'ACT:' + a, 'object': 'ACT:KEN', 'channel': 'energy',
                       'period': '2023', 'value': v, 'props': {'flow': 'M'}, 'sources': self.SRC}
                      for a, v in (('CHN', 3e9), ('FRA', 1e9), ('DEU', 1e9))]
        w('weights.csv', ['name', 'value'], [{'name': k, 'value': v} for k, v in
                                              {'sec_treaty': 40, 'sec_bases': 25, 'sec_arms': 25, 'sec_trainers': 10,
                                               'min_tie_security': 10, 'patron_ratio': 2.0, 'change_margin': 0.2,
                                               'firm_aligned': 1.5, 'firm_leaning': 1.2, 'min_leverage': 0.0001,
                                               'k_energy': 1.0}.items()])
        self.eu = ['DEU', 'FRA', 'POL']
        self.leads = {}   # instrument -> lead player (world_board/instrument_leads.csv)
        self.ties = [
            {'tile': 'CHN', 'player': 'RUS', 'indicator': 'arms', 'value': 0.66},   # great power buying arms: no patron
            {'tile': 'PAK', 'player': 'CHN', 'indicator': 'arms', 'value': 0.8},
            {'tile': 'DEU', 'player': 'ISR', 'indicator': 'arms', 'value': 0.55},   # weaker supplier: no patron
            {'tile': 'DEU', 'player': 'USA', 'indicator': 'treaty', 'value': 1, 'ins': 'NATO'},
            {'tile': 'FRA', 'player': 'USA', 'indicator': 'treaty', 'value': 1, 'ins': 'NATO'},
            {'tile': 'POL', 'player': 'USA', 'indicator': 'treaty', 'value': 1, 'ins': 'NATO'},
            {'tile': 'POL', 'player': 'USA', 'indicator': 'bases', 'value': 1},
            {'tile': 'MLI', 'player': 'RUS', 'indicator': 'bases', 'value': 1},
            {'tile': 'MLI', 'player': 'FRA', 'indicator': 'trainers', 'value': 1},
        ]
        self.leads = {'INS:NATO': 'ACT:USA'}
        self._write_ties()

    def _write_ties(self, econ=()):
        """Write the test ties as schema-4 facts into a fresh graph: a treaty, FTA or customs union is an instrument
        with two members (or the instrument named in `ins`), presence and training are direct relations, arms shares
        are measures, EU membership is MEMBER_OF ACT:EU. The board's rules turn them back into ties."""
        import shutil as _sh
        _sh.rmtree(gstore.GRAPH, ignore_errors=True)
        write_csv(os.path.join(self.d, 'instrument_leads.csv'), ['instrument', 'lead', 'reason', 'source_url'],
                  [{'instrument': k, 'lead': v, 'reason': 'test', 'source_url': 'https://example.invalid'} for k, v in self.leads.items()])
        g = gstore.Graph()
        actors = {t['iso3'] for t in common.read_csv(os.path.join(self.d, 'countries.csv'))}
        nodes = [{'id': 'ACT:' + a, 'type': 'actor', 'kind': 'state', 'name': a} for a in sorted(actors)]
        nodes.append({'id': 'ACT:EU', 'type': 'actor', 'kind': 'eu', 'name': 'EU'})
        rows = list(self.ties) + list(econ)
        ins = {}
        for r in rows:
            if r['indicator'] in INS_KIND:
                code = r.get('ins') or f"{r['indicator'].upper()}_{'_'.join(sorted((r['player'], r['tile'])))}"
                ins.setdefault('INS:' + code, INS_KIND[r['indicator']])
        nodes += [{'id': k, 'type': 'instrument', 'kind': v, 'name': k} for k, v in sorted(ins.items())]
        g.add_nodes(nodes, 'test')
        recs, ends, arms, seen = [], [], [], set()
        for r in rows:
            v = float(r.get('value', 1))
            base = {'observed': '2026-01-01', 'sources': self.SRC}
            if r['indicator'] == 'arms':
                arms.append({'metric': 'arms_import_share', 'subject': 'ACT:' + r['player'], 'object': 'ACT:' + r['tile'],
                             'period': '2021-2025', 'value': v, 'sources': self.SRC})
            elif r['indicator'] in DIRECT:
                key = f"E:{DIRECT[r['indicator']]}:ACT:{r['player']}:ACT:{r['tile']}"
                if v <= 0:
                    ends.append({'op': 'end', 'key': key, 'valid_to': '2026-12-01', 'sources': self.SRC})
                else:
                    recs.append(dict(base, type=DIRECT[r['indicator']], **{'from': 'ACT:' + r['player'], 'to': 'ACT:' + r['tile']}))
            else:
                code = 'INS:' + (r.get('ins') or f"{r['indicator'].upper()}_{'_'.join(sorted((r['player'], r['tile'])))}")
                for m in (r['player'], r['tile']):
                    if (m, code) not in seen:
                        seen.add((m, code))
                        recs.append(dict(base, type='MEMBER_OF', **{'from': 'ACT:' + m, 'to': code}))
        recs += [dict({'observed': '2026-01-01', 'sources': self.SRC}, type='MEMBER_OF', **{'from': 'ACT:' + m, 'to': 'ACT:EU'})
                 for m in self.eu]
        g.assert_edges(recs, 'test')
        if ends:
            g.assert_edges(ends, 'test')
        g.record_measures(self.strength + self.flows + arms, 'test')

    def tearDown(self):
        common.WB = self._wb
        gstore.GRAPH = self._graph
        shutil.rmtree(self.d)

    def sec(self, rows):
        return {r['tile']: r for r in rows if r['dimension'] == 'security'}

    def test_patron_strength_leaders_and_treaties(self):
        s = self.sec(build.compute('05', as_of='2026-12-10'))
        self.assertEqual(s['CHN']['patron'], 'CHN')              # leads its own camp, not Russia's client
        self.assertEqual(s['CHN']['firmness'], 3)
        self.assertEqual((s['PAK']['patron'], s['PAK']['bloc']), ('CHN', 'CHN'))
        self.assertEqual(s['DEU']['patron'], 'USA')              # treaty binds; Israel too weak to be a patron
        self.assertEqual(s['POL']['firmness'], 3)                # treaty + bases = locked
        self.assertEqual(s['USA']['bloc'], 'USA')
        self.assertEqual(s['MLI']['bloc'], 'RUS')

    def test_membership_ties_follow_the_lead_rule_not_the_data(self):
        from tools.board.ties import ties_at
        ids = {'USA', 'CHN', 'RUS', 'PAK', 'DEU', 'ISR', 'MLI', 'FRA', 'POL', 'KEN'}
        ties, flags = ties_at('security', '2026-12-10', ids, {'treaty': 40})
        self.assertEqual(dict(ties['POL']), {'USA': 40})          # NATO lead USA: members tied to the US only
        self.assertNotIn('FRA', ties['POL'])
        self.leads = {}                                           # no lead and 4 members: no patron ties at all
        self._write_ties()
        ties, _f = ties_at('security', '2026-12-10', ids, {'treaty': 40})
        self.assertEqual(dict(ties.get('POL', {})), {})
        self.ties += [{'tile': 'MLI', 'player': 'FRA', 'indicator': 'treaty', 'value': 1}]   # bilateral: both ways
        self._write_ties()
        ties, _f = ties_at('security', '2026-12-10', ids, {'treaty': 40})
        self.assertEqual((dict(ties['MLI']).get('FRA'), dict(ties['FRA']).get('MLI')), (40, 40))

    def test_armed_group_presence_counts_for_its_backer(self):
        from tools.board.ties import ties_at
        g = gstore.Graph()
        g.add_nodes([{'id': 'ACT:GRP', 'type': 'actor', 'kind': 'armed_group', 'name': 'a group',
                      'props': {'state': 'ACT:KEN', 'source': 'https://example.invalid'}}], 'test')
        g.assert_edges([{'type': 'PROXY_SUPPORT', 'from': 'ACT:RUS', 'to': 'ACT:GRP', 'observed': '2026-01-01', 'sources': self.SRC},
                        {'type': 'FORCES_PRESENCE', 'from': 'ACT:GRP', 'to': 'ACT:KEN', 'observed': '2026-01-01', 'sources': self.SRC}], 'test')
        ties, flags = ties_at('security', '2026-12-10', {'KEN', 'RUS'}, {'bases': 25})
        self.assertEqual(dict(ties['KEN']), {'RUS': 25})
        self.assertEqual(flags[('KEN', 'RUS')], {'bases'})

    def test_mutual_treaty_makes_only_the_stronger_party_patron(self):
        self.ties += [{'tile': 'RUS', 'player': 'PAK', 'indicator': 'treaty', 'value': 1},
                      {'tile': 'PAK', 'player': 'RUS', 'indicator': 'treaty', 'value': 1}]
        self._write_ties()
        s = self.sec(build.compute('05', as_of='2026-12-10'))
        self.assertEqual(s['RUS']['bloc'], 'RUS')
        self.assertEqual(s['PAK']['patron'], 'RUS')            # treaty 40 beats China's arms 20

    def test_split_tile_is_contested_and_equal_ties_go_to_the_stronger(self):
        rows = [dict(r) for r in common.read_csv(os.path.join(self.d, 'countries.csv'))]
        for r in rows:
            r['split'] = 'Y' if r['iso3'] == 'POL' else ''
        write_csv(os.path.join(self.d, 'countries.csv'), ['iso3', 'name', 'tile', 'split'], rows)
        self.ties += [{'tile': 'KEN', 'player': 'FRA', 'indicator': 'bases', 'value': 1},
                      {'tile': 'KEN', 'player': 'CHN', 'indicator': 'bases', 'value': 1}]
        self._write_ties()
        s = self.sec(build.compute('05', as_of='2026-12-10'))
        self.assertEqual(s['POL']['firmness'], 0)
        self.assertEqual(s['KEN']['patron'], 'CHN')            # 25 = 25: China has more military weight than France

    def test_projection_table_needs_enough_rows(self):
        ids = {'USA', 'CHN', 'RUS', 'PAK', 'DEU', 'ISR', 'MLI', 'FRA', 'POL', 'KEN'}
        without = build.military_weight(ids, as_of='2026-12-10')
        gstore.Graph().record_measures([{'metric': 'power_projection', 'subject': 'ACT:USA', 'period': '2026-12-01',
                                         'value': 1, 'sources': self.SRC}], 'test')
        self.assertAlmostEqual(build.military_weight(ids, as_of='2026-12-10')['USA'], without['USA'])  # one row is ignored

    def test_pre_split_economic_rows_are_not_a_previous_state(self):
        write_csv(os.path.join(self.d, 'board.csv'), build.BOARD_HDR,
                  [{'edition': '05', 'tile': 'KEN', 'dimension': 'economic', 'patron': 'CHN', 'bloc': 'CHN', 'firmness': 2},
                   {'edition': '05', 'tile': 'KEN', 'dimension': 'security', 'patron': 'USA', 'bloc': 'USA', 'firmness': 2}])
        last, prev = build.previous_snapshot()
        self.assertEqual(last, '05')
        self.assertIn(('KEN', 'security'), prev)
        self.assertNotIn(('KEN', 'economic'), prev)

    def test_nested_bloc_follows_the_patron_chain(self):
        self.ties.append({'tile': 'KEN', 'player': 'FRA', 'indicator': 'bases', 'value': 1})
        self._write_ties()
        s = self.sec(build.compute('05', as_of='2026-12-10'))
        self.assertEqual((s['KEN']['patron'], s['KEN']['bloc']), ('FRA', 'USA'))

    def test_later_row_ends_a_tie(self):
        self.ties.append({'tile': 'MLI', 'player': 'RUS', 'indicator': 'bases', 'value': 0})
        self._write_ties()
        s = self.sec(build.compute('05', as_of='2026-12-10'))
        self.assertEqual(s['MLI']['patron'], 'FRA')              # Russia's bases ended: France's trainers remain

    def test_economic_camp_from_alignment_and_leverage_as_its_own_view(self):
        self._write_ties(econ=[dict(tile='KEN', player='USA', indicator='fta', value=1),
                               dict(tile='PAK', player='CHN', indicator='customs_union', value=1)])
        rows = build.compute('05', as_of='2026-12-10')
        e = {r['tile']: r for r in rows if r['dimension'] == 'economic'}
        lv = {r['tile']: r for r in rows if r['dimension'] == 'leverage'}
        self.assertEqual((e['POL']['patron'], e['POL']['firmness']), ('EU', 3))   # EU members: EU camp by rule
        self.assertEqual(e['KEN']['patron'], 'USA')               # aligned with the US (FTA) ...
        self.assertEqual(lv['KEN']['patron'], 'CHN')              # ... while China holds the most leverage over it
        self.assertEqual(lv['KEN']['bloc'], 'CHN')                # leverage is direct: no chaining
        self.assertEqual(lv['KEN']['second'], 'EU')               # EU members' leverage summed (FRA + DEU)
        self.assertEqual((e['PAK']['patron'], e['PAK']['firmness']), ('CHN', 3))  # customs union = locked
        self.assertEqual(e['DEU']['bloc'], 'EU')

    def test_change_needs_margin_in_two_editions_or_a_decisive_move(self):
        prev = {('MLI', 'security'): {'patron': 'FRA', 'firmness': '1', 'challenger': '', 'challenger_streak': '0'}}
        s1 = self.sec(build.compute('06', prev, as_of='2026-12-10'))
        self.assertEqual(s1['MLI']['patron'], 'FRA')              # first edition of a lead: kept, challenger noted
        self.assertEqual((s1['MLI']['challenger'], s1['MLI']['challenger_streak']), ('RUS', 1))
        prev2 = {('MLI', 'security'): dict(s1['MLI'])}
        s2 = self.sec(build.compute('07', prev2, as_of='2026-12-10'))
        self.assertEqual(s2['MLI']['patron'], 'RUS')              # second consecutive edition: changes
        self.assertIn('margin', s2['MLI']['change'])
        s3 = self.sec(build.compute('06', prev, {('MLI', 'security'): ['MV-06-G3-01']}, as_of='2026-12-10'))
        self.assertEqual(s3['MLI']['patron'], 'RUS')              # decisive move: at once
        self.assertEqual(s3['MLI']['moves'], 'MV-06-G3-01')


if __name__ == '__main__':
    unittest.main()
