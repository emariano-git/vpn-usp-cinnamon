import os, tempfile, runpy, pathlib, time
from unittest.mock import MagicMock,patch
from types import SimpleNamespace
tmp=tempfile.TemporaryDirectory()
os.environ["XDG_CONFIG_HOME"]=tmp.name
src='package/usr/bin/vpn-usp-cinnamon'
d=runpy.run_path(src,run_name='vpnapp')
Gtk=d['Gtk']
app=d['VPN'](application_id='local.cinnamon.VpnUsp')
assert app.get_application_id().endswith('VpnUsp')
for lang in ('pt_BR','es_AR','en_US','fr_BE'):
    with patch.object(d['GLib'],'get_language_names',return_value=[lang]):
        assert d['language']()==(lang[:2] if lang!='fr_BE' else 'pt')
for k,v in d['TEXT'].items():
    assert len(v)==3 and all(v)
assert d['elapsed'](8130)=='02:15:30'
for name in ('help_item','guide_item','health_button','appearance','win','tray','lang_item','options','about_item','field','save','alert','forget','number','label','button','leave','image'):
    setattr(app,name,MagicMock())
app.tool_items={}
app.last_wake=time.clock_gettime(time.CLOCK_BOOTTIME)-time.monotonic()
app.lang='pt'
app.theme_items={k: MagicMock() for k in d['THEMES']}
app.native_tray=True
app.tray_items=[MagicMock() for i in range(5)]
app.tray_available=lambda:True
app.alerts=False
with patch('subprocess.Popen') as pop,patch('threading.Thread'):
    for lang,label,about in [('en','Connect','About'),('es','Conectar','Acerca de'),('pt','Conectar','Sobre')]:
        app.choose(MagicMock(),lang)
        assert d['language']()==lang
        app.about_item.set_label.assert_called_with(about)
        app.button.set_label.assert_called_with(label)
        for key in d['ERRORS']|d['WAIT']|{'off'}:
            app.status(key)
            app.label.set_text.assert_called_with(app.tr(key))
        app.number.get_text.return_value='123456'
        app.save.get_active.return_value=True
        p=app.proc=MagicMock()
        app.event(p,'up')
        assert app.saved()=='123456'
        assert (d['DIR']/'numero').stat().st_mode & 0o777==0o600
        app.started=time.monotonic()-123
        app.tick()
        assert '00:02:03' in app.label.set_text.call_args.args[0]
        app.stop()
        app.done(p,'failed')
        assert app.state=='off'
        app.forget_saved()
        assert app.saved()==''
    pop.assert_not_called()
    app.notify('lost')
    pop.assert_called_once()
    app.change_alerts(SimpleNamespace(get_active=lambda: True))
    assert d['read_pref']('alerts')=='1'
    app.notify('on')
    assert pop.call_count==2
assert not d['valid']('123a4')
assert d['valid']('0012')
print('PT EN ES: translations; states, notifications, timer, saved IDs, preferences passed')
import xml.etree.ElementTree as ET
with patch.object(Gtk.Settings,'get_default') as get:
    pref=get.return_value
    app.theme='system'
    for mode in ('light','dark','system'):
        app.choose_theme(MagicMock(),mode)
        assert app.theme==mode and d['read_pref']('theme')==mode
        if mode=='system':
            assert pref.reset_property.call_count==2
        else:
            pref.set_property.assert_any_call('gtk-theme-name','Adwaita')
            pref.set_property.assert_called_with('gtk-application-prefer-dark-theme',mode=='dark')
for native in (False,True):
    app.native_tray=native
    for key,suffix in [('okvpn','on'),('limited','warn'),('on','on'),('off','off'),('connecting','wait'),('lost','warn')]:
        app.status(key)
        name=d['ICON']+'-v14-'+suffix+'-symbolic'
        (app.tray.set_icon_name if native else app.tray.set_from_icon_name).assert_called_with(name)
        path=pathlib.Path('package/usr/share/icons/hicolor/scalable/status')/(name+'.svg')
        ET.parse(path)
print('themes, native and fallback state icons OK')
app.proc=None
app.number.get_text.return_value='123456'
with patch('subprocess.Popen') as pop, patch('threading.Thread'):
    app.toggle()
    assert pop.call_args.args[0]==['/usr/bin/pkexec','--disable-internal-agent','/usr/lib/vpn-usp/connect']
    app.event(app.proc,'account')
    app.proc.stdin.write.assert_called_once_with(b'123456\n')
print('GUI account pipe OK')
g=app.scan.__func__.__globals__
def inspect(live=True,dev='ppp7',route='ppp7',dns='configured',links=True):
    def query(*a):
        if a[0]=='addr':
            return [{'ifname':'ppp7','flags':['UP'],'addr_info':[dict(family='inet',local='10.2.2.1')]}] if links else []
        if a[0]=='-6':return []
        if route==None:return None
        return [{'dev':route if a[-1]==g['SAMPLES']['usp'] else 'wlan0'}]
    with patch.dict(g,ipquery=query,dns_config=lambda:(dns,['10.1.1.1']),ppps=lambda:{'ppp7','ppp9'}):
        return g['inspect_local'](live,dev,set())
ok=inspect()
bad=inspect(route='wlan0')
assert ok[0]=='okvpn' and ok[2]['v4']=='outside' and ok[2]['v6']=='noroute'
assert bad[:2]==('limited','badroute')
assert inspect(links=False)[1]=='badif'
assert inspect(dns='emptydns')[1]=='baddns'
assert inspect(dev='')[0]==inspect(route=None)[0]=='unknownvpn'
assert inspect(False)[0]=='off'
app.notify=MagicMock()
app.started=time.monotonic()
app.status('on')
app.reset_checks()
stamp=app.generation
for data,expected in [(ok,'okvpn'),(bad,'okvpn'),(bad,'limited'),(ok,'okvpn')]:
    app.scanned(stamp,data)
    assert app.state==expected
app.remote=('iplabel','8.8.8.8')
for lang in ['pt','en','es']:
    app.lang=lang
    assert not any(word in app.report() for word in ('ppp7','123456','10.1.1.1','8.8.8.8','143.107','wlan0'))
app.network_changed()
app.scanned(stamp,bad)
assert app.state=='okvpn' and not app.remote
app.done(app.proc,'lost')
assert app.state=='lost'
with patch.object(Gtk,'MessageDialog') as dialog,patch('threading.Thread') as spawn:
    dialog.return_value.run.return_value=Gtk.ResponseType.CANCEL
    for k in ['public','web']:app.ask_external(None,k)
    spawn.assert_not_called()
with patch.dict(g,command=MagicMock(side_effect=[(0,'8.8.8.8',''),(0,'127.0.0.1',''),(1,'',''),(0,'x',''),(0,'200 143.107.1.2','')])):
    for k,v in [('public','iplabel'),('public','ipfail'),('web','dnsfail'),('web','webok')]:
        assert g['external'](k)[0]==v
print('Routes, DNS, loss, recovery, consent, public IP validation, privacy OK',len(g['TEXT']))
for lan in ('pt','en','es'):
    app.lang=lan
    app.started=time.monotonic()
    app.proc=MagicMock()
    app.device="ppp7"
    app.notify.reset_mock()
    app.status("connecting")
    with patch("threading.Thread"):
        app.event(app.proc,"up")
        assert app.state=="on" and app.running
        assert app.tray.set_icon_name.call_args.args[0].endswith("-on-symbolic")
        app.notify.assert_called_once_with("on")
        old=app.generation
        app.network_changed()
        app.scanned(old,bad)
        assert app.state=="on"
        app.scanned(app.generation,ok)
        assert app.state=="okvpn"
        app.notify.assert_called_once_with("on")
        app.last_wake-=300
        app.monitor()
        assert app.state=="okvpn"
        app.scanned(app.generation,ok)
        assert app.state=="okvpn"
        app.notify.assert_called_once_with("on")
    with patch.object(g['Gtk'],'Dialog'),patch.object(g['Gtk'],'Box'),patch.object(g['Gtk'],'ScrolledWindow'),patch.object(g['Gtk'],'Label'),patch.object(g['Gtk'],'Expander'),patch.object(g['Gtk'],'Button'),patch.object(g['Gtk'],'Separator'),patch.object(app,'scan'):
        app.open_diag()
        app.scanned(app.generation,ok)
        app.guide()
        assert app.actions['public'].set_tooltip_text.called
        app.closed_diag()
    app.number.get_text.return_value='123456'
    with patch.object(app,'toggle') as connect:
        p=app.proc
        app.restart()
        assert app.stopping and app.restarting
        connect.assert_not_called()
        app.done(p,'lost')
        connect.assert_called_once()
        assert not app.restarting
for dev,status in [('ppp7','webvia'),('eth0','webout'),(None,'webok')]:
    with patch.dict(g,command=MagicMock(side_effect=[(0,'a',''),(0,'301 2001:db8::1','')]),ipquery=MagicMock(return_value=[{'dev':dev}])):
        assert g['external']('web','ppp7')[0]==status
        g['ipquery'].assert_called_once_with('-6','route','get','2001:db8::1')
print('Immediate up before scan, notification count, wake, changed network, recovery, guides, mocked dialogs, restart order, remote routes OK')

# 1.4.1: cancel during Linux authorization, and keep or clear an unsaved ID.
app.diag=app.dialog=None
app.exiting=app.restarting=False
app.save.get_active.return_value=False
d['write_pref']('numero','')
def session(*events):
    app.stopping=False
    app.started=app.proc=None
    app.status('off')
    with patch('subprocess.Popen'),patch('threading.Thread'):
        app.toggle()
        for code in events:
            app.event(app.proc,code)
    app.number.set_text.reset_mock()
    return app.proc
p=session()
p.terminate.side_effect=PermissionError
app.stop()
p.terminate.assert_called_once()
app.done(p,'failed')
assert app.state=='off'
app.number.set_text.assert_not_called()
p=session('account')
app.stop()
p.terminate.assert_not_called()
app.done(p,'failed')
app.number.set_text.assert_not_called()
p=session('account','up')
app.done(p,'lost')
assert app.state=='lost'
app.number.set_text.assert_not_called()
p=session('account','up')
app.stop()
app.done(p,'failed')
app.number.set_text.assert_called_once_with('')
print('Cancel during authorization, unsaved ID kept on cancel and loss, cleared on disconnect OK')
