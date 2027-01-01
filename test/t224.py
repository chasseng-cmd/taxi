from h import *
# «كلها عربي»: كل مبلغ بكل الصفحات بالعربي، ورقم المحفظة والباركود بس 123
NOT="""()=>{const o=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||!e.offsetParent||/^(SCRIPT|STYLE)$/.test(e.tagName)||!/\\d/.test(n.data))continue;const ar=getComputedStyle(e).fontFamily.startsWith('TKD'),mix=/[A-Za-z].*\\d|\\d.*[A-Za-z]/.test(n.data);if(!ar&&!(e.closest('.lt')))o.push(n.data.trim().slice(0,50));if(ar&&mix&&e.closest('bdi'))o.push('خليط '+n.data.slice(0,40))}
for(const i of document.querySelectorAll('input'))if(i.offsetParent&&!i.matches('.lt')&&i.type!=='password'&&!getComputedStyle(i).fontFamily.startsWith('TKD'))o.push('خانة '+(i.id||i.type));return o}"""
S='/tmp/p224_';I=lambda k:'u'+ph[k]
LT="()=>[...document.querySelectorAll('.lt')].filter(e=>e.offsetParent&&e.tagName!=='INPUT').map(e=>e.textContent.trim()).filter(t=>/\\d,\\d{3}|^[+−-]?\\d{1,3}$|د\\.ع|تك/.test(t))"
EN="()=>{const o=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(e?.offsetParent&&!/^(SCRIPT|STYLE|OPTION)$/.test(e.tagName)&&/\\d,\\d{3}/.test(n.data)&&!getComputedStyle(e).fontFamily.startsWith('TKD'))o.push(n.data.trim().slice(0,40))}return o}"
def look(g,n):
    g.wait_for_timeout(150);x=g.evaluate(NOT)+g.evaluate(LT)+g.evaluate(EN);ck(n,not x and wide(g)<=390,(x[:6],wide(g)))
with P() as p:
    n=now();db=seed(plan=85,tcOn=True,cards=True,crOn=True,cbOn=True,wa='07800000000',pays=[{'n':'زين كاش','a':'07800000000'}])
    db['drivers/'+I('d')].update(cr=51250);db['users/'+I('c')].update(cb=29000,bal=12500);db['agents/'+I('c')]={'nm':'وكيل','ph':ph['c'],'shop':'محل','on':True,'bal':50000,'lx':''}
    for k,q in(('c','12345678'),('d','90817263')):db['dc/'+q]={'u':I(k),'nm':'نور' if k=='c' else 'أبو علي','r':k};db['upin/'+I(k)]={'c':'5678','n':0,'g':'','by':'','at':TS(1),'tr':''}
    for k in'cd':
        for i,(a,w,v,f) in enumerate((('top','بطريقة «زين كاش»',10000,'cb' if k=='c' else 'cr'),('wd','عمولة 500: زين كاش: 07800000000',-5000,'cb' if k=='c' else 'cr'),('pt','من رحلة',250,'bal'))):db['ledger/L%s%d'%(k,i)]={'uid':I(k),'name':'نور','k':a,'w':w,'n':v,'f':f,'by':'','at':TS(n-i*60000)}
    h=H(p,db);h.keep=True
    for k,num in(('c','12345678'),('d','90817263')):
        g=h.page(k);g.wait_for_timeout(700);look(g,k+' الرئيسية');seen=set();todo=[()]
        def nav(path):
            g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(250)
            for q in path:
                e=g.locator(f'#v [data-pg="{q}"]')
                if not e.count():return False
                e.first.evaluate('x=>x.click()');g.wait_for_timeout(450)
            return True
        while todo:
            q=todo.pop(0)
            if not nav(q):continue
            look(g,k+' صفحة '+('/'.join(q) or 'حسابي'))
            if q==('wal',):ck(k+' رقم المحفظة 123',num in g.inner_text('#v') and g.evaluate("t=>[...document.querySelectorAll('#v .lt')].some(e=>e.textContent.replace(/ /g,'')===t)",num),g.inner_text('#v')[:200]);g.screenshot(path=S+k+'wal.png')
            if len(q)<2:
                for z in g.eval_on_selector_all('#v [data-pg]','l=>l.map(x=>x.dataset.pg)'):
                    if z not in seen and z not in('out','acc'):seen.add(z);todo.append(q+(z,))
        print(k,sorted(seen))
    a=h.page('a');a.wait_for_timeout(700);look(a,'الإدارة')
    for z in a.eval_on_selector_all('#v [data-sec]','l=>[...new Set(l.map(x=>x.dataset.sec))]'):
        a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(250);a.locator(f'#v [data-sec="{z}"]').first.evaluate('x=>x.click()');a.wait_for_timeout(900);look(a,'إدارة '+z)
end()
