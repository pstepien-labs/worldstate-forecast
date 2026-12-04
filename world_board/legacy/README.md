# Frozen tables (superseded by the world graph)

These tables were the inputs of the World Board until 04.12.2026. They were migrated once into the world graph
(`world_graph/`, methodology v2.0 §15) and are kept here unchanged for the record. `tools/registry_guard.py`
refuses any change to them. Nothing reads them any more except the one-time migrations in `tools/graph/migrate.py`.

| Table | Now in the graph as | Written by |
|---|---|---|
| `security_ties.csv`, `economic_ties.csv` | edges (`edges.jsonl`) | `python3 -m tools.graph assert-edge / end-edge` (stages BB, MS) |
| `moves.csv` | events (`events.jsonl`) | `python3 -m tools.graph record-move` (stage MS) |
| `structural.csv` (GDP, military spending, forces, population) | measures, every year the World Bank returns | `python3 -m tools.board base` |
| `leverage.csv` (pairwise trade exposure) | `trade_exposure` measures per year | `python3 -m tools.board leverage` |
| `nuclear.csv`, `power_projection.csv` | `nuclear_armed`, `power_projection` measures | `python3 -m tools.graph measure` (stage BB) |
