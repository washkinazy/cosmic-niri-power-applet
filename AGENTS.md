# Working on COSMIC Niri Power Applet

The applet is based on System76's COSMIC Applets epoch-1.12.0 release. Keep its
license and attribution. The executable and desktop ID identify the fork to
existing panel configurations.

1. Use a feature branch and a Conventional Commit PR title. Use `codex/` for
   agent-created branches. Release Please owns version bumps.
2. Run `just check` and `just rpm /tmp/cosmic-niri-power-rpm`. Verify menu
   changes in an isolated COSMIC panel. Use stub power and session services if
   exercising actions.
3. Open a draft PR and record the checks. Mark it ready after review. Ready
   owner-authored and Cargo-only Dependabot PRs merge after **RPM validation**.
   Use `gh pr merge --squash --match-head-commit` for manual merges.
4. After merge, run `just sync-main`. Verify the generated release PR, GitHub
   tag, and COPR submission. Confirm the target chroot before reporting that an
   RPM is available.

Markdown-only PRs use a lightweight diff check for auto-merge. Skip local build
and test commands for these PRs. Markdown-only pushes to main skip Release
Please and COPR.

Keep the source RPM self-contained and the binary RPM build offline. Release
automation uses `RELEASE_PLEASE_TOKEN`; the shared session COPR uses
`COPR_CONFIG`.

Use `just install` and `just uninstall` for the current user’s development copy.

RPM validation builds and tests the binary package for source changes. A
verified version-only Release Please PR builds the source RPM and checks
that release metadata agrees. COPR builds the published binary packages.
