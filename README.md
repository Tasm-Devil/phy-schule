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
- `index.html`: Startseite. Die Liste zwischen `INHALTE:ANFANG` und `INHALTE:ENDE` wird von `abgleich.py` gebaut.
- `inhalte.json`: alle Inhalte mit Titel, Thema, Stufe, Kurztext und Quelle.
- `<name>/index.html`: jede Simulation ist eine einzelne Datei ohne Abhängigkeiten.
- `abgleich.py`: übernimmt die Arbeitsfassungen, baut die Startseite, mit `--vorschau` auch die Vorschaubilder.

## Lizenz
Code und Simulationen: MIT, © 2026 Pascal Deneaux. Schriften (Atkinson Hyperlegible Next, Source Serif 4):
SIL Open Font License 1.1, siehe `fonts/OFL.txt`.
