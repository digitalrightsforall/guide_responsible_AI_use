from brand import NAME,SUBTITLE,ENGLISH,THEMES,QUESTIONS
from plates import chapter_image, mechanism
# -*- coding: utf-8 -*-
import re
from practice import practice, exercise
from knowledge import refs, unit_docs
from stream_guides import stream_guides
from layout import head, page, row, section, link, related, feed, titles, units, unit_by_slug, streams, cases, case_by_slug

chapters = [
    (
        '交出资料前，先看它能记住什么',
        '你想让 AI 润色一份简历。复制一句工作经历就能开始，但上传原件只需要点一下。多出来的那一步，会把住址、同事姓名和联系方式也带进去；而更隐蔽的是，很多系统还会自动保存记忆、保留反馈副本。',
        '如果拿掉姓名和照片，别人还能从学校、医院、年份或本地配置认出你吗？',
        '我担心隐私与机密泄露',
        '匿名再识别、涉密禁区、留存删除、自动记忆、本地与云端边界',
        [
            ('identity', '删了姓名和电话，别人还能认出我吗？'),
            ('secrets', '哪些材料哪怕自己“脱敏替换”了也不能传？'),
            ('retention', '删除聊天后，资料真的从后台清除了吗？'),
            ('memory', '为什么新开对话还记得我以前提过的私事？'),
            ('local-cloud', '装在自己电脑上的 AI 或开源模型，就一定安全吗？')
        ]
    ),
    (
        '相信回答前，先找独立依据',
        '你催着交一份报告。助手给出三条看似完整的引文，你追问“确定吗”，它又肯定了一遍。可真实论文的年份仍可能出错，长期靠 AI 代写或用它筛选评估他人，可能影响独立思考和他人受到的评价。',
        '如果这句话明天被别人引用，你能指出哪一页原文支持它吗？在危急、物理危险或评价别人时，你把决定权交给谁？',
        '我担心被误导、操控、退化或担责',
        '虚假引文、迎合偏见、暗黑引导、健康与物理安全、认知依赖、偏见公平、长文遗漏、发布合规',
        [
            ('sources', '引用看起来有 DOI 和案号，怎么查真伪和实质错误？'),
            ('influence', '它一直赞同我，是在帮忙还是在顺着我？'),
            ('dark-patterns', '润色被悄悄改了立场，或者它在推自家产品、挽留我继续聊？'),
            ('wellbeing', '聊健康、照着做或遇危机，何时必须找真人？'),
            ('dependence', '越来越离不开 AI，我还在真正学习和思考吗？'),
            ('fairness', '让 AI 评价或筛选一个人，真的更客观公平吗？'),
            ('long-context', '长文交给 AI，它会漏掉关键条件吗？'),
            ('rights', '把 AI 辅助生成的内容发出去，哪些地方会让我担责？')
        ]
    ),
    (
        '交给 AI 办事，在哪一步接手？',
        '你只想让助手读一封邮件，授权页却写着可以管理整个邮箱。如果开启了自动执行或长期后台任务，不仅几秒钟可能误删或漏算，连弹出“点确认”的弹窗也未必代表你真的掌控全局。',
        '假如它误解了你的要求，或者漏掉了一条限制条件，你点下的“确认”真的能停住和恢复它吗？',
        '我担心 AI 越权或失控',
        '网盘与知识库授权、多步任务中的误解、自动执行与误删、付款接管、实质人类监督',
        [
            ('permissions', '只想读一个文件，需要授权整个网盘吗？'),
            ('workflow', '几个助手接力，哪一步把原意改了？'),
            ('execution', '开启“自动执行”改代码或理文件，最坏会发生什么？'),
            ('checkout', '助手说“已办好”，付款和提交就真的稳了吗？'),
            ('oversight', '点了确认，就算我真正控制了 AI 吗？')
        ]
    )
]

groups = [[u[0] for u in units if u[1] == f] for f in range(3)]
order = []
for f, g in enumerate(groups):
    ck = 'chapter-' + str(f + 1)
    titles[ck] = '第' + '一二三'[f] + '章 · ' + THEMES[f]
    order += [ck] + g


def pager(k):
    p = order.index(k)
    prev = order[p - 1] if p else 'contents'
    nex = order[p + 1] if p + 1 < len(order) else 'finish'
    return f'<div class="read-progress">顺序阅读　{p+1} / {len(order)}<progress value="{p+1}" max="{len(order)}" aria-label="全书阅读位置"></progress>' + (link('contents','全书目录') if p else '') + '</div><div class="flip">' + link(prev, '← 上一页<small>' + titles.get(prev, '全书目录') + '</small>') + link(nex, '下一页 →<small>' + titles.get(nex, '读完了，做一次自查') + '</small>') + '</div>'


def book():
    practice()
    page(
        'index',
        SUBTITLE,
        f'''<div class="hero"><div class="wrap"><div class="label"><span lang="en">{ENGLISH}</span></div><h1>安全、<wbr>负责任地使用 AI<span>。</span></h1><p>让 AI 知道多少，相信它多少，又让它做多少？<br>从对话问答、长文摘要到自动代办，了解 AI 的局限，知道何时该自己接手。</p>{link('chapter-1', '从第一章开始读　 →', 'cta')}{link('contents', '全书目录　→', 'under')}</div></div><div class="wrap scenes"><div class="line"><h2>从你的问题出发</h2></div><div class="routes">{link('scenarios', icon_card(0) + '<div><div class="label">按场景探索</div><h3>你想用 AI 做什么？</h3><small>6 个日常场景，无需上传文件或填写个人信息</small></div><b>→</b>', 'card')}{link('explore', icon_card(1) + '<div><div class="label">按风险探索</div><h3>你最担心发生什么？</h3><small>从隐私泄露、误信回答或操作失控开始排查</small></div><b>→</b>', 'card')}</div><div class="line shelf"><h2>全书三章</h2></div><div class="grid">''' + ''.join(link('chapter-' + str(i + 1), f'<div><div class="label">0{i + 1}　/　{s} · {len(groups[i])} 节</div><h3>{THEMES[i]}</h3><small>{QUESTIONS[i]}</small></div><b>→</b>', 'card') for i, s in enumerate(streams)) + '</div></div>',
        0
    )
    toc = head('CONTENTS', '全书目录', '三章，十八个风险专题。从大模型回答到智能体代办，看看系统在哪一步容易出错，可能影响谁，你能做什么。')
    explore = head('01 / 02　　按风险探索', '你最担心发生什么？', '先选一种担心，再找和眼前情况最接近的迹象。')
    for f, (title, story, ask, fear, hint, options) in enumerate(chapters):
        ck = 'chapter-' + str(f + 1)
        g = groups[f]
        q = 'concern-' + str(f + 1)
        sg = stream_guides[f]
        toc += '<div class="section-line"><h2>'+titles[ck]+'</h2>'+link(ck,'阅读本章导读 →')+'</div><p class="toc-theme">'+streams[f]+'　/　'+QUESTIONS[f]+'</p>'+related(g)
        short = [['辨认个人信息','涉密与授权','删除与留存','记忆管理','设备与客户端'],['核对引用','识别迎合','暗黑模式','健康与安全','认知依赖','公平与评价','长文遗漏','对外发布'],['连接权限','任务交接','自动执行','付款与提交','实质监督']][f]
        jump = ''.join(f'<a href="#{b["slug"]}"><b>{n:02d}</b>{short[n-1]} ↓</a>' for n,b in enumerate(sg['beats'],1))
        overview = f'<div class="overview"><div><strong>本章路线　·　约 {5 if f==1 else 4} 分钟</strong><div class="jump">{jump}</div></div><img src="art/step-{f+1}.svg" width="900" height="600" alt="{["先遮住个人信息","对照原文再采信","确认后再发送"][f]}"></div>'
        beats_html = '' 
        for beat in sg['beats']:
            u_title = unit_by_slug[beat['slug']][2]
            u_doc = unit_docs[beat['slug']]
            deep_card = row(beat['slug'], u_title, f'{u_doc["context"]} · {u_doc["level"]}风险 · 看证据和做法')
            beats_html += f'''<div class="beat" id="{beat['slug']}"><div class="beat-kicker">{beat["kicker"]}</div><h3>{beat["title"]}</h3><p>{beat["scene"]}</p><p>{beat["insight"]}</p><div class="beat-move"><strong>这一步怎么做：</strong>{beat["move"]}</div>{deep_card}<a class="up" href="#route">返回本章路线 ↑</a></div>'''
        takeaway_li = ''.join(f'<li>{item}</li>' for item in sg['takeaways'])
        takeaway_html = f'<div class="takeaway"><h3>{sg["takeaway_title"]}</h3><ul>{takeaway_li}</ul></div>'
        guide_body = (
            head(titles[ck]+'　/　'+streams[f], QUESTIONS[f])
             + '<div id="route">' + overview + '</div>' 
            + '<p class="intro">' + sg['lead'] + '</p>'

            + section('读这篇前，先想一想', ask, 'go')
            + '<h2>' + ['一份资料会留下哪些痕迹？','哪些判断需要自己做？','每多给一步权限，会改变什么？'][f] + '</h2>'
            + beats_html
            + takeaway_html
            + section('个人的边界与平台责任', sg['boundary'], 'platform')
            + exercise(f)
            + pager(ck)
            + (link('chapter-'+str(f+2),'跳过本章专题，读下一章导读 →','skip-section') if f<2 else link('finish','跳过本章专题，回顾全书 →','skip-section'))
        )
        guide_search = ' '.join([title, story, sg['lead'], sg['boundary']] + [b['title'] + ' ' + b['scene'] + ' ' + b['insight'] + ' ' + b['move'] for b in sg['beats']])
        page(ck, THEMES[f]+' · '+QUESTIONS[f], guide_body, 5, streams[f]+' '+guide_search)
        explore += row(q, fear, hint)
        page(q, fear, head('02 / 02　　' + streams[f], '你遇到了哪种情况？') + ''.join(row(target_slug, opt) for target_slug, opt in options) + link('explore', '← 换一种担心', 'back'), 2)
    page('contents', '全书目录', toc, 5)
    page('explore', '按风险探索', explore + link('atlas', '直接查看全部风险　→', 'back'), 2)
    finish_grid = format_inline_refs(
        '<h2>打开 AI 之前，先决定“要不要用”（四格判断）</h2>'
        '<div class="watch-grid">'
        '<div class="watch-card"><strong>1. 结果易核验、出错容易恢复</strong><small>如个人草稿润色、结构提纲：可放心适度委托，最后自己通读定稿。</small></div>'
        '<div class="watch-card"><strong>2. 有助准备，但最终需要专业判断</strong><small>如行业研究、法律/财务梳理：只用于信息整理，必回一手原文与专业核查。</small></div>'
        '<div class="watch-card"><strong>3. 自己无法评判、错一次后果极重</strong><small>如急诊症状、化学品混合、删生产库或替人做命运裁决：交由具备资质的真人。</small></div>'
        '<div class="watch-card"><strong>4. 触及明确禁区或违法伤害</strong><small>如国家秘密、商密、未授权他人隐私或生成侵权：依据“非设计/停用边界”[baumer]，立刻不用。</small></div>'
        '</div>'
        '<div class="takeaway pocket"><div class="label">人机分寸指北　/　随身卡</div><h3>用 AI 前，记住这五件事</h3><button id="print-card">打印或存为 PDF</button><ul>'
        '<li><strong>交资料前：</strong>自己能看不等于能喂给公网 AI；涉密与未授权他人信息守住零上传。</li>'
        '<li><strong>信回答前：</strong>不问 AI“确定吗”，也不靠“以机验机”；必看一手原文，思考与学习先自己动笔。</li>'
        '<li><strong>重大与危急：</strong>急症、物理危险、崩溃危机、影响他人的重要评判，一律停下找真人。</li>'
        '<li><strong>让它干活：</strong>先看草稿和操作清单，逐步核对，限制自动执行范围。</li>'
        '<li><strong>点确认前：</strong>看不懂影响、改不了局部或出事无法挽回，就把最后点击权留给自己。</li>'
        '</ul></div>',
        ['baumer'],
        'finish',
    )
    page('finish', '阅读小结', head('人机分寸指北　/　全书回顾', '下一次打开 AI 之前', '先判断这件事适不适合交给 AI，再在操作前回答三个问题。') + finish_grid + ''.join(row(case_key, s, '用一个场景练习') for case_key, s in [('upload', '能否只提供必要的部分，且不碰涉密红线？'), ('verify', '我手上有独立可查的一手依据吗？'), ('connect', '最后一步还能由我亲自确认并能撤销吗？')]) + link('contents','← 返回全书目录','back'), 5)


def icon_card(i):
    from layout import icon
    return icon(i)


def cite(z):
    name, url, loc = refs[z]
    return (
        f'<div class="cite-group">'
        + link('evidence#src-' + z, f'{name} · 查看引文与摘要 →', 'cite')
        + f'<a class="cite-ext" href="{url}" target="_blank" rel="noopener noreferrer" title="在新标签页查看原始来源">原始链接 ↗<small>{loc}</small></a>'
        + '</div>'
    )


def format_inline_refs(text, ref_keys, slug):
    idx_map = {k: str(idx + 1) for idx, k in enumerate(ref_keys)}

    def repl(m):
        k = m.group(1)
        if k in refs:
            n = idx_map.get(k, k)
            label = refs[k][0]
            return f'<sup><a href="evidence.html#src-{k}" title="在证据库查看引文与摘要：{label}">[{n}]</a></sup>'
        return m.group(0)

    return re.sub(r'\[([a-z0-9_]+)\]', repl, text)


from benchmarks import embedded as render_benchmarks

def risk(slug):
    slug, f, t, rel_slug = unit_by_slug[slug]
    doc = unit_docs[slug]
    ref_keys = doc['refs']
    mode_key, mode_label = doc['defense_mode']
    badge_cls = 'def-badge' + ('' if mode_key == 'speedbump' else ' ' + mode_key)

    top = head(link('chapter-' + str(f + 1) + '#' + slug, '← ' + titles['chapter-' + str(f + 1)]) + '　 /　 ' + str(groups[f].index(slug) + 1).zfill(2), t)
    summary = f'''<div class="summary" data-level="{doc['level']}"><div class="sum-head"><div class="label">先看结论　 /　{doc["context"]}</div><span class="{badge_cls}">{mode_label}</span></div><p>{doc["summary"]}</p><div class="facts"><div><small>风险等级</small><strong class="sev{doc["level"]}">{doc["level"]}</strong></div><div><small>能否彻底解决？</small><strong>{doc["control"]}</strong></div></div><div class="do">核心解决方法　{doc["first"]}</div></div>'''

    mental_li = ''.join(f'<li>{item}</li>' for item in doc['compare'][0])
    sys_li = ''.join(f'<li>{item}</li>' for item in doc['compare'][1])
    compare_html = f'<div class="compare"><div class="compare-col"><h4>你可能以为</h4><ul>{mental_li}</ul></div><div class="compare-col sys"><h4>工具可能怎样处理</h4><ul>{sys_li}</ul></div></div>'

    mech_html = '<ul class="prose-list">' + ''.join(f'<li>{format_inline_refs(m, ref_keys, slug)}</li>' for m in doc['mechanism']) + '</ul>'

    mirror_html = ''
    if 'mirror' in doc:
        m = doc['mirror']
        mirror_html = f'''<div class="mirror"><div class="mirror-cap">{m["caption"]}</div><div class="mirror-q"><strong>用户提问：</strong>{m["prompt"]}</div><div class="mirror-pair"><div class="stop"><strong>⛔ 风险回复</strong>{m["dark"]}<small>{m["dark_note"]}</small></div><div class="go"><strong>✓ 守住边界回复</strong>{m["healthy"]}<small>{m["healthy_note"]}</small></div></div></div>'''

    part1 = '<h2 id="mechanism">一、风险是怎样发生的？</h2>' + compare_html + mechanism(slug) + mech_html + mirror_html

    ev_cards = ''
    for label, kind, desc, rkey in doc['evidence']:
        name, url, loc = refs[rkey]
        ev_link = link('evidence#src-' + rkey, f'{name} · 证据库引文与摘要 →', 'cite')
        ext_link = f'<a class="cite-ext" href="{url}" target="_blank" rel="noopener noreferrer" title="在新标签页查看原始来源">原始链接 ↗</a>'
        ev_cards += f'<div class="ev-item"><div class="ev-top"><span class="ev-title">{label}</span><span class="ev-kind {kind}">{loc}</span></div><p>{format_inline_refs(desc, ref_keys, slug)}</p><div class="cite-group">{ev_link}{ext_link}</div></div>'
    part2 = '<h2 id="cases">二、风险依据</h2><div class="ev-list">' + ev_cards + '</div>'

    part3 = render_benchmarks(doc.get('benchmarks', [])) or '<p class="no-data">本节尚无可直接比较的模型测评数据。</p>'

    sol_cards = ''.join(f'<div class="sol-item"><h4>✓ {stitle}</h4><p>{format_inline_refs(sdesc, ref_keys, slug)}</p></div>' for stitle, sdesc in doc['empirical_solutions'])
    ineff_html = section('容易忽略的限制', format_inline_refs(doc['ineffective_note'], ref_keys, slug), 'check') if doc.get('ineffective_note') else ''

    prompt_html = ''
    if 'prompt' in doc:
        ptitle, ptext = doc['prompt']
        prompt_html = f'<div class="prompt-box"><strong>{ptitle}</strong><code>{ptext}</code></div>'

    wisdom_li = ''.join(f'<li>{w}</li>' for w in doc['wisdom'])
    wisdom_html = f'<div class="wisdom"><h3>B. 实践经验与民间智慧</h3><p class="w-note">说明：以下做法来自一线实践总结与社区经验，尚未经过统一的对照实验验证，供日常使用参考。</p><ul>{wisdom_li}</ul>{prompt_html}</div>'

    skills_html = ''
    if doc['skills']:
        sli = ''.join(f'<li><code>{sid}</code>：{sdesc}</li>' for sid, sdesc in doc['skills'])
        skills_html = f'<details class="fold"><summary>进阶工具减速带 · 供使用编程/桌面智能体的读者选用（{len(doc["skills"])} 项规范清单）</summary><div class="fold-body"><ul class="skill-list">{sli}</ul><p><small>仅使用网页或手机 App 的读者无需安装上述进阶工具，按上方“A”和“B”操作即可。</small></p></div></details>'

    hard_text = doc['hard_stop'].replace('[健康与情绪危机硬停机]', link('wellbeing', '健康、物理安全与心理危机硬停机')) if doc.get('hard_stop') else ''
    hard_html = section('什么时候必须立即停手？', format_inline_refs(hard_text, ref_keys, slug), 'stop') if hard_text else ''
    plat_html = section('个人的边界与平台责任', format_inline_refs(doc['platform'], ref_keys, slug), 'platform')
    part4 = ('<h2 id="actions">四、解决方法与经验建议</h2>' if doc.get('benchmarks') else '<h2 id="actions">三、解决方法与经验建议</h2>') + '<h3>A. 结合研究、规范和产品机制的建议</h3><div class="sol-list">' + sol_cards + '</div>' + ineff_html + wisdom_html + skills_html + hard_html + plat_html

    ref_items = ''.join(f'<div id="ref-{slug}-{rkey}"><small>[{idx + 1}] <strong>{refs[rkey][0]}</strong></small>{cite(rkey)}</div>' for idx, rkey in enumerate(ref_keys))
    refs_folded = f'<details class="fold" id="refs"><summary>全部参考出处与核验链接（{len(ref_keys)} 条）</summary><div class="fold-body">{ref_items}</div></details>'
    refs_full = '<h2 id="references">全部参考出处与核验链接</h2>' + ref_items

    meta = '<small>资料核对于 2026-12-20 · 等级对应本情境判断，不代表发生概率。' + link('scope', '查看评定方法 →', 'under') + '</small>'
    jumps = [('mechanism','风险机制'),('cases','证据与依据')] + ([('benchmarks','模型差异')] if doc.get('benchmarks') else [])
    def shortcuts(items):
        return '<div class="jump local">' + ''.join(f'<a href="#{target}">{text} ↓</a>' for target,text in items) + '</div>'
    evidence_body = part1 + part2 + part3 + part4

    body = (
        top
        + summary
        + meta
        + shortcuts(jumps + [('actions','解决方法'),('refs','参考出处')])
        + row(slug + '-evidence', '查看独立证据页', f'{len(ref_keys)} 条出处，可单独分享')
        + evidence_body
        + refs_folded
        + '<a class="up" href="#main">回到结论 ↑</a>'
        + '<h2>把方法用到生活中</h2>'
        + ''.join(row(c[0], c[1]) for c in cases if slug in c[6])
        + (row(rel_slug, '关联问题 · ' + unit_by_slug[rel_slug][2]) if abs(order.index(rel_slug)-order.index(slug))>1 else '')
        + link('chapter-'+str(f+1)+'#'+slug,'← 回到导读中的这一段','back')
        + (exercise(f) if slug == groups[f][-1] else '')
        + pager(slug)
        + feed(slug)
    )
    search_blob = ' '.join([
        doc['context'], doc['summary'], doc['first'], doc['platform'],
        ' '.join(doc['compare'][0]), ' '.join(doc['compare'][1]),
        ' '.join(doc['mechanism']), ' '.join(doc['wisdom']),
        ' '.join(e[2] for e in doc['evidence']),
        str(doc.get('benchmarks', ''))
    ])
    page(slug, t, body, 2, search_blob)

    ev_intro = f'本页收录 {len(doc["evidence"])} 项依据、{len(ref_keys)} 条参考出处。先读研究或事件记录，再核对原文及其适用范围。'
    ev_body = (
        head('资料核查　 /　' + streams[f], t, ev_intro)
        + shortcuts([('cases','证据与依据')] + jumps[2:] + [('mechanism','风险机制'),('references','全部出处')])
        + part2.replace('>二、','>')
        + part3.replace('>三、','>')
        + part1.replace('>一、','>')
        + section('这些证据能回答什么、不能回答什么？', '本页只覆盖列明的一手来源、裁判状态与测试条件。' + ('基准数字反映特定任务配置下的表现，不能直接预测个人日常使用中的发生概率，也不可跨任务横向排名。' if doc.get('benchmarks') else '本节没有可直接横向对比的模型基准打分；指引和理论可以解释需要考虑的边界，不能用来估计发生率。'))
        + refs_full
        + meta
        + row(slug, '返回风险指南正文')
    )
    page(slug + '-evidence', '证据 · ' + t, ev_body, 2, ' '.join(refs[r][0] for r in ref_keys))


def scope():
    page(
        'scope',
        '等级与证据说明',
        head('METHOD', '风险有多大，证据怎么读？', '我们按使用场景评估后果和可恢复性。等级是编辑判断，不是发生概率，也不是对某款工具的评分。')
        + section('为什么同时谈安全和责任？','同一份 AI 摘要把“待讨论”写成“已同意”，你可能据此安排错工作，客户也可能把它当成承诺。前者提醒你防止损失，后者提醒你对发出的内容负责。平台也应让你看得见原文、改得了草稿、停得下发送。')
        + section('中 · 先核验再采纳', '主要影响判断准确性、立场表达或曝光偏好，通常还有时间复核与修正。', 'check')
        + section('高 · 先限制信息与权限', '涉及个人准标识符拼图、不可轻易撤回的公开发布、他人人格权或工作区宽泛权限。', 'limit')
        + section('极高 · 先停下或物理隔离', '涉及涉密/商密红线、急性健康或心理危机、自动删库或付款授权，一次失误即可能造成难以挽回的损失。', 'stop')
        + section('为什么单独写“能否彻底解决”？', '“暂停发送能阻止这一次误发，却不能保证下一份摘要准确。”“删除界面记录可以减少可见内容，却无法独立验证后台覆写”。把控制边界讲清楚，比空喊小心更有用。')
        + section('怎样区分三种信息来源？', '① 风险依据严格标明来源：生效法院判决、行政处罚、安全通报、尚在审理中的诉讼争议、同行评审实验、预印本或厂商公开复盘；② 基准数据仅代表特定任务与版本，不用来给消费端产品打总分；③ 解决方法拆分为“实证/机制明确支持”与“民间智慧（未经对照实验验证）”。')
        + section('哪些时候别指望插件帮你把关？', '遇到受限制的资料或紧急危险，先停止使用。提示词和插件不能替你取得许可，也无法提供现场救援。')
        + row('secrets', unit_by_slug['secrets'][2]) + row('wellbeing', unit_by_slug['wellbeing'][2])
        + section('核查范围 · 2026-12-20', '本版对照仓库归档论文、法院发布、行政处罚公示、安全通报与厂商官方文档编写，尚未对国内外消费端产品进行统一现场实测。')
        + row('atlas', '查看全部风险图谱'),
        4
    )
