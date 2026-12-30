from h import *
import h as HH;GEO.append(1)
STEPS[:]=[{'distance':5000,'name':'','maneuver':{'type':'depart'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);x.route('**/*',serve);x.route('**/demo/drive.html*',lambda r:r.fulfill(path='/home/claude/real/demo/drive.html'));g=x.new_page();g.on('pageerror',lambda e:print('PE',e))
    g.goto('https://app.test/taxi/demo/drive.html');g.tap('#go');g.wait_for_timeout(4000);g.evaluate("window.n=0;new MutationObserver(()=>n++).observe(document.querySelector('.nvb'),{childList:true})");g.wait_for_timeout(6000);print('rebuilds in 6s',g.evaluate('n'));g.tap('#nv [data-a=nav]');g.wait_for_timeout(500);print('hidden',g.locator('#nv[hidden]').count());g.screenshot(path='/tmp/d4.png')
