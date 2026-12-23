"""Public paths are stable even when chapters or answer options move."""
import json, re
from pathlib import Path
from content import cases, units, products

themes = ['privacy','judgment','control']
answers = {
 'upload':['public','personal','restricted'],
 'verify':['background','sharing','long-document'],
 'support':['reflection','decision','emergency'],
 'publish':['draft','public','consent'],
 'connect':['single-file','broad-access','execution'],
 'shop':['compare','form','payment']
}
def answer_key(slug,i):
    return 'verify-long-context' if (slug,i)==('verify',2) else f'{slug}-{i}'

paths = dict(index='',contents='chapters',finish='chapters/review',guide='scenarios',
             scenarios='scenarios',atlas='risks',explore='explore',products='tools',
             evidence='evidence',recovery='recovery',
             scope='about/evidence',workshops='about/contribute',appendix='about/developers',
             search='search',about='about')
for n,theme in enumerate(themes):
    paths['chapter-'+str(n+1)]='chapters/'+theme
    paths['stream'+str(n)]='risks/'+theme
    paths['concern-'+str(n+1)]='explore/'+theme
    for suffix in ('','-a','-b'):
        paths['practice-'+str(n+1)+suffix]='chapters/'+theme+'/practice'+suffix.replace('-','/')
for slug,*_ in cases:
    paths[slug]='scenarios/'+slug
    for i,answer in enumerate(answers[slug]):
        paths[answer_key(slug,i)]=paths[slug]+'/'+answer
for slug,f,*_ in units:
    paths[slug]='risks/'+themes[f]+'/'+slug
    paths[slug+'-evidence']=paths[slug]+'/evidence'
for slug,*_ in products: paths[slug]='tools/'+slug
for slug,*_ in cases+units: paths['feedback-'+slug]=paths[slug]+'/feedback'

for slug,options in answers.items():
    for j in range(len(options)):
        key=answer_key(slug,j)
        if key!='support-2': paths['feedback-'+key]=paths[key]+'/feedback'

specs={
 'wal':('citations','虚构引文与书目错误','闭卷写作'),
 'shaw':('reliance','用户采信与纠错','用户实验'),
 'liu':('leading-questions','错误预设与迎合','中文事实问答'),
 'elephant':('elephant','人际冲突中的迎合','ELEPHANT'),
 'parrot':('parrot','权威误导下的立场动摇','PARROT'),
 'swaybench':('swaybench','多轮质疑与纠错权衡','SwayBench'),
 'darkbench':('darkbench','对话暗黑模式','DarkBench'),
 'nature_med':('medical-interaction','公众问诊人机协作效果','Nature Medicine 2026'),
 'sycoeval':('sycoeval-em','医疗对话中的顺从','SycoEval-EM'),
 'bastani':('learning-guardrails','无护栏学习退步实验','PNAS 2025'),
 'fida':('fida-bench','智能体偏差漏报','FIDA-Bench'),
 'tricky':('trickyarena','网页诱导','TrickyArena'),
 'op':('operator','操作前请求确认','Operator')
}
paths['benchmarks']='benchmarks'
for key,(path,_,_) in specs.items():paths['bench-'+key]='benchmarks/'+path
def url(key):
    return paths[key]+'/' if paths[key] else './'

def publish(root, entries):
    assert len(set(paths.values()))==len(paths)-1
    # Retired bookmarks lead to the relevant index, never to an unrelated article.
    retired={'feedback-verify-2':('scenarios/verify/urgent-request/feedback','feedback-verify'),'verify-2':('scenarios/verify/urgent-request','verify'),'bench-tox':('benchmarks/mcptox','benchmarks')}
    retired['verify-ranking']=('scenarios/verify/recommendations','verify')
    retired['feedback-verify-ranking']=('scenarios/verify/recommendations/feedback','feedback-verify')
    for old,theme in [('ranking','judgment'),('impersonation','judgment'),('instructions','control')]:
        for suffix,sub in [('',''),('-evidence','/evidence'),('-feedback','/feedback')]:
            key='feedback-'+old if sub=='/feedback' else old+suffix
            retired[key]=(f'risks/{theme}/{old}'+sub,'stream1' if theme=='judgment' else 'stream2')
    retired['library'] = ('library', 'products')
    retired['incidents'] = ('incidents', 'evidence')
    retired['default-check'] = ('default-check', 'scenarios')
    retired['default-watch'] = ('default-watch', 'products')
    retired['methodology'] = ('methodology', 'scope')
    assert set(paths)=={p.stem for p in root.glob('*.html')} - (set(retired)-set(paths))
    for key,(path,target) in retired.items():
        files=[(root/path/'index.html','../'*len(path.split('/'))+url(target))]
        if key not in paths: files.append((root/(key+'.html'),url(target)))
        for file,href in files:
            file.parent.mkdir(parents=True,exist_ok=True)
            file.write_text(f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>此页已归档</title><a href="{href}">此页已归档，查看当前目录</a><script>location.replace("{href}"+(location.protocol==="file:"?"index.html":""))</script>')
    # Keep the original self-contained flat pages for file:// and old bookmarks.
    for key,path in paths.items():
        orig=root/(key+'.html')
        html=re.sub(r'`([^`<>\n]+)`', r'<code>\1</code>',orig.read_text())
        prefix='../'*len(path.split('/')) if path else ''
        def fix(m):
            attr,value=m.groups()
            if value.startswith(('#','https://','http://','/_vercel/')): return m[0]
            target,sep,anchor=value.partition('#')
            if target.endswith('.html'):
                target=url(target[:-5])
                if target=='./' and prefix: target=''
            return attr+ '="'+prefix+target+sep+anchor+'"'
        clean=re.sub(r'(href|src|srcset|action)="([^"]+)"',fix,html)
        if key!='guide':
            dest=root/path
            dest.mkdir(parents=True,exist_ok=True)
            (dest/'index.html').write_text(clean.replace('<body ',f'<link rel="canonical" href="./"><body data-root="{prefix}" '))
        if path:
            jump=f'<link rel="canonical" href="{url(key)}"><script>if(/^https?:$/.test(location.protocol))location.replace("{url(key)}"+location.search+location.hash)</script>'
            orig.write_text(html.replace('<title>',jump+'<title>'))
    data=[[key,title,extra,url(key),kind(key)] for key,title,extra in entries if key!='guide']
    (root/'data.js').write_text('window.items='+json.dumps(data,ensure_ascii=False))
    base_url = 'https://rai.putongren.org/'
    (root / 'robots.txt').write_text(
        f'User-agent: *\nAllow: /\nDisallow: /recovery/\nSitemap: {base_url}sitemap.xml\n',
        encoding='utf-8'
    )
    sitemap_urls = []
    for k in paths:
        if k in ('recovery', 'guide') or k.startswith('feedback-'):
            continue
        loc = base_url if k == 'index' else base_url + url(k)
        sitemap_urls.append(f'  <url><loc>{loc}</loc></url>')
    (root / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(sitemap_urls) + '\n</urlset>\n',
        encoding='utf-8'
    )

def kind(key):
    if key=='evidence' or key.endswith('-evidence'):return '证据'
    if key=='recovery':return '补救'
    if key.startswith('bench'):return '测评'
    if key.startswith('feedback-'):return '反馈'
    if key.startswith('chapter-'):return '导读'
    if key.startswith('practice-'):return '练习' if key[-1].isdigit() else '解析'
    if key in ('guide','scenarios') or key in answers:return '场景'
    if key.split('-')[0] in answers:return '行动'
    if key in ('explore',) or key.startswith('concern-'):return '排查'
    if key.startswith('stream') or key=='atlas':return '图谱'
    if key in (u[0] for u in units):return '风险'
    if key in (p[0] for p in products):return '工具'
    return '指南'
