# Niri Power for COSMIC

A standalone fork of the COSMIC User Session applet for Cosmic Niri Session.
Suspend appears in the menu with **Super + Shift + Escape** beside it. Log Out
takes the first position in the bottom icon strip. Configure the actual
shortcut in Niri.

The fork is based on [COSMIC Applets epoch-1.12.0][upstream] and is licensed
GPL-3.0-only.

## Fedora RPM

When the RPM is available for your Fedora release, enable the shared session
COPR and install the fork.

```sh
sudo dnf copr enable washkinazy/cosmic-niri-session
sudo dnf install cosmic-niri-power-applet
```

## Build and install

On Fedora, install the Rust and Wayland build tools.

```sh
sudo dnf install cargo rust gcc libxkbcommon-devel wayland-devel desktop-file-utils just
just check
just install
```

In COSMIC Settings, open the panel applet configuration and add **Niri Power**.
Remove **User Session** from the panel if you want to use the fork in its place.
`just install` builds the applet and installs a development copy in your
user directories. Run `just uninstall` to remove it.

[upstream]: https://github.com/pop-os/cosmic-applets/tree/epoch-1.12.0/cosmic-applet-power
