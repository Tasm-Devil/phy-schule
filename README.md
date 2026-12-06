# phy-schule.de

Simulationen und Spiele für den Physikunterricht. Alles läuft direkt im Browser, ohne Anmeldung und ohne Cookies.
Ein privates Projekt von Pascal Deneaux, inspiriert von [inf-schule.de](https://inf-schule.de).

| Thema | Inhalt | Stufe |
|---|---|---|
| Optik | [Speerfischen](speerfischen/) (Spiel) | Klasse 8 |
| Elektrizität | [Ladung und Stromstärke](ladung-und-stromstaerke/) | Oberstufe |
| Wellen | [Doppler-Effekt](dopplereffekt/) | Oberstufe |
| Quantenobjekte | [Der Fotoeffekt](fotoeffekt/), [Die De-Broglie-Wellenlänge](de-broglie/) | Oberstufe |
| Atomphysik | [Energiestufen im Atom](energiestufen/), [Energiestufen im Einsatz](energiestufen-im-einsatz/) | Oberstufe |

## Aufbau
- `<name>/index.html`: jede Simulation ist eine einzelne Datei ohne Abhängigkeiten. **Das hier ist die Quelle.**
  Lernpakete (SCORM 1.2) haben daneben `imsmanifest.xml`.
- `inhalte.json`: alle Inhalte mit Titel, Thema, Stufe, Kurztext und dem Ablageort der Kopie.
- `abgleich.py`: prüft den Lehrermodus, legt Kopien in die Unterrichtsordner, baut die Liste auf der Startseite
  (zwischen `INHALTE:ANFANG` und `INHALTE:ENDE`), mit `--vorschau` auch die Vorschaubilder.
- Lehrermodus in den Simulationen: Strg + Umschalt + L.

## Lizenz
Code und Simulationen: MIT, © 2026 Pascal Deneaux. Schriften (Atkinson Hyperlegible Next, Source Serif 4):
SIL Open Font License 1.1, siehe `fonts/OFL.txt`.
