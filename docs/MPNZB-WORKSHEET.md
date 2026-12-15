# mpNZB 1.5.5.0 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/Shukuyen/mpNZB`, HEAD `93e2b3d` ("Update README.md"), Code seit 2013 unveraendert |
| Version | 1.5.5.0, Dustin Brett (Shukuyen), .NET 3.5 |
| Installer | `Installer/mpNzb_1.5.5.xmp2` (6 Ziele, davon 4 `%Base%\plugins\windows\*` — falscher Platzhalter) |

## Build und Test

1. `build_plugin.py ... mpNZB/mpNZB.csproj x64 AnyCPU`: 0 Fehler (8 Warnungen); `mpNZB.dll` AnyCPU, 86.528 B.
2. Client x64: `file version: 1.5.5.0`, End loading 225 ms, keine Fehler (erster Versuch, kein Quellfix noetig).
3. Build x86: 0 Fehler (10 Warnungen); Client x86: End loading 224 ms, keine Fehler.

## Paket

Template aus xmp2 (`tools/xmp2_to_template.py`): Version 1.5.5.999, MP-Dependency 1.4.0.0-1.999 WarnOnly,
Ziele `%Base%\plugins\windows\*` -> `%Plugins%\Windows\*` (4 Ersetzungen), Lokalpfade `mpNZB.dll` -> `..\build\mpNZB.dll`, `mpNZB.xml` -> `..\Installer\mpNZB.xml`.
MpeIndex `installable=3`, `package.py` -> 4 Dateien, 72.984 B, SHA-256
`8023f4ab48aef301578501f07af36c075b5bccd1aefc5037e05e4ceed82a5628`.
`mpei_install.py` x64: 6 Dateien geschrieben; Client laedt die DLL aus dem Paket.

Hinweis: Die gebuendelten Usenet-Suchseiten sind von 2013, viele davon sind tot; das Plugin selbst laedt und startet.
