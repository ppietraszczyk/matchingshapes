
prefix=/opt/pietraszczyk

all:

install:
	mkdir -pm 0755 $(DESTDIR)$(prefix)
	mkdir -pm 0755 $(DESTDIR)$(prefix)/matchingshapes
	mkdir -pm 0755 $(DESTDIR)/usr/share/applications
	install -m 0755 matchingshapes.py $(DESTDIR)$(prefix)/matchingshapes/
	install -m 0644 matchingshapes.png $(DESTDIR)$(prefix)/matchingshapes/
	install -m 0644 COPYING $(DESTDIR)$(prefix)/matchingshapes/
#	cp -r ./lib $(DESTDIR)$(prefix)/matchingshapes/
	install -m 0644 matchingshapes.desktop $(DESTDIR)/usr/share/applications
	#/usr/bin/update-desktop-database

uninstall:
	rm -r $(prefix)/matchingshapes
	rm /usr/share/applications/matchingshapes.desktop
	#/usr/bin/update-desktop-database
.PHONY: all install uninstall
