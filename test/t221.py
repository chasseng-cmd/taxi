from h import *
# محافظات العراق: كل محافظة بمناطقها، المحافظة حسب مكان الموبايل، والوجهة البعيدة ما ينطيها سعر غلط
S='/tmp/p221_';I=lambda k:'u'+ph[k]
Q=lambda g:g.inner_text('#qr')
def op(g,k='to'):g.click(f'[data-qk={k}]');g.wait_for_selector('#pq');g.wait_for_timeout(500)
def cl(g):
    if g.locator('[data-a=qclr]').count():g.click('[data-a=qclr]');g.wait_for_timeout(400)
def gv(g,n):g.select_option('#v [data-gv]',n);g.wait_for_timeout(350)
tx=lambda g:g.inner_text('#v')
def sd():
    d=seed(plan=85);d['config/main']['gvs']={g['n']:True for g in json.load(open(APP+'geo.json',encoding='utf8'))};return d
with P() as p:
    h=H(p,sd());h.nosel=True;h.ask=True;m=h.page('m');m.wait_for_timeout(1500)
    ck('بالنجف يفتح على النجف',m.eval_on_selector('#v [data-gv]','e=>e.value')=='النجف');op(m);ck('مناطق النجف بالقائمة','مناطق النجف' in Q(m) and 'حي السعد' in Q(m) and 'المناذرة' in Q(m),Q(m)[:300]);m.screenshot(path=S+'najaf.png');m.locator('#qr .gar button',has_text='حي السعد').first.click();m.wait_for_timeout(1200);ck('ضغطة على الحي تنطي السعر','٣٬٠٠٠' in tx(m),tx(m)[:500])
    cl(m);op(m);m.locator('#qr .gar button',has_text='حي القادسية').first.click();m.wait_for_timeout(1200);L=m.evaluate("Object.entries(localStorage).filter(([k,v])=>v.includes('حي القادسية')&&v.startsWith('[')).map(x=>JSON.parse(x[1])[0])");ck('حي القادسية بالنجف مو بناحية القادسية',L and L[0]['n']=='حي القادسية' and L[0]['p'][0]>31.9,L)
    # كل محافظة إلها قائمة
    cl(m);op(m);G=m.eval_on_selector_all('#sr [data-gv] option','l=>l.map(x=>x.value)');n0={}
    for g in G:
        m.select_option('#sr [data-gv]',g);m.wait_for_timeout(180);n0[g]=m.locator('#qr .gar button').count()
    ck('١٩ محافظة، وكل وحدة بيها مناطق',len(G)==19 and all(v>=3 for v in n0.values()),n0);m.select_option('#sr [data-gv]','بابل');m.wait_for_timeout(300);m.screenshot(path=S+'babil.png')
    # الحلة: ماكو سعر ثابت بيها، ينحسب بالمسافة لو يگول
    NOM['sub']='حي الحسين';m.locator('#qr .gar button',has_text='الحلة').first.click();m.wait_for_timeout(1500);v=tx(m);ck('الحلة ما تاخذ سعر النجف','٣٬٠٠٠' not in v and '٤٬٠٠٠' not in v,v[:600]);m.screenshot(path=S+'hilla.png',full_page=True)
    # كربلاء بسعرها، والهندية مو بسعر كربلاء
    cl(m);gv(m,'كربلاء');op(m);m.locator('#qr .gar button',has_text='كربلاء').first.click();m.wait_for_timeout(1500);k1=tx(m);m.screenshot(path=S+'krb.png',full_page=True);cl(m);gv(m,'كربلاء');op(m);m.locator('#qr .gar button',has_text='الهندية').first.click();m.wait_for_timeout(1500);k2=tx(m);PR=lambda t:[x for x in t.replace('\n',' ').split(' ') if '٬' in x];print('كربلاء',PR(k1)[:3],'الهندية',PR(k2)[:3]);ck('كربلاء إلها سعر',bool(PR(k1)),k1[:500]);ck('الهندية مو بسعر كربلاء',PR(k2)[:1]!=PR(k1)[:1],k2[:500])
    # قضاء بدون مكان محفوظ: يدور عليه من تضغطه
    cl(m);J=json.load(open(APP+'geo.json',encoding='utf8'));z=next((g['n'],t[0],g['c']) for g in J for t in g['t'] if not t[1]);SEEN.clear();gv(m,z[0]);op(m);NOM['l']=[{'name':z[1],'display_name':z[1],'lat':str(z[2][0]+.1),'lon':str(z[2][1]+.1),'category':'place'}];m.locator('#qr .gar button',has_text=z[1]).first.click();m.wait_for_timeout(1500);ck('ينلگى '+z[1]+' من الخارطة',len([u for u in SEEN if 'bounded=1' in u])==1 and z[1] in tx(m),(SEEN[-1:],tx(m)[:300]))
    # البحث الحي بس من يضغط بحث
    cl(m);gv(m,'البصرة');op(m);SEEN.clear();NOM['l']=[{'name':'مستشفى الموانئ','display_name':'مستشفى الموانئ، البصرة','lat':'30.53','lon':'47.80'}];m.locator('#pq').press_sequentially('مستشفى الموانئ',delay=70);m.wait_for_timeout(1500);ck('ما يدور وقت الكتابة',not SEEN,SEEN);ck('زر البحث واضح','دور على' in Q(m) and 'البصرة' in Q(m),Q(m)[:200]);m.screenshot(path=S+'ask.png');m.click('#qr [data-qs]');m.wait_for_timeout(1200);ck('يلگى داخل البصرة','مستشفى الموانئ' in Q(m) and len(SEEN)==1 and 'bounded=1' in SEEN[0],(SEEN,Q(m)[:200]));m.fill('#pq','الزبير');m.wait_for_timeout(500);ck('القضاء يطلع ويا الكتابة','الزبير' in Q(m).split('دور على')[0] and len(SEEN)==1,Q(m)[:200]);NOM['l']=None;ck('حقوق الخارطة','OpenStreetMap' in Q(m) and 'GeoNames' in Q(m));ck('عرض',wide(m)<=390);h.b.close()
    # زبون بكربلاء
    for n,at in(('كربلاء',(32.6164,44.0324)),('البصرة',(30.5085,47.7804))):
        NOM['sub']='حي الحسين';h=H(p,sd());h.nosel=True;h.ask=True;h.x.set_geolocation({'latitude':at[0],'longitude':at[1]});m=h.page('m');m.wait_for_timeout(2500);ck('بـ'+n+' يفتح على '+n,m.eval_on_selector('#v [data-gv]','e=>e.value')==n,tx(m)[:300]);op(m);ck('ومناطقها','مناطق '+n in Q(m),Q(m)[:200]);m.screenshot(path=S+('k' if n=='كربلاء' else 'b')+'1.png');m.locator('#qr .gar button').nth(1).click();m.wait_for_timeout(1600);v=tx(m);ck('بدون سعر غلط وبدون زر طلب',m.locator('.ordm').count()==0 and ('بعدها' in v or 'برا المناطق' in v) and 'إنت بيا حي' not in v,v[:600]);m.screenshot(path=S+('k' if n=='كربلاء' else 'b')+'2.png',full_page=True);h.b.close()
    # بدون ملف المحافظات: يبقى شغال مثل قبل
    h=H(p,sd());h.nosel=True;h.ask=True;h.x.route('**/geo.json*',lambda r:r.abort());m=h.page('m');m.wait_for_timeout(1500);o=m.eval_on_selector_all('#v [data-gv] option','l=>l.map(x=>x.value)');op(m);m.locator('#qr .gar button',has_text='حي السعد').first.click();m.wait_for_timeout(1200);ck('بدون الملف يشتغل',o[0]=='النجف' and 'بغداد' in o and '٬٠٠٠' in tx(m).replace('٥٠٠','٠٠٠'),(o,tx(m)[:300]));h.b.close()
    end()
