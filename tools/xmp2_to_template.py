# -*- coding: utf-8 -*-
"""mpNZB: Installer/mpNzb_1.5.5.xmp2 -> packaging/template.xml (MpeIndex-Schema)."""
import os
import xml.etree.ElementTree as ET

ROOT = r"C:\OpenCode\mpNZB"
SRC = os.path.join(ROOT, "Installer", "mpNzb_1.5.5.xmp2")
OUT = os.path.join(ROOT, "packaging", "template.xml")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

tree = ET.parse(SRC)
root = tree.getroot()
print("Kinder:", [c.tag for c in root])
for tag in ("ProjectSettings", "PluginDependencies", "IsSkin"):
    el = root.find(tag)
    if el is not None:
        root.remove(el)

ver = root.find("GeneralInfo/Version")
for k, v in zip(("Major", "Minor", "Build", "Revision"), (1, 5, 5, 999)):
    e = ver.find(k)
    if e is None:
        e = ET.SubElement(ver, k)
    e.text = str(v)

v = root.find("Version")
if v is not None:
    v.text = "2.0"

for dep in root.findall("./Dependencies/Items/DependencyItem"):
    if (dep.findtext("Type") or "") == "MediaPortal":
        mv = dep.find("MinVersion")
        for k, val in zip(("Major", "Minor", "Build", "Revision"), (1, 4, 0, 0)):
            mv.find(k).text = str(val)
        xv = dep.find("MaxVersion")
        for k in ("Major", "Minor", "Build", "Revision"):
            xv.find(k).text = "*"
        dep.find("WarnOnly").text = "true"

changed = {"dest": 0, "local": 0}
for el in root.iter("DestinationFilename"):
    if el.text and el.text.lower().startswith("%base%\\plugins\\windows\\"):
        el.text = "%Plugins%\\Windows\\" + el.text.split("\\")[-1]
        changed["dest"] += 1
for el in root.iter("LocalFileName"):
    t = (el.text or "").strip()
    if t.lower() == "mpnzb.dll":
        el.text = "..\\build\\mpNZB.dll"
        changed["local"] += 1
    elif t.lower() == "mpnzb.xml":
        el.text = "..\\Installer\\mpNZB.xml"
        changed["local"] += 1
print("geaendert:", changed)

tree.write(OUT, encoding="utf-8", xml_declaration=True)
r2 = ET.parse(OUT).getroot()
print("Gruppen:", [(g.get("Name"), len(g.findall("./Files/Items/FileItem"))) for g in r2.findall("./Groups/Items/GroupItem")])
for d in sorted({(fi.findtext("DestinationFilename") or "") for fi in r2.iter("FileItem")}):
    print("  ->", d)
