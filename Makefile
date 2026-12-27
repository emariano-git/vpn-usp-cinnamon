VERSION := $(shell sed -n 's/^Version: //p' package/DEBIAN/control)
.PHONY: test deb
test:
	desktop-file-validate package/usr/share/applications/*.desktop
	/usr/bin/python3 tests/package.py
	timeout 20 /usr/bin/python3 tests/connection.py
	/usr/bin/python3 tests/preferences.py

deb:
	mkdir -p dist
	chmod 755 package/usr/bin/vpn-usp-cinnamon package/usr/lib/vpn-usp/connect
	dpkg-deb --root-owner-group --build package dist/vpn-usp-cinnamon_$(VERSION)_all.deb
