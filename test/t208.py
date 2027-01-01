# مثل استعمال الناس: ضغطتين ورا بعض، نت ضعيف ومقطوع، رجوع وفتح من جديد، وكل رصيد قبل وبعد
from h import *
S='/tmp/p208_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.activeElement?.blur();const b=document.createElement('button');Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click();b.remove()}",a);g.wait_for_timeout(700)
def net(g,**k):g.evaluate("k=>{for(const x in k)k[x]?localStorage[x]=k[x]:delete localStorage[x]}",k)
def two(g,sel,n=2,gap=60):g.evaluate("([s,n,w])=>new Promise(async r=>{for(let i=0;i<n;i++){document.querySelector(s)?.click();await new Promise(q=>setTimeout(q,w))}r()})",[sel,n,gap])
B=lambda g:{k:sum(h.db(g,'users/'+I(k)).get(f,0) for f in('cb','cd')) for k in('c','m')}|{k:h.db(g,'drivers/'+I(k))['cr'] for k in('d','d2')}|{k+'t':h.db(g,'users/'+I(k)).get('bal',0) for k in('c','m','d')}
with P() as p:
    db=seed(plan=85,cards=True,r10=1);db['users/'+I('c')].update(cb=20000,bal=8000);db['users/'+I('m')].update(cb=3000,bal=0)
    for k in('c','m','d'):db['upin/'+I(k)]={'c':'7391','n':0,'g':'','by':'','at':TS(now()-9e8),'tr':''}
    db['dc/22223333']={'u':I('m'),'nm':'مهند','r':'c'};db['dc/44445555']={'u':I('d'),'nm':'أبو علي','r':'d'}
    h=H(p,db);c=h.page('c');a=h.page('a');d=h.page('d');b0=B(c)
    # السحب: ضغطات هواي ونت بطيء
    go(c,{'pg':'wd'});c.wait_for_timeout(600);c.fill('#wdn','5000');c.fill('#wda','07701112233');net(c,netms='700');two(c,'#wdf .main',4,150);c.wait_for_timeout(2500);net(c,netms='');M=lambda g:h.db(g,'support/'+I('c'))['msgs'];ck('طلب سحب واحد',len(M(c))==1,M(c))
    c.reload();c.wait_for_selector('#v h2,#v .main');c.wait_for_timeout(900);go(c,{'pg':'wd'});c.wait_for_timeout(600);ck('بعد الفتح من جديد: الطلب معروض وما يتكرر','طلب سحب' in c.inner_text('#v') and c.locator('#wdf').count()==0);ck('الرصيد ما انمس قبل الدفع',B(c)==b0,(b0,B(c)))
    # الإدارة تدفع السحب، ضغطتين
    go(a,{'sec':'crq'});a.wait_for_timeout(800);s='[data-wdok]';ck('الإدارة تشوف السحب',a.locator(s).count()==1,a.inner_text('#v')[:300]);net(a,netms='500');two(a,s,3,200);a.wait_for_timeout(3500);net(a,netms='');b1=B(a);ck('انخصم مرة وحدة',b1['c']==b0['c']-5000 and {k:v for k,v in b1.items() if k!='c'}=={k:v for k,v in b0.items() if k!='c'},(b0,b1,toast(a)))
    # طلب شحن: ضغطتين، والإدارة تضيف ضغطتين
    go(c,{'pg':'top'});c.wait_for_timeout(600)
    if c.locator('[data-tpm]').count():c.locator('[data-tpm]').first.click();c.wait_for_timeout(300)
    n0=len(M(c));c.fill('#crn','10000');btn=c.evaluate("()=>{const b=[...document.querySelectorAll('#v button')].find(b=>/وصل|حوّلت|حولت|إرسال|أرسل/.test(b.innerText)&&!b.dataset.copy);return b?JSON.stringify({...b.dataset})+'|'+(b.form?.id||'')+'|'+b.innerText:null}");print('زر الشحن',btn)
    c.evaluate("()=>{const b=[...document.querySelectorAll('#v button')].find(b=>/وصل|حوّلت|حولت|إرسال|أرسل/.test(b.innerText)&&!b.dataset.copy);b.id='zq'}");net(c,netms='500');two(c,'#zq',3,120);c.wait_for_timeout(2500);net(c,netms='');ck('طلب شحن واحد',len([m for m in M(c)[n0:] if m['t'].startswith('🔋')])==1,M(c)[n0:])
    go(a,{'sec':'crq'});a.wait_for_timeout(800);net(a,netms='500');two(a,'[data-crok]',3,200);a.wait_for_timeout(3500);net(a,netms='');b2=B(a);ck('انضاف مرة وحدة',b2['c']==b1['c']+10000 and sum(b2.values())==sum(b1.values())+10000,(b1,b2,toast(a)))
    # تحويل لشخص: ضغطتين، ونت مقطوع بنص الدفع، وانقطاع بعد ما وصلت
    def send(v,pre=None,clicks=1):
        go(c,{'tz':'br:go|pay2'});c.wait_for_timeout(500);c.fill('#brcn','22223333');c.click('#brc button:not([type])');c.wait_for_timeout(900);c.fill('#brsv',v);c.click('#brs .main');c.wait_for_timeout(500);c.fill('#brpp','٧٣٩١'); 
        if pre:net(c,**pre)
        two(c,'#brp .main',clicks,150);c.wait_for_timeout(2600)
    send('2000',{'netms':'500'},3);net(c,netms='');b3=B(c);ck('التحويل مرة وحدة',b3['c']==b2['c']-2000 and b3['m']==b2['m']+2000,(b2,b3,toast(c)));ck('المجموع ثابت',sum(b3.values())==sum(b2.values()))
    send('1000',{'netoff':'1'});c.wait_for_timeout(10500);t=toast(c);b4=B(c);ck('مقطوع: ما انخصم شي',b4==b3,(b3,b4));ck('مقطوع: ينگالله',t!='' and 'تم' not in t,t);c.screenshot(path=S+'off.png');net(c,netoff='');c.wait_for_timeout(2500);b4=B(c);ck('رجع النت: ما صار شي وحده',b4==b3,(b3,b4))
    if c.locator('#brpp').count():c.fill('#brpp','7391');c.click('#brp .main');c.wait_for_timeout(1800)
    b5=B(c);ck('إعادة المحاولة تنجح مرة وحدة',b5['c']==b3['c']-1000 and b5['m']==b3['m']+1000,(b3,b5,toast(c)))
    send('1000',{'netlost':'1'});t=toast(c);b6=B(c);ck('انقطع بعد ما وصل: انخصم مرة',b6['c']==b5['c']-1000,(b5,b6,t));c.screenshot(path=S+'lost.png')
    if c.locator('#brpp').count():c.fill('#brpp','7391');c.click('#brp .main');c.wait_for_timeout(1800)
    b7=B(c);ck('يضغط مرة ثانية: ما ينخصم مرتين',b7==b6,(b6,b7,toast(c)))
    ck('السائق والإدارة ما تأثروا',b7['d']==b0['d'] and b7['d2']==b0['d2']);end()
