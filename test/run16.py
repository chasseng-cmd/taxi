from playwright.sync_api import sync_playwright as P
src=open('run14.py').read();exec(src[:src.index("with P() as p:")])
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844});x.route('**/*',serve);g=x.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto('https://app.test/');g.wait_for_selector('#auth')
    g.click('[data-a=reg]');g.fill('#name','نور');g.fill('#phone','07705550103');g.fill('#pass','secret1');g.click('#auth .main');g.click('[data-a=hi]');g.wait_for_function("document.querySelector('#v').innerText.includes('الموقع مطفي')");print('denied card ok',g.is_disabled('[data-a=order]'));g.screenshot(path='v9.png',full_page=True)
    x.set_geolocation({'latitude':32.0305,'longitude':44.3655});x.grant_permissions(['geolocation']);g.click('.box [data-a=gps]');g.wait_for_function("document.querySelector('#v').innerText.includes('الانطلاق من موقعك')");print('after allow',g.inner_text('.fromline'),er)
