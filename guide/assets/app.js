const root=document.body.dataset.root;
if(location.protocol==='file:'&&root!==undefined){
 for(const a of document.querySelectorAll('a[href],form[action]')){
  const attr=a.tagName==='FORM'?'action':'href';
  const current=a.getAttribute(attr);
  if(!current.startsWith('#')&&!current.startsWith('http')&&current.split('#')[0].endsWith('/'))
    a.setAttribute(attr,current.replace(/\/(?=#|$)/,'/index.html'));
 }
}
const el=id=>document.getElementById(id);
if(el('copy'))el('copy').onclick=async()=>{
 try{await navigator.clipboard.writeText(location.href);el('copy').textContent='已复制 ✓'}catch{prompt('复制本页链接',location.href)}
};
if(el('results')){
 const q=new URLSearchParams(location.search).get('q')?.trim()||'';
 document.querySelector('input').value=q;
 const s=document.createElement('script');s.src=(root||'')+'data.js';
 s.onload=()=>{
 const term=q.toLowerCase();
 const topics={identity:'匿名 脱敏 截图 情境完整性 简历 发简历 文件上传 上传文件',secrets:'涉密 商密',retention:'留存 删除 分享链接 默认 撤回 删聊天 聊天记录 误传 发错了 隐私泄露',memory:'记忆 个性化', 'local-cloud':'本地 云端 手机 识屏',sources:'引用 引文 幻觉 AI幻觉 胡说八道 瞎编 LLM DOI 以机验机',influence:'迎合 顺从 权威 PARROT SwayBench', 'dark-patterns':'暗黑模式 DarkBench Sneaking 隐蔽改写 品牌偏见 留存',wellbeing:'健康 物理 蘑菇 急救 危机 Nature Medicine',dependence:'依赖 学习 思考 伴学 PNAS Bastani',fairness:'偏见 公平 简历 AI检测 歧视 检测器 生成评语 员工评价 误判 筛简历','long-context':'长文 长文摘要 摘要 总结 遗漏 漏读 长上下文 上下文 截止日期 例外条款 长文档',rights:'版权 肖像 标识 学术诚信',permissions:'授权 权限 RAG 知识库 会议助手',workflow:'智能体 智能体系统 多步任务 接力 交接 agentic 自动代办',execution:'执行 沙盒 删库 代码 安全',checkout:'付款 订单 订阅 被扣费 自动续费',oversight:'确认 监督 道德缓冲区 可恢复 持续任务',evidence:'证据 库 文献 引文 原始链接 摘要'};
 const score=([key,title,body,path,kind])=>{
   const heading=title.toLowerCase();
   const words=term.split(/\s+/);
   const tags=(topics[key]||'').toLowerCase().split(' ');
   if(heading===term)return 100;
   if(tags.includes(words.join('')))return 95;
   if(words.length>1 && words.every(w=>tags.includes(w)))return 94;
   if(words.length>1 && words.every(w=>(heading+' '+body+' '+tags.join(' ')).toLowerCase().includes(w)))return kind==='风险'?70:40;
   if(heading.includes(term))return kind==='风险'?90:80;
   if(key===term)return 75;
   const at=body.toLowerCase().indexOf(term);
   if(at<0)return 0;
   return (kind==='风险'?60:kind==='导读'?35:25)+(at<100?10:0);
 };
 const rows=window.items.filter(x=>score(x)>0).sort((a,b)=>score(b)-score(a));
 el('results').textContent=q?'找到 '+rows.length+' 个页面'+(rows.length?'':'，换个词试试，或从生活场景开始。'):'常用入口';
 for(const [k,t,extra,path,kind] of (q&&rows.length?rows:window.items.filter(x=>['contents','scenarios','atlas','products'].includes(x[0])))){
 const a=document.createElement('a');a.className='row type-'+kind;
 const em=document.createElement('em'),span=document.createElement('span'),arrow=document.createElement('b');
 em.textContent=kind;span.textContent=t;arrow.textContent='→';
 if(q&&extra){
   const plain=extra.replace(/<[^>]+>|\[[a-z0-9_]+\]/gi,'');
   const at=plain.toLowerCase().indexOf(term);
   if(at>=0){
     const snippet=document.createElement('small'),start=Math.max(0,at-18);
     snippet.textContent=(start?'…':'')+plain.slice(start,at+36)+(plain.length>at+36?'…':'');
     span.append(snippet);
   }
 }a.append(em,span,arrow);
 a.href=root===undefined?k+'.html':root+path+(location.protocol==='file:'?'index.html':'');if(k==='evidence'&&q&&extra.slice(extra.indexOf('机器摘要')+4).toLowerCase().includes(term))a.search='?q='+encodeURIComponent(q);el('results').append(a)}
 };document.head.append(s)
}
if(el('draft'))el('draft').onsubmit=e=>{
 e.preventDefault();const a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([document.querySelector('header .brand').textContent+' · '+document.querySelector('main .label').textContent+'\n'+el('draft').dataset.page+'\n'+document.querySelector('select').value+'\n'+document.querySelector('textarea').value],{type:'text/plain'}));a.download='人机分寸指北-反馈草稿.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}

// Expose a citation or evidence brief even if collapsed on arrival.
function showReference(){
 for(const prev of document.querySelectorAll('.ev-entry.is-target'))prev.classList.remove('is-target');
 if(location.hash==='#refs'&&el('refs'))el('refs').open=true;
 const h=location.hash.slice(1);
 if(!h)return;
 const target=el(h);
 if(!target)return;
 const outer=target.closest('details');
 if(outer)outer.open=true;
 if(h.startsWith('src-')){
  const brief=target.querySelector('details.brief');
  if(brief)brief.open=true;
  target.classList.add('is-target');
 }
 target.scrollIntoView({block:'start'});
}
addEventListener('hashchange',showReference);
showReference();

if(el('print-card'))el('print-card').onclick=()=>window.print();
if(el('find-source')){
 const search=el('find-source'),filters=[...document.querySelectorAll('[data-filter]')];
 const lists=[...document.querySelectorAll('[data-category]')];
 const records=[...document.querySelectorAll('.ev-entry')].map(card=>({
  card,category:card.closest('[data-category]').dataset.category,
  text:(card.textContent+' '+card.querySelector('.source-actions a').href).toLowerCase(),
  brief:card.querySelector('details')
 }));
 let category='all';
 function update(persist=true){
  const terms=search.value.toLowerCase().trim().split(/\s+/);
  let count=0;
  for(const r of records){
   r.card.hidden=(category!=='all'&&r.category!==category)||!terms.every(t=>r.text.includes(t));
   if(!r.card.hidden)count++;
  }
  for(const list of lists){
   const size=list.querySelectorAll('article:not([hidden])').length;
   list.hidden=size===0;list.querySelector('h2 small').textContent=size+' 条'
  }
  for(const f of filters)f.setAttribute('aria-pressed',String(f.dataset.filter===category));
  el('lib-count').textContent=count?'显示 '+count+' / '+records.length+' 条':'没有匹配的文献，请调整关键词或重置分类。';
  el('lib-open').hidden=!count;
  if(persist&&location.protocol!=='file:'){
   const u=new URL(location.href);u.hash='';
   if(category==='all')u.searchParams.delete('type');else u.searchParams.set('type',category);
   if(search.value)u.searchParams.set('q',search.value);else u.searchParams.delete('q');
   history.replaceState(null,'',u);
   document.querySelector('.is-target')?.classList.remove('is-target')
  }
  syncToggle();
 }
 function syncToggle(){
  el('lib-open').textContent=records.every(r=>r.card.hidden||r.brief.open)?'收起全部摘要':'展开全部摘要';
 }
 function restore(){
  const u=new URL(location.href),key=u.searchParams.get('type');
  category=filters.some(f=>f.dataset.filter===key)?key:'all';search.value=u.searchParams.get('q')||'';
  if(/^#(src-|cat-)/.test(u.hash)){category='all';search.value=''}
  update(false);showReference()
 }
 for(const f of filters)f.onclick=()=>{category=f.dataset.filter;update();el('evidence-top').scrollIntoView()};
 search.oninput=()=>update();
 el('clear-source').onclick=()=>{category='all';search.value='';update();search.focus()};
 el('lib-open').onclick=()=>{const open=records.some(r=>!r.card.hidden&&!r.brief.open);for(const r of records)if(!r.card.hidden)r.brief.open=open};
 for(const {card,brief} of records){
  brief.ontoggle=syncToggle;
  for(const b of card.querySelectorAll('[data-source],[data-bib]')){
   const label=b.textContent;
   b.onclick=async()=>{
    const u=new URL(location.href);u.hash=card.id;u.search='';
    const value=b.hasAttribute('data-bib')?card.querySelector('.ev-citation').textContent:u.href;
    try{await navigator.clipboard.writeText(value);b.textContent='已复制 ✓';setTimeout(()=>b.textContent=label,1800)}
    catch{prompt(label,value)}
   }
  }
 }
 restore();addEventListener('hashchange',restore);
}

const menu=document.querySelector('.mobile-links');
if(menu){
 document.addEventListener('click',e=>{if(!menu.contains(e.target))menu.open=false});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.open){menu.open=false;menu.querySelector('summary').focus()}});
 menu.addEventListener('focusout',e=>{if(e.relatedTarget&&!menu.contains(e.relatedTarget))menu.open=false});
}
