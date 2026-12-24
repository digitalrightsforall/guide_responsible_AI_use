# -*- coding: utf-8 -*-
"""The public identity used in page titles, navigation and chapter openers."""
from pathlib import Path
from loader import load_content

_store = load_content(Path(__file__).resolve().parent.parent)
_brand = _store.book["brand"]
_notice = _store.book["site_notice"]

NAME = _brand["name"]
SUBTITLE = _brand["subtitle"]
ENGLISH = _brand["english"]
MOTTO = _brand["motto"]
COMMUNITY = _brand["community"]
SITE_NOTICE_TAG = _notice["tag"]
SITE_NOTICE_TEXT = _notice["text"]
THEMES = tuple(ch["title"] for ch in _store.chapters)
QUESTIONS = tuple(ch["question"] for ch in _store.chapters)
COMPASS = """<svg width="44" height="44" viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><circle cx="24" cy="24" r="19.5"/><path d="M24 1v7m0 32v7M1 24h7m32 0h7M10 10l2 2m24 24 2 2M10 38l2-2m24-24 2-2"/><g transform="rotate(23 24 24)"><path d="M24 6 30 24H18Z" fill="#e96730" stroke="#c54b22" stroke-width="1"/><path d="m18 24 6 18 6-18Z" fill="currentColor" stroke-width="1"/><circle cx="24" cy="24" r="2.6" fill="#fff7e2" stroke-width="1.3"/></g></svg>"""
