# -*- coding: utf-8 -*-
"""Common Entity Envelope, Content Type Registry, and thin Page derivation (ADR-3 / ADR-9)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from loader import ContentStore


@dataclass
class ContentTypeSpec:
    name: str
    kind_label: str
    indexable: bool = True
    derive_evidence_page: bool = False
    derive_feedback_page: bool = False
    section_title: str = ""


@dataclass
class Entity:
    key: str  # "<type>:<id>"
    id: str
    type: str
    title: str
    summary: str
    status: str
    canonical_path: str
    search_aliases: list[str] = field(default_factory=list)
    payload: dict[str, Any] = field(default_factory=dict)


@dataclass
class DerivedPage:
    key: str  # route key, e.g. "memory", "memory-evidence", "feedback-memory"
    owner_entity: str  # "<type>:<id>"
    role: str  # "primary" | "evidence" | "feedback"
    path: str  # normalized path without leading/trailing slashes ("" for root)
    status: str  # "public" | "unlisted" | "draft" | "retired"
    kind_label: str


class ContentRegistry:
    """Declarative registry mapping content types -> envelopes and derived pages."""

    def __init__(self, store: ContentStore) -> None:
        self.store = store
        self.types: dict[str, ContentTypeSpec] = {
            "chapter": ContentTypeSpec("chapter", "导读"),
            "risk": ContentTypeSpec("risk", "风险", derive_evidence_page=True, derive_feedback_page=True),
            "scenario": ContentTypeSpec("scenario", "场景", derive_feedback_page=True),
            "tool": ContentTypeSpec("tool", "工具"),
            "benchmark": ContentTypeSpec("benchmark", "测评"),
            "page": ContentTypeSpec("page", "指南"),
        }
        for col in store.collections:
            self.types[col["type"]] = ContentTypeSpec(
                name=col["type"],
                kind_label=col.get("kind_label", "延伸"),
                section_title=col["section_title"],
            )

        self.entities: dict[str, Entity] = {}
        self.pages: list[DerivedPage] = []
        self._populate()

    def _register(self, entity: Entity) -> None:
        if entity.key in self.entities:
            raise ValueError(f"Duplicate entity key in registry: {entity.key}")
        self.entities[entity.key] = entity

    def _populate(self) -> None:
        for ch in self.store.chapters:
            self._register(
                Entity(
                    key=f"chapter:{ch['id']}",
                    id=ch["id"],
                    type="chapter",
                    title=ch["title"],
                    summary=ch["question"],
                    status=ch["status"],
                    canonical_path=ch["canonical_path"],
                    payload=ch,
                )
            )
        for r in self.store.risks:
            self._register(
                Entity(
                    key=f"risk:{r['id']}",
                    id=r["id"],
                    type="risk",
                    title=r["title"],
                    summary=r["summary"],
                    status=r["status"],
                    canonical_path=r["canonical_path"],
                    search_aliases=list(r.get("search_aliases", [])),
                    payload=r,
                )
            )
        for sc in self.store.scenarios:
            self._register(
                Entity(
                    key=f"scenario:{sc['id']}",
                    id=sc["id"],
                    type="scenario",
                    title=sc["title"],
                    summary=sc["subtitle"],
                    status=sc["status"],
                    canonical_path=sc["canonical_path"],
                    payload=sc,
                )
            )
        for t in self.store.tools:
            self._register(
                Entity(
                    key=f"tool:{t['id']}",
                    id=t["id"],
                    type="tool",
                    title=t["title"],
                    summary=t["subtitle"],
                    status=t["status"],
                    canonical_path=t["canonical_path"],
                    payload=t,
                )
            )
        for b in self.store.benchmarks:
            self._register(
                Entity(
                    key=f"benchmark:{b['id']}",
                    id=b["id"],
                    type="benchmark",
                    title=b["title"],
                    summary=b["desc"],
                    status=b["status"],
                    canonical_path=b["canonical_path"],
                    payload=b,
                )
            )
        for pid, pmeta in self.store.pages.items():
            self._register(
                Entity(
                    key=f"page:{pid}",
                    id=pid,
                    type="page",
                    title=pmeta["title"],
                    summary=pmeta.get("search_extra", ""),
                    status=pmeta["status"],
                    canonical_path=pmeta["canonical_path"],
                    payload=pmeta,
                )
            )
        for ce in self.store.custom_entities:
            self._register(
                Entity(
                    key=f"{ce['type']}:{ce['id']}",
                    id=ce["id"],
                    type=ce["type"],
                    title=ce["title"],
                    summary=ce.get("summary", ""),
                    status=ce["status"],
                    canonical_path=ce["canonical_path"],
                    search_aliases=list(ce.get("search_aliases", [])),
                    payload=ce,
                )
            )

        # Thin page derivation (ADR-9)
        for ent in self.entities.values():
            if ent.status in ("draft", "retired"):
                continue
            spec = self.types[ent.type]
            rel_path = ent.canonical_path.strip("/")
            route_key = f"{ent.type}-{ent.id}" if ent.type in self.custom_types() else ent.id
            if ent.type == "benchmark":
                route_key = f"bench-{ent.id}"
            elif ent.type == "chapter":
                idx = next(i for i, c in enumerate(self.store.chapters) if c["id"] == ent.id)
                route_key = f"chapter-{idx + 1}"
            self.pages.append(
                DerivedPage(
                    key=route_key,
                    owner_entity=ent.key,
                    role="primary",
                    path=rel_path,
                    status=ent.status,
                    kind_label=ent.payload.get("kind_label", spec.kind_label),
                )
            )
            if spec.derive_evidence_page:
                self.pages.append(
                    DerivedPage(
                        key=f"{route_key}-evidence",
                        owner_entity=ent.key,
                        role="evidence",
                        path=f"{rel_path}/evidence",
                        status=ent.status,
                        kind_label="证据",
                    )
                )
            if spec.derive_feedback_page:
                self.pages.append(
                    DerivedPage(
                        key=f"feedback-{route_key}",
                        owner_entity=ent.key,
                        role="feedback",
                        path=f"{rel_path}/feedback",
                        status=ent.status,
                        kind_label="反馈",
                    )
                )

    def custom_types(self) -> set[str]:
        return {c["type"] for c in self.store.collections}

    def custom_entities(self) -> list[Entity]:
        ctypes = self.custom_types()
        return [e for e in self.entities.values() if e.type in ctypes]
