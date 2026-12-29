from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
import os
base=os.path.expanduser('~/workspace/goals/goal/files')
def font(sz): return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',sz,index=2)
W,H=1080,1440
# morning cover: street frame bg + pink overlay + own layout
import subprocess
subprocess.run(['ffmpeg','-y','-v','error','-ss','6','-i',os.path.join(base,'assets/bg-video/tokyo-dawn.mp4'),'-frames:v','1','/tmp/street.png'],check=True)
bg=Image.open('/tmp/street.png').convert('RGB')
bg=ImageOps.fit(bg,(W,H)).filter(ImageFilter.GaussianBlur(2))
ov=Image.new('RGBA',(W,H),(255,182,213,70));bg=Image.alpha_composite(bg.convert('RGBA'),ov)
d=ImageDraw.Draw(bg)
d.rounded_rectangle((70,80,1010,210),65,fill=(255,255,255,235))
d.text((540,145),'爱音电台 · ANON RADIO',font=font(54),fill=(219,39,119),anchor='mm')
d.text((540,360),'早安',font=font(210),fill=(255,255,255),anchor='mm',stroke_width=10,stroke_fill=(190,24,93))
d.rounded_rectangle((200,500,880,640),36,fill=(255,255,255,240))
d.text((540,570),'12月29日 · 星期二',font=font(56),fill=(55,65,81),anchor='mm')
anon=Image.open(os.path.join(base,'assets/anon-expressions/anon-happy.png')).convert('RGBA')
anon.thumbnail((520,700));bg.paste(anon,(540-anon.width//2,660),anon)
d=ImageDraw.Draw(bg)
d.rounded_rectangle((140,1240,940,1360),60,fill=(219,39,119,245))
d.text((540,1300),'千早爱音陪你开启今天',font=font(56),fill=(255,255,255),anchor='mm')
bg.convert('RGB').save(os.path.join(base,'cover-morning-1229.jpg'),quality=92)
# noon cover own style
im=Image.new('RGB',(W,H),(13,20,38));d=ImageDraw.Draw(im)
for y in range(H): d.line([(0,y),(W,y)],fill=(13+int(20*y/H),20+int(12*y/H),38+int(30*y/H)))
d.rounded_rectangle((70,80,1010,210),65,fill=(244,114,182))
d.text((540,145),'爱音午间 AI 电台',font=font(60),fill=(255,255,255),anchor='mm')
d.text((540,330),'12.29',font=font(150),fill=(125,211,252),anchor='mm')
d.text((540,470),'今天 3 条 AI 新鲜事',font=font(64),fill=(255,255,255),anchor='mm')
topics=['Kimi API 上线','机器人模型开源','0.8B 文档识别']
y=590
for t in topics:
    d.rounded_rectangle((120,y,960,y+110),32,fill=(30,41,70),outline=(71,96,150),width=2)
    d.text((540,y+55),t,font=font(52),fill=(255,255,255),anchor='mm');y+=140
anon=Image.open(os.path.join(base,'assets/anon-expressions/anon-pointing-side.png')).convert('RGBA')
anon=ImageOps.mirror(anon);anon.thumbnail((420,520));im.paste(anon,(W-anon.width-60,H-anon.height-40),anon)
d=ImageDraw.Draw(im)
d.text((90,1330),'13:00 开播',font=font(56),fill=(253,224,71))
im.save(os.path.join(base,'cover-noon-1229.jpg'),quality=92)
print('covers ok')
