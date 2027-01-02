import h as HM
from h import *
# رحلة مدفوعة من المحفظة وما صارت: المدير يرجع أجرتها للزبون وينسحب من السائق وترجع النسبة. النقدية تبقى نسبتها بس، وفحص الأرصدة يبقى مطابق
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(700)
BAD="window.confirm=t=>{window.__c=t;return true}"
with P() as p:
    db=seed(plan=85,tcOn=True,rate={'whN':0});C,D=I('c'),I('d')
    db['users/'+C].update(cb=10000,cd=500,bal=300);db['users/'+D].update(bal=100);db['drivers/'+D]['cr']=6000
    O=lambda i,**x:{'status':'done','created':TS(now()-9e5-i*1000),'fare':5000,'com':15,'comp':False,'cust':C,'custName':'نور حسين','custG':'f','offer':D,'drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':''},'from':{'n':'الكوفة','a':'','at':[32.0305,44.3655]},'to':{'n':'حي الكرامة','a':'','at':[32.0,44.33]},'dloc':[32.0305,44.3655,0],'code':'1111','pay':'w','paid':'ok','label':'','kind':'s','msgs':[],'tried':[],'rate':0,'gm':0,'rm':6500,'rw':'end','cp':750,'cg':True,**x}
    db['trips/p1']=O(1,wl=5000,wc=500);db['trips/p2']=O(2,wl=4000,disc=1000);db['trips/p3']=O(3,pay='c',paid='cash');db['trips/p4']=O(4)
    db['tcx/p4']={'u':C,'drv':D,'dn':'أبو علي','v':5000,'com':0,'st':'paid','m':'p','ser':'tk','card':'','at':TS(now()-8e5)}
    h=H(p,db);h.still=True;h.keep=True;a=h.page('a');a.evaluate(BAD);a.wait_for_timeout(1500);u=lambda k:h.db(a,'users/'+I(k));dr=lambda:h.db(a,'drivers/'+D)
    go(a,{'sec':'secu'});go(a,{'a':'audit'});a.wait_for_timeout(1500);ck('نقطة المقارنة',bool(h.db(a,'audit/base')))
    go(a,{'sec':'wait'});a.wait_for_timeout(1200);X=tx(a);ck('المدفوعة إلها زر ترجيع الأجرة',a.locator('[data-tbk]').count()==3 and 'ما صارت، رجّع ٥٬٠٠٠' in X,X[:700]);ck('النقدية نسبتها بس',a.locator('[data-cpb]').count()==1 and a.locator('[data-cpb=p3]').count()==1);ck('كلام السواق الجدد واضح','ماكو شي ينتظر' not in X and ('ماكو سائق جديد' in X or a.locator('[data-ok]').count()>0),X)
    a.screenshot(path='/tmp/p234.png')
    a.click('[data-tbk=p1]');a.wait_for_timeout(1500);q=h.db(a,'trips/p1');x=u('c');ck('رجعت من وين ما انخصمت',x['cb']==14500 and x['cd']==1000 and x['bal']==300,x);ck('السائق: تنسحب الأجرة وترجع النسبة',dr()['cr']==1750,dr()['cr']);ck('الرحلة ملغية',q['status']=='cancel' and q['cpb'] and q['paid']=='back',q)
    ck('خبر للاثنين',h.db(a,'support/'+C)['msgs'][-1]['t'].startswith('💰') and 'انسحبت' in h.db(a,'support/'+D)['msgs'][-1]['t'])
    a.click('[data-tbk=p2]');a.wait_for_timeout(1500);x=u('c');ck('التك ترجع تك والرصيد رصيد',x['cb']==18500 and x['bal']==1300,x);ck('يصير عليه: ينبه المدير قبل',dr()['cr']==-2500 and 'ما يكفي' in a.evaluate('window.__c') and 'رصيدك ناقص' in h.db(a,'support/'+D)['msgs'][-1]['t'],(dr()['cr'],a.evaluate('window.__c')))
    a.click('[data-tbk=p4]');a.wait_for_timeout(1500);ck('مدفوعة بعد الرحلة بالتك',u('c')['bal']==6300 and dr()['cr']==-6750,(u('c')['bal'],dr()['cr']))
    go(a,{'tbk':'p1'});a.wait_for_timeout(700);ck('مرتين ما ترجع',u('c')['bal']==6300 and dr()['cr']==-6750)
    a.click('[data-cpb=p3]');a.wait_for_timeout(1500);ck('النقدية: النسبة بس',dr()['cr']==-6000 and h.db(a,'trips/p3')['status']=='done',dr()['cr'])
    go(a,{'sec':'secu'});go(a,{'a':'audit'});a.wait_for_timeout(1500);X=tx(a);ck('فحص الأرصدة مطابق','ما يطابق' not in X and 'كل الأرصدة مطابقة' in X,X[:900])
    for k,z in(('c',('رجعت أجرة','+')),('d',('انسحبت أجرة','رجعت نسبة'))):
        g=h.page(k);g.wait_for_timeout(1300);go(g,{'pg':'mov'});g.wait_for_timeout(1500);X=tx(g);ck('الحركة مكتوبة عند '+k,z[0] in X and (k=='c' or z[1] in X) and '270' not in X,X[:900]);g.screenshot(path='/tmp/p234'+k+'.png',full_page=True)
HM.end()
