%undefine _debugsource_packages

Name:           cosmic-session
Version:        1.12.0
#define beta beta.7
Release:        %{?beta:0.%{beta}.}1
Summary:        Session manager for the COSMIC desktop environment
License:        GPL-3.0-only
Group:          Session/COSMIC
URL:            https://github.com/pop-os/cosmic-session
Source0:        https://github.com/pop-os/cosmic-session/archive/epoch-%{version}%{?beta:-%{beta}}/%{name}-epoch-%{version}%{?beta:-%{beta}}.tar.gz
Source1:        vendor.tar.xz
Source2:        cargo_config
#Patch0:         fix-justfile.patch

BuildRequires:  make
BuildRequires:  rust-packaging
BuildRequires:  just
BuildRequires:  dconf
Requires:       switcheroo-control

%description
%{summary}.

%prep
%autosetup -n %{name}-epoch-%{version}%{?beta:-%{beta}} -a1 -p1
mkdir .cargo
cp %{SOURCE2} .cargo/config

%build
just

%install
just rootdir=%{buildroot} prefix=%{_prefix} install

%files
%license LICENSE.md
%{_bindir}/%{name}
%{_bindir}/start-cosmic
%{_datadir}/applications/cosmic-mimeapps.list
%{_datadir}/wayland-sessions/cosmic.desktop
%{_datadir}/dconf/profile/cosmic
%{_prefix}/lib/systemd/user/cosmic-session.target
%dir %{_datadir}/wayland-sessions
