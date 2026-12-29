"""Exercise the released GTK UI in a virtual desktop without a VPN session."""
import os
import runpy
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as profile:
    os.environ["XDG_CONFIG_HOME"] = profile
    os.environ.pop("GTK_THEME", None)
    import gi
    gi.require_version("Gtk", "3.0")
    gi.require_version("Gdk", "3.0")
    from gi.repository import Gdk, Gio, GLib, Gtk

    scenarios = iter([("pt", "light"), ("en", "light"), ("es", "light")])
    finished = []

    def select():
        app = Gio.Application.get_default()
        case = next(scenarios, None)
        if case is None:
            app.quit()
            return False
        lang, theme = case
        app.choices[lang].set_active(True)
        app.theme_items[theme].set_active(True)
        GLib.timeout_add(700, capture, lang, theme)
        return False

    def capture(lang, theme):
        app = Gio.Application.get_default()
        win = app.win
        assert win.get_visible() and not app.number.get_text() and app.proc is None
        assert app.lang == lang and app.theme == theme
        assert app.button.get_label() == ("Connect" if lang == "en" else "Conectar")
        for state in ("on", "off", "wait", "warn"):
            name = "vpn-usp-cinnamon-v14-" + state + "-symbolic"
            assert Gtk.IconTheme.get_default().load_icon(name, 22, 0).get_width() > 0
        pix = Gdk.pixbuf_get_from_window(win.get_window(), 0, 0, win.get_allocated_width(),
                                        win.get_allocated_height())
        path = Path(f"vpn-usp-{lang}.png")
        pix.savev(str(path), "png", [], [])
        assert path.stat().st_size > 1000
        app.open_diag()
        assert app.diag.get_visible() and len(app.values) == 6
        app.diag.destroy()
        about = app.about()
        assert about.get_visible()
        about.destroy()
        finished.append(lang)
        GLib.idle_add(select)
        return False

    GLib.timeout_add(1000, select)
    runpy.run_path(str(root / "package/usr/bin/vpn-usp-cinnamon"), run_name="__main__")
    assert finished == ["pt", "en", "es"]
