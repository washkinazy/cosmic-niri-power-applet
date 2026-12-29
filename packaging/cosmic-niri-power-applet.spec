Name:           cosmic-niri-power-applet
# x-release-please-start-version
Version:        0.1.0
# x-release-please-end
Release:        1%{?dist}
Summary:        Niri session power controls for the COSMIC panel
# The applet is GPL-3.0-only. The remaining terms cover bundled Rust code.
License:        GPL-3.0-only AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND ISC AND MIT AND MPL-2.0 AND Unicode-3.0 AND Unlicense AND Zlib
URL:            https://github.com/washkinazy/cosmic-niri-power-applet
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.zst

BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  python3
BuildRequires:  rust
BuildRequires:  zstd
Requires:       cosmic-panel >= 1.12.0
Requires:       libwayland-client%{?_isa}
Requires:       cosmic-osd

%description
Adds a Niri Power applet to the COSMIC panel. The menu puts Suspend
in the session rows and Log Out in the icon strip.

%prep
%autosetup -a 1

%build
cargo build --release --frozen
python3 packaging/cargo-notices.py cargo-notices

%install
install -Dm0755 target/release/cosmic-niri-power-applet %{buildroot}%{_bindir}/cosmic-niri-power-applet
install -Dm0644 data/dev.washkinazy.CosmicNiriPowerApplet.desktop \
    %{buildroot}%{_datadir}/applications/dev.washkinazy.CosmicNiriPowerApplet.desktop
install -Dm0644 data/icons/scalable/apps/dev.washkinazy.CosmicNiriPowerApplet-symbolic.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/dev.washkinazy.CosmicNiriPowerApplet-symbolic.svg

%check
cargo test --release --frozen
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.washkinazy.CosmicNiriPowerApplet.desktop
grep -Fx 'X-CosmicApplet=true' %{buildroot}%{_datadir}/applications/dev.washkinazy.CosmicNiriPowerApplet.desktop
grep -Fx 'Exec=cosmic-niri-power-applet' %{buildroot}%{_datadir}/applications/dev.washkinazy.CosmicNiriPowerApplet.desktop

%files
%license LICENSE packaging/LICENSE.MIT cargo-notices/
%doc README.md
%{_bindir}/cosmic-niri-power-applet
%{_datadir}/applications/dev.washkinazy.CosmicNiriPowerApplet.desktop
%{_datadir}/icons/hicolor/scalable/apps/dev.washkinazy.CosmicNiriPowerApplet-symbolic.svg

%changelog
* Tue Dec 29 2026 Washkinazy <noreply@github.com> - 0.1.0-1
- Package the Niri Power applet for COSMIC
