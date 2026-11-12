from playwright.sync_api import sync_playwright
L=open("log4.txt","w")
def log(*a): L.write(" ".join(map(str,a))+"\n"); L.flush()
def page(b):
    pg=b.new_page(viewport=dict(width=430,height=932),device_scale_factor=2); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(10000)
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(500); pg.add_style_tag(content="#bnav,#fabs,#fabgear,#bgmfab,.fab,#ffb{display:none!important}"); return pg
with sync_playwright() as p:
    b=p.chromium.launch()
    try:
        pg=page(b); pg.evaluate("go('read')"); pg.wait_for_timeout(800)
        pg.get_by_text("A morning in a small city").first.click(); pg.wait_for_timeout(1200)
        el=pg.locator("text=/^baker$/").first
        log("cnt",pg.locator("text=/^baker$/").count())
        el.click(); pg.wait_for_timeout(1500); pg.screenshot(path="en_read_tap.jpg",type="jpeg",quality=88); log("tap ok")
    except Exception as e: log("read","ERR",str(e)[:300])
    try:
        pg=page(b); pg.evaluate("go('scan')"); pg.wait_for_timeout(800)
        pg.locator("textarea").first.fill("CAUTION: WET FLOOR. Please walk carefully.")
        pg.get_by_text("TRANSLATE WORD BY WORD").first.click(); pg.wait_for_timeout(3000)
        h=min(2800,pg.evaluate("document.documentElement.scrollHeight")); pg.set_viewport_size(dict(width=430,height=h)); pg.wait_for_timeout(400); pg.screenshot(path="en_scan_res.jpg",type="jpeg",quality=88); log("scan ok")
    except Exception as e: log("scan","ERR",str(e)[:300])
    b.close()
