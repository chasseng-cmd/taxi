from h import *
import time
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
D='/home/claude/pdf/168/'
with P() as p:
    db=seed(plan=85,crOn=True);h=H(p,db);a=h.page('a')
    n=int(time.time()*1000)
    for i,(k,v,w) in enumerate([('wd',-5000,'عمولة 500: زين كاش'),('top',10000,'ماستر')]):h.put(a,'ledger/L%d'%i,{'uid':'u'+ph['d'],'name':'أبو علي','k':k,'f':'cr','n':v,'at':{'__t':n-60000},'by':'x','w':w})
    print(h.db(a,'ledger/L0'))
    h.put(a,'ledger/L3',{'uid':'u'+ph['c'],'name':'زينب عبد الحسين كاظم','k':'wd','f':'cb','n':-12000,'at':{'__t':n-90000},'by':'x','w':'عمولة 1200: ماستر'});h.put(a,'ledger/L4',{'uid':'u'+ph['c'],'name':'زينب عبد الحسين كاظم','k':'top','f':'cb','n':25000,'at':{'__t':n-90000},'by':'x','w':'زين كاش'})
    a.wait_for_timeout(2500);a.evaluate("document.querySelector('[data-sec=crq]').click()");a.wait_for_timeout(1500)
    w=lambda:a.inner_text('#tpw');v=lambda:a.inner_text('#tpa');ck('جزئين','15,300' in w() and '1,700' in w() and '17,000' in w() and '35,000' in v() and '25,000' not in w(),(w(),v()))
    ck('العرض',a.evaluate("[...document.querySelectorAll('.tpt')].every(t=>t.scrollWidth<=t.parentNode.clientWidth)&&document.documentElement.scrollWidth<=390"))
    a.locator('#tpw').evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-120)");a.wait_for_timeout(200);a.screenshot(path=D+'1 المبالغ المحوّلة.png');a.locator('#tpa').evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-60)");a.wait_for_timeout(200);a.screenshot(path=D+'2 المبالغ المستلمة.png')
    a.evaluate("window.confirm=()=>false");a.click('[data-tpz="1"]');a.wait_for_timeout(500);ck('إلغاء ما يمسح','أبو علي' in w())
    a.evaluate("window.confirm=()=>true");a.click('[data-tpz="1"]');a.wait_for_timeout(1000);ck('انمسح المحوّلة بس','أبو علي' not in w() and 'أبو علي' in v(),w())
    c=h.db(a,'config/main');ck('الإعدادات والسجل محفوظة',c.get('crOn')==True and 'rate' in c and h.db(a,'ledger/L0') is not None);a.click('[data-tpzb="1"]');a.wait_for_timeout(900);ck('رجع','أبو علي' in w() and a.locator('[data-tpzb]').count()==0)
    a.click('[data-pdf=tpa]');a.wait_for_timeout(4000);ck('PDF',a.locator('[data-a=shtpa]').count()==1 and a.locator('[data-pdf=tpw]').count()==1,toast(a))
end()
