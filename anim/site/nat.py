from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto("file:///home/claude/fv/web/index_live.html",wait_until="commit"); pg.wait_for_timeout(2500); pg.add_script_tag(path='/tmp/site/sets.js')
    res=pg.evaluate("""()=>{const out=[];const skins=[1,2,0,3,1,2,0,4,1,2];let i=0;
      SETS2.filter(s=>s.ctx==='nat'&&!/Malaysia/.test(s.en)).forEach(s=>{const g=s.g==='f';
        const m=Object.assign({},ME_DEF,{kind:0,hair:g?3:0,hc:i%3,skin:skins[i%10],eyes:1,mouth:1,bg:i%6,pet:0},s.L);i++;
        out.push([s.en,meSvg(m,{})])});return out}""")
    import re
    names=[]
    for en,svg in res:
        n=re.sub(r'[^a-z]+','_',en.lower()).strip('_'); names.append((n,en)); open(f"/home/claude/fv/anim/av/nat/{n}.svg","w").write(svg)
    print(names)
    html="<body style='margin:0;display:flex;flex-wrap:wrap;width:1200px;background:#fff'>"+"".join(f"<div style='width:200px;height:300px'><img src='file:///home/claude/fv/anim/av/nat/{n}.svg' style='width:200px'><div style='font:12px sans-serif;text-align:center'>{e}</div></div>" for n,e in names)
    open("/tmp/site/nat.html","w").write(html); pg.goto("file:///tmp/site/nat.html"); pg.set_viewport_size(dict(width=1200,height=900)); pg.wait_for_timeout(500); pg.screenshot(path="/tmp/site/nat.jpg",type="jpeg")
    b.close()
