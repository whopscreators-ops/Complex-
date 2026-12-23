# Complex Android APK

This repository builds a debug APK from the public
[LastWave Native](https://github.com/Clash-Projects/LastWave-Native) source and changes
its visible app and widget names to **Complex**.

The **Build Complex APK** workflow runs on pushes to `main` or `master`, or can be
started manually from the **Actions** tab with **Run workflow**. After a successful
run, download the `Complex-debug-apk` artifact from that workflow run.

The workflow builds a debug APK only; it does not sign a release APK or change the
upstream application ID. Upstream features, licensing, and device compatibility remain
the responsibility of the upstream project.
