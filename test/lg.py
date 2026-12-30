from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();s=open('../logo/icon.svg').read()
    for n in(180,192,512,1024):
        g=b.new_page(viewport={'width':n,'height':n});g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{n}px}}</style>'+s);g.screenshot(path=f'../app/icon-{n}.png' if n<1024 else '../logo/logo-icon.png')
    g=b.new_page(viewport={'width':1200,'height':560});g.goto('file:///home/claude/real/logo/lockup.html');g.wait_for_timeout(900);g.screenshot(path='../logo/logo-name.png')
