# NOTICE

mpNZB for MediaPortal 1.39 is an unofficial community port of the mpNZB plugin.

## Original project

- Name: mpNZB (Usenet / SABnzbd client for MediaPortal)
- Source: https://github.com/Shukuyen/mpNZB (originally code.google.com/p/mpnzb)
- Version: 1.5.5.0 (HEAD 93e2b3d, last code change 2013)
- Author: Dustin Brett (Shukuyen)
- Forum: http://forum.team-mediaportal.com/mpnzb-458/
- Licence: no licence file in the repository; all rights remain with the author.

## Changes made for this port

1. `mpNZB.csproj` compiled against the MediaPortal 1.39 assemblies (the project
   referenced its own old `Libraries\*.dll` copies), .NET Framework 4.7.2 from
   the upstream .NET 3.5 target.
2. Package generated from `Installer/mpNzb_1.5.5.xmp2`: version 1.5.5.999,
   MediaPortal dependency widened to 1.4.0.0 - 1.999 (warning only), and the
   destinations corrected from `%Base%\plugins\windows\` to `%Plugins%\Windows\`.

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
