from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':1000});er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file:///home/claude/taxi2/index.html',wait_until='domcontentloaded');g.wait_for_timeout(900)
    c=lambda s:(g.click(s),g.wait_for_timeout(60))
    c('[data-want=f]');g.screenshot(path='p1.png');c('[data-act=order]');c('#cv [data-go=d]');c('[data-act=accept]');c('#t-c');g.screenshot(path='p2.png');c('#t-d')
    for i in range(3):c('[data-step]')
    c('#t-c');c('[data-act=paid]');c('#t-d');c('[data-act=got]');c('#t-c');g.screenshot(path='p3.png');c('#t-a');c('#t-c');c('[data-act=new]');c('[data-g=m]');print(g.locator('[data-want]').count(),er)
