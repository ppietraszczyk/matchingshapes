#
# spec file for package photocrop
#
# Copyright (c) 2020 SUSE LLC
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

%define unmangled_version 0.261223-0
Name:       matchingshapes
Version:	0.261223
Release:    0
Summary:	Match the Tetris shapes
License:	GPL
URL:		https://github.com/ppietraszczyk/matchingshapes
Source0:	%{name}-%{unmangled_version}.tar.gz
%if 0%{?suse_version}>=1600
BuildRequires:	python3, python3-PySDL2
Requires:       python3, python3-PySDL2
%endif
%if 0%{?fedora}>=35
BuildRequires:	python3, python3-PySDL2
Requires:		python3, python3-PySDL2
%endif
BuildArch:	noarch

%description

%prep
%setup -n %{name}-%{unmangled_version}

%build

%install
%make_install
make DESTDIR="%{buildroot}" install

%files
%defattr(0755,root,root)
/opt/pietraszczyk
/opt/pietraszczyk/matchingshapes
/opt/pietraszczyk/matchingshapes/matchingshapes.py
/usr/share/applications/
%defattr(0644,root,root)
/opt/pietraszczyk/matchingshapes/matchingshapes.png
/usr/share/applications/matchingshapes.desktop

%changelog
* Tue Dec 23 10:06:00 UTC 2026 - Przem <przem@prymula.ct8.pl>
* Changes package 1.261223-0 for openSUSE:
