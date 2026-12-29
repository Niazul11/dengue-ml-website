"""End-to-end checks for index.html.

Covers: model output against scikit-learn, navigation, the five-step demo,
theme, layout at five widths, and an axe-core accessibility audit.

Setup (once):
    pip install playwright && python -m playwright install chromium
    npm install --prefix tests
Run:
    python tests/test_site.py

Set BROWSER_CHANNEL=msedge or chrome to use an installed browser instead.
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / "index.html").as_uri()
AXE = ROOT / "tests" / "node_modules" / "axe-core" / "axe.min.js"
REF = json.loads((ROOT / "tests" / "reference_predictions.json").read_text())
results = []


def check(name, ok, info=""):
    results.append((ok, name, info))


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel=os.environ.get("BROWSER_CHANNEL"))
        ctx = await browser.new_context(viewport={"width": 1280, "height": 850})
        page = await ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto(URL)
        await page.wait_for_timeout(500)

        diff, flips = await page.evaluate(
            "rows=>{let m=0,f=0;for(const r of rows){const q=predictDengue(MODEL,r);"
            "m=Math.max(m,Math.abs(q-r.p));if((q>=.5)!=(r.p>=.5))f++;}return [m,f]}", REF)
        check("Model matches scikit-learn", diff < 1e-8 and flips == 0, f"max diff {diff:.1e}, flips {flips}")

        missing = await page.evaluate(
            "[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href'))"
            ".filter(h=>h.length>1&&!document.querySelector(h))")
        check("In-page links have targets", not missing, str(missing))
        check("64 districts listed", await page.evaluate("document.querySelectorAll('#district option').length-1") == 64)

        check("Dots add up to 630 positive and 388 negative patients", await page.evaluate(
            "Dots.Q.every(q=>q.n.reduce((a,c)=>a+c[0],0)===630&&q.n.reduce((a,c)=>a+c[1],0)===388)"))

        for sec, name in [("dengue", "Background"), ("work", "Earlier studies"), ("method", "Method"),
                          ("results", "Results"), ("data", "Data"), ("check", "Model demo")]:
            await page.evaluate(f"document.documentElement.style.scrollBehavior='auto';"
                                f"document.getElementById('{sec}').scrollIntoView();dispatchEvent(new Event('scroll'))")
            await page.wait_for_timeout(450)
            top = await page.evaluate("document.querySelector('.tabs').closest('.top').getBoundingClientRect().top")
            cur = await page.evaluate("[...document.querySelectorAll('.tabs a[aria-current=true]')].map(a=>a.textContent)")
            check(f"Tab bar on top, active tab at #{sec}", abs(top) < 2 and cur == [name], f"top={top} active={cur}")

        await page.click("#next")
        check("Step 1 blocks empty required fields",
              await page.evaluate("document.querySelectorAll('[aria-invalid=true]').length") == 4)
        await page.fill("#age", "30")
        await page.check('input[name=gender][value=female]')
        await page.select_option("#district", "Sylhet")
        await page.check('input[name=area_type][value=rural]')
        for _ in range(2):
            await page.click("#next")
        await page.click("#next")
        blocked = await page.text_content("#stepcount")
        await page.fill("#fever_days", "4")
        await page.press("#fever_days", "Enter")
        await page.click("#next")
        await page.click("#next")
        await page.wait_for_timeout(300)
        check("Five-step demo gives a result", blocked == "Step 3 of 5" and await page.is_visible("#out"))

        await page.click('[data-ex="0"]')
        a = await page.text_content("#pct")
        await page.click('[data-ex="1"]')
        b = await page.text_content("#pct")
        check("Examples A and B", a == ">99" and b == "<1", f"A {a}, B {b}")

        await page.click("#clearBtn")
        check("Start over resets", await page.is_hidden("#out") and await page.input_value("#age") == "")
        await page.click("#theme")
        await page.reload()
        check("Theme choice remembered", await page.evaluate("document.documentElement.dataset.theme") == "dark")
        check("No JavaScript errors", not errors, str(errors))
        await ctx.close()

        axe = AXE.read_text() if AXE.exists() else None
        for theme in ("light", "dark"):
            for width in (1440, 1024, 768, 390, 360):
                ctx = await browser.new_context(viewport={"width": width, "height": 850}, color_scheme=theme)
                page = await ctx.new_page()
                await page.goto(URL)
                await page.wait_for_timeout(400)
                await page.evaluate("document.querySelectorAll('.wait').forEach(e=>e.classList.remove('wait'))")
                await page.click('[data-ex="0"]')
                await page.wait_for_timeout(1200)
                sw = await page.evaluate("document.documentElement.scrollWidth")
                check(f"No sideways scroll ({theme}, {width}px)", sw <= width, f"{sw}px")
                if axe:
                    await page.add_script_tag(content=axe)
                    v = await page.evaluate(
                        "async()=>(await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','best-practice']}))"
                        ".violations.map(v=>v.id)")
                    check(f"axe-core audit ({theme}, {width}px)", not v, str(v))
                await ctx.close()
        await browser.close()


asyncio.run(main())
for ok, name, info in results:
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info and not ok else ""))
failed = sum(not ok for ok, _, _ in results)
print(f"\n{len(results) - failed}/{len(results)} passed")
sys.exit(1 if failed else 0)
