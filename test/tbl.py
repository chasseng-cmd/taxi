from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
with P() as p:
    TS=lambda v:{'__t':v}
    db=seed(plan=85,crOn=True);k0=ph['c'];now=int(time.time()*1000)
    db['support/u'+ph['c']]={'name':'نور حسين','phone':ph['c'],'role':'c','open':True,'seen':True,'at':TS(now),'msgs':[{'w':'u','t':'🔋 تعبئة رصيد 10000 دينار بالماستر.','k':now}]}
    db['support/u'+ph['d']]={'name':'أبو علي','phone':ph['d'],'role':'d','open':True,'seen':True,'at':TS(now),'msgs':[{'w':'u','t':'متى أستلم الاشتراك؟','k':now}]}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(1500);print(a.inner_text('.hbl'));a.screenshot(path='/tmp/wm/b1.png')
    ck('الجرس ٢',a.inner_text('.hbl').strip()=='٢',a.inner_text('.hbl'));ck('المربع ١',a.inner_text('.tile[data-sec=crq] em')=='١');a.click('.hbl');a.wait_for_timeout(500);t=a.inner_text('#v');a.screenshot(path='/tmp/wm/b2.png');ck('الطلب يبين','نور حسين' in t and 'تعبئة' in t,t)
    a.locator('#v .mrow').first.click();a.wait_for_timeout(500);ck('يفتح الموافقة',a.locator('[data-crok]').count()==1);ck('عرض',wide(a)<=390)
    end()
