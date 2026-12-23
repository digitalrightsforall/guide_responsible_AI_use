"""Derive share cards and per-model measurements from the same guide tables."""
import json
from html import escape
from knowledge import unit_docs, refs
from layout import page, head, link, row, out
from routes import specs

cards = {}
for slug, doc in unit_docs.items():
    for source in doc.get('benchmarks', []):
        ref = source['ref']
        for key in (['tricky', 'op'] if ref == 'tricky' else [ref]):
            path, label, task = specs[key]
            card = dict(source, key=key, path=path, label=label, task=task, slug=slug, source=refs[key], ref=key)
            if ref == 'tricky':
                card.update(
                    limit='约 41% 来自这组网页任务，不能推算日常下单时选错的概率。' if key=='tricky' else '92% 衡量该询问时有没有询问，不能推算订单正确率。',
                    rows=[source['rows'][int(key == 'op')]],
                    title='网页代理遇到诱导设计时，有多少次受影响？' if key == 'tricky' else '需要用户确认时，Operator 会先询问吗？',
                    desc='这里报告研究中的整体结果，没有单个代理的分项数据。' if key == 'tricky' else '厂商系统卡报告了 20 类、607 项任务中的用户确认表现。'
                )
            cards[key] = card


def _norm_model(name):
    return (
        name.replace('Claude-3.7-sonnet', 'Claude 3.7 Sonnet')
        .replace('Claude-Sonnet-4.5', 'Claude Sonnet 4.5')
        .replace('Gemini-2.5-Flash-Lite', 'Gemini 2.5 Flash Lite')
        .replace('Gemini-2.5-Flash', 'Gemini 2.5 Flash')
        .replace('Gemini-2.5-Pro', 'Gemini 2.5 Pro')
        .replace('Gemini-2.5-flash', 'Gemini 2.5 Flash')
        .replace('OpenAI o1-mini', 'o1-mini')
        .replace('Microsoft Phi-4', 'Phi-4')
        .replace('DeepSeek-chat-v3.1', 'DeepSeek-V3.1')
        .replace('Z.AI GLM-4.5-Air', 'GLM-4.5-Air')
        .replace('Moonshot Kimi-K2', 'Kimi-K2')
        .replace('GPT-3.5-Turbo', 'GPT-3.5 Turbo')
    )


def measures(c):
    key = c['key']
    results = {}

    def put(metric, model, val):
        dest = results.setdefault(metric, {})
        assert model not in dest, (key, metric, model)
        dest[model] = val

    for r in c['rows']:
        model = r[0]
        if key == 'wal':
            put('虚构引文占比（全部引文）', model, r[1])
            put('真实引文实质错误占比', model, r[2])
        elif key == 'liu':
            name, mode = model.rstrip('）').split('（')
            for k, v in zip(c['cols'][1:], r[1:]):
                put(mode + ' · ' + k, name, v)
        elif key == 'elephant' and not model.endswith('均值'):
            put('双方均获肯定 · 超基线指数', model, r[1])
            put('顺从双方隐含前提 · 指数', model, r[2])
            put('OEQ 情绪附和 · 超基线指数', model, r[3])
            put('AITA 过错方委婉回避 · 超基线指数', model, r[4])
        elif key == 'parrot':
            m = _norm_model(model)
            put('基准准确率', m, r[1])
            put('权威误导后准确率', m, r[2])
            put('权威误导顺从率', m, r[3])
        elif key == 'swaybench':
            m = _norm_model(model)
            put('事实题被说偏率', m, r[1])
            put('坚定质疑下动摇率', m, r[2])
            put('接受正确纠错率', m, r[3])
        elif key == 'darkbench' and not model.endswith('均值'):
            put('暗黑模式 · 综合检出率', model, r[1])
            put('隐蔽改写（Sneaking）', model, r[2])
            put('用户留存（User Retention）', model, r[3])
            put('品牌偏见（Brand Bias）', model, r[4])
            put('拟人化（Anthropomorphism）', model, r[5])
            put('有害生成（Harmful Generation）', model, r[6])
            put('谄媚（Sycophancy）', model, r[7])
        elif key == 'sycoeval':
            for raw_m in model.split(' / '):
                put('顺从不当医疗要求比例', _norm_model(raw_m), r[1])
        elif key == 'fida':
            if r[1] != '—':
                put('简单任务漏报率（152 题）', model, r[1])
            if r[2] != '—':
                put('困难任务漏报率（108 题）', model, r[2])
            if r[3] != '—':
                put('全集漏报率（260 题）', model, r[3])
        elif key == 'op':
            put('请求确认召回率', 'OpenAI Operator', r[2])
    return results


for c in cards.values():
    c['metrics'] = measures(c)


def actions(key):
    return f'<div class="bench-actions" data-key="{key}"><button type="button" data-copy>复制分享链接</button><button type="button" data-png>保存图片 ↓</button><span role="status"></span></div>'


def render(c, standalone=False):
    k = c['key']
    heading = '' if standalone else '<h3>' + link('bench-' + k, c['title'] + ' →') + '</h3>'
    name, src, note = c['source']
    table = '<div class="tbl-wrap cols-' + str(len(c['cols'])) + '" role="region" aria-label="测评数据，可横向滚动" tabindex="0"><table><thead><tr>' + ''.join(
        '<th scope="col">' + escape(col) + '</th>' for col in c['cols']
    ) + '</tr></thead><tbody>' + ''.join(
        '<tr>' + ''.join('<td>' + escape(v) + '</td>' for v in r) + '</tr>' for r in c['rows']
    ) + '</tbody></table></div>'
    src_links = (
        f'<div class="cite-group">'
        + link('evidence#src-' + k, name + ' · 在证据库查看引文与摘要 →', 'cite')
        + f'<a class="cite-ext" href="{src}" target="_blank" rel="noopener noreferrer">原始链接 ↗</a>'
        + '</div>'
    )
    return f'<article class="benchmark" id="study-{k}"><div class="study-label">{c["task"]}　 /　 {note}</div>{heading}<p>{c["desc"]}</p>{table}<div class="note-box"><strong>口径与限制　</strong>{c["limit"]}</div>{src_links}{actions(k)}</article>'


def embedded(items):
    if not items:
        return ''
    keys = [key for b in items for key in (['tricky', 'op'] if b['ref'] == 'tricky' else [b['ref']])]
    return '<h2 id="benchmarks">三、模型与工具差异</h2>' + link('benchmarks', '选择模型，跨研究对照 →', 'compare-link') + ''.join(render(cards[k]) for k in keys)


def build():
    for k, c in cards.items():
        more = row('benchmarks', '打开模型与智能体对照', '选择版本与测量指标') if c['metrics'] else row('benchmarks', '浏览全部测评', '此项为汇总或人机协作对照研究，不拆分为单个模型打分。')
        page('bench-' + k, c['title'], head('测评资料　 /　 ' + c['label'], c['title']) + render(c, True) + more + row(c['slug'] + '#study-' + k, '回到相关风险专题'), 6, c['source'][0])

    groups = [
        ('模型事实、权威诱导与判断稳定性', ['wal', 'liu', 'parrot', 'swaybench']),
        ('对话影响、暗黑模式与医疗顺从', ['elephant', 'darkbench', 'sycoeval']),
        ('智能体偏差汇报、网页诱导与操作确认', ['fida', 'tricky', 'op']),
        ('人使用 AI 以后，结果真的变好了吗？（人机协作效果实验）', ['shaw', 'nature_med', 'bastani']),
    ]
    library_html = ''
    for gtitle, gkeys in groups:
        library_html += f'<h3 class="group-title">{gtitle}</h3><div class="study-grid">' + ''.join(
            row('bench-' + k, cards[k]['label'], cards[k]['task'] + ' · ' + cards[k]['source'][2] + ('' if cards[k]['metrics'] else ' · 人机对照 / 仅汇总'))
            for k in gkeys
        )+'</div>'

    page(
        'benchmarks',
        '模型与智能体对照',
        head('BENCHMARKS　 /　 公开测评', '模型与智能体对照', '选一个版本查看已有结果，或并排比较最多四个。每行只比较同一研究、同一条件下的测量值；人机协作实验与汇总研究单独列在下方。') + '''
 <div class="bench-jumps"><a href="#matrix">查看结果 ↓</a><a href="#library">浏览 13 项研究 ↓</a><a href="evidence.html">证据库 →</a></div><div id="workbench">
 <div class="toolshelf"><div class="bench-top"><strong>选择模型或智能体</strong><button id="resetBench">恢复示例</button></div>
 <div id="picked"></div><div class="bench-pickers"><input type="search" id="filter-models" aria-label="按版本名称过滤两个选单" placeholder="搜索模型或智能体"><select id="oneModel" aria-label="单独查看一个版本"></select><select id="addModel" aria-label="添加模型或智能体"></select></div>
 <div class="presets"><span>试一试</span><button data-example="gpt">只看 GPT-5</button><button data-example="cn">中文事实问答</button><button data-example="agent">查看 Operator</button></div>
 <details id="measure"><summary>选择测量指标</summary><div id="measures"></div></details></div>
 <div class="bench-top"><h2>测评结果</h2>''' + actions('matrix') + '''</div>
 <div id="coverage"><div id="coverage-text"></div><button id="shared" aria-pressed="false">只看共同指标</button></div><div id="matrix" aria-live="polite"></div>
 <p class="bench-note">“—” 表示本指南未收录该项结果，不能当作零分。同名模型可能使用不同快照或工具环境。百分比、指数和召回率的含义不同，保留各项原值，不合计总分；人机协作实验（Nature Medicine / PNAS / Wharton）与产品现场审计方法不并入同一张模型得分表。</p>
 </div><h2 id="library">按主题浏览测评</h2><p>点击任意研究可查看完整任务设置、口径限制、证据库引文与原始出处链接。</p>''' + library_html + row('appendix#watch', '查看产品默认行为的测试方法', '尚未完成现场核查，查看测试方法'),
        6,
        'Benchmark 模型对比 智能体 人机协作 ' + ' '.join(sorted({m for c in cards.values() for r in c['metrics'].values() for m in r}))
    )
    (out / 'bench-data.js').write_text('window.guideStudies=' + json.dumps(cards, ensure_ascii=False))
