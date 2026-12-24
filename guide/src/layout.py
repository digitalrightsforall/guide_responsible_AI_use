# -*- coding: utf-8 -*-
from brand import NAME, SUBTITLE, MOTTO, ENGLISH, COMPASS, COMMUNITY, SITE_NOTICE_TAG, SITE_NOTICE_TEXT
from html import escape
import re
from routes import kind
from plates import scene_image
from knowledge import unit_docs
from content import *
from loader import load_content
from pathlib import Path
import json

_store = load_content(Path(__file__).resolve().parent.parent)
_nav_labels = {
    'contents': '全书目录',
    'scenarios': '生活场景',
    'atlas': '风险图谱',
    'products': '产品检查',
    'benchmarks': '测评对照',
    'evidence': '证据库',
    'about': '关于指南',
}

REPO_ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent.parent
out = REPO_ROOT / 'site'
out.mkdir(parents=True, exist_ok=True)
logo = COMPASS
SITE_NOTICE = (
    '<div class="site-notice" role="note" aria-label="站点状态提示">'
    '<div class="wrap site-notice-inner">'
    f'<span class="site-notice-tag">{SITE_NOTICE_TAG}</span>'
    f'<span>{SITE_NOTICE_TEXT}</span>'
    '</div></div>'
)
icons = [
    '<path fill="#f6bf6c" d="M6 14h18l5 6h28v32H6z"/><g transform="rotate(-10 34 30)"><path fill="ivory" d="M17 9h34v33H17z"/><circle cx="40" cy="18" r="4" fill="#ed8757"/><path fill="#8cb5a3" d="M20 36l10-14 8 10 5-4 5 8z"/></g><path fill="#f6bf6c" d="M6 52l6-22h49l-5 22Z"/>',
    '<path fill="ivory" d="M8 8h36v46H8z"/><path d="M15 16h14M15 23h21M15 31h14M15 39h14"/><path stroke-width="8" d="M44 42l13 13"/><path stroke="#ed8757" stroke-width="4" d="M44 42l13 13"/><circle cx="36" cy="33" r="15" fill="#bcded8"/><path d="M29 33l5 5 9-10"/>',
    '<path fill="#9bc9bc" d="M24 29h34v22h-5v8l-10-8H24z"/><path fill="ivory" d="M6 10h42v30H23L11 49v-9H6z"/><path fill="#ed855b" d="M27 33C1 18 25 12 27 21 31 12 51 18 27 33Z"/>',
    '<path fill="ivory" d="M10 7h35v49H10z"/><path d="M17 17h18M17 25h13M17 34h8"/><path fill="#f4bc62" d="M22 48l3-11L50 9l9 8-26 28Z"/><path d="M25 37l8 8m11-29 8 8"/>',
    '<path fill="#a8cfc4" d="M5 16h51v35H5z"/><path d="M6 17l24 20 25-20M6 50l18-18m31 18L37 32"/><rect x="36" y="32" width="24" height="22" rx="3" fill="#f5bd66"/><path d="M41 32v-6a7 7 0 0114 0v6m-7 9v5"/>',
    '<path fill="#f3bf74" d="M12 20h45l-6 21H17Z"/><path d="M4 10h6l9 38h32"/><circle cx="24" cy="54" r="4"/><circle cx="46" cy="54" r="4"/><circle cx="44" cy="18" r="13" fill="#b8d8ca"/><path d="M38 18l5 5 8-10"/>',
]


def icon(i):
    svg_inner = icons[i] if i < len(icons) else icons[0]
    return '<svg class="pic" viewBox="0 0 66 66" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">' + svg_inner + '</svg>'


def link(k, t, cl=''):
    key, sep, fragment = k.partition('#')
    return f'<a class="{cl}" href="{key}.html{sep}{fragment}">{t}</a>'


def row(k, t, sub=''):
    tag = kind(k.split('#')[0])
    badge = f'<em>{tag}</em>' if tag != '指南' else ''
    if tag == '风险' and k in unit_docs and sub:
        level = unit_docs[k]['level']
        badge = f'<em data-severity="{level}">{level}风险</em>'
        sub = sub.replace(' · ' + level + '风险', '')
    return link(k, f'{badge}<span>{t}<small>{sub}</small></span><b aria-hidden="true">→</b>', 'row type-' + tag)


def head(label, title, desc=''):
    return f'<div class="label">{label}</div><h1>{title}</h1><p class="intro">{desc}</p>'


def section(t, d, cl=''):
    return f'<section class="{cl}"><h3>{t}</h3><p>{d}</p></section>'


def card_image(slug):
    return f'<picture><source media="(max-width:760px)" srcset="art/{slug}-small.svg">{scene_image(slug)}</picture>'


def cards():
    return '<div class="grid scenarios">' + ''.join(
        link(c[0], card_image(c[0]) + f'<div><h3>{c[1]}</h3><small>{c[2]}</small></div><b>→</b>', 'card')
        for c in cases
    ) + '</div>'


nav = [('index', '首页'), ('scenarios', '生活场景'), ('atlas', '风险图谱'), ('products', '产品检查'), ('about', '关于指南')]
entries = []
titles = {c[0]: c[1] for c in cases}
titles.update({u[0]: u[2] for u in units})
titles.update({p[0]: p[1] for p in products})
sequence = list(titles)
(out / 'compass.svg').write_text(logo.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" color="#143f37" '))


def page(k, t, body, n=1, extra='', index=True):
    if k == 'index':
        extra = ' '.join([NAME, SUBTITLE, MOTTO, ENGLISH])
    if index:
        entries.append([k, t, extra])
    home = k == 'index'
    if home:
        scene = '<figure class="vista manual"><img src="art/manual.svg" alt="翻开《人机分寸指北》，了解如何保护隐私、核验回答、掌握授权。" width="900" height="600" fetchpriority="high"></figure>'
        body = body.replace('</div></div><div class="wrap scenes">', '</div>' + scene + '</div><div class="wrap scenes">', 1)
    brand = link('index', logo + f'<strong>{NAME}</strong>', 'brand')
    active = 'evidence' if k == 'evidence' else nav[n][0]
    if k.startswith('feedback-'):
        active = 'scenarios' if k[9:].split('-')[0] in {c[0] for c in cases} else 'atlas'

    def item(key, text):
        if key != active:
            return link(key, text)
        state = 'page' if k == key else 'location'
        return link(key, text, 'on').replace('class="on"', f'class="on" aria-current="{state}"')

    nav_cfg = _store.book['navigation']
    primary = ''.join(item(nk, _nav_labels[nk]) for nk in nav_cfg['primary'])
    resources = [(nk, _nav_labels[nk]) for nk in nav_cfg['resources']]
    tools = ''.join(item(*pair) for pair in resources)
    group = '工具与资料'
    menu = primary + '<div class="nav-resources">' + tools + '</div>' + f'<details class="mobile-links"><summary>{group}</summary><div>{tools}</div></details>'
    search = link('search', '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6"/></svg> 搜索', 'search')
    trail = [('index', '首页')]
    if n and k != nav[n][0] and k not in ('recovery', 'evidence'):
        trail.append(nav[n])
    base = k.removesuffix('-evidence')
    for u in units:
        if base == u[0]:
            trail.append(('stream' + str(u[1]), streams[u[1]]))
            if k != base:
                trail.append((base, '风险正文'))
    if k.startswith('feedback-'):
        trail = [('index', '首页'), nav[1 if active == 'scenarios' else 2]]
    for c in cases:
        if k.startswith(c[0] + '-'):
            trail.append((c[0], c[1]))
    if k.startswith('practice-'):
        ch_num = int(k.split('-')[1])
        trail.append(('chapter-' + str(ch_num), streams[ch_num - 1]))
        if k.endswith(('-a', '-b')):
            trail.append((k[:-2], '情境练习'))
    if k.startswith('concern-'):
        trail.append(('explore', '按风险探索'))
    crumb = '' if home else '<div class="crumb"><div aria-label="上级页面" role="navigation">' + '<i>/</i>'.join(link(*pair) for pair in trail) + '</div><button id="copy" aria-live="polite">复制链接</button></div>'

    def footgroup(title, items):
        anchors = ''.join(link(key, name) if key != k else f'<span aria-current="page">{name}</span>' for key, name in items)
        return f'<div class="foot-group"><strong>{title}</strong>{anchors}</div>'

    footer = (
        '<div class="foot-brand">' + brand + f'<span class="motto">{MOTTO}</span></div>'
        + footgroup('阅读与探索', [('contents', _nav_labels['contents']), ('scenarios', _nav_labels['scenarios']), ('explore', '按风险排查')])
        + footgroup('工具与资料', resources)
        + footgroup('关于与参与', [('about', '关于指南'), ('scope', '评定方法'), ('workshops', '参与共创'), ('appendix', '专业附录')])
    )
    footer += f'<div class="community-line"><a class="community" href="{COMMUNITY}" target="_blank" rel="noopener noreferrer"><span>社区</span>普通人的数字权利 <b aria-hidden="true">↗</b><small>putongren.org</small></a><a class="to-top" href="#top">回到顶部 ↑</a></div>'
    if k in {p[0] for p in products}:
        body += link('products#types', '← 查看其他工具类型', 'back')
    bench = '<script src="bench-data.js"></script><script src="bench.js"></script>' if 'bench-actions' in body else ''
    robots = '<meta name="robots" content="noindex, nofollow">' if k == 'recovery' else ''
    home_style = '<link rel="stylesheet" href="home.css">' if home else ''
    title = escape(f'{NAME}｜{SUBTITLE}' if home else f'{t}｜{NAME}')
    intro = re.search(r'<p class="intro">(.+?)</p>', body)
    desc = (re.sub('<[^>]+>', '', intro[1]).strip() if intro else '') or SUBTITLE + '。从信息、信任和授权三个角度，判断何时核验、何时接手。'
    desc = escape(desc[:145])
    share = f'<meta name="description" content="{desc}"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary">'
    (out / (k + '.html')).write_text(
        f'''<!DOCTYPE html><html lang="zh-CN"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">{robots}<title>{title}</title>{share}<link rel="icon" href="compass.svg"><link rel="stylesheet" href="style.css">{home_style}<link rel="stylesheet" href="field.css"><link rel="stylesheet" href="guide.css"><link rel="stylesheet" href="edition.css"><link rel="stylesheet" href="brand.css"><script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script><body data-kind="{kind(k)}" data-page="{k}"><a class="skip" href="#main">跳至正文</a>{SITE_NOTICE}<header id="top"><div class="wrap bar">{brand}<nav aria-label="主导航">{menu}</nav>{search}</div></header><main id="main" class="{'home' if home else 'wrap inner'}">{crumb}{body}</main><footer class="wrap site-end">{footer}</footer><script src="app.js"></script>{bench}</body></html>'''
    )


nav.extend([('contents', '全书目录'), ('benchmarks', '测评对照')])


def related(slugs):
    return ''.join(
        row(s, unit_by_slug[s][2], streams[unit_by_slug[s][1]] + ' · ' + unit_docs[s]['context'] + ' · ' + unit_docs[s]['level'] + '风险')
        for s in slugs
    )


def feed(k):
    return link('feedback-' + k, '对这页有建议？写一份反馈草稿 →', 'feedback-note')
