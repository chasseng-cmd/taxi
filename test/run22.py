import re
s=open('/home/claude/real/test/run21.py').read();pre=s[:s.index("    a.click('[data-sec=prize]')")]
# road model: 25 km/h, 1.35 x straight distance
i=pre.index("        a,b=[tuple(map(float");j=pre.index("    if 'router.projectx'")
pre=pre[:i]+"""        a,b=[tuple(map(float,q.split(','))) for q in u.split('/')[-1].split('?')[0].split(';')];km=((a[0]-b[0])**2*.72+(a[1]-b[1])**2)**.5*111.2*1.2;pts=[[a[0]+(b[0]-a[0])*i/20,a[1]+(b[1]-a[1])*i/20] for i in range(21)]
        return r.fulfill(json={'routes':[{'distance':km*1000,'duration':km/SPD[0]*3600,'geometry':{'coordinates':pts}}]})
"""+pre[j:]
pre=pre.replace("er=[]","er=[];SPD=[25]",1)
body='''    c=page('c ');c.clock.install() if 0 else None;reg(c,'07705550103','نور حسين');w(c,'إلى وين')
    A0=[32.0,44.33];B0=[32.0,44.42]
    def go(name,path,after=None):
        SPD[0]=25
        c.select_option('[data-s=pay]','c');c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(250);c.click('[data-a=order]');w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة')
        S="p=>{const d=JSON.parse(localStorage.db);const k=Object.keys(d).find(k=>k.startsWith('trips/')&&['here','acc','ride'].includes(d[k].status));if(!k)return;d[k].dloc=p;d[k].to.at=[32.0,44.42];localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}"
        c.evaluate(S,A0);d1.click('[data-step=here]');d1.click('[data-step=ride]');w(c,'بالطريق للوجهة');c.wait_for_timeout(700);seen=[]
        for p in path:
            c.evaluate(S,p);c.wait_for_timeout(500);b=c.locator('.offb,.offy');seen.append(b.first.inner_text().split(chr(10))[0] if b.count() else '-')
        if after:after()
        c.wait_for_timeout(300);b=c.locator('.offb,.offy');print(name,'|',' > '.join(dict.fromkeys(seen)),'| final:',b.first.inner_text().replace(chr(10),' ')[:150] if b.count() else 'no alert')
        c.screenshot(path='z'+name+'.png',full_page=True);d1.click('[data-step=done]');w(c,'الحمد لله');c.click('[data-a=close]');w(c,'إلى وين')
    def adv():
        # let the 15 s reroute window pass
        c.wait_for_timeout(16000)
    on=[[32.0,44.33+.01*i] for i in range(1,8)]
    go('1on',on)
    go('2away',on[:2],lambda:(c.evaluate("0"),[ (c.evaluate(MV,p),c.wait_for_timeout(q)) for p,q in(([32.012,44.34],700),([32.02,44.33],700),([32.03,44.32],16000),([32.034,44.316],1500))]))
    go('3short',on[:3],lambda:[(c.evaluate(MV,p),c.wait_for_timeout(q)) for p,q in(([32.005,44.366],700),([32.006,44.37],16000),([32.0055,44.375],1500))])
    go('4back',on[:2],lambda:[(c.evaluate(MV,p),c.wait_for_timeout(q)) for p,q in(([32.01,44.355],700),([32.011,44.36],1000),([32.0,44.37],900))])
    go('5gps',on[:2],lambda:[(c.evaluate(MV,p),c.wait_for_timeout(q)) for p,q in(([32.02,44.36],600),([32.0,44.36],900))])
    go('6late',on[:2],lambda:(c.evaluate("()=>{const n=Date.now;Date.now=()=>n()+20*6e4}"),c.evaluate(MV,[32.0,44.351]),c.wait_for_timeout(16500),c.evaluate(MV,[32.0,44.352]),c.wait_for_timeout(1500)))
    print('errors',[e for e in er if 'vibrate' not in e])
'''
body=body.replace("    on=[[","    MV=\"p=>{const d=JSON.parse(localStorage.db);const k=Object.keys(d).find(k=>k.startsWith('trips/')&&d[k].status==='ride');d[k].dloc=p;localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}\"\n    on=[[",1)
open('/home/claude/real/test/run22b.py','w').write(pre+body)
