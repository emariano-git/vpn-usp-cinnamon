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
for name in ('appearance','win','tray','lang_item','options','about_item','field','save','alert','forget','number','label','button','leave','image'):
    setattr(app,name,MagicMock())
app.lang='pt'
app.theme_items={k: MagicMock() for k in d['THEMES']}
app.native_tray=True
app.tray_items=[MagicMock() for i in range(4)]
app.tray_available=lambda:True
app.alerts=False
with patch('subprocess.Popen') as pop:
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
print('PT EN ES: 42 strings; states, notifications, timer, saved IDs, preferences passed')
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
    for key,suffix in [('on','on'),('off','off'),('connecting','wait'),('lost','off')]:
        app.status(key)
        name=d['ICON']+'-'+suffix+'-symbolic'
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
