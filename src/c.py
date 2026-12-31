from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':964,'height':704});e=[];g.on('pageerror',lambda x:e.append(str(x)));g.goto('file:///home/claude/qd/out/index.html');g.locator('#foes [data-j]').first.click();g.wait_for_timeout(500);g.screenshot(path='c.png');print(e)
