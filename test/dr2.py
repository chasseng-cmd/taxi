import sys;from h import *
import h as HH;GEO.append(1)
STEPS[:]=[{'distance':1500,'name':'','maneuver':{'type':'depart'}},{'distance':3500,'name':'شارع الكوفة','maneuver':{'type':'turn','modifier':'right'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844});x.route('**/*',serve)
    x.route('**/demo/drive.html*',lambda r:r.fulfill(path='/home/claude/real/demo/drive.html'));g=x.new_page();g.add_init_script('Date.prototype.getHours=()=>20');g.on('pageerror',lambda e:print('PE',e));g.on('console',lambda m:print(m.type,m.text[:200]))
    g.goto('https://app.test/taxi/demo/drive.html?auto=1&s=1650');g.wait_for_timeout(9000);g.screenshot(path='/tmp/d2.png')
