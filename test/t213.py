from h import *
import re
# ملاحظة وليد: كل أيقونة تفتح شغلتها بس، وعنوان الصفحة نفس اسم الأيقونة. يضغط كل أيقونة ويقارن
I=lambda k:'u'+ph[k]
# أسماء مختصرة بالشريط الجوه، واسم الشخص، وأزرار تفتح نافذة الموبايل مو صفحة
OKX={('home','الرئيسية'),('home','الطلبات'),('ad','اربحي'),('ad','اربح'),('past','رحلاتي'),('prof','نور حسين'),('prof','أبو علي'),('invite','ارسلي دعوة لصديقتج'),('invite','ارسل دعوة لصديقك'),('glink','اربط حسابك بكوكل'),('pts','استلمها')}
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(350)
JS="""()=>[...document.querySelectorAll('#v button,#v a.btn,#nav button,#hd button,#bar button')].filter(b=>b.offsetParent&&(b.dataset.pg||b.dataset.nav||b.dataset.tpc||/^(br:(go|scn|num|crd|vcd|vc0)|.*)$/.test(b.dataset.tz||'-')&&b.dataset.tz||['support','idea','about','glink','ad','past','log','sos','treat','invite','wheel'].includes(b.dataset.a))).map(b=>({d:{...b.dataset},t:(b.querySelector('b,span>b')?.innerText||b.querySelector('span')?.innerText||b.innerText||b.getAttribute('aria-label')||'').split('\\n')[0].trim()}))"""
n_=lambda t:re.sub(r'[^\w ]','',re.sub(r'\s+',' ',re.sub(r'TK Point','',t))).replace('أ','ا').replace('إ','ا').strip()
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,pays=[{'n':'زين كاش','a':'07705550100'},{'n':'نقداً للإدارة','a':''}]);db['users/'+I('c')].update(bal=9000,cb=9000);db['users/'+I('d')].update(bal=9000)
    for k in'cd':db['upin/'+I(k)]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    h=H(p,db);h.keep=True;bad=[];tot=0
    for role in'cd':
        g=h.page(role);g.wait_for_timeout(900);seen=set()
        for start in [{'nav':'home'},{'nav':'acc'},{'pg':'wal'},{'pg':'chg'},{'pg':'gft'},{'pg':'snd'},{'nav':'rew'},{'pg':'safe'},{'pg':'prof'}]:
            go(g,start);src=g.inner_text('#v h2') if g.locator('#v h2').count() else '';l=g.evaluate(JS)
            for b in l:
                key=(json.dumps(b['d'],sort_keys=True),b['t'])
                if key in seen or not b['t'] or b['d'].get('tz','').startswith(('br:lk','br:pau','br:giv')):continue
                seen.add(key);go(g,start);go(g,b['d']);g.wait_for_timeout(500);t=g.inner_text('#v h2') if g.locator('#v h2').count() else '(ماكو)'
                if g.locator('#sr').count():t='بحث';g.evaluate("document.querySelector('#sr')?.remove()")
                tot+=1
                if n_(t)!=n_(b['t']) and ((w:=b['d'].get('pg') or b['d'].get('tz') or b['d'].get('a') or b['d'].get('nav') or b['d'].get('tpc')),b['t']) not in OKX:bad.append((role,src,b['t'],t,w))
        g.close()
    for x in bad:print('≠',x)
    print('أيقونات:',tot);ck('كل أيقونة عنوانها نفس اسمها',not bad,len(bad));end()
