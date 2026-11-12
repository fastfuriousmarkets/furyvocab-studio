import re,json
from playwright.sync_api import sync_playwright
TABS="ch pro err session road member path life world shelf vid dlg ngc sp60 aff me scan town fash stage read mem pod pass dict walk comm map travel chat teachers feed surv res pet shadow".split()
VN=re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]",re.I)
out={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in TABS:
        try:
            pg=b.new_page(viewport=dict(width=430,height=932)); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(6000)
            pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2200)
            pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(300)
            pg.evaluate(f"go('{k}')"); pg.wait_for_timeout(500)
            t=pg.evaluate("document.querySelector('#view').innerText")
            lines=[l.strip() for l in t.split("\n") if VN.search(l) and len(l.strip())>2]
            out[k]=lines; pg.close()
            open("audit_live.txt","a").write(k+" "+str(len(lines))+" | "+" || ".join(lines[:5])[:400]+"\n")
        except Exception as e: out[k]=["ERR "+str(e)[:80]]
    b.close()
json.dump(out,open("audit.json","w"),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,len(v),"|"," || ".join(v[:4])[:300])
