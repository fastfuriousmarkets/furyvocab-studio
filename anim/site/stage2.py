from playwright.sync_api import sync_playwright
L=open("logst2.txt","w")
SEEK="""ms=>{const a=document.getAnimations();a.forEach(x=>{try{x.pause();x.currentTime=ms}catch(e){}});return a.length}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=430,height=932),device_scale_factor=2); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(8000)
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(300)
    pg.add_style_tag(content="#bnav,#fabs,#fabgear,#bgmfab,.fab,#ffb{display:none!important}")
    pg.evaluate("Object.assign(ME,{name:'Leo',kind:4,skin:0,eyes:1,mouth:1,top:4,tc:6,acc:23,bg:3,pet:1});meSave()")
    pg.evaluate("go('stage')"); pg.wait_for_timeout(800)
    for w in ["jump","swim","climb","fly"]:
        try:
            pg.evaluate("w=>{const els=[...document.querySelectorAll(\"small,b,div,span\")].filter(e=>e.childElementCount===0&&e.innerText.trim()===w);const e=els[els.length-1];(e.closest(\"button,[data-a],[data-w],.tile\")||e).click()}",w); pg.wait_for_timeout(300)
            n=pg.evaluate(SEEK,0); L.write(f"{w} anims {n}\n"); L.flush()
            for k in range(24):
                pg.evaluate(SEEK,k*1000/12); pg.screenshot(path=f"stf/{w}_{k:02d}.jpg",type="jpeg",quality=85)
            pg.evaluate("document.getAnimations().forEach(x=>{try{x.play()}catch(e){}})")
        except Exception as e: L.write(w+" ERR "+str(e)[:200]+"\n")
    b.close()
