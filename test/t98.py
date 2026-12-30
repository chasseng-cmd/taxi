from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85);h=H(p,db);h.ask=True;h.srch=True;a=h.page('a');c=h.page('c')
    a.locator('.mg [data-sec=hood]').click();a.wait_for_timeout(900);t=a.inner_text('#v');ck('قائمة أحياء الخارطة','أحياء بالخارطة وما مسجلة' in t and 'حي ميسان' in t and 'حي السعد' not in t[t.find('أحياء بالخارطة'):t.find('أماكن بحثوا')],t[:200]);a.screenshot(path='/tmp/ma.png',full_page=True)
    a.click('[data-man="حي ميسان"]');a.wait_for_timeout(500);k=[x for x in h.db(a,'config/main')['places'] if x['n']=='حي ميسان'];ck('انضاف قريب بمكانه',len(k)==1 and k[0]['far']==False and k[0]['at'],k);ck('اختفى من القائمة',a.locator('[data-man="حي ميسان"]').count()==0)
    a.click('[data-maf="حي العسكري"]');a.wait_for_timeout(500);ck('انضاف بعيد',[x['far'] for x in h.db(a,'config/main')['places'] if x['n']=='حي العسكري']==[True])
    # إضافة منطقة بالاسم بدون تحديد
    NOM['l']=[{'name':'العباسية','display_name':'العباسية، النجف','lat':'32.0782','lon':'44.4414'}]
    a.fill('#pln','العباسية');a.fill('#plp','18000');a.click('#plf .main');a.wait_for_selector('#pkl');
    a.wait_for_timeout(300)
    if a.locator('#pkl').count():a.screenshot(path='/tmp/ma2.png');a.click('#pkl [data-i="0"]')
    a.wait_for_timeout(600);k=[x for x in h.db(a,'config/main')['places'] if x['n']=='العباسية'];ck('منطقة بالاسم',len(k)==1 and abs(k[0]['at'][0]-32.078)<.01,(k,toast(a)))
    # مكان معروف بالاسم
    NOM['l']=[{'name':'مديرية ماء النجف','display_name':'مديرية ماء النجف، النجف','lat':'32.01','lon':'44.35'}]
    a.fill('#sptn','مديرية ماء النجف');a.click('#sptf .gold');a.wait_for_selector('#pkl');a.click('#pkl [data-i="0"]');a.wait_for_timeout(600);ck('مكان بالاسم',h.db(a,'config/main').get('spots',[{}])[0].get('n')=='مديرية ماء النجف',toast(a))
    # ما انلگى: يفتح الخارطة
    NOM['l']=[{'lat':'x','lon':'y','name':'','display_name':''}];a.fill('#sptn','ديوان خيالي');a.click('#sptf .gold');a.wait_for_timeout(900);ck('ما انلگى يفتح التحديد',not a.evaluate("document.getElementById('pk').hidden"))
    # خانة البحث ثابتة، والنتائج تطلع وياه الكتابة
    NOM['l']=[]
    sb=c.locator('[data-qk=to]');ck('كلمة بحث بالصفحة','بحث' in sb.inner_text());sb.scroll_into_view_if_needed();c.screenshot(path='/tmp/s0.png')
    def go(q,want,shot=None):
        c.click('[data-qk=to]');ck('المؤشر بالخانة',c.evaluate("document.activeElement.id")=='pq');c.locator('#pq').press_sequentially(q,delay=20);c.wait_for_timeout(900);v=c.inner_text('#qr');ck('وياه الكتابة: '+q,want in v,v[:300])
        if shot:c.screenshot(path=shot)
    go('مديريه الماء','مديرية ماء النجف','/tmp/s1.png');c.locator('#qr .crow',has_text='مديرية ماء النجف').first.click();c.wait_for_timeout(900)
    v=c.inner_text('#v');ck('الاسم مبين بعد الاختيار','مديرية ماء النجف' in v and 'المكان بـحي الأمير' in v,v[:500]);ck('بحث باقية بعد الاختيار',c.locator('[data-qk=to]').count()==1 and c.locator('#sr').count()==0);c.screenshot(path='/tmp/s2.png')
    go('كباب تحس','مطعم كباب تحسين');c.click('[data-a=qoff]');ck('رجوع',c.locator('#sr').count()==0)
    go('مستوصف حورا','مستوصف الحوراء');c.click('#qf .gold');c.wait_for_timeout(900);ck('زر بحث','مستوصف الحوراء' in c.inner_text('#qr'));c.click('[data-a=qoff]')
    go('حي السعد','حي السعد');c.locator('#qr .crow').first.click();c.wait_for_timeout(700);ck('حي من القائمة','حي السعد' in c.inner_text('.srg'),c.inner_text('.srg'))
    NOM['l']=[{'lat':'x','lon':'y','name':'','display_name':''}];c.click('[data-qk=to]');c.fill('#pq','زقزقزق خيالي');c.click('#qf .gold');c.wait_for_timeout(1200);ck('ما لگينا','ما لگينا' in c.inner_text('#qr'));c.screenshot(path='/tmp/s3.png');c.click('[data-a=qmap]');c.wait_for_timeout(500);ck('خارطة',not c.evaluate("document.getElementById('pk').hidden"));c.click('#pkok');c.wait_for_timeout(700);ck('وصول من الخارطة',c.locator('#sr').count()==0 and c.locator('.srg').count()==1)
    c.click('[data-qk=to]');c.click('[data-a=qmap]');c.wait_for_timeout(500);c.screenshot(path='/tmp/s4.png');c.click('#pkb');c.wait_for_timeout(400);ck('رجوع من الخارطة يرجع للبحث',c.evaluate("document.getElementById('pk').hidden") and c.locator('#sr').count()==1)
    c.fill('#pq','مستوصف الحورا');c.wait_for_timeout(300);c.locator('#qr [data-qp]').first.click();c.wait_for_timeout(800);c.screenshot(path='/tmp/s5.png');c.click('[data-a=qclr]');c.wait_for_timeout(400);ck('إلغاء المكان',c.locator('.srg').count()==0 and c.locator('[data-a=order]').count()==0)
    LN="document.querySelectorAll('#map .leaflet-overlay-pane path').length"
    ck('الملاحظة نظيفة',c.input_value('#note')=='',c.input_value('#note'));ck('الخط انمسح',c.evaluate(LN)==0,c.evaluate(LN))
    c.click('[data-qk=to]');c.fill('#pq','كباب تحس');c.wait_for_timeout(300);c.locator('#qr [data-qp]').first.click();c.wait_for_timeout(1200);ck('الخط موجود',c.evaluate(LN)>0);c.screenshot(path='/tmp/s6.png')
    c.click('[data-a=qclr]');c.wait_for_timeout(500);ck('الإلغاء يمسح الخط',c.evaluate(LN)==0 and c.locator('.srg').count()==0 and c.locator('.srb').count()==2)
    hs=c.evaluate("[...document.querySelectorAll('.two2 .srb')].map(e=>{const r=e.getBoundingClientRect();return [r.width,r.height]})");ck('مستطيلين متساويين',hs[0]==hs[1],hs);c.screenshot(path='/tmp/s7.png',full_page=True)
    NOM['l']=[];c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(1200);ck('الحي',c.evaluate(LN)>0 and c.locator('[data-a=order]').is_enabled() and 'حي السعد' in c.inner_text('.srg'));c.screenshot(path='/tmp/s8.png',full_page=True)
    c.select_option('[data-s=to]','حي الأمير');c.wait_for_timeout(900);ck('تغيير الحي','حي الأمير' in c.inner_text('.srg'))
    c.click('[data-a=qclr]');c.wait_for_timeout(500);ck('إلغاء الحي',c.evaluate(LN)==0 and c.locator('[data-a=order]').count()==0)
    c.click('[data-svc=b]');c.wait_for_timeout(700);ck('حجز: أربع مستطيلات',c.locator('.two2 .srb').count()==4,c.locator('.two2 .srb').count());c.screenshot(path='/tmp/s9.png',full_page=True)
    c.click('[data-qk=from]');c.fill('#pq','كباب تحس');c.wait_for_timeout(300);c.locator('#qr [data-qp]').first.click();c.wait_for_timeout(1200);c.click('[data-qk=to]');c.fill('#pq','مستوصف الحوراء');c.wait_for_timeout(300);c.locator('#qr [data-qp]').first.click();c.wait_for_timeout(1200);v=c.locator('.srg').all_inner_texts();ck('من والى',len(v)==2 and 'كباب تحسين' in v[0] and 'الحوراء' in v[1] and c.evaluate(LN)>0,v);c.screenshot(path='/tmp/s10.png',full_page=True)
    c.click('[data-a=pkx]');c.wait_for_timeout(900);ck('من موقعي','من موقعك' in c.inner_text('.fromline'));c.select_option('[data-s=fromh]','حي السعد');c.wait_for_timeout(1200);ck('من حي','حي السعد' in c.locator('.srg').first.inner_text(),toast(c))
    ck('العرض',wide(a)<=390 and wide(c)<=390);end()
