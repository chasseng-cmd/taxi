from h import *
import h as HH
# صوت اتجاهات الخارطة على متصفح يتصرف مثل الآيفون: أول كلمة لازم من ضغطة، cancel وبعدها speak تضيع، والرجوع من الخلفية يوقف الصوت
I=lambda k:'u'+ph[k];HH.H.ask=True;GEO.append(1);S='/tmp/p220_'
STEPS[:]=[{'distance':1500,'name':'','maneuver':{'type':'depart'}},{'distance':1500,'name':'شارع الكوفة','maneuver':{'type':'turn','modifier':'right'}},{'distance':2000,'name':'','maneuver':{'type':'turn','modifier':'left'}},{'distance':0,'name':'','maneuver':{'type':'arrive'}}]
IOS='''(()=>{window.HEARD=[];window.LOG=[];const M={un:false,dead:false,voices:true,c:0};window.SM=M;let q=[],cur=null,paused=false;
 const next=()=>{if(cur||paused||!q.length)return;cur=q.shift();const u=cur;setTimeout(()=>{if(cur!==u)return;if(M.dead){return}if(u.volume>0)HEARD.push(u.text);u.onstart?.({});setTimeout(()=>{if(cur===u){cur=null;u.onend?.({});next()}},250)},40)};
 const Y={getVoices:()=>M.voices?[{lang:'en-US',name:'S',localService:true},{lang:'ar-001',name:'Majed',localService:true}]:[{lang:'en-US',name:'S',localService:true}],addEventListener(){},
  get speaking(){return!!cur},get pending(){return q.length>0},get paused(){return paused},
  speak(u){LOG.push(u.text);if(!M.un){if(!navigator.userActivation?.isActive||M.scroll)return;M.un=true}if(performance.now()-M.c<60)return;q.push(u);next()},
  cancel(){M.c=performance.now();q=[];cur=null},resume(){paused=false;next()},pause(){paused=true}};M.pause=()=>{paused=true};
 Object.defineProperty(window,'speechSynthesis',{value:Y,configurable:true});window.SpeechSynthesisUtterance=function(t){this.text=t;this.volume=1}})()'''
H_=lambda d:d.evaluate('HEARD')
def go(h,d,A,B,ks):
    for k in ks:h.x.set_geolocation({'latitude':A[0]+(B[0]-A[0])*k,'longitude':A[1]+(B[1]-A[1])*k});d.wait_for_timeout(1300)
with P() as p:
    db=seed(plan=85);tid='trips/V1';db[tid]={'cust':I('m'),'custName':'أبو علي','custG':'m','custPhone':ph['m'],'from':{'n':'حي الأمير','at':[32.0305,44.3655],'a':''},'to':{'n':'حي السعد','at':[32.0105,44.3455],'a':'','ap':False},'note':'','fare':3000,'label':'قريب','pay':'c','paid':'cash','want':'','kind':'e','status':'acc','offer':I('d'),'tried':[],'code':'1234','msgs':[],'drv':{'id':I('d'),'name':'حيدر','car':'كورولا','plate':'1','phone':ph['d']},'dloc':[32.05,44.38],'rate':0,'created':TS(now())}
    db['users/'+I('m')]['last']='V1';db['drivers/'+I('d')]['trip']='V1'
    h=H(p,db);h.x.add_init_script(IOS);d=h.page('d');d.wait_for_timeout(1200);ck('الرحلة عند السائق','أبو علي' in d.inner_text('#v'),d.inner_text('#v')[:300])
    # سحب الشاشة ما ينحسب ضغطة: جان يحرق محاولة الفتح الوحيدة
    d.evaluate("SM.un=false;SM.scroll=true;document.body.dispatchEvent(new Event('touchend',{bubbles:true}))");d.wait_for_timeout(1700);d.evaluate("SM.scroll=false");ck('بعده ما مفتوح',not d.evaluate('SM.un'))
    if d.locator('#nv:not([hidden])').count():d.click('#nv [data-a=nav]');d.wait_for_timeout(300)
    d.click('#v [data-a=nav]');d.wait_for_selector('#nv:not([hidden])');d.wait_for_timeout(1200);ck('أول ما تنفتح الخارطة يحچي','اتبع الخط الأزرق' in H_(d),(H_(d),d.evaluate('LOG')))
    A=(32.05,44.38);B=(32.0305,44.3655);go(h,d,A,B,(.05,.12,.2,.27,.3,.34));l=H_(d);print(l);ck('يگول يمين',any('يمين' in x for x in l),l);n=len(l);go(h,d,A,B,(.5,.58,.63,.66,.7));l=H_(d)[n:];print(l);ck('ويگول يسار',any('يسار' in x for x in l),l)
    ck('زر السماعة والتصغير بس',d.locator('.nvr button').count()==2 and wide(d)<=390);d.screenshot(path=S+'1.png')
    # كتم وفتح: cancel وبعدها speak
    d.click('[data-a=nvm]');d.wait_for_timeout(300);ck('الكتم واضح','مطفي' in d.inner_text('[data-a=nvm]'));d.screenshot(path=S+'3.png');n=len(H_(d));d.click('[data-a=nvm]');d.wait_for_timeout(500);ck('يرجع يحچي','الصوت شغال' in H_(d)[n:],H_(d)[n:]);d.evaluate("0")
    # راح للخلفية ورجع
    d.evaluate("SM.pause();SM.un=false;Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");d.wait_for_timeout(200);d.click('.nvt');d.wait_for_timeout(1700);n=len(H_(d));go(h,d,A,B,(.9,.97,.995));ck('يحچي بعد الخلفية',len(H_(d))>n,(H_(d)[n:],d.evaluate('LOG').__len__()))
    # الصوت ميت: يطلع سبب قصير، ويروح من يشتغل
    d.evaluate("SM.dead=true;speechSynthesis.cancel()");d.click('[data-a=nvm]');d.wait_for_timeout(200);d.click('[data-a=nvm]');d.wait_for_timeout(5600);t=d.inner_text('.nvb');ck('ينگله شنو يشوف','ما طلع' in t and 'الصامت' in t,t);d.screenshot(path=S+'4.png');d.evaluate("SM.dead=false;speechSynthesis.cancel()");d.wait_for_timeout(200);d.click('[data-a=nvm]');d.wait_for_timeout(200);d.click('[data-a=nvm]');d.wait_for_timeout(800);ck('اشتغل والتنبيه يروح',d.locator('.nvw').count()==0 and 'الصوت شغال' in H_(d)[-1:],H_(d)[-2:])
    end()
