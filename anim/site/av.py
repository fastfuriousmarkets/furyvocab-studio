import json
from playwright.sync_api import sync_playwright
L=[
 ("leo_kid",dict(kind=0,hair=0,hc=1,skin=1,eyes=0,mouth=0,top=1,tc=2,acc=1,bg=1,pet=4)),
 ("fox_aodai",dict(kind=4,skin=0,eyes=1,mouth=1,top=6,tc=0,acc=11,bg=0,pet=0)),
 ("cat_witch",dict(kind=1,skin=0,eyes=3,mouth=2,top=7,tc=5,acc=8,bg=6,pet=0)),
 ("bunny_princess",dict(kind=2,skin=0,eyes=1,mouth=1,top=11,tc=0,acc=7,bg=7,pet=8)),
 ("bear_knight",dict(kind=3,skin=0,eyes=0,mouth=1,top=12,tc=1,acc=16,bg=4,pet=0)),
 ("kid_star",dict(kind=0,hair=8,hc=4,skin=0,eyes=4,mouth=1,top=13,tc=5,acc=17,bg=6,pet=5)),
 ("panda_santa",dict(kind=5,skin=0,eyes=1,mouth=1,top=8,tc=0,acc=9,bg=0,pet=0)),
 ("dino_sailor",dict(kind=6,skin=0,eyes=0,mouth=1,top=14,tc=2,acc=23,bg=1,pet=0)),
 ("kid_travel",dict(kind=0,hair=4,hc=2,skin=2,eyes=1,mouth=1,top=4,tc=6,acc=12,bg=3,pet=1)),
 ("chick_chef",dict(kind=7,skin=0,eyes=1,mouth=1,top=5,tc=4,acc=18,bg=3,pet=0)),
 ("fox_dancer",dict(kind=4,skin=0,eyes=3,mouth=1,top=10,tc=0,acc=21,bg=7,pet=0)),
 ("kid_galaxy",dict(kind=0,hair=6,hc=5,skin=4,eyes=1,mouth=0,top=15,tc=5,acc=5,bg=6,pet=6)),
]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500)
    out={}
    for n,m in L:
        m2=dict(dict(name="",kind=0,hair=0,hc=0,skin=0,eyes=0,mouth=0,top=1,tc=0,acc=0,mark=0,bg=0,pet=0),**m)
        svg=pg.evaluate("m=>meSvg(m,{})",m2); open(f"/home/claude/fv/anim/av/{n}.svg","w").write(svg); out[n]=len(svg)
    print(out)
    html="<body style='margin:0;display:flex;flex-wrap:wrap;width:1200px;background:#fff'>"+"".join(f"<div style='width:200px;height:240px'>{open(f'/home/claude/fv/anim/av/{n}.svg').read()}</div>" for n,_ in L)
    pg.set_content(html); pg.set_viewport_size(dict(width=1200,height=480)); pg.wait_for_timeout(300); pg.screenshot(path="/tmp/site/av.jpg",type="jpeg")
    b.close()
