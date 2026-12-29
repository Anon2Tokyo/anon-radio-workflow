from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, json
base=os.path.expanduser('~/workspace/goals/goal/files')
out=os.path.join(base,'assets/noon-cards-v4');os.makedirs(out,exist_ok=True)
W,H=1080,1920
# safe zone for tall phones cropping sides + Douyin UI top/bottom
L,R=170,910
def font(sz,bold=True):
    p='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc' if bold else '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
    return ImageFont.truetype(p,sz,index=2)
def bg():
    im=Image.new('RGB',(W,H),(13,20,38));d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=(13+int(18*y/H),20+int(10*y/H),38+int(28*y/H)))
    return im,d
def header(d,prog):
    d.rounded_rectangle((L,270,680,338),36,fill=(244,114,182))
    d.text(((L+680)//2,304),'爱音午间 AI 电台 · 12.29',font=font(38),fill=(255,255,255),anchor='mm')
    d.rounded_rectangle((710,270,R,338),36,outline=(148,184,255),width=3)
    d.text(((710+R)//2,304),prog,font=font(38),fill=(191,219,254),anchor='mm')
def char(im,name,flip=True,hgt=460):
    p=Image.open(os.path.join(base,'assets/anon-expressions',name)).convert('RGBA')
    if flip: p=ImageOps.mirror(p)
    p.thumbnail((380,hgt));im.paste(p,(R-p.width,1360-p.height),p)
def card(idx,prog,title1,title2,desc,cards,verdict,expr):
    im,d=bg();header(d,prog)
    d.text((L,385),title1,font=font(64),fill=(255,255,255))
    d.text((L,470),title2,font=font(64),fill=(125,211,252))
    d.text((L+2,565),desc,font=font(38,False),fill=(203,213,225))
    y=640
    for a,b in cards:
        d.rounded_rectangle((L,y,R,y+150),32,fill=(30,41,70),outline=(71,96,150),width=2)
        d.text((L+36,y+24),a,font=font(62),fill=(255,255,255))
        d.text((L+36,y+96),b,font=font(32,False),fill=(165,195,235));y+=178
    char(im,expr);d=ImageDraw.Draw(im)
    d.multiline_text((L,1175),verdict,font=font(44),fill=(255,255,255),spacing=12)
    im.save(os.path.join(out,f'card{idx}.png'))
im,d=bg();header(d,'开场')
d.text((L,420),'午间 AI 电台',font=font(80),fill=(255,255,255))
d.text((L,525),'今天 3 条',font=font(80),fill=(125,211,252))
d.multiline_text((L+2,690),'Kimi API 上线\n机器人模型开源\n0.8B 文档识别神器',font=font(50,False),fill=(203,213,225),spacing=24)
char(im,'anon-happy.png',flip=False,hgt=520);im.save(os.path.join(out,'card0.png'))
card(1,'1 / 3','Kimi K3.2 Flash','API 正式上线','开发者现在可以直接调用了',
 [('1M','上下文'),('¥2 / ¥8','每百万 token 输入 / 输出'),('5 档','推理强度 low → max')],
 '一句话：便宜、长上下文，\n但思考关不掉。','anon-pointing-side.png')
card(2,'2 / 3','DM1-Flash','机器人模型开源','原力灵机 · 昨天发布',
 [('5B','参数规模'),('62.92%','178 个真机任务（官方自测）'),('Apache 2.0','权重和代码全开源')],
 '注意：厂商自测，\n还没第三方复现。','anon-phone-serious.png')
card(3,'3 / 3','DT-OCR-1.0','文档识别开源','蚂蚁数科 · 昨天放权重',
 [('0.8B','小模型，本地能跑'),('97.83','OmniDocBench 官方自测第一'),('Apache 2.0','商用免费')],
 '文字表格公式一锅端，\n输出 Markdown。','anon-excited.png')
im,d=bg();header(d,'结尾')
d.text((L,420),'今天就到这里',font=font(84),fill=(255,255,255))
d.multiline_text((L+2,560),'明天想听哪个模型？\n评论区告诉我\n\n13:00 准时开播',font=font(52,False),fill=(203,213,225),spacing=22)
char(im,'anon-wink-confident.png',flip=False,hgt=540);im.save(os.path.join(out,'card4.png'))
# subtitles: bar above Douyin caption zone
data=json.load(open(os.path.join(base,'assets/noon-cards/timeline.json')))
for i,(name,s,e,sub,src) in enumerate(data['timeline']):
    if 'AI 配音' in src: src='爱音午间 AI 电台'
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((L,1400,R,1546),32,fill=(0,0,0,255))
    f=font(42);lines=[];cur=''
    for ch in sub:
        if d.textlength(cur+ch,font=f)>700: lines.append(cur);cur=ch
        else: cur+=ch
    lines.append(cur);y=1418 if len(lines)>1 else 1436
    for ln in lines[:2]:
        d.text((540,y),ln,font=f,fill=(253,224,71),anchor='ma');y+=54
    d.text((540,1506),src,font=font(28,False),fill=(203,213,225),anchor='ma')
    im.save(os.path.join(out,f'sub{i}.png'))
print('v2 cards ok')
