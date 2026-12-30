from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file:///home/claude/taxi2/index.html',wait_until='domcontentloaded');g.wait_for_timeout(900)
    c=lambda s:(g.click(s),g.wait_for_timeout(60))
    c('[data-act=regc]');print(g.locator('[role=alert]').count());g.fill('#f-cn','نور');g.fill('#f-cp','٠٧٧٠٥٥٥٠١٩٩');g.screenshot(path='q1.png',full_page=True);c('[data-g=m]');c('[data-g=f]');c('[data-act=regc]');g.screenshot(path='q2.png')
    c('#t-d');c('[data-act=newd]');g.fill('#f-dn','سارة');c('[data-dg=f]');g.fill('#f-dp','+964 770 555 0188');g.fill('#f-dc','كيا');g.fill('#f-dl','55555');g.screenshot(path='q3.png',full_page=True);c('[data-act=regd]');print('وصل طلبك' in g.inner_text('#dv'));c('#t-a');print('سارة' in g.inner_text('#av'));c('[data-ok="4"]');c('#t-d');g.select_option('#me','4');print(g.inner_text('#dv .card'));c('#t-c');c('[data-act=order]');c('#cv [data-go=d]');c('[data-act=accept]');print(er,g.evaluate('document.documentElement.scrollWidth'))
