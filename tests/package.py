"""Check that the stable launcher, helper, policy and package agree."""
from pathlib import Path
from xml.etree import ElementTree as ET
import os
import re

package = Path("package")
control = (package / "DEBIAN/control").read_text()
version = re.search(r"^Version: (.+)$", control, re.M)[1]
launcher = package / "usr/bin/vpn-usp-cinnamon"
code = launcher.read_text()
assert f'VERSION = "{version}"' in code
assert os.access(launcher, os.X_OK)
assert "Exec=/usr/bin/vpn-usp-cinnamon\n" in (package / "usr/share/applications/vpn-usp-cinnamon.desktop").read_text()
policy, = (package / "usr/share/polkit-1/actions").glob("*.policy")
action = ET.parse(policy).find("action")
assert action.attrib["id"] == "io.github.emariano-git.vpnusp.connect"
helper = action.findtext("annotate[@key='org.freedesktop.policykit.exec.path']")
assert helper == "/usr/lib/vpn-usp/connect" and helper in code
assert os.access(package / helper.lstrip("/"), os.X_OK)
assert action.findtext("defaults/allow_active") == "auth_admin"
for key in ("allow_any", "allow_inactive"):
    assert action.findtext("defaults/" + key) == "no"
for message in action.findall("message"):
    assert "$(" not in message.text and "/usr/" not in message.text
assert not any("beta" in str(p).lower() for p in package.rglob("*"))
print("Stable package and Polkit policy OK")
