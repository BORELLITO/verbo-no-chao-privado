import sys;from playwright.sync_api import sync_playwright
f,o,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=w,height=h));g.goto('file:///tmp/v5/marca/'+f);g.evaluate("document.fonts.ready");g.wait_for_timeout(400);g.screenshot(path=o,omit_background=len(sys.argv)>5);b.close()
