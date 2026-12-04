# Frozen tables (superseded by the world graph)

These tables were inputs of the World Board until 04.12.2026. They were migrated into the world graph
(`world_graph/`, methodology v2.0 §15) and are kept here unchanged for the record. `tools/registry_guard.py`
refuses any change to them. Nothing reads them any more.

| Table | Now in the graph (schema 4, framework 4.0.0) as | Written by |
|---|---|---|
| `security_ties.csv`, `economic_ties.csv` | memberships (`MEMBER_OF` a treaty, union, bloc or the US MNNA list), `FORCES_PRESENCE`, `TRAINING_MISSION`, `JOINT_EXERCISE`, `PROXY_SUPPORT`; arms shares as `arms_import_share` measures | `python3 -m tools.graph claim …` then `promote` (stages G, BB, MS) |
| `moves.csv` | events (`events.jsonl`) | `claim record-move` |
| `structural.csv` (GDP, military spending, forces, population) | measures, every year the World Bank returns | `python3 -m tools.ingest worldbank` |
| `leverage.csv` (pairwise trade exposure) | raw `trade_value_usd` flows; the board derives exposure (`tools/board/leverage.py`) | `python3 -m tools.ingest comtrade` |
| `nuclear.csv`, `power_projection.csv` | `nuclear_armed`, `power_projection` measures | `claim measure` (stage BB) |
| `eu_members.csv` | `MEMBER_OF` → `ACT:EU` | `claim assert-edge` |

The graph itself went from schema 3 to schema 4 on 04.12.2026 (framework 4.0.0); the schema-3 files are frozen in
`world_graph/legacy/v3/`.
