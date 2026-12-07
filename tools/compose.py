import json, glob, subprocess, os
from PIL import Image, ImageDraw, ImageFont
T=json.load(open('rec/times.json')); V=glob.glob('rec/out/*.webm')[0]
S0=T['home']-1.0; SP=1.2
FONT='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
caps=[(T['home'],T['log'],"Your cases, mapped by specialty."),
 (T['log'],T['pb']-2.2,"Log a case as you go."),
 (T['pb']-2.2,T['pb']+0.2,"Saved."),
 (T['pb']+0.2,T['diagram'],"Playbooks build themselves."),
 (T['diagram'],T['insights'],"Steps become a flow diagram."),
 (T['insights'],T['cases'],"Your numbers, at a glance."),
 (T['cases'],T['end'],"Export when you're ready.")]
import textwrap
os.makedirs('rec/caps',exist_ok=True); dts=[]
for i,(a,b,t) in enumerate(caps):
    lines=textwrap.wrap(t,24); open(f'rec/caps/c{i}.txt','w').write('\n'.join(lines))
    a2=round((a-S0)/SP,2); b2=round((b-S0)/SP,2)
    dts.append(f"drawtext=fontfile={FONT}:textfile=rec/caps/c{i}.txt:fontcolor=white:fontsize=68:line_spacing=14:x=(w-text_w)/2:y=150:enable='between(t,{a2},{b2})'")
dts.append(f"drawtext=fontfile={FONT}:text='opnotic.com':fontcolor=0x6cc3d1:fontsize=52:x=(w-text_w)/2:y=1700")
# end card
W,H=1080,1920; e=Image.new('RGB',(W,H),(15,28,34)); d=ImageDraw.Draw(e)
F=lambda s: ImageFont.truetype(FONT,s)
for txt,fs,col,yy in [('OPnotic',120,(240,246,248),760),('opnotic.com',64,(108,195,209),920),('Cases. Playbooks. Diagrams.',48,(170,190,198),1020),('Free on the web and App Store',40,(140,160,170),1120)]:
    w=d.textlength(txt,font=F(fs)); d.text(((W-w)/2,yy),txt,font=F(fs),fill=col)
e.save('rec/end.png')
dur=(T['end']+0.4-S0)/SP
vf=f"[0:v]trim=start={S0}:end={T['end']+0.4},setpts=(PTS-STARTPTS)/{SP},scale=1080:1200,pad=1080:1920:0:360:color=0x0f1c22,fps=30,{','.join(dts)},setsar=1,format=yuv420p[a];[1:v]fps=30,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[o]"
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V,'-loop','1','-t','2.5','-i','rec/end.png','-filter_complex',vf,'-map','[o]','-c:v','libx264','-preset','veryfast','-crf','22','-movflags','+faststart','-an','web_reel.mp4'],check=True)
print('dur',round(dur+2.5,1))
