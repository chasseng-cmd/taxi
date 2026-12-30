from h import *
import sys
TS=lambda v:{'__t':v}
def go(extra,name,exp):
    with P() as p:
        db=seed(plan=85,crOn=True,tcOn=True,cards=True);n=int(time.time()*1000);u='u'+ph['c']
        db['users/'+u].update({'cb':5000+extra,'cd':0,'bal':0});db['audit/base']={'at':n-9e6,'m':{u:[0,0,0,0]}}
        for k in list(db):
            if k.split('/')[0] in('trips','ledger','mv','gifts','vouch','cards','tcx','tcc'):del db[k]
        # كارت حك ٥ آلاف (cd)، دفع ٥ آلاف لشخص (تنخصم من cd أول)، تعبئة ٥ آلاف
        db['cards/k1']={'st':'used','by':u,'to':'c','v':5000};db['mv/m_1']={'fr':u,'to':'zz','k':'cc','v':5000,'frn':'x','ton':'y','at':TS(n-5e6)}
        db['ledger/l1']={'uid':u,'name':'x','k':'top','f':'cb','n':5000,'at':TS(n-4e6)}
        db['support/'+u]={'name':'نور حسين','phone':ph['c'],'role':'c','open':True,'seen':True,'at':TS(n),'msgs':[{'w':'u','t':'💸 سحب 5000 دينار. الحساب: نقداً','k':n}]}
        h=H(p,db);a=h.page('a');m=[];a.wait_for_timeout(1500);a.evaluate("window.confirm=t=>{window.__c=t;return false}");a.click('.tile[data-sec=crq]');a.wait_for_timeout(1500)
        b=a.locator('#v button',has_text='حوّلت المبلغ');b.first.click();a.wait_for_timeout(900);t=a.evaluate('window.__c')or toast(a);print(t);ck(name,('انتبه' in t)==exp,t);a.close()
go(0,'المطابق ما يحذر',False)
go(3000,'الزيادة الحقيقية تحذر',True)
end()
