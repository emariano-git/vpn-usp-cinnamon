import subprocess as sp,pathlib,os
import tempfile
tmp = tempfile.TemporaryDirectory()
root = pathlib.Path(tmp.name)
(root/'mock').write_bytes(pathlib.Path('tests/mock.py').read_bytes())
(root/'mock').chmod(0o700)
code=pathlib.Path('package/usr/lib/vpn-usp/connect').read_text().replace("pathlib.Path('/proc')","pathlib.Path('/nonexistent')")
compile(pathlib.Path('package/usr/bin/vpn-usp-cinnamon').read_text(),'gui','exec')
for a,b in [('/run/vpn-usp-cinnamon.lock','mock.lock'),('/usr/bin/openfortivpn','mock')]:
    code=code.replace(a,str(root/b))
(root/'simulate').write_text(code)
def run(number='123456'):
    p=sp.Popen(['/usr/bin/python3','-I',str(root/'simulate')],stdin=sp.PIPE,stdout=sp.PIPE,text=True)
    if number!='busy':
        check(p,'account')
        p.stdin.write(number+'\n')
        p.stdin.flush()
    return p
def check(p,s):
    r=p.stdout.readline().strip()
    print(r,flush=True)
    assert r==s
check(run('123abc'),'config')
check(run(''),'config')
check(run('1'*16),'config')
a=run()
check(a,'password')
a.stdin.write('simulacao\n')
a.stdin.flush()
check(a,'device ppp7')
check(a,'up')
check(run('busy'),'busy')
a.stdin.close()
assert a.wait(timeout=4)==0
b=run('987654')
check(b,'password')
b.stdin.write('wrong\n')
b.stdin.flush()
check(b,'auth')
b.wait()
d=run()
check(d,'password')
d.stdin.write('posterior\n')
d.stdin.flush()
check(d,'failed')
d.wait()
c=run()
check(c,'password')
c.stdin.close()
assert c.wait(timeout=4)==0
print('OK')
