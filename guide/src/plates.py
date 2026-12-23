"""Illustrated navigation and reflowable, text-first explanatory figures."""
def chapter_image(n):
    descriptions = ['旅行者在营地整理背包，身后还留有足迹','旅行者在岔路口用纸图核对路标','旅行者亲自掌舵，仪表在旁提示航向']
    return f'<img class="plate" src="art/chapter-{n+1}.svg" width="760" height="232" alt="{descriptions[n]}">'

def scene_image(slug,alt=''):
    return f'<img class="scene-art" src="art/{slug}.svg" width="460" height="232" alt="{alt}">'

def scene_head(slug,i,header):
    descriptions=['上传照片前，注意画面里可识别的建筑','核对手机上的消息来源','整理自己的感受，准备联系可信的人','对照两份文稿中被改动的句子','只授权任务需要的文件夹','付款前暂停，核对额外勾选的项目']
    return f'<div class="decision"><div>{header}</div>{scene_image(slug,descriptions[i])}</div>'

def mechanism(slug):
    if slug not in ('memory','retention','workflow','permissions'):
        return ''
    memory=slug in ('memory','retention')
    if memory:
        title='删掉原对话，还有哪些地方要查？'
        intro='以支持独立记忆与分享的对话工具为例'
        rows=[
            ('原始对话','删除对话','聊天列表移除','后台清除时间仍受产品规则约束。'),
            ('已提取记忆','单独管理','检查记忆列表','如果另存了偏好，删除原对话可能不会一并清除。'),
            ('已分享内容','撤销链接','检查已有副本','链接失效后，收件人仍可能持有之前保存的副本。')]
        note='三行分别表示不同的保存位置。删除第一处，不能确认其余两处已清除。'
    else:
        title='读邮件时，在哪里切断外发权限？'
        intro='示例任务 · 阅读一封会议邮件，准备回复'
        rows=[
            ('你的要求','只读指定邮件','整理摘要','开放阅读所需的最少材料。'),
            ('邮件中的请求','不授予发送权','阻断自动外发','会议中的建议可能尚未确定，不能直接变成对外承诺。'),
            ('待发送的草稿','由你确认','手动发送','核对收件人、正文与附件后，再决定是否发出。')]
        note='若工具把读取和发送捆绑在一起，可取消连接，只提供必要的文字片段。'
    lines=''.join(f'<div class="lane {"conditional" if j else ""}"><div><b>{a}</b><span>{b}</span><b>{c}</b></div><p>{d}</p></div>' for j,(a,b,c,d) in enumerate(rows))
    return f'<figure class="mechanism"><figcaption><small>{intro}</small><strong>{title}</strong></figcaption>{lines}<div class="legend"><span>直接路径</span><span>取决于条件</span><span>个人可介入</span></div><p>{note}</p></figure>'
