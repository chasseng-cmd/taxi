from h import *
# المحفظة: فاصل واضح بين الرصيد والتك وكارت مشوار، ومبلغ الكارت المثبت يطلع ويه الرصيد والتك
S='/tmp/p237_';I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
def go(g,d):g.evaluate("d=>{document.activeElement?.blur();document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(700)
def shot(g,n,full=True):g.evaluate("f=>{document.querySelector('#nav').style.display=f?'none':''}",full);g.evaluate("document.querySelector('#zz')?.remove()");g.screenshot(path=S+n+'.png',full_page=full);g.evaluate("document.querySelector('#nav').style.display=''")
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True)
    for k,b,cb in(('c',333,12000),('m',0,0)):db['users/'+I(k)].update(bal=b,cb=cb)
    db['drivers/'+I('d')].update(cr=9999750);db['users/'+I('d')].update(bal=1234567)
    for i,(n,u,b,d) in enumerate((('44444442','c',0,False),('55555553','d',1999750,True))):
        db['tc/'+n]={'ser':'M01-00%d'%(i+1),'k':'g','st':'on','u':I(u),'np':False,'d':d,'dn':'x','at':TS(now())};db['tcm/'+n]={'bal':b,'lx':''};db['tcp/'+n]={'c':'1357','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);h.keep=True;c=h.page('c');m=h.page('m');d=h.page('d');c.wait_for_timeout(1500)
    SEC=lambda g:[x.strip() for x in g.locator('#v .wsp').all_inner_texts()]
    for g,n in((c,'c'),(m,'m'),(d,'d')):
        g.click('[data-nav=acc]');g.wait_for_timeout(900);v=g.inner_text('.wlc');k=g.locator('.wlc2>span').count();ck(n+' محفظتي: عدد الأرقام',k==(2 if n=='m' else 3),v)
        if n=='c':ck('كارت بدون مبلغ: يدفع من رصيدك','من رصيدك' in v,v)
        if n=='d':ck('مبلغ الكارت بالأرقام العربية','١٬٩٩٩٬٧٥٠' in v and '٩٬٩٩٩٬٧٥٠' in v and '١٬٢٣٤٬٥٦٧' in v,v)
        for w in(390,320):
            g.set_viewport_size({'width':w,'height':844});g.wait_for_timeout(300);o=g.evaluate("()=>[...document.querySelectorAll('.wlc2>span')].map(e=>e.scrollWidth-e.clientWidth)");ck(f'{n} يكفي بعرض {w}',max(o)<=1 and wide(g)<=w,(o,wide(g)))
            if w==320 and n=='d':shot(g,'d320',False)
        g.set_viewport_size({'width':390,'height':844});shot(g,'hub_'+n,False)
        go(g,{'pg':'wal'});g.wait_for_timeout(600);ck(n+' ثلاث أقسام بفواصل',SEC(g)==['الرصيد','التك','كارت مشوار'],SEC(g));v=tx(g)
        if n=='m':ck('مو مثبت: زر بعرض القسم',g.locator('.kno').count()==1 and g.locator('.kno').bounding_box()['width']>320 and 'بعده ما مثبت' in v,v[-300:]);
        else:ck(n+' مثبت: مبلغه ومنين يدفع',g.locator('.kcd').count()==1 and ('من رصيدك' if n=='c' else '١٬٩٩٩٬٧٥٠') in g.inner_text('.kcd').replace('\xa0',' ') and g.locator('[data-tz^="br:mvc|"]').count()==(0 if n=='c' else 1),g.inner_text('.kcd'))
        ck(n+' عرض المحفظة',wide(g)<=390);shot(g,'wal_'+n)
        if n=='m':g.click('.kno');g.wait_for_timeout(400);ck('يفتح التثبيت','ثبت كارت' in tx(g),tx(g)[:200])
        else:g.click('#v [data-tz^="br:vcd|"]');g.wait_for_timeout(900);ck(n+' الباركود ينفتح','كارت مشوار دائم' in tx(g),tx(g)[:200])
    end()
