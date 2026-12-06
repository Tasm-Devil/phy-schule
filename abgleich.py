#!/usr/bin/env python3
"""Abgleich für phy-schule.de

Quelle jeder Simulation ist ihr Ordner in diesem Repository (<slug>/index.html, bei Lernpaketen auch imsmanifest.xml).
Das Skript
  1. prüft, dass der Lehrermodus überall aus ist (const LEHRERMODUS = false),
  2. legt eine Kopie in den Themenordner in ~/Cloud (Pfad unter "cloud" in inhalte.json); dort liegen auch Planung
     und SCORM-Paket. Die Kopie wird nie bearbeitet, ein Hinweis daneben sagt das,
  3. baut die Liste auf der Startseite neu (zwischen INHALTE:ANFANG/ENDE und THEMEN:ANFANG/ENDE),
  4. nimmt mit --vorschau die Vorschaubilder neu auf (Chrome headless).

    python3 abgleich.py              # prüfen, Kopien in die Cloud, Startseite bauen
    python3 abgleich.py --vorschau   # zusätzlich Vorschaubilder

Hochgeladen wird nichts: danach mit git prüfen, committen und pushen. Das SCORM-Paket baut der Skill lernsimulation
im Cloud-Ordner (paket.py), nicht hier.
"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLOUD = Path.home() / "Cloud"
ANFANG, ENDE = "<!-- INHALTE:ANFANG -->", "<!-- INHALTE:ENDE -->"


def laden():
    return json.loads((ROOT / "inhalte.json").read_text(encoding="utf-8"))


HINWEIS = """Diese Kopie nicht bearbeiten.

Die Quelle von {datei} ist {slug}/index.html im Repository phy-schule (~/coding/phy-schule,
https://github.com/Tasm-Devil/phy-schule). Dort ändern, dann `python3 abgleich.py` ausführen:
Das Skript legt die Kopie wieder hierher. Planung und SCORM-Paket bleiben in diesem Ordner.
"""


def kopieren(inhalte):
    fehler = []
    for e in inhalte:
        quelle = ROOT / e["slug"] / "index.html"
        ziel = CLOUD / e["cloud"]
        if not quelle.is_file():
            fehler.append(f"{e['slug']}: {quelle} fehlt")
            continue
        daten = quelle.read_bytes()
        if re.search(rb"const LEHRERMODUS\s*=\s*true", daten):
            fehler.append(f"{e['slug']}: LEHRERMODUS steht auf true, bitte auf false setzen (nichts kopiert)")
            continue
        if not ziel.parent.is_dir():
            fehler.append(f"{e['slug']}: Cloud-Ordner fehlt ({ziel.parent})")
            continue
        paare = [(quelle, ziel)]
        manifest = ROOT / e["slug"] / "imsmanifest.xml"
        if manifest.is_file():
            paare.append((manifest, ziel.parent / "imsmanifest.xml"))
        for q, z in paare:
            if z.is_file() and z.read_bytes() == q.read_bytes():
                continue
            shutil.copyfile(q, z)
            print("Kopie in der Cloud aktualisiert:", z.relative_to(CLOUD))
        hinweis = ziel.parent / "Hinweis - Quelle im Repository phy-schule.txt"
        text = HINWEIS.format(datei=ziel.name, slug=e["slug"])
        if not hinweis.is_file() or hinweis.read_text(encoding="utf-8") != text:
            hinweis.write_text(text, encoding="utf-8")
    return fehler


def vorschau(inhalte):
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        for e in inhalte:
            seite = (ROOT / e["slug"] / "index.html").as_uri() + e.get("vorschau", "")
            roh = Path(tmp) / f"{e['slug']}.png"
            subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--no-first-run", f"--user-data-dir={tmp}/profil", "--window-size=1600,900",
                            "--virtual-time-budget=6000", f"--screenshot={roh}", seite],
                           capture_output=True, timeout=120)
            if not roh.is_file():
                print("Vorschau fehlgeschlagen:", e["slug"])
                continue
            bild = Image.open(roh).convert("RGB").resize((800, 450), Image.LANCZOS)
            bild.save(ROOT / e["slug"] / "vorschau.webp", quality=82, method=6)
            print("Vorschau:", e["slug"])


def art_text(e):
    stufe = e["stufe"]
    if stufe == "Oberstufe":
        return f"{e['art']} für die Oberstufe"
    return f"{e['art']} für {stufe}"


def anker(thema):
    t = thema.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def ersetzen(text, anfang, ende, inhalt, einzug):
    a, b = text.index(anfang) + len(anfang), text.index(ende)
    return text[:a] + "\n" + inhalt + "\n" + einzug + text[b:]


def startseite(inhalte):
    themen = {}
    for e in inhalte:
        themen.setdefault(e["thema"], []).append(e)
    teile = []
    for thema, liste in themen.items():
        a = anker(thema)
        teile.append(f'      <section class="thema" id="{a}" aria-labelledby="t-{a}">')
        teile.append(f'        <h2 id="t-{a}">{html.escape(thema)}</h2>')
        teile.append('        <ul class="eintraege">')
        for e in liste:
            bild = ""
            if (ROOT / e["slug"] / "vorschau.webp").is_file():
                bild = (f'<img src="{e["slug"]}/vorschau.webp" alt="" width="800" height="450" '
                        f'loading="lazy" decoding="async">')
            teile.append(
                f'          <li><a class="eintrag" href="{e["slug"]}/">'
                f'<span class="bild">{bild}</span>'
                f'<span class="name">{html.escape(e["titel"])}</span>'
                f'<span class="art">{html.escape(art_text(e))}</span>'
                f'<span class="text">{html.escape(e["text"])}</span></a></li>')
        teile.append("        </ul>")
        teile.append("      </section>")
    sprung = [f'        <li><a href="#{anker(t)}">{html.escape(t)}</a></li>' for t in themen]
    seite = ROOT / "index.html"
    text = seite.read_text(encoding="utf-8")
    neu = ersetzen(text, ANFANG, ENDE, "\n".join(teile), "      ")
    neu = ersetzen(neu, "<!-- THEMEN:ANFANG -->", "<!-- THEMEN:ENDE -->", "\n".join(sprung), "        ")
    if neu != text:
        seite.write_text(neu, encoding="utf-8")
        print("Startseite neu gebaut")


def main():
    inhalte = laden()
    fehler = kopieren(inhalte)
    if "--vorschau" in sys.argv:
        vorschau(inhalte)
    startseite(inhalte)
    for f in fehler:
        print("FEHLER:", f, file=sys.stderr)
    subprocess.run(["git", "-C", str(ROOT), "status", "--short"])
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()
