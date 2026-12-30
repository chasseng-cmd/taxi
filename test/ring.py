s=open('run5.py').read()
k="w(d2,'طلب جديد');d2.click('[data-a=accept]');w(c,'رمز الرحلة')";assert k in s
probe="d2.evaluate('window.__n')"
s=s.replace(k,"w(d2,'طلب جديد');d2.wait_for_timeout(5200);n1="+probe+";d2.click('[data-a=accept]');w(c,'رمز الرحلة');n2="+probe+";d2.wait_for_timeout(4500);print('beeps while waiting',n1,'after accept',"+probe+"-n2,d2.title())",1)
s=s.replace("g.goto('https://app.test/')","g.add_init_script('window.__n=0;const s0=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__n++;return s0.call(this,t)}');g.goto('https://app.test/')",1)
open('run8.py','w').write(s)
