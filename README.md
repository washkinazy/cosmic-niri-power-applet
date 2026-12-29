# Niri Power for COSMIC

A standalone fork of the COSMIC User Session applet for Cosmic Niri Session.

The fork is based on [COSMIC Applets epoch-1.12.0][upstream] and is licensed
GPL-3.0-only.

## Build and install

On Fedora, install the Rust and Wayland build tools.

```sh
sudo dnf install cargo rust gcc libxkbcommon-devel wayland-devel desktop-file-utils just
just check
just build
just install-user
```

In COSMIC Settings, open the panel applet configuration and add **Niri Power**.
Remove **User Session** from the panel if you want to use the fork in its place.
Run `just uninstall-user` to remove a user installation.

[upstream]: https://github.com/pop-os/cosmic-applets/tree/epoch-1.12.0/cosmic-applet-power
