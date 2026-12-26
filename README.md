# mpNZB for MediaPortal 1.39

mpNZB is a Usenet (NZB) client plug-in for MediaPortal: it searches NZB sites,
sends releases to SABnzbd and shows the download queue and history inside
MediaPortal, including trailer / TV series / movie integration hooks.

This repository is an **unofficial port for MediaPortal 1.39 (x86 + x64)** of
mpNZB 1.5.5.0 (Dustin Brett / Shukuyen, `github.com/Shukuyen/mpNZB`). The upstream
readme is `README-upstream.md`.

## Version and package

| Item | Value |
|---|---|
| Version | **1.5.7.0** (upstream 1.5.5.0, HEAD 93e2b3d) |
| Package | `dist/mpNZB-1.5.7.0-MP139.mpe1` - 2 payload files |
| Plugin | `%Plugins%\Windows\mpNZB.dll` - AnyCPU, .NET Framework 4.7.2, 86.528 B |
| Data | `%Plugins%\Windows\Sites.xml` (upstream site definitions) |
| Skin | layouts are owned by the MediaPortal 1.39 skin packages; none shipped in the package |
| Icon | `Installer\logo.png` (package icon) |

Note: the upstream SABnzbd/NZB site URLs are from 2013; the plug-in loads and runs
but many of the bundled Usenet search sites are dead (see the compatibility list).

## Changes made for the port

- Compiled against the MediaPortal 1.39 assemblies (upstream referenced its own
  `Libraries\Core.dll`, `Databases.dll`, `Dialogs.dll`, `Utils.dll`,
  `Common.Utils.dll` copies), target framework .NET Framework 4.7.2, AnyCPU.
- No source code changes.
- Package from `Installer/mpNzb_1.5.5.xmp2` via `tools/xmp2_to_template.py`,
  `MpeIndex`, `tools/package.py`: version 1.5.5.999; dependency on MediaPortal
  widened from "1.1.6.27644 only" to 1.4.0.0 - 1.999 (warning only);
  destinations `%Base%\plugins\windows\*` corrected to `%Plugins%\Windows\*`.
- 1.5.7.0: removed all `%Skin%` payload (bundled `Skins/` tree and the old
  `mpNZB.xml` copy); package keeps only `mpNZB.dll` and `Sites.xml`.

## Verification

| Check | Result |
|---|---|
| Build x64 / x86 against 1.39 | Release build, 0 errors (MSBuild, Build Tools 18) |
| Client x64 | `PluginManager: '...\mpNZB.dll' file version: 1.5.5.0`, `End loading` 225 ms, no errors |
| Client x86 | same, `End loading` 224 ms, no errors |
| Package install (x64) | 6 files written; plugin loads from the package |

Origin and licence: see `NOTICE.md`.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (mpNZB, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![mpNZB - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![mpNZB - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![mpNZB - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![mpNZB - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
