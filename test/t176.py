from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
def S(g,n):
    g.evaluate("document.getElementById('toast').style.display='none'");g.wait_for_timeout(250);g.evaluate("scrollTo(0,0)");g.set_viewport_size({'width':390,'height':844});H0=g.evaluate("(()=>{const b=document.querySelector('.sqb');return Math.ceil(b.getBoundingClientRect().bottom+scrollY)+110})()");g.set_viewport_size({'width':390,'height':max(844,H0)});g.wait_for_timeout(300);g.screenshot(path='/tmp/wn/sq_%s.png'%n);g.set_viewport_size({'width':390,'height':844})
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main']['net']={'on':True,'p':[5,4,3,2,1]};C,D='u'+ph['c'],'u'+ph['d']
    for k in list(db):
        if k.startswith('users/'):db[k].pop('ref',None);db[k].pop('refS',None)
    mk=time.strftime('%Y-%m',time.gmtime(time.time()+10800));E={};i0=[0]
    def add(par,nm,role='c',g='m',rn=0):
        i0[0]+=1;i='t%02d'%i0[0];db['users/'+i]={'name':nm,'phone':'0771000%04d'%i0[0],'role':role,'g':g,'bal':rn*40,'rn':rn,'ref':par};E[i]=(par,rn);return i
    A1=add(C,'أبو حسن الكعبي','d','m',22);A2=add(C,'سارة علي','c','f',6);A3=add(C,'مهدي كريم','c','m',9);A4=add(C,'حيدر جاسم','d','m',14);add(C,'أم زهراء','c','f',3);add(C,'رقية','c','f',5);add(C,'ميثم','d','m',7)
    B1=add(A1,'كرار عباس','d','m',17);B2=add(A1,'زينب محمد','c','f',5);add(A1,'علي رضا','c','m',2);add(A4,'مصطفى','c','m',4)
    C1=add(B1,'حسين ناصر','c','m',8);add(B1,'أحمد ستار','d','m',11);F1=add(C1,'جواد','c','m',3);G1=add(F1,'ياسر','c','m',2);add(G1,'سادس','c','m',1)
    X1=add(D,'عمار سلمان','d','m',12);add(D,'نور','c','f',4);add(X1,'سجاد','d','m',7)
    # أرباح كل صاحب شجرة
    par={k:v[0] for k,v in E.items()};pct=[5,4,3,2,1]
    for r in(C,D):
        pp={}
        for i,(q,rn) in E.items():
            d=1;z=q
            while z!=r and z in par:z=par[z];d+=1
            if z==r and d<=5:pp[i]=rn*(6*pct[d-1]+15*(6-d))//2
        db['team/'+r]={'l':[],'p':{k:v*2 for k,v in pp.items()},'m':{'k':mk,'n':sum(pp.values()),'c':50,'p':pp}}
    H.keep=True;h=H(p,db);a=h.page('a');a.wait_for_timeout(3000)
    c=h.page('c');c.wait_for_timeout(1200);c.click('[data-nav=acc]');c.wait_for_timeout(400);c.evaluate("document.querySelector('[data-pg=tree]').click()");c.wait_for_timeout(500)
    ck('مربع واحد أول',c.locator('.sqt').count()==1);S(c,'1');c.click('.sqt.me');c.wait_for_timeout(300);ck('المستوى ١',c.locator('.sqg2.l1 .sqt').count()==7,c.locator('.sqt').count());t=c.inner_text('.sqb');ck('اسم البنت يطلع','سارة علي' in t and 'زبونة' not in t and 'أبو حسن الكعبي' in t);ys=c.locator('.sqg2.l1 .sqt').evaluate_all('e=>e.map(x=>Math.round(x.getBoundingClientRect().top))');ck('خمسة بالصف',ys.count(ys[0])==5 and len(set(ys))==2,ys);ck('الكتابة داخل المربع',c.evaluate("[...document.querySelectorAll('.sqg2 .sqt')].every(b=>{const x=b.querySelector('.sqx'),r=x.getBoundingClientRect();return Math.abs(r.width-r.height)<1.5&&[...x.children].every(k=>k.tagName==='EM'||k.getBoundingClientRect().width<=r.width)&&b.querySelector('b').scrollWidth<=b.clientWidth+1})"));S(c,'2')
    for i in(A1,B1,C1,F1):c.click(f'[data-sq$="|{i}"]');c.wait_for_timeout(250)
    ck('خمس مستويات',c.locator('.sqg2').count()==5);ck('السادس ما يطلع','سادس' not in c.inner_text('.sqb') and c.locator(f'[data-sq$="|{G1}"]').is_disabled());S(c,'3');c.click(f'[data-sq$="|{A4}"]');c.wait_for_timeout(250);ck('يبدل الجماعة',c.locator('.sqg2').count()==2 and 'مصطفى' in c.inner_text('.sqb'));c.click(f'[data-sq$="|{A4}"]');c.wait_for_timeout(200);ck('ينغلق الشخص',c.locator('.sqg2').count()==1);c.click('.sqt.me');c.wait_for_timeout(200);ck('ينسد',c.locator('.sqt').count()==1)
    d=h.page('d');d.wait_for_timeout(1000);d.click('[data-nav=acc]');d.wait_for_timeout(300);d.evaluate("document.querySelector('[data-pg=tree]').click()");d.wait_for_timeout(400);d.click('.sqt.me');d.wait_for_timeout(300);ck('السائق شجرته بس',d.locator('.sqg2 .sqt').count()==2 and 'كرار' not in d.inner_text('.sqb'))
    a.evaluate("document.querySelector('[data-sec=tree]').click()");a.wait_for_timeout(900);ck('شجرتين',a.locator('.sqr.two .sqt').count()==2);S(a,'4');a.click('[data-tk=c]');a.wait_for_timeout(300);t=a.inner_text('.sqb');ck('الزبائن وحد','نور' in t or 'سارة' not in t);ck('ماكو سائق كصاحب',a.locator('.sqg2 .sqt').count()==4,a.locator('.sqg2 .sqt').count());a.click(f'[data-sq="a|0|{C}"]');a.wait_for_timeout(300);a.click(f'[data-sq$="|{A1}"]');a.wait_for_timeout(300);ck('الإدارة تشوف الاسم','سارة' in a.inner_text('.sqb'));S(a,'5')
    a.click('[data-tk=d]');a.wait_for_timeout(300);a.click(f'[data-sq="a|0|{D}"]');a.wait_for_timeout(300);ck('السواق وحد','عمار' in a.inner_text('.sqb') and 'حيدر' not in a.inner_text('.sqb'));S(a,'6');ck('عرض',wide(a)<=390 and wide(c)<=390);end()
