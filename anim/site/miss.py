import json
from playwright.sync_api import sync_playwright
TABS="home ch pro err session road member path life world shelf vid dlg ngc sp60 aff me scan town fash stage read mem pod pass dict walk comm map travel chat teachers feed surv res pet shadow".split()
VNJS="()=>{const VN=/[ăơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđ]/i;return [...document.body.innerText.split('\\n')].map(s=>s.trim()).filter(l=>VN.test(l))}"
allv=set()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=430,height=932)); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(6000)
    pg.goto("file:///tmp/site/fixed2.html",wait_until="commit"); pg.wait_for_timeout(2300)
    pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(500)
    for k in TABS:
        try:
            if k!="home": pg.evaluate(f"go('{k}')")
            pg.wait_for_timeout(500); allv.update(pg.evaluate(VNJS))
        except Exception as e: pass
    miss=pg.evaluate("Object.keys(window.__enMiss||{})")
    b.close()
json.dump({"miss":miss,"body":sorted(allv)},open("miss.json","w"),ensure_ascii=False,indent=0)
print(len(miss),len(allv))
