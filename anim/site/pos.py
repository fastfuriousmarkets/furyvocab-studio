import json
from playwright.sync_api import sync_playwright
Q={"me":["Leo","Outfit","Accessory"],"travel":["Tipping","Plug and voltage","Emergency numbers","Phrasebook","Hello"],"scan_res":["TRANSLATE WORD BY WORD","WET","Words in the library"],
   "shadow":["Hello, how are you today?","Lesson shadowing, line by line","Shadow any YouTube video"],"map":["Today's trip","Selamat pagi","SPEAK AND SCORE","Fly there"],"fash":["Birthday party","Royal ball","style words"],"read_art":["baker","Words worth learning"]}
out={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,ts in Q.items():
        pg=b.new_page(viewport=dict(width=430,height=932)); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(8000)
        pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
        pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(400)
        if k=="me": pg.evaluate("Object.assign(ME,{name:'Leo',kind:4,skin:0,eyes:1,mouth:1,top:4,tc:6,acc:23,bg:3,pet:1});meSave()")
        tab={"scan_res":"scan","read_art":"read"}.get(k,k); pg.evaluate(f"go('{tab}')"); pg.wait_for_timeout(900)
        if k=="read_art": pg.get_by_text("A morning in a small city").first.click(); pg.wait_for_timeout(900)
        if k=="scan_res":
            pg.locator("textarea").first.fill("CAUTION: WET FLOOR. Please walk carefully."); pg.get_by_text("TRANSLATE WORD BY WORD").first.click(); pg.wait_for_timeout(1500)
        r={}
        for t in ts:
            try:
                bb=pg.get_by_text(t).first.bounding_box(); r[t]=[round((bb["x"]+bb["width"]/2)*2),round((bb["y"]+bb["height"]/2)*2)]
            except Exception as e: r[t]=None
        out[k]=r; pg.close()
    b.close()
open("pos.json","w").write(json.dumps(out,ensure_ascii=False,indent=0))
