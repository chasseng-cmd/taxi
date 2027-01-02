# الخانات: اللي ينكتب ما ينمسح من توصل تحديثات، كل طريقة سحب إلها رقمها، ✕ تمسح
from h import *
import re
S='/tmp/p205_';I=lambda k:'u'+ph[k]
s=(open(APP+'app.js',encoding='utf8').read()+open(APP+'admin.js',encoding='utf8').read());i=s.find(' wal:()=>walPg()');j=s.rfind('\nconst ',0,i);k=s.find('function goPg(',i)
PG=sorted(set(re.findall(r"[,{\n ]([a-zA-Z0-9]{2,6}):\(\)=>",s[j:k]))|{'acc','prof','wd','wal','pts','card','idea'})
def go(g,a):g.evaluate("a=>{document.activeElement?.blur();document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click();b.remove()}",a);g.wait_for_timeout(450)
n=[0]
def bump(o,k='users/'):  # تحديث يوصل من مكان ثاني لكل الصفحات
    n[0]+=1;d=h.db(o)
    for q in('u'+ph['c'],'u'+ph['d'],'u'+ph['a'],'u'+ph['m']):
        if 'users/'+q in d:h.put(o,'users/'+q,{'lastx':n[0]})
        if 'drivers/'+q in d:h.put(o,'drivers/'+q,{'zz':n[0]})
    h.put(o,'config/main',{'zz':n[0]});o.wait_for_timeout(120)
def slow(g,sel,t,o,every=3):
    g.click(sel)
    for i,ch in enumerate(t):
        g.keyboard.type(ch);g.wait_for_timeout(60)
        if i%every==every-1:bump(o)
FLD="""()=>[...document.querySelectorAll('#v input[id],#v textarea[id]')].filter(e=>['text','tel','number','search','password','textarea'].includes(e.type)&&!e.disabled&&e.offsetParent&&!['uq','bsq','pq'].includes(e.id)).map(e=>e.id)"""
with P() as p:
    db=seed(plan=85,cards=True,pays=[{'n':'زين كاش','a':'07700000000'},{'n':'آسيا حوالة','a':'','on':False},{'n':'فاست باي','a':'','on':False}]);db['users/'+I('c')].update(cb=20000,bal=20000,wallet='سوبر كي: 7711223344');db['drivers/'+I('d')]['cr']=40000
    h=H(p,db);o=h.page('m');a=h.page('a');c=h.page('c');d=h.page('d')
    # الإدارة: طرق الدفع
    go(a,{'sec':'pay'});slow(a,'#pya1','07712345678',o);ck('ينكتب والتحديثات توصل',a.input_value('#pya1')=='07712345678',a.input_value('#pya1'))
    a.evaluate("document.activeElement.blur()");a.wait_for_timeout(900);bump(o);a.wait_for_timeout(700);ck('بعد غلق الكيبورد باقي',a.input_value('#pya1')=='07712345678',a.input_value('#pya1'));a.screenshot(path=S+'pay1.png')
    a.fill('#pya2','FAST55');a.wait_for_timeout(200);a.click('[data-payt="1"]');a.wait_for_timeout(900);y=h.db(a,'config/main')['pays'];ck('تفعلت برقمها',y[1].get('on') is True and y[1]['a']=='07712345678',y);ck('خانة ثانية ما انمسحت',a.input_value('#pya2')=='FAST55',a.input_value('#pya2'))
    a.click('[data-pyq="ناس والت"]');a.wait_for_timeout(100);slow(a,'#pya','07755555555',o);a.evaluate("document.activeElement.blur()");a.wait_for_timeout(900);ck('خانات الإضافة باقية',a.input_value('#pyn')=='ناس والت' and a.input_value('#pya')=='07755555555',(a.input_value('#pyn'),a.input_value('#pya')))
    a.click('#payf .gold');a.wait_for_timeout(1300);y=h.db(a,'config/main')['pays'];ck('انضافت الطريقة',any(q['n']=='ناس والت' and q['a']=='07755555555' for q in y),y);ck('الخانات فرغت بعد الحفظ',a.input_value('#pyn')=='' and a.input_value('#pya')=='',(a.input_value('#pyn'),a.input_value('#pya')));a.screenshot(path=S+'pay2.png')
    a.fill('#pya','123');a.click('[data-clr=pya]');ck('✕ تمسح',a.input_value('#pya')=='')
    # الزبونة: السحب
    go(c,{'pg':'wd'});c.wait_for_timeout(500);ck('زين كاش مختارة: ما يطلع رقم السوبر كي',c.input_value('#wda')=='',c.input_value('#wda'));c.click('[data-wdm=m]');c.wait_for_timeout(400);ck('الماستر: حسابه المحفوظ رقم بس',c.input_value('#wda')=='7711223344',c.input_value('#wda'));c.locator('#wda').scroll_into_view_if_needed();c.screenshot(path=S+'wd1.png')
    c.click('[data-wdm=z]');c.wait_for_timeout(300);ck('زين كاش: فارغة، مو رقم السوبر كي',c.input_value('#wda')=='',c.input_value('#wda'));slow(c,'#wda','07701112233',o);ck('ما يرجع القديم',c.input_value('#wda')=='07701112233',c.input_value('#wda'))
    c.click('[data-wdm=m]');c.wait_for_timeout(300);ck('الماستر رقمه',c.input_value('#wda')=='7711223344',c.input_value('#wda'));c.click('[data-clr=wda]');c.wait_for_timeout(100);bump(o);c.evaluate("document.activeElement.blur()");c.wait_for_timeout(900);bump(o);ck('الممسوح يبقى ممسوح',c.input_value('#wda')=='',c.input_value('#wda'))
    slow(c,'#wda','9988776655',o);c.click('[data-wdm=z]');c.wait_for_timeout(300);ck('زين باقي',c.input_value('#wda')=='07701112233');c.click('[data-wdm=m]');c.wait_for_timeout(300);ck('السوبر كي يثبت',c.input_value('#wda')=='9988776655');c.fill('#wdn','5000');c.locator('#wda').scroll_into_view_if_needed();c.screenshot(path=S+'wd2.png')
    c.click('#wdf .main');c.wait_for_timeout(900);m=h.db(c,'support/'+I('c'))['msgs'][-1]['t'];ck('الطلب بالرقم الجديد',m=='💸 سحب 5000 دينار. الحساب: ماستر 9988776655',m)
    # السائق: حسابات الاستلام
    go(d,{'pg':'prof'});
    pg=next((q for q in ['top']+PG if (go(d,{'pg':q}),d.locator('#wal').count())[1]),None);ck('صفحة حسابات السائق',pg,pg);slow(d,'#wal','07708889999',o);d.select_option('#waln','آسيا حوالة');d.evaluate("document.activeElement.blur()");d.wait_for_timeout(900);bump(o);ck('حساب السائق باقي',d.input_value('#wal')=='07708889999' and d.input_value('#waln')=='آسيا حوالة',(d.input_value('#wal'),d.input_value('#waln')));d.click('#walf .gold');d.wait_for_timeout(900);ck('انحفظ وفرغت',d.input_value('#wal')=='' and '07708889999' in h.db(d,'drivers/'+I('d'))['payTo'],h.db(d,'drivers/'+I('d'))['payTo'])
    # كل الخانات بكل الصفحات: نكتب، يوصل تحديث، ولا وحدة تنمسح
    SEC=sorted(set(re.findall(r'data-sec="([a-z0-9]+)"',s)))
    for nm,g,L in(('الزبونة',c,[{'pg':x} for x in PG]),('السائق',d,[{'pg':x} for x in PG]),('الإدارة',a,[{'sec':x} for x in SEC])):
        bad=[];N=0
        for q in L:
            try:go(g,q)
            except Exception:continue
            f=g.evaluate(FLD)
            if not f:continue
            V={}
            for e in f:
                v='7'+str(len(V)+1)+'00'
                try:g.fill('#'+e,v,timeout=800);V[e]=g.input_value('#'+e)
                except Exception:pass
            g.evaluate("document.activeElement?.blur()");g.wait_for_timeout(700);g.evaluate("()=>new Promise(r=>setTimeout(r,2600))") if not N else None;bump(o);g.wait_for_timeout(500)
            for e,v in V.items():
                N+=1
                if not g.locator('#'+e).count() or g.input_value('#'+e)!=v:bad.append((str(q),e,v,g.input_value('#'+e) if g.locator('#'+e).count() else None))
        ck(f'{nm}: ولا خانة انمسحت من {N}',N>3 and not bad,bad)
    end()
