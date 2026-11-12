from playwright.sync_api import sync_playwright
L=open("logsets.txt","w")
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=430,height=932),device_scale_factor=2); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(8000)
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(300)
    pg.add_style_tag(content="#bnav,#fabs,#fabgear,#bgmfab,.fab,#ffb{display:none!important}")
    pg.evaluate("Object.assign(ME,{name:'Leo',kind:0,hair:0,hc:1,skin:1,eyes:1,mouth:1,top:4,tc:6,acc:23,bg:3,pet:1});meSave()")
    pg.evaluate("go('me')"); pg.wait_for_timeout(800)
    pg.get_by_text("Outfit sets").first.click(); pg.wait_for_timeout(600)
    pg.get_by_text("Costumes of the world").first.click(); pg.wait_for_timeout(600)
    try:
        pg.get_by_text("Japan yukata").first.click(); pg.wait_for_timeout(700)
    except Exception as e: L.write("yuk "+str(e)[:100]+"\n")
    for t in ["Leo","Costumes of the world","Japan yukata","Scotland kilt"]:
        try:
            bb=pg.get_by_text(t).first.bounding_box(); L.write(f"{t} {round((bb['x']+bb['width']/2)*2)} {round((bb['y']+bb['height']/2)*2)}\n")
        except Exception as e: L.write(t+" none\n")
    h=min(3800,pg.evaluate("document.documentElement.scrollHeight")); pg.set_viewport_size(dict(width=430,height=h)); pg.wait_for_timeout(400)
    pg.screenshot(path="en_sets.jpg",type="jpeg",quality=88)
    b.close()
