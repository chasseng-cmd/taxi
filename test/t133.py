# تزريق نص خبيث بكل حقل يكتبه المستخدم، وفتح كل الصفحات
from h import *
import h as H0
src=open('/home/claude/real/test/t126.py').read().split("    h=H(p,db)")[0]
SKIP={'phone','ver','role','g','status','pay','paid','kind','want','offer','cust','uid','u','st','k','svc','by','fr','to_','hp','c','m','drv_','custPhone','custG','w','code','last','mx','rx','tx','tp','lx','card','toM','toP','ph','offer','pv','f','r','__t','rn_'}
SAFE_DOC=('config/','admins/','rv/','helpers/','agents/','tcm/','tcp/','upin/')
def bad(v,k=''):
    if isinstance(v,dict):return {a:(b if a in SKIP and not isinstance(b,dict) else bad(b,a)) for a,b in v.items()}
    if isinstance(v,list):return [bad(x,k) if not(isinstance(x,str) and k=='tried') else x for x in v]
    if isinstance(v,str):return X
    return v
exec(src+"""    CUR='';n=now()
    db['support/u'+ph['c']]={'name':'x','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'x','k':n},{'w':'u','t':'💳 طلب تحويل 5000 تك. الحساب: x','k':n+1}],'at':TS(n),'open':True,'seen':True}
    db['support/idea']={'msgs':[]} if False else db['support/u'+ph['c']]
    db['gifts/G']={'fr':'u'+ph['m'],'name':'x','toM':ph['c']+'@phone.banat-taxi.app','toP':ph['c'],'amt':500,'status':'new','by':'','at':TS(n)}
    db['bk/B']={'cust':'u'+ph['c'],'custName':'x','custG':'f','from':{'n':'x','at':[32,44.3]},'to':{'n':'x','at':[32,44.4]},'note':'x','who':'x','fare':4000,'label':'x','com':15,'kind':'s','want':'','when':TS(n+4*36e5),'drv':'','dn':'x','st':'new','by':'','dv':None,'sure':False,'nx':0,'at':TS(n)}
    db['mv/m_1']={'fr':'u'+ph['m'],'to':'u'+ph['c'],'frn':'x','ton':'x','v':500,'k':'cc','at':TS(n)}
    db['ledger/L']={'uid':'u'+ph['c'],'name':'x','k':'top','f':'cb','n':500,'at':TS(n),'by':'x','w':'x'}
    db['miss/x']={'n':'x','c':2,'at':TS(n)};db['dir/u'+ph['d']]={'name':'x','car':'x','fem':False,'photo':'x','rat':4,'n':3,'at':TS(n)}
    db['live/u'+ph['d']]={'name':'x','fem':False,'card':True,'lat':32.03,'lng':44.36,'at':TS(n)}
    db['vouch/V']={'uid':'u'+ph['c'],'name':'x','of':'P','t':'x','shop':'x','cat':'x','sm':'','pts':500,'code':'123456','status':'new','at':TS(n),'end':TS(n+9e8)}
    db['ev/E']={'t':'T1','k':'can','i':0,'u':'u'+ph['c'],'w':'c','at':TS(n),'a':'x'}
    db['drivers/u'+ph['d2']]['ok']=0;db['docs/u'+ph['d2']]={'lic':'x','reg':'x','at':TS(n)}
    db['drivers/u'+ph['d']].update(newPhoto='x',carPic='x',addr='x')
    db['tc/22223333']={'ser':'x','k':'g','st':'on','u':'u'+ph['c'],'np':False,'d':False,'dn':'x','at':TS(n)};db['tcm/22223333']={'bal':0,'lx':''};db['config/main'].update(tcOn=True,cards=True)
    tot=0
    for X in ('<img src=x onerror="window.__pwn=1">','"><img src=x onerror=window.__pwn=1>',"'><svg onload=window.__pwn=1>"):
        D2={k:(v if k.startswith(SAFE_DOC) else bad(v)) for k,v in db.items()}
        H0.CSP="default-src * data: blob: 'unsafe-inline' 'unsafe-eval'"
        h=H(p,D2)
        for who in 'acd':
            g=h.page(who);g.wait_for_timeout(500);seen=set();trip=0
            def chk(where):
                global tot
                tot+=1
                if g.evaluate('window.__pwn||0'):ck('حقن '+who+' '+where,False,X);g.evaluate('window.__pwn=0')
            chk('home')
            SEL="[...document.querySelectorAll('[data-pg],[data-sec],[data-nav],[data-a=about],[data-a=past],[data-a=support],[data-tz]')].map(e=>['pg','sec','nav','a','tz'].filter(k=>k in e.dataset).map(k=>'[data-'+k+'=\\\\''+e.dataset[k]+'\\\\']')[0]).filter(s=>s&&!s.includes('out')&&!/\\\\|del|rep|prt/.test(s))"
            q=g.evaluate(SEL)
            for _ in range(70):
                q=[s for s in q if s not in seen]
                if not q:break
                s=q[0];seen.add(s)
                try:
                    for nv in (None,'[data-nav=hub]','[data-nav=acc]','[data-nav=home]'):
                        if nv:g.evaluate("s=>document.querySelector(s)?.click()",nv);g.wait_for_timeout(120)
                        if g.evaluate("s=>{const e=document.querySelector(s);e?.click();return !!e}",s):break
                    g.wait_for_timeout(220);chk(s)
                    if g.locator('.tnm').count():g.evaluate("document.querySelector('.tnm').click()");g.wait_for_timeout(150);chk(s+' row')
                    q+=g.evaluate(SEL)
                except Exception as e:print('skip',s,str(e)[:80])
            print(who,'صفحات',len(seen))
        h.b.close()
    ck('ولا حقن اشتغل، فحوص '+str(tot),True)
    end()
""")
