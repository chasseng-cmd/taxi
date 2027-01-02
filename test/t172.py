from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
import base64
TS=lambda v:{'__t':v}
def S(g,n,sel=None):
    g.evaluate("document.getElementById('toast').style.display='none'")
    if sel:g.evaluate("s=>{document.querySelector(s).scrollIntoView({block:'start'});scrollBy(0,-90)}",sel)
    else:g.evaluate('scrollTo(0,0)')
    g.wait_for_timeout(250);g.screenshot(path='/tmp/wn/%s.png'%n)
bdg=lambda a:a.evaluate("document.querySelector('.hbl em')?.textContent||''")
with P() as p:
    db=seed(plan=85,crOn=True,tcOn=True,cards=True);n=int(time.time()*1000);D='u'+ph['d'];C='u'+ph['c']
    for k in list(db):
        if k.split('/')[0] in('trips','ledger','mv','gifts','vouch','tcx','tcc','support'):del db[k]
    db['drivers/'+D].update({'cr':20000,'claim':False});db['users/'+C].update({'cb':9000,'cd':0,'bal':0})
    db['audit/base']={'at':n-9e6,'m':{D:[0,0,0,20000],C:[9000,0,0,0]}}
    mk=lambda nm,k,r,t:{'name':nm,'phone':ph[k],'role':r,'open':True,'seen':True,'at':TS(n),'msgs':[{'w':'u','t':t,'k':n-6e4}]}
    db['support/'+D]=mk('علي كاظم','d','d','💸 سحب 5000 دينار. الحساب: ماستر 7700123456')
    db['support/'+C]=mk('نور حسين','c','c','💸 سحب 90000 دينار. الحساب: زين كاش 07801112222')
    H.keep=True;h=H(p,db);a=h.page('a');a.wait_for_timeout(1500);a.evaluate("window.confirm=t=>{window.__c=t;return true}")
    b0=bdg(a);print('badge',b0);ck('الجرس بيه رقم',b0!='');a.click('.hbl');a.wait_for_timeout(500);t=a.inner_text('#v');ck('الطلبات بالقائمة','طلب سحب، علي كاظم' in t,t[:200]);ck('بدون تكرار','رسالة من' not in t);S(a,'1bell')
    a.locator('[data-sec=""]').first.click();a.wait_for_timeout(500);ck('الرقم راح من الجرس',bdg(a)=='',bdg(a));S(a,'2home');a.reload();a.wait_for_timeout(2000);ck('يبقى رايح بعد الفتح',bdg(a)=='',bdg(a));a.evaluate("window.confirm=t=>{window.__c=t;return true}")
    ck('المربع يبقى مكتوب بدون رقم أحمر',a.locator('.tile[data-sec=crq] em').count()==0 and 'ينتظر' in a.inner_text('.tile[data-sec=crq]'),a.inner_text('.tile[data-sec=crq]'))
    a.click('.tile[data-sec=crq]');a.wait_for_timeout(1500);t=a.inner_text('#v');print(t[:700]);ck('الصافي','٤٬٥٠٠' in t);ck('نسخ',a.locator('[data-copy="7700123456"]').count()==1);ck('ما يكفي','لا تحوّل' in t and a.locator(f'[data-wdok="{C}"]').is_disabled());S(a,'3req')
    a.locator(f'[data-wdok="{D}"]').dblclick();a.wait_for_timeout(1800);print(a.evaluate('window.__c'));x=h.db(a);ck('انخصم مرة',x['drivers/'+D]['cr']==15000,x['drivers/'+D]['cr']);m=x['support/'+D]['msgs'][-1]['t'];print(m);L=[v for k,v in x.items() if k.startswith('ledger/')];ck('سجل واحد',len(L)==1,L);ck('الطلب خلص',a.locator(f'[data-wdok="{D}"],[data-wdpd="{D}"]').count()==0)
    t=a.inner_text('#tpw');print(t);ck('السجل',all(q in t for q in('علي كاظم','4,500','500')));S(a,'4log','#tpw')
    a.click('[data-pdf=tpw]');a.wait_for_selector('[data-a=shtpw]',timeout=20000);b=a.evaluate("fetch(document.querySelector('#tpw a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(Array.from(new Uint8Array(b),c=>String.fromCharCode(c)).join('')))");open('/tmp/wn/out.pdf','wb').write(base64.b64decode(b));ck('PDF',len(b)>2000)
    ck('وصلتني فارغ','ماكو مبالغ' in a.inner_text('#tpa'))
    a.locator(f'[data-wdno="{C}"]').click();a.wait_for_timeout(1200);ck('الرفض ما يخصم',h.db(a,'users/'+C)['cb']==9000)
    d=h.page('d',js="localStorage['ns%s']=1"%D) if 0 else h.page('d');d.wait_for_timeout(1000);d.evaluate("u=>localStorage['ns'+u]=Date.now()-36e5",D);d.reload();d.wait_for_timeout(1800);ck('جرس السائق',d.locator('[data-pg=notif] em').count()>=1);d.locator('[data-pg=notif]').first.click();d.wait_for_timeout(500);t=d.inner_text('#v');ck('إشعار السائق','وحوّلنا لك' in t,t[:300]);S(d,'5drv');d.click('[data-nav=acc]');d.wait_for_timeout(400);ck('راح رقم السائق',d.locator('.hgr[data-pg=notif] em').count()==0)
    (d.click('.wlc'),d.wait_for_timeout(400),d.locator('#v [data-pg=wd]').first.click());d.wait_for_timeout(1300);t=d.inner_text('#v');ck('بدون تأكيد',d.locator('[data-wdgot]').count()==0 and 'حوّلنا لك' in t and d.locator('#wdf').count()==1,t[:300]);S(d,'6drvwd')
    ck('عرض',wide(a)<=390 and wide(d)<=390)
    # طلب قديم «دفعنا لك» ينسد وحده، وطلب محجوز قديم ينتهي بضغطة
    d.evaluate("([D,n])=>{const x=JSON.parse(localStorage.db);x['support/'+D].msgs=[{w:'u',t:'💸 سحب 5000 دينار. الحساب: زين كاش 0780',k:n},{w:'s',t:'💸 انخصم ٥٬٠٠٠ دينار من رصيدك للسحب. العمولة ٥٠٠، نحوّلك ٤٬٥٠٠.',k:n+1},{w:'s',t:'💸 دفعنا لك ٤٬٥٠٠ دينار. وصلك المبلغ؟',k:n+2}];localStorage.db=JSON.stringify(x)}",[D,n])
    a.reload();a.wait_for_timeout(2000);ck('القديم المدفوع مسدود',a.locator('.tile[data-sec=crq] em').count()==0);end()
