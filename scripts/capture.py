"""Capture the unmodified GTK window without a connection or saved number."""
import os
import runpy
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as profile:
    os.environ["XDG_CONFIG_HOME"] = profile
    os.environ["XDG_DATA_DIRS"] = str(root / "package/usr/share") + ":/usr/local/share:/usr/share"
    os.environ["GTK_THEME"] = "Adwaita:dark"
    import gi
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gdk, Gio, GLib, Gtk

    def capture():
        app = Gio.Application.get_default()
        win = app.win
        assert win.get_visible() and not app.number.get_text() and app.proc is None
        icon = Gtk.IconTheme.get_default().load_icon("vpn-usp-cinnamon-off", 48, 0)
        assert icon.get_width() > 0
        pix = Gdk.pixbuf_get_from_window(win.get_window(), 0, 0,
                                         win.get_allocated_width(), win.get_allocated_height())
        pix.savev("vpn-usp.png", "png", [], [])
        app.quit()
        return False

    GLib.timeout_add(1700, capture)
    runpy.run_path(str(root / "package/usr/bin/vpn-usp-cinnamon"), run_name="__main__")
    assert Path("vpn-usp.png").stat().st_size > 1000
