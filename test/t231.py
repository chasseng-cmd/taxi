from h import *
import re,base64,os
# قائمة ١/١ المسا: أسماء المدير، «وصلت» بعد الحركة، دقيقتين للسائق، «من» و«إلى»، جدول الحركات والمسح وPDF، حركات الكارت، والخارطة الكبيرة
S='/tmp/p231_';I=lambda k:'u'+ph[k];NEW='991' in str(sum(1 for _ in open(RULES))) or sum(1 for _ in open(RULES))>950
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(500)
def shot(g,n,full=False):
    g.evaluate("document.querySelector('#brg button')?.click()");g.evaluate("document.querySelector('#toast').hidden=true");g.evaluate("f=>{for(const q of['#nav'])if(document.querySelector(q))document.querySelector(q).style.display=f?'none':''}",full);g.wait_for_timeout(600);g.screenshot(path=S+n+'.png',full_page=full);g.evaluate("for(const q of['#nav'])if(document.querySelector(q))document.querySelector(q).style.display=''")
tx=lambda g:g.inner_text('#v')
h2=lambda g:g.locator('#v h2').first.inner_text()
mode=lambda g,k:(g.evaluate("k=>{document.activeElement?.blur();const b=document.createElement('button');b.dataset.mode=k;document.querySelector('#v').append(b);b.click()}",k),g.wait_for_timeout(1800))
def geo(la,lo,acc=10):h.x.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc})
def rws(g):return[[y.strip() for y in r.split('\t')] for r in g.locator('.trt.mv tbody tr[data-mvr]').all_inner_texts()]
def pdf(g,n):
    g.click('[data-pdf=mvt]');g.wait_for_selector('[data-a=shmvt]',timeout=20000);b=g.evaluate("async()=>{const r=await fetch(document.querySelector('.soc[download]').href),a=new Uint8Array(await r.arrayBuffer());let s='';for(const c of a)s+=String.fromCharCode(c);return btoa(s)}");open(S+n+'.pdf','wb').write(base64.b64decode(b));return base64.b64decode(b)
BAD="window.confirm=t=>{window.__c=t;return true}"
with P() as p:
    db=seed(plan=85,tcOn=True,rate={'whN':0});A=I('a');db['drivers/'+I('d2')]['ok']=0
    db['users/'+A].update(name='TK غسان حمزة',cb=4000);db['support/'+A]={'name':'TK غسان حمزة','phone':ph['a'],'role':'c','msgs':[],'at':TS(now()-9e5),'open':False,'seen':True}
    db['drivers/'+A]={**db['drivers/'+I('d')],'name':'TK غسان حمزة','phone':'07705550999'}
    db['dc/33334444']={'u':A,'nm':'TK','r':'c'};db['dc/33335555']={'u':A,'nm':'TK غسان حمزة','r':'d'}
    T=lambda i,**x:{'status':'closed','created':TS(now()-9e7-i*1000),'fare':3000,'from':{'n':'حي السعد','a':'','at':[32.0,44.33]},'to':{'n':'حي الأمير','a':'','at':[32.008,44.364]},'code':'1111','custG':'m','pay':'c','label':'','kind':'s','msgs':[],'tried':[],'paid':'cash',**x}
    db['trips/o1']=T(1,cust=A,custName='أبو زينب',offer='zz',drv={'name':'فلان','car':'','plate':'','phone':'','fem':False,'photo':''});db['trips/o2']=T(2,cust='yy',custName='زبون',offer=A,drv={'name':'أبو جعفر','car':'','plate':'','phone':'','fem':False,'photo':''})
    for k,v in(('c',40000),('m',20000)):db['users/'+I(k)].update(cb=v,bal=900,log=[{'k':now()-8e7,'n':500,'t':'هدية الإدارة'},{'k':now()-7e7,'n':300,'t':'ربح من الدولاب'}])
    db['upin/'+I('g')]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''};db['agents/'+I('g')]={'nm':'محل السلام','ph':ph['g'],'shop':'محل السلام','on':True,'bal':90000,'lx':''}
    for i,(k,u,b) in enumerate((('44444442','c',0),('55555553','',8000))):
        db['tc/'+k]={'ser':'M01-00%d'%(i+1),'k':'g','st':'on','u':I(u) if u else '','np':False,'d':False,'dn':'نور' if u else '','at':TS(now())};db['tcm/'+k]={'bal':b,'lx':''};db['tcp/'+k]={'c':'1357','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    db['tcc/Z1']={'card':'55555553','ser':'M01-002','v':9000,'by':I('g'),'nm':'محل السلام','at':TS(now()-6e6),'k':'ag','cm':0};db['tcx/zz1']={'card':'55555553','ser':'M01-002','drv':I('d'),'dn':'أبو علي','v':1000,'com':0,'st':'paid','m':'p','at':TS(now()-5e6),'u':''}
    db['tcx/zz2']={'card':'44444442','ser':'M01-001','drv':I('d'),'dn':'أبو علي','v':3000,'com':0,'st':'paid','m':'c','at':TS(now()),'u':I('c')};db['tcc/old']={'card':'','ser':'','drv':I('c'),'dn':'نور','v':5000,'cm':0,'by':I('g'),'nm':'محل السلام','at':TS(now()-9e6),'k':'cu'}
    db['ledger/L9']={'uid':I('c'),'name':'نور','k':'adj','f':'cb','n':2000,'by':A,'at':TS(now()-4e6),'w':'شحن كارت M01-001'};db['ledger/L8']={'uid':I('c'),'name':'نور','k':'adj','f':'cb','n':700,'by':A,'at':TS(now()-3e6)}
    h=H(p,db);h.still=True;h.keep=True
    # ===== الأسماء
    a=h.page('a');a.wait_for_timeout(1200);r=a.locator('.mecard .tkr');ck('TK وحدها حمرا وكبيرة والباقي أسود',r.count()==1 and r.inner_text().split()==['TK','غسان','حمزة'] and a.evaluate("()=>{const i=document.querySelector('.mecard .tkr i'),b=i.parentElement,c=getComputedStyle;return c(i).color==='rgb(211, 18, 46)'&&c(b).color==='rgb(17, 17, 17)'&&parseFloat(c(i).fontSize)>parseFloat(c(b).fontSize)*1.3}"),r.inner_text() if r.count() else '');shot(a,'adm')
    sv=lambda n:(go(a,{'pg':'nme'}),a.wait_for_selector('#nmei'),a.fill('#nmei',n),a.click('#nmef .main'),a.wait_for_timeout(1300));nm=lambda D:(D['users/'+A].get('an'),D['drivers/'+A]['name'],D['users/'+A]['name'])
    go(a,{'pg':'nme'});a.wait_for_selector('#nmei');ck('الإدارة: اسمها بس',h2(a)=='اسم الإدارة' and a.locator('.nmf').count()==1 and 'كسائق' not in tx(a) and 'القديم' not in tx(a),tx(a));shot(a,'nme_a')
    sv('غسان العرداوي');D=h.db(a);ck('اسم الإدارة وحده',nm(D)==('غسان العرداوي','TK غسان حمزة','TK غسان حمزة'),nm(D));a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(500);ck('اللوحة: TK تنضاف وحدها',a.inner_text('.mecard .tkr').split()==['TK','غسان','العرداوي'])
    mode(a,'d');go(a,{'pg':'nme'});a.wait_for_selector('#nmei');ck('السائق: اسمه بس',h2(a)=='اسمك كسائق' and a.locator('.nmf').count()==1 and a.locator('.nmf button').count()==1 and 'زبون' not in tx(a).replace('يشوفه الزبون','') and 'القديم' not in tx(a),tx(a));shot(a,'nme_d')
    sv('أبو جعفر');D=h.db(a);ck('اسم السائق وحده',nm(D)==('غسان العرداوي','أبو جعفر','TK غسان حمزة') and D['dc/33335555']['nm']=='أبو جعفر' and D['dc/33334444']['nm']=='TK',(nm(D),toast(a)))
    mode(a,'c');go(a,{'pg':'nme'});a.wait_for_selector('#nmei');ck('الزبون: اسمه بس',h2(a)=='اسمك كزبون' and a.locator('.nmf').count()==1 and 'القديم' not in tx(a),tx(a));shot(a,'nme_c')
    sv('أبو زينب');D=h.db(a);ck('اسم الزبون وحده',nm(D)==('غسان العرداوي','أبو جعفر','أبو زينب') and D['support/'+A]['name']=='أبو زينب' and D['dc/33334444']['nm']=='أبو',(nm(D),toast(a)))
    a.reload();a.wait_for_timeout(1800);mode(a,'a');ck('الإدارة تبقى بعد الفتح','العرداوي' in a.inner_text('.mecard'));mode(a,'c');ck('كزبون يطلع اسم الزبون','أبو زينب' in a.inner_text('#hb'),a.inner_text('#hb'));mode(a,'d');ck('كسائق يطلع اسم السائق','أبو جعفر' in a.inner_text('#hb'),a.inner_text('#hb'));go(a,{'pg':'nme'});a.wait_for_selector('#nmei');ck('والخانة بيها الجديد',a.input_value('#nmei')=='أبو جعفر');mode(a,'a')
    # ===== الكارتات عند الإدارة
    go(a,{'sec':'balk'});a.wait_for_timeout(1500);a.click('[data-cmv="44444442"]');a.wait_for_timeout(1600);X=tx(a);R=rws(a);print(R);ck('كارت مربوط: صاحبه ورصيده وحركاته','صاحبه نور حسين' in X and 'رصيد صاحبه' in X and len(R)==2 and any('شحن من الإدارة' in q[1] and '٢٬٠٠٠' in q for q in R) and any('أجرة' in q[1] and '٣٬٠٠٠' in q for q in R),X[:700]);ck('الشحن القديم ما ينحزر','أكو شحنات قديمة' in X);ck('باقي حد اليوم','٧٬٠٠٠ د.ع من ١٠٬٠٠٠' in X.replace('\xa0',' '),X[:500]);ck('عرض',wide(a)<=390);shot(a,'cmv',True)
    go(a,{'cmv':'55555553'});a.wait_for_timeout(1300);X=tx(a);R=rws(a);ck('كارت بلا صاحب: رصيده وحركاته والرصيد بعد كل حركة','بلا صاحب' in X and len(R)==2 and R[0][-1]=='٨٬٠٠٠' and R[1][-1]=='٩٬٠٠٠',(R,X[:300]))
    # ===== رصيد وتك الزبون عند الإدارة
    go(a,{'bmv':I('c')+'|c'});a.wait_for_timeout(1600);R=rws(a);print(R);B=h.db(a,'users/'+I('c'))['cb'];ck('آخر رصيد بالجدول = الرصيد',int(re.sub(r'\D','',R[0][-1].translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))))==B,R[0]);ck('شحن الكارت بتسلسله','M01-001' in tx(a));n0=len(R)
    a.evaluate(BAD);a.click('[data-mvx=on]');a.wait_for_timeout(200);a.locator('[data-mvr]').nth(0).click();a.locator('[data-mvr]').nth(1).click();ck('صفين محددين','مسح (٢)' in tx(a));shot(a,'sel',True);a.click('[data-mvx=del]');a.wait_for_timeout(400);ck('الإدارة مسحت من قائمتها',len(rws(a))==n0-2 and 'قائمة الإدارة' in a.evaluate('window.__c') and h.db(a,'users/'+I('c'))['cb']==B,a.evaluate('window.__c'))
    b=pdf(a,'bmv');ck('PDF',b[:4]==b'%PDF' and len(b)>20000,len(b));a.click('[data-bmt=k]');a.wait_for_timeout(1200);R=rws(a);print(R);ck('التك عند الإدارة',len(R)==3 and R[0][-1]=='٩٠٠' and 'ربح من الدولاب' in R[0][1] and 'غير مسجل' in R[2][1],R);shot(a,'bmk',True)
    # ===== صاحب الكارت
    c=h.page('c');c.wait_for_timeout(1000);c.evaluate(BAD);go(c,{'pg':'stm'});c.wait_for_timeout(1200);R=rws(c);ck('مسح الإدارة ما أثر على الزبونة',len(R)==n0,(len(R),n0));c.click('[data-mvx=on]');c.click('[data-mvx=all]');c.click('[data-mvx=del]');c.wait_for_timeout(300);ck('مسحت كلها والرصيد نفسه',len(rws(c))==0 and h.db(c,'users/'+I('c'))['cb']==B and 'الرصيد ما تغير' in tx(c),tx(c)[-300:]);c.click('[data-mvx=back]');c.wait_for_timeout(300);ck('ورجعت',len(rws(c))==n0)
    c.locator('[data-mvr]').first.click();ck('التفاصيل تنفتح بضغطة',c.locator('.tdx').count()==1);c.click('[data-mvx=on]');c.locator('[data-mvr]').nth(0).click();c.click('[data-mvx=del]');c.wait_for_timeout(300);shot(c,'stm',True);b=pdf(c,'stm');ck('PDF الزبونة',b[:4]==b'%PDF')
    go(c,{'pg':'pcr'});c.wait_for_timeout(600);c.locator('[data-tz="br:vcd|44444442"]').first.click();c.wait_for_timeout(1800);X=tx(c);R=rws(c);ck('صفحة الكارت: رصيد المحفظة والحد والحركات','رصيد محفظتك' in X and 'باقي من حد اليوم' in X and len(R)==2,(R,X[:400]));ck('عرض',wide(c)<=390);shot(c,'pcv',True)
    go(c,{'pg':'log'});c.wait_for_timeout(900);R=rws(c);ck('سجل التك جدول',len(R)==3 and R[0][-1]=='٩٠٠',R);shot(c,'log',True)
    # ===== الوكيل يشحن الكارت: التسلسل يوصل وياه
    g=h.page('g');g.wait_for_timeout(800);go(g,{'pg':'tag'});g.wait_for_timeout(600);g.click('[data-tz="agc|"]');g.click('[data-tz="agk|k"]');g.wait_for_timeout(300);g.evaluate("document.querySelector('[data-tz=\"agn|\"]')?.click()");g.wait_for_selector('#tznn');g.fill('#tznn','44444442');g.wait_for_selector('#tzdv');g.fill('#tzdv','3000');g.fill('#tzdp','2468');g.click('#tzd .main');g.wait_for_timeout(1500)
    K=[k for k in h.db(g) if k.startswith('tcc/k_M01-001_')];ck('شحنة الكارت بيها تسلسله',len(K)==1 and h.db(g,K[0])['ser']=='' and h.db(g,'users/'+I('c'))['cb']==B+3000,(K,toast(g)));g.close();go(c,{'pg':'stm'});c.wait_for_timeout(1400);ck('وتطلع بالكشف','M01-001' in rws(c)[0][1] and 'شحن من الوكيل' in rws(c)[0][1],rws(c)[0]);go(c,{'pg':'pcv'});c.wait_for_timeout(1300);ck('وبصفحة الكارت',len(rws(c))==3,rws(c));a.close();go(c,{'nav':'home'})
    # ===== الطلب: خارطة كبيرة، من وإلى، دقيقتين
    d=h.page('d');d.wait_for_timeout(600);d.evaluate(BAD);d.click('[data-a=on]');w(d,'متاح');geo(32.0305,44.3655)
    H0=c.evaluate("document.querySelector('#map').offsetHeight");c.select_option('[data-s=to]','حي الزهراء');c.wait_for_timeout(1300);H1=c.evaluate("document.querySelector('#map').offsetHeight");ck('الخارطة كبرت وبيها المنطقة والمسار',H1>H0*1.5 and c.evaluate("document.body.classList.contains('pik')&&!!document.querySelector('#map path')") and 'حي الزهراء' in c.inner_text('.plab') and c.evaluate('scrollY')<5,(H0,H1));shot(c,'pik')
    ck('زر الطلب ظاهر',c.locator('[data-a=order]').is_visible());c.click('[data-a=pikx]');c.wait_for_timeout(300);ck('رجوع يصغرها والوجهة باقية',not c.evaluate("document.body.classList.contains('pik')") and 'حي الزهراء' in tx(c));c.click('[data-a=piko]');c.wait_for_timeout(300)
    c.evaluate("window.__ow=8000");c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');X=tx(d);print(X);ck('بطاقة السائق: من وإلى وقريب منك','من حي الأمير' in X and 'إلى حي الزهراء' in X and 'قريب منك' in X and '٠٫٠' not in X and 'النجف' in X,X);ck('عداد دقيقتين',re.search('باقي حتى تجاوب\n?\s*(٢:٠٠|١:٥)',X) is not None,X);shot(d,'new');Y=tx(c);ck('الزبون: من وإلى والمنطقة','من حي الأمير' in Y and 'إلى حي الزهراء' in Y and 'دقيقتين' in Y and '٣٠' not in Y,Y);shot(c,'srch')
    z=d.evaluate("[...document.querySelectorAll('#map .tcar,#map .spa')].every(e=>{const r=e.getBoundingClientRect(),m=document.querySelector('#map').getBoundingClientRect();return r.top>=m.top&&r.bottom<=m.bottom})");ck('السيارة والزبون داخل الخارطة',z,d.evaluate("[...document.querySelectorAll('#map,#map .tcar,#map .spot')].map(e=>{const r=e.getBoundingClientRect();return [e.className.slice(0,20),r.top|0,r.bottom|0]})"))
    c.wait_for_timeout(8500);k,t=[(k,t) for k,t in h.trips(c).items() if t['status'] in('search','none') and t['cust']==I('c')][0];ck('خلص الوقت: انتقل',t['status']=='none',t['status']);c.evaluate("window.__ow=0")
    c.click('[data-a=again]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=reject]');c.wait_for_timeout(1200);ck('الرفض ينتقل فوراً',h.db(c,k)['status']=='none',h.db(c,k)['status'])
    c.click('[data-a=again]');d.wait_for_selector('[data-a=accept]');c.reload();c.wait_for_timeout(1500);ck('إعادة الفتح ما تبدي الوقت من جديد',c.evaluate("()=>{const o=JSON.parse(localStorage.ofs);return Date.now()-o.at>1200}"))
    # ===== «وصلت»
    d.click('[data-a=accept]');d.wait_for_timeout(1500);X=tx(d);ck('ما تحرك: ماكو زر وصلت',d.locator('[data-step=here]').count()==0 and 'تحرك للزبونة' in X and 'من البداية' in X,X);ck('وخريطة السياقة هم بدونه',d.locator('#nv [data-a=nvs]').count()==0);shot(d,'still');shot(c,'acc')
    geo(32.0505,44.3655);d.wait_for_timeout(1500);X=tx(d);ck('بعيد: يكتب الباقي',d.locator('[data-step=here]').count()==0 and 'باقي ٢٫٢ كم' in X,X[:300]);shot(d,'far');geo(32.0309,44.3655);d.wait_for_timeout(1500);ck('تحرك ووصل: طلع الزر',d.locator('[data-step=here]').count()==1,tx(d)[:300]);shot(d,'near');d.click('[data-step=here]');d.wait_for_timeout(800);q=h.db(d,k);ck('وصل عادي',q['status']=='here' and not q.get('hm'),q.get('hm'));shot(d,'here');shot(c,'here')
    # من البداية يمها: يأكدون
    h.put(d,k,{'status':'acc','hr':None});d.evaluate("localStorage.removeItem('acp')");d.reload();d.wait_for_timeout(1600);ck('بعد إعادة الفتح بدون حركة',d.locator('[data-step=here]').count()==0,tx(d)[:200]);d.evaluate(BAD);d.click('[data-a=arman]');d.wait_for_timeout(900);q=h.db(d,k);ck('آني يمها من البداية: يوصل والزبونة تعرف',q['status']=='here' and (q.get('hm')==True or any('📍 وصلت' in m.get('t','') for m in q['msgs'])),q);print('hm',q.get('hm'),q['msgs'][-1:] )
    if NEW:ck('انسجل للإدارة',any(v.get('k')=='hm' and 'ما تحرك' in v.get('a','') for kk,v in h.db(d).items() if kk.startswith('ev/')))
    # بعيد: ما يعبر بضغطته وحده
    h.put(d,'config/main',{'pin2':False,'pinOn':False});h.put(d,k,{'status':'acc','hr':None,'hm':None,'ak':None});geo(32.0505,44.3655);d.wait_for_timeout(1800);d.evaluate(BAD)
    if not NEW:
        ck('٩١٩: البعيد ما عنده زر',d.locator('[data-a=arman]').count()==0);go(d,{'a':'arman'});d.wait_for_timeout(600);ck('٩١٩: وما يعبر',h.db(d,k)['status']=='acc' and 'بعدك تبعد' in toast(d),(h.db(d,k)['status'],toast(d)))
    else:
        d.click('[data-a=arman]');d.wait_for_timeout(900);ck('البعيد: ينتظر الزبونة',h.db(d,k)['status']=='here' and h.db(d,k)['hm']==True);go(d,{'step':'ride'});d.wait_for_timeout(700);ck('ما تبدي بدون تأكيدها',h.db(d,k)['status']=='here' and 'وصولك أول' in toast(d),(h.db(d,k)['status'],toast(d)));ck('الزبونة تنسأل',c.locator('#arv [data-a=arno]').count()==1);c.click('#arv [data-a=arno]');c.wait_for_timeout(800);ck('لا: ترجع بالطريق',h.db(d,k)['status']=='acc')
        d.click('[data-a=arman]');d.wait_for_timeout(900);c.click('#arv [data-a=ak]');c.wait_for_timeout(600);go(d,{'step':'ride'});d.wait_for_timeout(900);ck('أكدت: تبدي',h.db(d,k)['status']=='ride',(h.db(d,k)['status'],toast(d)))
        ck('الإدارة تشوف بعد السائق',any(v.get('k')=='hm' and 'متر' in v.get('a','') for kk,v in h.db(d).items() if kk.startswith('ev/')))
    ck('نص التفاصيل داخل الكارت',d.evaluate("(()=>{const e=document.querySelector('.tmo>summary');return e?parseFloat(getComputedStyle(e).paddingRight)>=14:true})()"))
    ck('عرض سائق وزبون',wide(d)<=390 and wide(c)<=390)
end()
