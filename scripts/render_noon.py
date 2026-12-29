import json,os,subprocess
base=os.path.expanduser('~/workspace/goals/goal/files')
data=json.load(open(os.path.join(base,'assets/noon-cards-v4/timeline.json')))
tl=data['timeline'];total=data['total']
cards=[('card0.png',0,6.77),('card1.png',6.77,23.88),('card2.png',23.88,45.10),('card3.png',45.10,63.12),('card4.png',63.12,total)]
inputs=[];fc=[]
for i,(c,s,e) in enumerate(cards):
    inputs+=['-loop','1','-t',str(round(e-s,3)),'-i',f'assets/noon-cards-v4/{c}']
    fc.append(f'[{i}:v]scale=1080:1920,fps=30,format=yuv420p[c{i}]')
fc.append('[c0][c1][c2][c3][c4]concat=n=5:v=1:a=0[bg]')
cur='bg'
for i,(name,s,e,sub,src) in enumerate(tl):
    inputs+=['-i',f'assets/noon-cards-v4/sub{i}.png']
    idx=5+i
    fc.append(f'[{cur}][{idx}:v]overlay=0:0:enable=\'between(t,{s:.3f},{e+0.45:.3f})\'[o{i}]');cur=f'o{i}'
voice_idx=5+len(tl)
for name,s,e,sub,src in tl:
    inputs+=['-i',f'assets/voice/{name}.mp3']
for i,(name,s,e,sub,src) in enumerate(tl):
    fc.append(f'[{voice_idx+i}:a]adelay={int(s*1000)}|{int(s*1000)}[a{i}]')
fc.append(''.join(f'[a{i}]' for i in range(len(tl)))+f'amix=inputs={len(tl)}:normalize=0,apad=whole_dur={total:.3f},asplit=2[voice][vkey]')
bgm_idx=voice_idx+len(tl)
inputs+=['-i','assets/bgm/morning-piano-1.webm']
fc.append(f'[{bgm_idx}:a]atrim=0:{total:.3f},volume=0.10,afade=t=in:st=0:d=1,afade=t=out:st={total-2.5:.3f}:d=2.5[bgm]')
fc.append('[bgm][vkey]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck]')
fc.append('[voice][duck]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5[aout]')
cmd=['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(fc),'-map',f'[{cur}]','-map','[aout]','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-t',str(round(total,3)),'noon-1229-v7.mp4']
subprocess.run(cmd,cwd=base,check=True)
print('rendered',total)
