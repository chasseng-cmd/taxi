from h import *
import h as HH;HH.H.ask=True;GEO.append(1)
STEPS[:]=[{'distance':1500,'name':'','maneuver':{'type':'depart'}},{'distance':3500,'name':'شارع الكوفة','maneuver':{'type':'turn','modifier':'right'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]
N=lambda k:'u'+ph[k]
CAR="(()=>{const e=document.querySelector('#map .tcar');if(!e)return 'none';const r=e.getBoundingClientRect(),v=document.querySelector('#v').getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.bottom),Math.round(v.top)]})()"
with P() as p:
    T={'cust':N('m'),'custName':'مهند','custG':'m','from':{'n':'حي الأمير','at':[32.0305,44.3655],'a':'','ap':False},'to':{'n':'حي السعد','at':[32.004,44.327],'a':'','ap':False},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'ride','offer':N('d'),'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'ك','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()),'com':15,'comp':False}
    for cr in(20000,100):
        db=seed(plan=85);db['drivers/'+N('d')]['cr']=cr;h=H(p,db);d=h.page('d');d.wait_for_timeout(800);ck('السيارة تطلع قبل ابدأ',d.evaluate(CAR)!='none');ck('ما ينرسل مكانه',not [k for k in h.db(d) if k.startswith('live')]);print(cr,'offline',d.evaluate(CAR));d.screenshot(path=f'/tmp/r{cr}a.png')
        if cr>1000:d.click('[data-a=on]');d.wait_for_timeout(1500);print('online',d.evaluate(CAR));h.x.set_geolocation({'latitude':32.0705,'longitude':44.41});d.wait_for_timeout(1500);z=d.evaluate(CAR);ck('الخارطة تلحقه',0<z[0]<340 and 60<z[1]<440,z);h.x.set_geolocation({'latitude':32.0305,'longitude':44.3655});d.wait_for_timeout(1200);d.screenshot(path='/tmp/rb.png')
        h.put(d,'trips/T1',T) if 'trips/T1' in h.db(d) else d.evaluate("t=>{const d=JSON.parse(localStorage.db);d['trips/T1']=t;localStorage.db=JSON.stringify(d)}",T)
        d.reload();d.wait_for_timeout(5000);print('ride after reload: nav',d.locator('#nv:not([hidden])').count(),'nvcar',d.locator('#nv .nvz:not([hidden])').count());d.screenshot(path=f'/tmp/r{cr}c.png')
        if d.locator('#nv:not([hidden])').count():d.click('#nv [data-a=nav]');d.wait_for_timeout(900)
        print('mini',d.evaluate(CAR));d.screenshot(path=f'/tmp/r{cr}d.png');c=h.page('m','#v .trk');c.wait_for_timeout(2500);ck('عند الزبون',c.evaluate(CAR)!='none');print('customer',c.evaluate(CAR),h.db(c,'trips/T1')['dloc']);c.screenshot(path=f'/tmp/r{cr}e.png')
