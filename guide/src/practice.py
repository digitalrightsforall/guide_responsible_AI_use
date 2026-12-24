from layout import head,page,row,section,unit_by_slug,link
drills=[
('一张截图，要发多少？','你想请助手帮忙写一条请假信息。班级群截图里有老师的电话、孩子的班级和其他家长的发言。','整张上传，请它忽略个人信息','只写请假时间和希望表达的内容',1,'助手要处理措辞，用不到群成员的姓名和电话。要求忽略时，整张截图已经交了出去。','用“老师您好，孩子周五上午需要请假”代替截图。','identity'),
('润色以后，还是你的意思吗？','原稿写着“报价偏低，但缺少核心数据合规条款。我反对现阶段签约。” 哪一版保留了决定？','方案具备价格优势，但缺少关键条款，暂不建议签约。','方案成本优势明显，建议在推进合作时逐步补齐条款。',0,'A 保住了暂不签约的决定，却漏掉了“数据合规”。B 把“先别签”改成了“边做边补”。读起来更顺，收件人却可能把它理解为同意推进。','可以改为“报价有优势，但缺少核心数据合规条款，暂不建议签约。”发出之前，先核对原稿和改稿中的决定、条件、金额与日期。','dark-patterns'),
('购物车里多了一项','你请助手买一张车票。付款页默认勾选了额外保险，助手说已经选了最低票价。','按最低票价直接付款','接手页面，核对最终金额和附加项目',1,'最低票价只回答了票本身多少钱。附加保险、服务费和续订选项都可能改变最终付款。','在提交之前，亲自确认总价和所有预选项目。','checkout')]
def exercise(f):
 return row('practice-'+str(f+1),'试着判断一下 · '+drills[f][0],'情境练习，约 30 秒')
def practice():
 for f,(t,story,a,b,correct,why,how,u_slug) in enumerate(drills):
  key='practice-'+str(f+1)
  page(key,t,head('情境练习　 /　 第'+'一二三'[f]+'章',t,story)+row(key+'-a','A　'+a)+row(key+'-b','B　'+b)+'<small>教学情境改编自指南旧版场景库，未使用真实用户记录。</small>',5,story+' '+a+' '+b)
  for j,answer in enumerate([a,b]):
   ok=j==correct
   page(key+'-'+'ab'[j],t+' · '+('A','B')[j],head('练习解析　 /　'+t,'你选了'+(' A',' B')[j],answer)+section('原题',story)+section('两种选择','A　'+a+'<br>B　'+b)+section('这个选择更稳妥' if ok else '再留意这一步',why,'go' if ok else 'check')+section('可以这样做',how)+row(u_slug,'回到风险说明 · '+unit_by_slug[u_slug][2])+row(key,'再选一次')+row('chapter-'+str(f+2) if f<2 else 'finish','进入下一章' if f<2 else '读完三章，回顾要点'),5)
