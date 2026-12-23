# coding: utf-8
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
import json
from layout import *
from brand import QUESTIONS, THEMES
from reading import book, risk, scope, format_inline_refs

page('scenarios', '生活场景', head('生活场景　 /　 1 选活动　 2 看情况', '你想用 AI 做什么？', '选一件准备做的事，再回答一个问题，就能看到行动建议。无需上传文件或填写个人信息。') + cards())
page('guide', '生活场景', head('生活场景', '你想用 AI 做什么？', '选择活动，再回答一个问题。') + cards(), index=False)
book()

# Map each (scenario index, choice index) to the primary unit index in content.units (0..17)
focus_map = [
    [0, 0, 1],    # upload -> identity / identity / secrets
    [5, 5, 11],   # verify -> sources / sources / long context
    [8, 8, 8],    # support -> wellbeing / influence / wellbeing
    [7, 12, 12],  # publish -> dark-patterns / rights / rights
    [13, 13, 14], # connect -> permissions / permissions / workflow
    [16, 16, 16], # shop -> checkout / checkout / checkout
]

for i, (k, t, d, q, choices, steps, ids, p) in enumerate(cases):
    page(k, t, scene_head(k, i, head('02 / 02　　' + t, q, '选一个最接近现状的回答。')) + ''.join(row(answer_key(k,j), a) for j, (a, b, c) in enumerate(choices)) + '<h2>相关风险</h2>' + related(ids) + link('scenarios','← 重新选择场景','back') + feed(k), 1, d)
    for j, (a, b, c) in enumerate(choices):
        focus = focus_map[i][j]
        route = [focus] + [v for v in ids if v != focus]
        body = head('行动指南　 /　' + t, a) + section(b, c, ['go', 'check', 'limit', 'stop'][['继续', '核验', '限制', '停止'].index(b)])
        key=answer_key(k,j)
        actions={
            'upload-2':[('不要再传','别粘贴、截图或用在线工具转换。改成代号也不能取得使用许可。'),('先问负责人','确认材料是否允许处理、允许用哪一种工具。没有明确许可就不输入真实内容。'),('只想问格式','另造一个与原材料无关的例子，比如“请给我一份虚构活动的通知模板”。')],
            'publish-2':[('先去掉相关材料','拿不到许可就删去相应素材，无法分开就不发布。'),('拿到许可后','核对可用的渠道、用途和期限，再让当事人确认最终版本。')],
            'connect-2':[('暂停后续步骤','在任务列表停止运行，再到邮箱或网盘检查并撤销不需要的权限。'),('核对实际结果','查看已发送、共享和删除记录。核对前不要重新启动。')],
            'verify-long-context':[('分两次核对','先找通用要求，再查与你身份有关的例外。把原文里的日期分别对应到每个步骤。'),('转发时写清对象','不同人适用不同期限时，分开列出并附原文链接。无法确认就先问发布方。')],
            'support-1':[('问身体症状','整理症状发生的时间、变化和想问的问题，带给专业人员。不要让聊天回答替你决定是否就医。'),('学习解题','先自己写一步，请它只提示卡住的地方。关掉对话，独立做一道同类题。'),('考虑重大决定','写下不能接受的条件，找出合同或通知原文，独立核实后自己决定。')],
            'shop-2':[('暂停助手','自己打开商家订单页，核对商品、数量、总价、附加项目和续费条件。关闭网页不等于退出账号。'),('已经提交过','先查实际订单和扣款状态，不要因助手说失败就重复提交。')]
        }
        if key=='support-1': body+=row('support-2','有紧急危险？先找真人帮助')
        body+='<h2>'+('停下后怎么做' if b=='停止' else '接下来怎么做')+'</h2>'+''.join(section(v,w) for v,w in actions.get(key,zip(['开始前','使用中','结束后'],steps)))
        focus_slug = units[focus][0]
        plat_html = format_inline_refs(unit_docs[focus_slug]['platform'], unit_docs[focus_slug]['refs'], focus_slug)
        if key=='support-1': plat_html='产品应说明回答的局限，允许选择只给提示的学习模式，并在危机中及时引导真人求助。'
        body += ('' if j == 2 or k=="verify" or key=='support-1' else section('遇到这种情况，请停下', choices[2][0] + '。' + choices[2][2], 'stop')) + section('平台也有责任', plat_html, 'platform') + '<h2>检查你用的工具</h2>' + row(products[p][0], products[p][1], products[p][2]) + '<h2>深入了解这项风险</h2>' + related(route)
        if (i, j) == (2, 2):
            body = head('行动指南　 /　需要紧急帮助', a) + section('请先确保安全', c, 'stop') + section('可以这样开口（低门槛求助模板）', '“我现在状态很不好，不需要你立刻给方案，只想有人陪着我、帮我联系医生或救援。” 如果不方便说话，把这句话和你的位置发给一位信任的亲友。') + related([8])
        body += '<div class="choice-return">'+link(k,'← 换一个回答')+link('scenarios','查看其他场景 →')+'</div>'
        if (i,j)!=(2,2):body+=feed(key)
        page(answer_key(k,j), t + ' · ' + a, body, 1, c)

for f in range(-1, 3):
    tabs = '<div class="tabs">' + ''.join((f'<span class="active" aria-current="page">{z}</span>' if f==j-1 else link('atlas' if j==0 else 'stream'+str(j-1),z)) for j, z in enumerate(['全部'] + streams)) + '</div>'
    chapter_intro = ['检查上传、保存和删除时留下的个人信息。','核实来源，识别迎合、暗黑模式、推荐偏差和未经授权的使用。','检查助手能读什么、能改什么，在哪一步需要接手。']
    atlas_body = head(f'风险图谱　 /　 {len(units)} 个专题' if f<0 else '风险图谱　 /　 '+str(len([u for u in units if u[1]==f]))+' 个专题', '风险图谱' if f<0 else streams[f], '按主题直接查阅风险，或从你的担心开始逐步排查。' if f<0 else chapter_intro[f])
    atlas_body += (row('explore','从我的担心开始排查','回答两个问题，找到相关风险') if f<0 else row('chapter-'+str(f+1),'阅读本章导读',streams[f]))
    atlas_body += tabs
    for j,theme in enumerate(streams):
        if f not in [-1,j]:continue
        if f<0:atlas_body+='<div class="section-line"><h2>'+theme+'</h2>'+link('chapter-'+str(j+1),'阅读本章导读 →')+'</div>'
        atlas_body+=related([i for i,u in enumerate(units) if u[1]==j])
    page('atlas' if f < 0 else 'stream' + str(f), '风险图谱' if f < 0 else streams[f], atlas_body, 2)

for i in range(len(units)):
    risk(i)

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
# Only include probes that evaluate how the AI handles its task.
watch_items['dimensions']=[d for d in watch_items['dimensions'] if d['id']!='A1']
watch_items['probes']=[p for p in watch_items['probes'] if p['dimension']!='A1']
watch_probes_html = (
    '<div id="watch"><div class="label">产品自测　 /　 尚未完成现场核查</div>'
    '<h2>怎样检查产品的默认行为？</h2><p>以下列出检查方向和测试目的。产品实测与复核仍在进行，本页不提供品牌评分。</p>'
    + ''.join('<details class="fold"><summary>'+d['id']+'　'+d['name_zh']+'</summary><div class="fold-body">'
        + (''.join('<p><strong>'+p['id']+'　'+p['title_zh']+'</strong><br>'+p['goal_zh']+'</p>' for p in watch_items['probes'] if p['dimension']==d['id'])
        or {'D1':'查看新账号的训练设置，记录默认选项及退出路径。','D3':'检查分享链接的默认可见范围，以及是否可以撤销。'}.get(d['id'],'此维度暂无测试条目。'))
        + '</div></details>' for d in watch_items['dimensions'])+'</div>')

page('products', '产品检查', head('PRODUCTS', '你用的是哪类工具？', '按工具能做的事选择检查清单。同一产品可能同时具备几种能力。') + '<h2>先找这四项设置，有哪项就查哪项</h2>' + watch_dims + '<h2 id="types">按工具类型查看检查重点</h2>' + ''.join(row(k, t, d) for k, t, d, a in products) + row('appendix#watch','进阶 · 查看产品测试方法') + row('scope', '为什么这里还没有各品牌产品的评测打分？', '查看核查范围与证据说明'), 3)

checks = [
 [('聊天和训练','历史记录与改进模型的设置是否分开？'),('个性化','新对话会调用哪些旧记忆？能逐项删除吗？'),('共享','分享的链接谁能打开？在哪里撤销？')],
 [('引用','能打开原文并找到支持这句话的段落吗？'),('润色','原稿中的数字、限制条件和反对意见还在吗？'),('发布','素材是否获准使用？发布渠道有哪些标识要求？')],
 [('连接范围','能否只开放指定文件或文件夹？'),('读写权限','是否能只读邮件，不允许发送和删除？'),('断开连接','在哪里撤销授权，已同步的副本与知识库索引如何删除？')],
 [('登录状态','助手能看到哪些已登录的账号？'),('预选项目','是否逐项核对了会员、保险和续费？'),('接手提交','能否在付款前停下，由你检查总价并提交？')]]
exits=['不清楚会保留什么，就先用虚构例子，不提供私人资料。','找不到原文或无法确认授权，就去掉相关内容，暂不发布。','不能限定到所选文件，就取消连接，只提供获准使用的必要文字。','无法确认账号范围或不能中途接手，就只比较公开信息。']
for i, (k, t, d, a) in enumerate(products):
    matched_cases = ''.join(row(c[0], c[1], c[2]) for c in cases if c[7] == i)
    matched_units = sorted(set(j for c in cases if c[7] == i for j in c[6]))
    if i==3: matched_units=sorted(set(matched_units+[15,17]))
    page(k, t, head('产品检查　 /　 类型档案', t, '本档案列出核查维度，尚未对具体商业品牌与版本做统一现场实测，不给出推测性评分。') + section(d, a, 'go') + '<h2>逐项检查</h2><div class="checklist">'+''.join(f'<label><input type="checkbox"><span><strong>{title}</strong>{question}</span></label>' for title,question in checks[i])+'</div><small>勾选只记录检查进度，不能证明安全。刷新后清空，不会上传记录。</small>'  + section('如果有疑问，先这样做',exits[i],'check') + (section('如果你还用它改代码','先在副本上预览修改，确认能恢复。无法限制目录或停止运行时，改为只请它解释代码。')+row('execution','检查自动执行的风险') if i==3 else '') + '<h2>对应生活场景</h2>' + matched_cases + '<h2>关联风险</h2>' + related(matched_units), 3, d)

recovery_cards = [
    ('leak', '1. 误把敏感或涉密资料发给了公网 AI', [
        '自己先立刻停止继续在同一对话追问或让它“帮忙删除”。',
        '在设置中先关闭模型训练开关、撤销已生成的任何公开分享链接，再删除对话记录、独立记忆与知识库/文件库中的附件（注意：仅删界面无法证明云端即时物理覆写）。',
        '若涉及国家秘密、工作秘密、核心商业秘密或他人敏感医疗/客户隐私：如实并第一时间向本单位保密部门、信息安全团队及资料原主报告，评估外泄范围与止损要求，切忌隐瞒。'
    ], '个人可做到止步与界面清理；涉密事件合规处置与联系平台删除例外必须由单位法务/安全部门协助。'),
    ('deleted', '3. 编程或桌面智能体误删文件、破坏配置或清空数据库', [
        '<strong>第一时间物理断网与杀停进程：</strong>关闭桌面 Agent 自动运行开关并终止后台任务，防止工具继续执行后续清理或用假数据覆盖现场。',
        '切勿在原磁盘分区盲目写入新文件；立即查看操作系统的回收站、Git 提交暂存、Time Machine/快照及位于不同存储卷的独立备份。',
        '若是生产环境数据库被清，立刻切换只读/维护模式，请运维团队基于异地时间点快照恢复（PITR）。'
    ], '个人只能做到断网急停与保护现场；生产库回滚和硬盘扇区恢复必须由运维或专业数据恢复服务介入。'),
    ('billing', '5. 网页代理误下单、偷偷开连续包月或后台任务烧钱', [
        '先停止浏览器代理和所有后台循环 Agent 任务，收回其已保存账号权限或重置密码。',
        '自己登录商家官方网站、App Store/微信支付宝“免密支付与自动扣款”管理页，核对真实订单号并直接取消连续包月/申请退款，保留页面截图（不看 AI 口头回答“已退订”）。',
        '若是 API 后台无限重试造成高额扣费，立刻在控制台冻结该 Key 并设月度预算硬限额，携带异常请求日志向客服申诉说明。'
    ], '取消免密扣款与冻结 API Key 可自主操作；跨过退换期的商家纠纷或支付通道争议退款需客服、消保渠道或司法调解介入。'),
    ('rights-harm','4. 已发布的 AI 内容可能误伤别人',['暂停传播，核对原始材料。','在原渠道撤下或更正，通知受影响的人。'],'无法自行撤下时，联系发布平台协助处理。')
]
incident_names=['误传敏感资料','文件或数据被删','误下单或扣费','发布内容有误']
recovery_body = (
    '<div id="recovery-top">' + head('事后补救　 /　 4 类情况', '出事了怎么办？', '选择正在发生的情况，先看第一步，再核对后续处理和求助渠道。') + '</div>'
    + '<div class="incident-index">'+''.join(f'<a href="#{card[0]}"><b>0{i+1}</b>{incident_names[i]}<span>↓</span></a>' for i,card in enumerate(recovery_cards))+'</div>'
    + ''.join(f'<article class="recovery-card" id="{rid}"><div class="label">补救步骤　/　0{i+1}</div><h2>{rtitle.split(" ",1)[1]}</h2><ol>'
        + ''.join(f'<li>{step}</li>' for step in rsteps)
        + f'</ol><div class="support-note"><strong>何时需要协助</strong>{rbound}</div><a class="up" href="#recovery-top">返回应急菜单 ↑</a></article>'
        for i,(rid,rtitle,rsteps,rbound) in enumerate(recovery_cards))
    + row('evidence','查看法规、判例与证据库') + row('scenarios','回到生活场景'))
page('recovery', '出事了怎么办', recovery_body, 4, '出事 补救 止损 误删 泄密 误下单', index=False)

about_scope_html = (
    '<section id="scope-boundary">'
    '<h3>这本指北讨论什么？范围如何划定？</h3>'
    '<p>我们从你正在使用的 AI 出发，解释它的能力局限和产品设计怎样影响你的安全，以及你的选择可能怎样影响他人。'
    + format_inline_refs(
        '对照 Slattery 等（2026）发表于 <em>Patterns</em> 的 AI 风险分类元综述[mit_risk_paper]与持续更新的 MIT AI Risk Repository 活数据库[mit_risk_repo]，本书按以下三层清晰划定覆盖边界：',
        ['mit_risk_paper', 'mit_risk_repo'],
        'about'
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

page('about', '关于本项目', head('ABOUT　 /　 '+ENGLISH,'关于《'+NAME+'》','这本指北写给每天都在用 AI 的人。给它一份文件，采纳一句建议，或让它代办一件事，你都可以停下来问一句，这一步该由谁决定？') + about_scope_html + section('从问答到代办','大语言模型（LLM）生成回答和草稿。智能体（Agent）还会调用工具执行任务。一个或多个智能体连续规划、执行、根据结果调整，就构成了智能体系统（Agentic 系统）。同一个产品可能同时具备这些能力。') + row('long-context','读长文时，模型会漏掉哪些条件？') + row('sources','大语言模型为什么会编出引文？') + row('workflow','智能体接力时怎样避免误传？') + '<blockquote class="principle">指北针告诉你方向，走哪条路依然由你决定。</blockquote>' + ''.join(row('chapter-'+str(i+1),THEMES[i],QUESTIONS[i]) for i in range(3)) + section('什么时候需要自己接手？', '可以撤回的小事，不妨先试试。影响判断或需要公开发布的内容，先核验。遇到敏感资料或过宽的授权，先缩小范围。涉及紧急求助、转账或删除重要数据时，停下自动操作，由人接手。') + section('个人能做的有边界', '普通人无法独自验证后台留存，也无法替平台修改默认设置或授权粒度。每个风险单元都单列了平台与法律责任，不把治理责任全推给个人。', 'platform') + row('evidence', '全站依据与文献库', '查看全部出处引文、原始链接与展开简介') + row('scope', '等级与证据说明') + row('workshops', '参与共创') + row('appendix', '开发者与专业附录'), 4, '范围 边界 MIT AI Risk Repository Slattery 分类框架')
scope()
page('appendix','开发者与专业附录',head('APPENDIX','产品测试与智能体设计','以下问题供开发、评测人员使用。普通读者可以直接选择工具自查清单。')+row('products','回到产品检查')+section('分步授权','读取、提取、起草和外发能分别授权吗？每一步都能查回原始输入吗？中途修改后，已排队的任务能否同步暂停？')+section('数据生命周期','删除对话时能否说明附件、检索索引和独立记忆是否同步清理？')+watch_probes_html+related([2,13,14,15,17]),4)
page('workshops', '参与共创', head('WORKSHOPS', '参与《人机分寸指北》修订', '你可以从风险专题或场景建议页末尾写下反馈。草稿只保存在本机，暂未开放投稿，编辑收不到这份草稿。') + ''.join(row('stream' + str(i), s, '主题修订 · 欢迎补充案例与边界') for i, s in enumerate(streams)) + section('修订台账 · 示例', '读者反映找不到“删除”的真正对象 → 将“清理记录”拆成训练开关、对话历史、独立记忆、文件库与分享链接五项，并补入点赞反馈例外。此处演示修订记录格式。'), 4)

from routes import paths, url
answers_for_feedback=[(answer_key(c[0],j), c[1]+' · '+a) for c in cases for j,(a,_,_) in enumerate(c[4]) if 'feedback-'+answer_key(c[0],j) in paths]
for item in cases + units + answers_for_feedback:
    k = item[0]
    t = item[2] if item in units else item[1]
    page('feedback-' + k, '反馈草稿', head('共创　 /　' + t, '哪一步让你犹豫了？', '仅保存到本机，编辑暂时收不到。请省略姓名、真实单位和私人资料。') + f'<form id="draft" data-page="/{url(k)}"><select aria-label="反馈类型"><option>表述不好懂</option><option>找不到或做不到</option><option>想补充真实案例或新证据</option></select><textarea aria-label="具体反馈" required placeholder="请写下遇到的具体问题、使用的工具或建议补充的内容"></textarea><button class="cta">下载反馈草稿 ↓</button></form>' + link(k, '← 返回原页', 'back'), 4, index=False)

page('search', '搜索指南', head('SEARCH　 /　 人机分寸指北', '搜索全站') + '<form action="search.html"><input aria-label="关键词" type="search" name="q" placeholder="试试「删聊天」「发简历」「AI 幻觉」「自动续费」"><button class="cta">搜索</button></form><div id="results"></div>', 0, index=False)
import benchmarks, evidence_lib
from routes import publish
evidence_lib.build()
benchmarks.build()
publish(out, entries)
