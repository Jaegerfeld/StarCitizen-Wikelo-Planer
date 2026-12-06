# StarCitizen-Wikelo-Planer

**Version 1.1.0** · 🇩🇪 Deutsch · [🇬🇧 English](README.md)

Ein Ressourcen-Planer für **Wikelo's Emporium** in *Star Citizen*: Du trägst deinen
Ressourcen-Bestand ein und siehst sofort, **welche Wikelo-Angebote du bekommst** –
zuoberst die sofort verfügbaren, darunter nach **Beschaffungsaufwand gestaffelt**.

**▶ Online nutzen:** im SC Cockpit: https://jaegerfeld.github.io/sc-cockpit/#/werkstatt/wikelo · Einzelseite: https://jaegerfeld.github.io/StarCitizen-Wikelo-Planer/app.html
**▶ Offline nutzen:** [`SC_Wikelo_Planer.html`](SC_Wikelo_Planer.html) herunterladen und per Doppelklick öffnen.

Die ganze App ist **eine eigenständige HTML-Datei** – offline, kein Server, keine Installation.
Die Oberfläche ist **zweisprachig (Deutsch/Englisch)**, umschaltbar im Header.

![Übersicht](docs/screenshots/planer_uebersicht.png)

---

## Funktionen

- **Bestand eintragen** – links alle Zutaten, gruppiert nach Beschaffungsquelle (Währung / Mining /
  Creature-Loot / Contested Zone / craftbar …). Menge per **+/−**, **Mausrad**, **Rechtsklick**
  oder **Modifier-Klick** (Klick auf die Zeile schaltet 0↔1, Shift +10 · Strg +50 · Alt +100; die Knöpfe +/− zählen je 1).
- **Schnell-Eingabe** – Kommando-Leiste: `carinite 50` setzt, `name +10` addiert, mit Autovervollständigung.
- **Angebote gestaffelt nach Aufwand** – *Sofort verfügbar → 1 fehlt → 2 fehlen → 3+*. Oder nach Artikelgruppe.
- **Aufwand-Sterne (1–5)** – mengengewichtet: Summe aus *fehlender Menge × Beschaffungskosten je Quelle*,
  log-gestaucht. „Wikelo Arrive" ≈ 1★, eine Idris ≈ 5★.
- **„Fehlendes beschaffen"** je Angebot – Bauplan-Rezepte für craftbare Zutaten, Wikelo-Favor-Umrechnung,
  Erz-Preis-Hinweise.
- **Täglich frische Daten:** die Online-Version wird jeden Tag neu gebaut (GitHub Actions, 05:00 UTC).
  Der Knopf **„Neuesten Stand laden (GitHub)“** in der App holt die `data.json` dieses Builds von
  GitHub Pages – auch aus einer Offline-Kopie heraus – statt seeknd und star-head direkt
  abzufragen; lokal gecacht, Rechtsklick setzt auf die eingebauten Daten zurück.
- **Reputations-Filter**, zurückgezogene ausblenden, **Bestand speichern/laden** als `SC_Wikelo_Bestand.json`.

## Selbst neu bauen / aktualisieren

- **Windows:** [`Wikelo_Planer_aktualisieren.bat`](Wikelo_Planer_aktualisieren.bat) doppelklicken
- **Linux/macOS:** `./Wikelo_Planer_aktualisieren.sh`
- **direkt:** `python wikelo_planer_bauen.py`

Voraussetzung: **Python 3.9+**, **keine** externen Pakete (nur Standardbibliothek). Erzeugt
`SC_Wikelo_Planer.html` im selben Ordner. Alternativ einfach **„Neuesten Stand laden (GitHub)“** in der App.

## Datenquellen & Credits

- **Wikelo-Angebote:** community-Datenbank *Wikelo's Emporium Reference*
  ([seeknd.github.io/Wikelo](https://seeknd.github.io/Wikelo/))
- **Bauplan-Rezepte:** [star-head.de](https://star-head.de) (offene API)
- **Erz-Preise:** [star-head.de](https://star-head.de) (Verkaufspreise je Shop mit Ort; dieselbe Quelle wie im Handels-Planer)

Alle Quellen mit Bedingungen: [QUELLEN.md](QUELLEN.md).

Die Daten sind patch-abhängig und rotieren – im Zweifel im Spiel gegenprüfen.

## Experimentell

[`experimental/ocr/`](experimental/ocr/) – Vorarbeit, um den Bestand automatisch per OCR zu lesen.
Derzeit zurückgestellt, weil das SC-Inventar nur Icons ohne Namen zeigt; Details dort.

## Haftung

This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved. Alle Angaben ohne Gewähr.

## KI-Hinweis

> Dieses Projekt entstand als Erkundung KI-gestützter Softwareentwicklung.
> Der Code wurde weit überwiegend mit [Claude Code](https://claude.com/claude-code) (Anthropic) erstellt.

## Lizenz

[BSD-3-Clause](LICENSE) · © 2026 Robert Seebauer
