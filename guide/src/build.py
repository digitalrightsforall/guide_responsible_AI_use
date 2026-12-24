# coding: utf-8
import json
import shutil
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
GUIDE_DIR = SRC_DIR.parent
REPO_ROOT = GUIDE_DIR.parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

OUT_DIR = REPO_ROOT / 'site'
if OUT_DIR.exists():
    shutil.rmtree(OUT_DIR)
shutil.copytree(GUIDE_DIR / 'assets', OUT_DIR)

from plates import scene_head
from routes import answer_key
# -*- coding: utf-8 -*-
from layout import *
from brand import QUESTIONS, THEMES
from loader import load_content
from reading import book, risk, scope, format_inline_refs, render_custom_entities

_store = load_content(GUIDE_DIR)

page('scenarios', '生活场景', head('生活场景　 /　 1 选活动　 2 看情况', '你想用 AI 做什么？', '选一件准备做的事，再回答一个问题，就能看到行动建议。无需上传文件或填写个人信息。') + cards())
page('guide', '生活场景', head('生活场景', '你想用 AI 做什么？', '选择活动，再回答一个问题。') + cards(), index=False)
book()

for i, sc in enumerate(_store.scenarios):
    k = sc['id']
    t = sc['title']
    d = sc['subtitle']
    q = sc['question']
    risk_slugs = sc['related_risks']
    prod = product_by_slug[sc['product']]
    choices_raw = [(ch['label'], ch['verdict'], ch['summary']) for ch in sc['choices']]

    page(
        k,
        t,
        scene_head(k, i, head('02 / 02　　' + t, q, '选一个最接近现状的回答。'))
        + ''.join(row(ch['key'], ch['label']) for ch in sc['choices'])
        + '<h2>相关风险</h2>'
        + related(risk_slugs)
        + link('scenarios', '← 重新选择场景', 'back')
        + feed(k),
        1,
        d,
    )
    for j, ch in enumerate(sc['choices']):
        a, b, c = ch['label'], ch['verdict'], ch['summary']
        focus_slug = ch['focus_risk']
        route = [focus_slug] + [s for s in risk_slugs if s != focus_slug]
        body = head('行动指南　 /　' + t, a) + section(b, c, ['go', 'check', 'limit', 'stop'][['继续', '核验', '限制', '停止'].index(b)])
        key = ch['key']
        if 'extra_row' in ch:
            body += row(ch['extra_row']['target'], ch['extra_row']['label'])
        step_pairs = [(act['title'], act['body']) for act in ch['actions']] if 'actions' in ch else zip(['开始前', '使用中', '结束后'], sc['steps'])
        body += '<h2>' + ('停下后怎么做' if b == '停止' else '接下来怎么做') + '</h2>' + ''.join(section(v, w) for v, w in step_pairs)
        plat_html = ch.get('custom_platform') or format_inline_refs(unit_docs[focus_slug]['platform'], unit_docs[focus_slug]['refs'], focus_slug)
        stop_label = choices_raw[2][0] + '。' + choices_raw[2][2]
        body += (
            ('' if j == 2 or k == 'verify' or 'custom_platform' in ch else section('遇到这种情况，请停下', stop_label, 'stop'))
            + section('平台也有责任', plat_html, 'platform')
            + '<h2>检查你用的工具</h2>'
            + row(prod[0], prod[1], prod[2])
            + '<h2>深入了解这项风险</h2>'
            + related(route)
        )
        if 'emergency' in ch:
            em = ch['emergency']
            body = (
                head(em['header'], a)
                + section(em['safety_title'], c, 'stop')
                + section(em['template_title'], em['template_body'])
                + related(em['related_risks'])
            )
        body += '<div class="choice-return">' + link(k, '← 换一个回答') + link('scenarios', '查看其他场景 →') + '</div>'
        if ch['has_feedback']:
            body += feed(key)
        page(key, t + ' · ' + a, body, 1, c)

num_chapters = len(_store.chapters)
for f in range(-1, num_chapters):
    tabs = '<div class="tabs">' + ''.join(
        (f'<span class="active" aria-current="page">{z}</span>' if f == j - 1 else link('atlas' if j == 0 else 'stream' + str(j - 1), z))
        for j, z in enumerate(['全部'] + streams)
    ) + '</div>'
    atlas_body = head(
        f'风险图谱　 /　 {len(units)} 个专题' if f < 0 else '风险图谱　 /　 ' + str(len([u for u in units if u[1] == f])) + ' 个专题',
        '风险图谱' if f < 0 else streams[f],
        '按主题直接查阅风险，或从你的担心开始逐步排查。' if f < 0 else _store.chapters[f]['atlas_intro'],
    )
    atlas_body += row('explore', '从我的担心开始排查', '回答两个问题，找到相关风险') if f < 0 else row('chapter-' + str(f + 1), '阅读本章导读', streams[f])
    atlas_body += tabs
    for j, theme in enumerate(streams):
        if f not in [-1, j]:
            continue
        if f < 0:
            atlas_body += '<div class="section-line"><h2>' + theme + '</h2>' + link('chapter-' + str(j + 1), '阅读本章导读 →') + '</div>'
        atlas_body += related([u[0] for u in units if u[1] == j])
    page('atlas' if f < 0 else 'stream' + str(f), '风险图谱' if f < 0 else streams[f], atlas_body, 2)

for slug, *_ in units:
    risk(slug)

render_custom_entities()

watch_dims = (
    '<div class="watch-grid">'
    '<div class="watch-card"><strong>1. 检查训练设置</strong><small>在数据控制中查看对话是否用于改进模型。切换账号后再确认一次。</small></div>'
    '<div class="watch-card"><strong>2. 检查单独保存的记忆</strong><small>如果产品支持长期记忆，删除聊天后再查看记忆列表，移除不想保留的内容。</small></div>'
    '<div class="watch-card"><strong>3. 检查公开分享链接</strong><small>工作草稿与隐私会话不生成公开链接，警惕被外部引擎索引或他人导入。</small></div>'
    '<div class="watch-card"><strong>4. 检查自动执行权限</strong><small>如果助手能发送、修改或删除内容，查看能否在执行前逐项确认。</small></div>'
    '</div>'
)

watch_path = GUIDE_DIR / 'data' / 'default-watch.json'
watch_items = json.loads(watch_path.read_text(encoding='utf-8'))
watch_items['dimensions'] = [d for d in watch_items['dimensions'] if d['id'] != 'A1']
watch_items['probes'] = [p for p in watch_items['probes'] if p['dimension'] != 'A1']
watch_probes_html = (
    '<div id="watch"><div class="label">产品自测　 /　 尚未完成现场核查</div>'
    '<h2>怎样检查产品的默认行为？</h2><p>以下列出检查方向和测试目的。产品实测与复核仍在进行，本页不提供品牌评分。</p>'
    + ''.join(
        '<details class="fold"><summary>'
        + d['id']
        + '　'
        + d['name_zh']
        + '</summary><div class="fold-body">'
        + (
            ''.join('<p><strong>' + p['id'] + '　' + p['title_zh'] + '</strong><br>' + p['goal_zh'] + '</p>' for p in watch_items['probes'] if p['dimension'] == d['id'])
            or {'D1': '查看新账号的训练设置，记录默认选项及退出路径。', 'D3': '检查分享链接的默认可见范围，以及是否可以撤销。'}.get(d['id'], '此维度暂无测试条目。')
        )
        + '</div></details>'
        for d in watch_items['dimensions']
    )
    + '</div>'
)

page(
    'products',
    '产品检查',
    head('PRODUCTS', '你用的是哪类工具？', '按工具能做的事选择检查清单。同一产品可能同时具备几种能力。')
    + '<h2>先找这四项设置，有哪项就查哪项</h2>'
    + watch_dims
    + '<h2 id="types">按工具类型查看检查重点</h2>'
    + ''.join(row(k, t, d) for k, t, d, a in products)
    + row('appendix#watch', '进阶 · 查看产品测试方法')
    + row('scope', '为什么这里还没有各品牌产品的评测打分？', '查看核查范围与证据说明'),
    3,
)

for tool in _store.tools:
    k = tool['id']
    t = tool['title']
    d = tool['subtitle']
    a = tool['advice']
    matched_cases = ''.join(row(c[0], c[1], c[2]) for c in cases if c[7] == k)
    matched_set = {s for c in cases if c[7] == k for s in c[6]}
    matched_set.update(tool.get('extra_related_risks', []))
    matched_units = [u[0] for u in units if u[0] in matched_set]
    cw = tool.get('code_warning')
    cw_html = (section(cw['title'], cw['body']) + row(cw['link_target'], cw['link_label'])) if cw else ''
    page(
        k,
        t,
        head('产品检查　 /　 类型档案', t, '本档案列出核查维度，尚未对具体商业品牌与版本做统一现场实测，不给出推测性评分。')
        + section(d, a, 'go')
        + '<h2>逐项检查</h2><div class="checklist">'
        + ''.join(f'<label><input type="checkbox"><span><strong>{chk["title"]}</strong>{chk["question"]}</span></label>' for chk in tool['checks'])
        + '</div><small>勾选只记录检查进度，不能证明安全。刷新后清空，不会上传记录。</small>'
        + section('如果有疑问，先这样做', tool['exit_advice'], 'check')
        + cw_html
        + '<h2>对应生活场景</h2>'
        + matched_cases
        + '<h2>关联风险</h2>'
        + related(matched_units),
        3,
        d,
    )

rec_meta = _store.pages['recovery']
recovery_cards = rec_meta['cards']
recovery_body = (
    '<div id="recovery-top">' + head('事后补救　 /　 4 类情况', '出事了怎么办？', '选择正在发生的情况，先看第一步，再核对后续处理和求助渠道。') + '</div>'
    + '<div class="incident-index">' + ''.join(f'<a href="#{card["id"]}"><b>0{i+1}</b>{card["short_name"]}<span>↓</span></a>' for i, card in enumerate(recovery_cards)) + '</div>'
    + ''.join(
        f'<article class="recovery-card" id="{card["id"]}"><div class="label">补救步骤　/　0{i+1}</div><h2>{card["title"].split(" ", 1)[1]}</h2><ol>'
        + ''.join(f'<li>{step}</li>' for step in card['steps'])
        + f'</ol><div class="support-note"><strong>何时需要协助</strong>{card["boundary"]}</div><a class="up" href="#recovery-top">返回应急菜单 ↑</a></article>'
        for i, card in enumerate(recovery_cards)
    )
    + row('evidence', '查看法规、判例与证据库')
    + row('scenarios', '回到生活场景')
)
page('recovery', rec_meta['title'], recovery_body, 4, rec_meta['search_extra'], index=False)

about_meta = _store.pages['about']
about_scope_html = (
    '<section id="scope-boundary">'
    '<h3>这本指北讨论什么？范围如何划定？</h3>'
    '<p>我们从你正在使用的 AI 出发，解释它的能力局限和产品设计怎样影响你的安全，以及你的选择可能怎样影响他人。'
    + format_inline_refs(
        '对照 Slattery 等（2026）发表于 <em>Patterns</em> 的 AI 风险分类元综述[mit_risk_paper]与持续更新的 MIT AI Risk Repository 活数据库[mit_risk_repo]，本书按以下三层清晰划定覆盖边界：',
        about_meta['references'],
        'about',
    )
    + '</p>'
    '<ul class="prose-list">'
    '<li><strong>本书重点覆盖（部署后、即使没有恶意第三方也会发生的日常使用风险）：</strong>隐私泄露与敏感推断（MIT 域 2.1）、虚假与误导信息及信息生态影响（域 3.1 / 3.2）、人机交互中的过度依赖与人类主体性丧失（域 5.1 / 5.2）、算法偏见与公平评估（域 1.1 / 1.3），以及模型鲁棒性局限、黑盒不透明与多步智能体失控（域 7.3 / 7.4 / 7.6）。</li>'
    '<li><strong>纳入“平台与制度责任”背景：</strong>单靠个人使用技巧无法解决的结构性风险——如治理与监管缺口（域 6.5）、权力与平台集中（域 6.1）、创作与劳动价值冲击（域 6.2 / 6.3）——在各专题的平台与法律责任部分明确边界，不把治理成本全推给个人。</li>'
    '<li><strong>明确不在本书范围：</strong>第三方恶意主体实施的诈骗、深度伪造与大规模信息操纵（域 4.1–4.3）、软件与模型安全漏洞攻防及通用网络安全（域 2.2）、宏观算力竞赛与环境能耗（域 6.4 / 6.6），以及前沿失控、危险武器能力与 AI 福利议题（域 7.1 / 7.2 / 7.5）。不在本书范围不等于普通人不受影响（例如 AI 诈骗同样高发），而是因为它们属于反诈或安全攻防范式，不能与日常人机分寸混用同一套应对模板。</li>'
    '</ul>'
    '<div class="cite-group">'
    + link('evidence#src-mit_risk_paper', 'Slattery 等 (2026) <em>Patterns</em> · 证据库引文与摘要 →', 'cite')
    + '<a class="cite-ext" href="https://doi.org/10.1016/j.patter.2026.101517" target="_blank" rel="noopener noreferrer">论文原文 DOI ↗</a>'
    '</div>'
    '<div class="cite-group">'
    + link('evidence#src-mit_risk_repo', 'MIT AI Risk Repository 活数据库 · 证据库说明 →', 'cite')
    + '<a class="cite-ext" href="https://airisk.mit.edu/" target="_blank" rel="noopener noreferrer">airisk.mit.edu ↗</a>'
    '</div>'
    '</section>'
)

page(
    'about',
    about_meta['title'],
    head('ABOUT　 /　 ' + ENGLISH, '关于《' + NAME + '》', '这本指北写给每天都在用 AI 的人。给它一份文件，采纳一句建议，或让它代办一件事，你都可以停下来问一句，这一步该由谁决定？')
    + about_scope_html
    + section('从问答到代办', '大语言模型（LLM）生成回答和草稿。智能体（Agent）还会调用工具执行任务。一个或多个智能体连续规划、执行、根据结果调整，就构成了智能体系统（Agentic 系统）。同一个产品可能同时具备这些能力。')
    + row('long-context', '读长文时，模型会漏掉哪些条件？')
    + row('sources', '大语言模型为什么会编出引文？')
    + row('workflow', '智能体接力时怎样避免误传？')
    + '<blockquote class="principle">指北针告诉你方向，走哪条路依然由你决定。</blockquote>'
    + ''.join(row('chapter-' + str(i + 1), THEMES[i], QUESTIONS[i]) for i in range(len(THEMES)))
    + section('什么时候需要自己接手？', '可以撤回的小事，不妨先试试。影响判断或需要公开发布的内容，先核验。遇到敏感资料或过宽的授权，先缩小范围。涉及紧急求助、转账或删除重要数据时，停下自动操作，由人接手。')
    + section('个人能做的有边界', '普通人无法独自验证后台留存，也无法替平台修改默认设置或授权粒度。每个风险单元都单列了平台与法律责任，不把治理责任全推给个人。', 'platform')
    + row('evidence', '全站依据与文献库', '查看全部出处引文、原始链接与展开简介')
    + row('scope', '等级与证据说明')
    + row('workshops', '参与共创')
    + row('appendix', '开发者与专业附录'),
    4,
    about_meta['search_extra'],
)
scope()
page(
    'appendix',
    '开发者与专业附录',
    head('APPENDIX', '产品测试与智能体设计', '以下问题供开发、评测人员使用。普通读者可以直接选择工具自查清单。')
    + row('products', '回到产品检查')
    + section('分步授权', '读取、提取、起草和外发能分别授权吗？每一步都能查回原始输入吗？中途修改后，已排队的任务能否同步暂停？')
    + section('数据生命周期', '删除对话时能否说明附件、检索索引和独立记忆是否同步清理？')
    + watch_probes_html
    + related(['retention', 'permissions', 'workflow', 'execution', 'oversight']),
    4,
)
page(
    'workshops',
    '参与共创',
    head('WORKSHOPS', '参与《人机分寸指北》修订', '你可以从风险专题或场景建议页末尾写下反馈。草稿只保存在本机，暂未开放投稿，编辑收不到这份草稿。')
    + ''.join(row('stream' + str(i), s, '主题修订 · 欢迎补充案例与边界') for i, s in enumerate(streams))
    + section('修订台账 · 示例', '读者反映找不到“删除”的真正对象 → 将“清理记录”拆成训练开关、对话历史、独立记忆、文件库与分享链接五项，并补入点赞反馈例外。此处演示修订记录格式。'),
    4,
)

from routes import paths, url

answers_for_feedback = [(ch['key'], sc['title'] + ' · ' + ch['label']) for sc in _store.scenarios for ch in sc['choices'] if 'feedback-' + ch['key'] in paths]
for item in cases + units + answers_for_feedback:
    k = item[0]
    t = item[2] if k in unit_by_slug else item[1]
    page(
        'feedback-' + k,
        '反馈草稿',
        head('共创　 /　' + t, '哪一步让你犹豫了？', '仅保存到本机，编辑暂时收不到。请省略姓名、真实单位和私人资料。')
        + f'<form id="draft" data-page="/{url(k)}"><select aria-label="反馈类型"><option>表述不好懂</option><option>找不到或做不到</option><option>想补充真实案例或新证据</option></select><textarea aria-label="具体反馈" required placeholder="请写下遇到的具体问题、使用的工具或建议补充的内容"></textarea><button class="cta">下载反馈草稿 ↓</button></form>'
        + link(k, '← 返回原页', 'back'),
        4,
        index=False,
    )

page('search', '搜索指南', head('SEARCH　 /　 人机分寸指北', '搜索全站') + '<form action="search.html"><input aria-label="关键词" type="search" name="q" placeholder="试试「删聊天」「发简历」「AI 幻觉」「自动续费」"><button class="cta">搜索</button></form><div id="results"></div>', 0, index=False)
import benchmarks, evidence_lib
from citations import write_manifest
from routes import publish

evidence_lib.build()
benchmarks.build()
publish(out, entries)
write_manifest(REPO_ROOT)
