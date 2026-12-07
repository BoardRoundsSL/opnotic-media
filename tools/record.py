import time, json, sys, os, glob, shutil
from playwright.sync_api import sync_playwright
OUT='rec/out'; shutil.rmtree(OUT,ignore_errors=True)
CUR="""(()=>{if(document.getElementById('cur'))return;var c=document.createElement('div');c.id='cur';c.style.cssText='position:fixed;z-index:99999;width:26px;height:26px;border-radius:50%;background:rgba(11,107,120,.35);border:3px solid #0b6b78;pointer-events:none;left:-50px;top:-50px;transform:translate(-50%,-50%);transition:transform .08s';document.body.appendChild(c);
addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'},true);
addEventListener('mousedown',()=>c.style.transform='translate(-50%,-50%) scale(.7)',true);addEventListener('mouseup',()=>c.style.transform='translate(-50%,-50%) scale(1)',true)})()"""
T={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1040,'height':1156},device_scale_factor=1,record_video_dir=OUT,record_video_size={'width':1040,'height':1156})
    pg=ctx.new_page(); t0=time.time()
    pg.goto('file:///home/claude/reel/rec/demo.html'); pg.wait_for_timeout(6000)
    pg.click('[data-au=demo-enter]'); pg.wait_for_timeout(800)
    pg.evaluate(CUR); 
    def mark(n): T[n]=round(time.time()-t0,2)
    def mv(sel,nth=0):
        el=pg.locator(sel).nth(nth); el.scroll_into_view_if_needed(); bb=el.bounding_box()
        pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2,steps=28); pg.wait_for_timeout(250); return el
    def click(sel,nth=0,pause=700):
        mv(sel,nth).click(); pg.wait_for_timeout(pause)
    pg.mouse.move(430,500); pg.wait_for_timeout(900)
    mark('home'); pg.wait_for_timeout(1500)
    click('[data-act=hm][data-v=map]',pause=1800)
    # new case
    mark('log'); click('[data-act=new]',pause=900)
    el=mv('#f-proc'); el.click(); pg.wait_for_timeout(300)
    pg.keyboard.type('Inguinal hernia repair, laparoscopic',delay=60); pg.wait_for_timeout(700); pg.keyboard.press('Tab'); pg.wait_for_timeout(600)
    sels=pg.locator('select[data-opt]')
    try:
        for i,lab in enumerate(['PGY-2','Surgeon junior','Adult']):
            if i<sels.count():
                s=sels.nth(i); s.scroll_into_view_if_needed(); bb=s.bounding_box(); pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2,steps=22); pg.wait_for_timeout(200); s.select_option(label=lab); pg.wait_for_timeout(600)
    except Exception as e: print('sel',e)
    click('[data-act=diff]',nth=2,pause=600)
    click('[data-act=status]',nth=1,pause=900)
    pg.mouse.wheel(0,600); pg.wait_for_timeout(1200); pg.mouse.wheel(0,900); pg.wait_for_timeout(1200)
    click('[data-act=save]',pause=1800)
    # playbooks
    mark('pb'); click('.rb[data-view=playbooks]',pause=1200)
    el=pg.locator('[data-act=pb]').filter(has_text='Appendectomy').first; bb=el.bounding_box(); pg.mouse.move(bb['x']+bb['width']/2,bb['y']+bb['height']/2,steps=28); pg.wait_for_timeout(250); el.click(); pg.wait_for_timeout(1500)
    mark('diagram'); 
    pg.mouse.wheel(0,330); pg.wait_for_timeout(2800)
    pg.mouse.wheel(0,420); pg.wait_for_timeout(1800)
    # insights
    mark('insights'); click('.rb[data-view=insights]',pause=2200)
    pg.mouse.wheel(0,500); pg.wait_for_timeout(1500)
    # cases
    mark('cases'); click('.rb[data-view=cases]',pause=2200)
    mark('end'); pg.wait_for_timeout(600)
    ctx.close(); b.close()
json.dump(T,open('rec/times.json','w')); print(T)
print(glob.glob(OUT+'/*.webm'))
