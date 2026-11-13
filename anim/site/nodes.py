import re,json,sys
from playwright.sync_api import sync_playwright
TABS="ch pro err session road member path life world shelf vid dlg ngc sp60 aff me scan town fash stage read mem pod pass dict walk comm map travel chat teachers feed surv res pet shadow home".split()
JS=r"""()=>{const VN=/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i;const out=[];
const w=document.createTreeWalker(document.querySelector('#view'),NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=n.nodeValue.trim();if(t.length<2||!VN.test(t))continue;const p=n.parentElement;if(!p||p.offsetParent===null&&getComputedStyle(p).position!=='fixed')continue;
out.push([t,p.tagName.toLowerCase()+(p.className&&typeof p.className==='string'?'.'+p.className.split(' ').join('.'):'')])}return out}"""
res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in TABS:
        try:
            pg=b.new_page(viewport=dict(width=430,height=932)); pg.on("dialog",lambda d:d.dismiss()); pg.set_default_timeout(6000)
            pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2200)
            pg.click('.lang button[data-lang="en"]'); pg.wait_for_timeout(300)
            if k!="home": pg.evaluate(f"go('{k}')"); pg.wait_for_timeout(600)
            res[k]=pg.evaluate(JS); pg.close()
            json.dump(res,open("nodes.json","w"),ensure_ascii=False)
        except Exception as e: res[k]=[["ERR "+str(e)[:80],""]]
    b.close()
json.dump(res,open("nodes.json","w"),ensure_ascii=False); open("nodes.done","w").write("ok")
