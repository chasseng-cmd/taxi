from h import *
with P() as p:
    db=seed();q=H(p,db);st=q.x.storage_state();q.x=q.b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,permissions=['geolocation'],geolocation={'latitude':32.0305,'longitude':44.3655},storage_state=st);q.x.route('**/*',serve)
    ok=bad=0
    def T(n,c):
        global ok,bad
        ok+=bool(c);bad+=not c;print('✓' if c else '✗',n)
    for k in 'cd':
        g=q.page(k);g.wait_for_timeout(1500);C=q.x.new_cdp_session(g)
        def sw(dy,y=400,X=230):
            C.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':X,'y':y}]})
            for i in range(1,13):C.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':X,'y':y+dy*i/12}]});g.wait_for_timeout(16)
            C.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(400)
        print(g.evaluate("(()=>{const e=document.elementFromPoint(230,400);return e.className+' '+e.closest('#ui,#map')?.id+' '+getComputedStyle(document.getElementById('map')).touchAction})()"));b=g.evaluate("document.getElementById('map').getBoundingClientRect().toJSON()");print(k,b['top'],b['height'],g.evaluate("document.documentElement.scrollHeight"))
        g.evaluate("window.Lm=null");g.screenshot(path=f'/tmp/wm/m{k}.png')
        P0="document.querySelector('.leaflet-map-pane').style.transform"
        m0=g.evaluate(P0);sw(-200);T(k+' الإصبع على الخارطة يحرك الصفحة',g.evaluate('scrollY')>60);T(k+' الخارطة ثابتة',g.evaluate(P0)==m0)
        g.evaluate('scrollTo(0,0)');g.wait_for_timeout(200);g.tap('.mvb');g.wait_for_timeout(100);sw(-60);T(k+' بعد الزر تتحرك الخارطة',g.evaluate(P0)!=m0);T(k+' الصفحة ثابتة',g.evaluate('scrollY')<5)
        g.tap('.mvb');g.wait_for_timeout(100);sw(-150);T(k+' بعد «ثبّت» ترجع الصفحة',g.evaluate('scrollY')>40)
    print('ناجح',ok,'فاشل',bad)
