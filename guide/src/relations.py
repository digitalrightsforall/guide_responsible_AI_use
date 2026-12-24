# -*- coding: utf-8 -*-
"""Unified bidirectional relation graph across all entities."""

from __future__ import annotations

from dataclasses import dataclass

from loader import ContentStore
from registry import ContentRegistry


@dataclass(frozen=True)
class RelationEdge:
    source: str  # "<type>:<id>"
    target: str  # "<type>:<id>" or "ref:<key>"
    kind: str    # "related_risk" | "focus_risk" | "uses_tool" | "has_benchmark" | "beat_risk" | "explore_risk" | "practice_risk" | "cites_ref"


class RelationGraph:
    def __init__(self, store: ContentStore, registry: ContentRegistry) -> None:
        self.store = store
        self.registry = registry
        self.edges: list[RelationEdge] = []
        self._seen: set[RelationEdge] = set()
        self._build()

    def _add(self, source: str, target: str, kind: str) -> None:
        edge = RelationEdge(source=source, target=target, kind=kind)
        if edge not in self._seen:
            self._seen.add(edge)
            self.edges.append(edge)

    def _build(self) -> None:
        for r in self.store.risks:
            src = f"risk:{r['id']}"
            for rel in r["related_risks"]:
                self._add(src, f"risk:{rel}", "related_risk")
            for bk in r.get("benchmarks", []):
                self._add(src, f"benchmark:{bk}", "has_benchmark")
            for rk in r["references"]:
                self._add(src, f"ref:{rk}", "cites_ref")

        for ch in self.store.chapters:
            src = f"chapter:{ch['id']}"
            for b in ch["beats"]:
                for rs in b["related_risks"]:
                    self._add(src, f"risk:{rs}", "beat_risk")
            self._add(src, f"risk:{ch['practice']['target_risk']}", "practice_risk")

        for eg in self.store.explore_groups:
            src = f"chapter:{eg['theme']}"
            for opt in eg["options"]:
                self._add(src, f"risk:{opt['target_risk']}", "explore_risk")

        for sc in self.store.scenarios:
            src = f"scenario:{sc['id']}"
            for rs in sc["related_risks"]:
                self._add(src, f"risk:{rs}", "related_risk")
            self._add(src, f"tool:{sc['product']}", "uses_tool")
            for ch in sc["choices"]:
                self._add(src, f"risk:{ch['focus_risk']}", "focus_risk")

        for b in self.store.benchmarks:
            src = f"benchmark:{b['id']}"
            self._add(src, f"risk:{b['risk']}", "related_risk")
            self._add(src, f"ref:{b['ref']}", "cites_ref")

        for pid, pmeta in self.store.pages.items():
            src = f"page:{pid}"
            for rk in pmeta.get("references", []):
                self._add(src, f"ref:{rk}", "cites_ref")

        for ce in self.store.custom_entities:
            src = f"{ce['type']}:{ce['id']}"
            for rs in ce.get("related_risks", []):
                self._add(src, f"risk:{rs}", "related_risk")
            for rk in ce.get("references", []):
                self._add(src, f"ref:{rk}", "cites_ref")

        self.edges.sort(key=lambda e: (e.source, e.kind, e.target))

    def outbound(self, source: str, kinds: set[str] | None = None) -> list[RelationEdge]:
        return [e for e in self.edges if e.source == source and (kinds is None or e.kind in kinds)]

    def inbound(self, target: str, kinds: set[str] | None = None) -> list[RelationEdge]:
        return [e for e in self.edges if e.target == target and (kinds is None or e.kind in kinds)]
