from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
TS=lambda v:{'__t':v}
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main'].setdefault('net',{});db['config/main']['net']={'on':True,'p':[5,4,3,2,1]};C,D='u'+ph['c'],'u'+ph['d'];M='u'+ph['m']
    for i in(C,D,M):db['users/'+i].pop('refS',None);db['users/'+i].pop('ref',None)
    db['users/'+D]['ref']=C;db['users/'+M]['ref']=D
    mk=time.strftime('%Y-%m',time.gmtime(time.time()+10800))
    l=[{'i':D,'b':C,'n':'أبو','k':'d','r':3},{'i':M,'b':D,'n':'مهند','k':'m','r':2}]
    db['team/'+C]={'l':l,'p':{D:120,M:40},'m':{'k':'2020-01','n':999,'c':9}}
    n=now();db['trips/T9']={'cust':M,'custName':'مهند','custG':'m','from':{'n':'أ','at':[32,44],'a':''},'to':{'n':'ب','at':[32,44],'a':''},'note':'','fare':6000,'label':'','pay':'c','paid':'ok','want':'','kind':'s','status':'done','offer':D,'tried':[],'code':'1','msgs':[],'drv':{'name':'أبو علي','phone':'','plate':'1','car':'ك','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(n-6e5),'com':15,'comp':False}
    H.keep=True;h=H(p,db);c=h.page('c');c.wait_for_timeout(1200);c.evaluate("0");c.click('[data-nav=acc]');c.wait_for_timeout(500);print(c.locator('[data-pg=tree]').count())
    c.evaluate("document.querySelector('[data-pg=tree]').click()");c.wait_for_timeout(600);c.click('.sqt.me');c.wait_for_timeout(300);t=c.inner_text('.sqb');print(t);ck('شهر قديم ما ينحسب','٠ تك' in c.inner_text('.sqt.me'),t);ck('المجموع','١٦٠' in t);ck('المستويات','المستوى ١' in t)
    a=h.page('a');a.wait_for_timeout(3500);x=h.db(a,'team/'+C);print(x);
    # نسبة ٩٠٠: السايق مستوى ١ = ٤٥، الزبون مستوى ٢ = ٣٦
    ck('التسوية',x['m']['k']==mk and x['m']['n']==81 and x['m']['c']==1 and x['m']['p'][D]==45 and x['m']['p'][M]==36 and x['p'][D]==165 and x['p'][M]==76,x);ck('السايق دعى مهند',h.db(a,'team/'+D)['m']['n']==45,h.db(a,'team/'+D))
    c.wait_for_timeout(800);t=c.inner_text('.sqb');ck('تحدث وحده','٨١' in t and '٢٤١' in t,t);c.evaluate("document.getElementById('toast').style.display='none';scrollTo(0,0)");c.wait_for_timeout(200);c.screenshot(path='/tmp/wn/tree.png');ck('عرض',wide(c)<=390)
    db2=None;end()
