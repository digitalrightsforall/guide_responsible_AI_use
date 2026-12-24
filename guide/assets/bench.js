(()=>{
const cards=window.guideStudies, cfg=window.guideBenchConfig||{}, theme=cfg.theme||{}, $=id=>document.getElementById(id);
const aliases=cfg.metricAliases||{}, stableIds=cfg.stableMetricIds||{};
const items=Object.values(cards);
const url=c=>new URL('/benchmarks/'+c.path+'/',location.href).href;
const node=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;return n};
const button=(text,click)=>{const b=node('button',text);b.onclick=click;return b};
const data=items.flatMap(c=>Object.entries(c.metrics).map(([label,values],i)=>({id:stableIds[c.key]?.[label]||(c.key+'-'+i),c,label,values})));
const models=[...new Set(data.flatMap(d=>Object.keys(d.values)))].sort((a,b)=>a.localeCompare(b,'en'));
const defaults=['GPT-5','Claude 3.7 Sonnet','DeepSeek-V3'];
let picked=[],active=[],visible=[],custom=false,shared=false;
const relevant=d=>picked.some(m=>m in d.values);
const available=()=>data.filter(relevant);
function init(){
 const params=new URLSearchParams(location.search);shared=params.get('common')==='1';
 picked=[...new Set((params.get('models')||'').split(',').filter(m=>models.includes(m)))].slice(0,4);
 if(!picked.length)picked=defaults.slice();
 const metricParams=(params.get('metrics')||'').split(',').filter(Boolean).map(m=>aliases[m]||m);
 active=data.filter(d=>metricParams.includes(d.id));
 if(!active.length)active=available();
 custom=available().map(d=>d.id).join(',')!==active.map(d=>d.id).join(',');
 render();
}
function setModels(list,preserve=false){picked=list;shared=false;if(!preserve||!custom){active=available();custom=false}render()}
function modelOptions(){
 const query=$('filter-models').value.trim().toLowerCase();
 const matches=models.filter(m=>m.toLowerCase().includes(query));
 const one=$('oneModel'),add=$('addModel'),other=matches.filter(m=>!picked.includes(m));
 one.replaceChildren(new Option(matches.length?'单独查看一个版本':'无匹配版本',''),...matches.map(m=>new Option(m,m)));
 one.disabled=!matches.length;
 add.replaceChildren(new Option(picked.length===4?'已选 4 个，移除后可添加':other.length?'＋ 添加到对照':'没有其他匹配版本',''),...other.map(m=>new Option(m,m)));
 add.disabled=picked.length>=4||!other.length;
}
function render(){
 $('filter-models').value='';modelOptions();
 const box=$('picked'),measures=$('measures');
 box.replaceChildren();
 for(const m of picked){
  const b=button(m+(picked.length>1?'  ×':''),()=>setModels(picked.filter(v=>v!==m),true));
  b.disabled=picked.length===1;b.setAttribute('aria-label',(b.disabled?'已选 ':'移除 ')+m);box.append(b)
 }
 measures.replaceChildren();
 measures.append(button('只选有结果的指标',()=>{shared=false;custom=false;active=available();render()}),button('全选',()=>{shared=false;custom=true;active=data.slice();render()}));
 for(const c of items.filter(c=>Object.keys(c.metrics).length)){
  const field=node('fieldset','');field.append(node('legend',c.label+' · '+c.task));
  for(const d of data.filter(d=>d.c===c)){
   const label=node('label',''),input=document.createElement('input');
   input.type='checkbox';input.checked=active.includes(d);
   input.onchange=()=>{if(!input.checked&&active.length===1){input.checked=true;return}
    custom=true;active=data.filter(x=>x===d?input.checked:active.includes(x));results()};
   label.append(input,document.createTextNode(d.label+(relevant(d)?'':'（未收录所选版本）')));field.append(label)
  }
  const toggle=button('选此研究',()=>{custom=true;shared=false;active=data.filter(d=>d.c===c);render()});
  field.querySelector('legend').append(toggle);measures.append(field)
 }
 results()
}
function results(){
 const common=active.filter(d=>picked.every(m=>m in d.values));
 if(!common.length||picked.length<2)shared=false;
 visible=shared?common:active;
 $('shared').disabled=!common.length||picked.length<2;
 $('shared').setAttribute('aria-pressed',String(shared));
 $('shared').textContent=shared?'显示全部所选指标':'只看共同指标';
 $('coverage-text').textContent=picked.length===1?'已收录 '+active.filter(relevant).length+' 项所选指标':picked.length+' 个版本　·　'+common.length+' 项共同指标';
 
 const matrix=$('matrix');matrix.replaceChildren();
 $('measure').querySelector('summary').textContent='选择测量指标　'+active.length+' / '+data.length;
 const updated=new URL(location.href);updated.searchParams.set('models',picked.join(','));updated.searchParams.set('metrics',active.map(d=>d.id).join(','));
 if(shared)updated.searchParams.set('common','1');else updated.searchParams.delete('common');
 history.replaceState(null,'',updated);
 const region=node('div','');region.className='matrix-scroll';region.tabIndex=0;region.setAttribute('role','region');region.setAttribute('aria-label','测评对照，可横向滚动');
 const table=document.createElement('table'),thead=table.createTHead().insertRow();
 thead.append(node('th','测量指标'));
 for(const m of picked){
  const th=node('th',m);th.append(node('small','有结果 '+visible.filter(d=>m in d.values).length+' / '+visible.length+' 项'));thead.append(th)
 }
 const body=table.createTBody();
 for(const c of items){
  const group=visible.filter(d=>d.c===c);if(!group.length)continue;
  const section=body.insertRow(),cell=section.insertCell(),a=node('a',c.label+' · '+c.task+' →');
  a.href=url(c);cell.colSpan=picked.length+1;cell.append(a,node('small',c.source[2]));section.className='study-row';
  for(const d of group){
   const tr=body.insertRow();tr.append(node('th',d.label));
   for(const m of picked){
    const td=tr.insertCell();td.textContent=d.values[m]??'—';
    if(/^\d+(?:\.\d+)?%$/.test(td.textContent)){td.classList.add('ratio');td.style.setProperty('--pct',td.textContent)}
    if(!(m in d.values)){td.className='no-result';td.title='本指南未收录'}
   }
  }
 }
 if(!active.some(relevant))matrix.append(node('p','所选指标没有对应数据。请更换模型，或在指标菜单中选择“只选有结果的指标”。'));
 region.append(table);matrix.append(region);
 $('workbench').querySelector('[role=status]').textContent='';
}
if($('workbench')){
 $('filter-models').oninput=modelOptions;
 $('shared').onclick=()=>{shared=!shared;results()};
 $('filter-models').placeholder='筛选 '+models.length+' 个模型与智能体';
 $('oneModel').onchange=e=>{if(e.target.value)setModels([e.target.value])};
 $('addModel').onchange=e=>{if(e.target.value)setModels([...picked,e.target.value],true)};
 $('resetBench').onclick=()=>setModels(defaults.slice());
 const presets=cfg.presets||{};
 document.querySelectorAll('[data-example]').forEach(b=>b.onclick=()=>setModels(presets[b.dataset.example]||[]));
 init();
}
function exportPNG(c){
 const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d');
 const w=c?.cols.length>=7?1920:1440,pad=66,width=w-2*pad,ink=theme.ink,paper=theme.paper,muted=theme.muted;
 const ops=[];let y=0;
 const rect=(x,y,w,h,col)=>ops.push(()=>{ctx.fillStyle=col;ctx.fillRect(x,y,w,h)});
 function block(str,x,top,max,size=31,weight=450,color=ink,draw=true){
  const font=weight+' '+size+'px '+(theme.sans||'sans-serif');
  ctx.font=font;let lines=[],line='';
  for(const token of String(str).match(/[a-zA-Z0-9.%_+\-]+|./gu)||[]){
   if(ctx.measureText(line+token).width>max&&line){
    if(/^[。？！：；，、”）]/u.test(token)){
     const carry=line.slice(-2);lines.push(line.slice(0,-2));line=carry
    }else{lines.push(line.trimEnd());line=''}
   }
   for(const ch of token){
    if(ctx.measureText(line+ch).width>max&&line){lines.push(line);line=''}
    line+=ch
   }
  }
  if(line)lines.push(line);
  const lineHeight=Math.ceil(size*1.45);
  if(draw)ops.push(()=>{ctx.font=font;ctx.fillStyle=color;ctx.textBaseline='top';lines.forEach((l,i)=>ctx.fillText(l,x,top+i*lineHeight))});
  return lines.length*lineHeight
 }
 function para(s,size,weight,color,gap=24){y+=block(s,pad,y,width,size,weight,color)+gap}
 function row(cells,weights,header=false,alternate=false){
  const size=cells.length>4?26:29,weight=header?650:500;
  const h=Math.max(...cells.map((t,i)=>block(t,0,0,width*weights[i]-38,size,weight,ink,false)))+38;
  rect(pad,y,width,h,header?ink:alternate?theme.rowAlt:theme.rowBg);
  let x=pad;
  cells.forEach((t,i)=>{block(t,x+18,y+19,width*weights[i]-38,size,weight,header?'white':ink);x+=width*weights[i]});y+=h
 }
 rect(0,0,w,14,theme.accent);y=65;
 const brandText=cfg.brandName||document.querySelector('header .brand')?.textContent||'';
 para(brandText+'     /     '+(cfg.subtitle||'')+'                       '+(c?c.task:'测评对照'),27,700,theme.accentInk,30);
 para(c?c.title:'模型与智能体测评对照',c?.title.length>26?43:49,750,ink,30);
 if(c){
  para(c.desc,30,450,muted,38);
  const customW=cfg.colWidths?.[c.key];
  const widths=customW||(c.cols.length===3?[.31,.25,.44]:c.cols.length===4?[.27,.22,.22,.29]:[.22,...Array(c.cols.length-1).fill(.78/(c.cols.length-1))]);
  row(c.cols,widths,true);c.rows.forEach((r,i)=>row(r,widths,false,i%2));
  y+=38;para('口径与限制',29,700,theme.accentInk,12);para(c.limit,28,450,muted,28);
  para(c.source[0]+'　 /　'+c.source[2],25,600,ink,9);para(c.source[1],24,450,muted);
 }else{
  const weights=[.32,...picked.map(()=>.68/picked.length)];
  row(['测量指标',...picked],weights,true);
  for(const study of items){
   const group=visible.filter(d=>d.c===study);if(!group.length)continue;
   y+=20;para(study.label+'　/　'+study.task+'　·　'+study.source[2],26,650,theme.accentSub,12);
   group.forEach((d,i)=>row([d.label,...picked.map(m=>d.values[m]??'—')],weights,false,i%2));
  }
  y+=34;para('— 表示未收录，不等于零。只在同一行比较；不同实验的版本、环境、指标和单位各异。',28,500,muted);
  for(const study of items.filter(s=>visible.some(d=>d.c===s)))para(study.task+'　'+study.source[1],22,450,muted,8);
 }
 y+=34;canvas.width=w;canvas.height=y;ctx.fillStyle=paper;ctx.fillRect(0,0,w,y);ops.forEach(fn=>fn());
 canvas.toBlob(blob=>{
  if(!blob)return;
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='人机分寸指北-'+(c?.path||'comparison')+'.png';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000)
 },'image/png')
}
document.querySelectorAll('.bench-actions').forEach(group=>{
 const c=cards[group.dataset.key],status=group.querySelector('[role=status]');
 group.querySelector('[data-copy]').onclick=async()=>{
  const dest=c?url(c):location.href;
  try{await navigator.clipboard.writeText(dest);status.textContent='已复制链接'}catch{prompt('复制此链接',dest)}
 };
 group.querySelector('[data-png]').onclick=()=>exportPNG(c)
});
})();
