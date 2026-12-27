exec(open('package/usr/bin/vpn-usp-cinnamon').read().split('VPN(application_id=')[0])
with tempfile.TemporaryDirectory() as d:
    account_file=Path(d)/'a'/'numero'
    assert not remembered()
    remember('012345')
    assert remembered()=='012345' and account_file.stat().st_mode & 0o777==0o600
    class Entry:
        def get_text(self): return '654321'
        def get_active(self): return False
        def set_active(self,value): VPN.preference(self,self)
    a=Entry()
    a.number=a.save=a
    a.proc=None
    VPN.changed(a,a)
    assert remembered()=='012345'
    account_file=Path(d)/'b'/'numero'
    assert remembered()==''
    remember('654321')
    assert remembered()=='654321'
    remember('')
    assert not remembered()
    assert (Path(d)/'a'/'numero').read_text()=='012345'
    print('preferences OK')
