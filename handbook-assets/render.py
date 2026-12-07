import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name in ("steps","certs"):
            pg=await b.new_page(viewport={"width":1200,"height":800},device_scale_factor=2)
            await pg.goto(f"file:///home/claude/handbook-assets/{name}.html")
            await (await pg.query_selector("#s")).screenshot(path=f"{name}.png"); await pg.close()
        pg=await b.new_page(viewport={"width":1200,"height":400})
        await pg.goto("file:///home/claude/handbook-assets/banner.html")
        T=3.6; F=int(T*12)
        for i in range(F):
            await pg.evaluate(f"render({i/12},{T})")
            await (await pg.query_selector("#s")).screenshot(path=f"frames/b/{i:03d}.png")
        await pg.close()
        pg=await b.new_page(viewport={"width":1000,"height":420})
        await pg.goto("file:///home/claude/handbook-assets/terminal.html")
        n=await pg.evaluate("NSTATES")
        for i in range(n):
            await pg.evaluate(f"render({i})")
            await (await pg.query_selector("#s")).screenshot(path=f"frames/t/{i:03d}.png")
        await b.close()
asyncio.run(main())
