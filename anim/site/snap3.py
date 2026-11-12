import sys,time
from playwright.sync_api import sync_playwright
L=open("log3.txt","w")
def log(*a): L.write(" ".join(map(str,a))+"\n"); L.flush()
def page(b):
    pg=b.new_page(viewport=dict(width=430,height=932),device_scale_factor=2); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(12000)
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(500); pg.add_style_tag(content="#bnav,#fabs,#fabgear,#bgmfab,.fab,#ffb{display:none!important}"); return pg
def shot(pg,k,full=True):
    if full:
        h=min(3800,pg.evaluate("document.documentElement.scrollHeight")); pg.set_viewport_size(dict(width=430,height=h)); pg.wait_for_timeout(400)
    pg.screenshot(path=f"en_{k}.jpg",type="jpeg",quality=88); log(k)
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in ["travel"]:
        try:
            pg=page(b); pg.evaluate(f"go('{k}')"); pg.wait_for_timeout(1000); shot(pg,k); pg.close()
        except Exception as e: log(k,"ERR",str(e)[:200])
    try:
        pg=page(b)
        pg.evaluate("Object.assign(ME,{name:'Leo',kind:4,skin:0,eyes:1,mouth:1,top:4,tc:6,acc:23,bg:3,pet:1});meSave()")
        pg.evaluate("go('me')"); pg.wait_for_timeout(1000); shot(pg,"me"); pg.close()
    except Exception as e: log("me","ERR",str(e)[:200])
    try:
        pg=page(b); pg.evaluate("go('read')"); pg.wait_for_timeout(800)
        pg.get_by_text("A morning in a small city").first.click(); pg.wait_for_timeout(1200); shot(pg,"read_art")
        log(pg.evaluate("document.querySelector('#view').innerText.slice(0,600)"))
        pg.close()
    except Exception as e: log("read_art","ERR",str(e)[:200])
    b.close()
