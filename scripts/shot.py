import sys, asyncio
from playwright.async_api import async_playwright
async def main(pairs, w, h):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":w,"height":h}, reduced_motion="reduce")
        for src,dst in pairs:
            await pg.goto("file://"+src); await pg.wait_for_timeout(400)
            await pg.screenshot(path=dst)
        await b.close()
a=sys.argv; w,h=int(a[1]),int(a[2]); rest=a[3:]
asyncio.run(main(list(zip(rest[::2],rest[1::2])),w,h))
