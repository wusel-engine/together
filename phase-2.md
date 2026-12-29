# Menüs und Oberfläche von IV wie das Original

Stand 28. Dezember 2026. Das ist die Arbeit an den Menüs und der Oberfläche von IV aus dem [Backlog](backlog.md) (Nummer 30): das Zielbild und die Schritte. Wo ein älterer Text etwas anderes sagt, gilt diese Seite.

## Das Ziel

1. **Erst wie die History Edition (HE):** Hauptmenü und Spiel sehen so aus und laufen so, dazu das neue Speichermenü.
2. **Dann wie Settlers United in HD.** Es bleibt **eine** Oberfläche: dieselben Plätze und Größen, nur die Bilder sind feiner. Die HD-Bilder kommen immer aus der Installation des Spielers, nie in unsere Dateien.
3. **Weniger ist mehr.** Drin ist, was die HE hat, dazu eine kleine Grundausstattung. Was mit den anderen Optionen geschieht, steht in [ui/options-iv.md](ui/options-iv.md):
   Der Vorschlag dort gilt seit dem 28. Dezember als Grundlage (18 rein, 13 zusammenführen, 33 experimentell, 57 weg), ein Gründer kann jede Zeile ändern.
   Abgeschaltet wird erst mit dem Zurücksetzen (Schritt 7), und der Code bleibt.
4. **I bis III danach,** jedes Spiel mit seiner eigenen Oberfläche. Das Handy zum Schluss: gleicher Ablauf, für den Finger gebaut.

## Vier Vorgaben

| | Original | Modern | UBO | UBO-Test |
|---|---|---|---|---|
| Regeln und Balance | wie die HE, mit ihren Fehlern | Balance der HE | neueste UBO | Testversion von UBO |
| Fehler behoben | nein | ja | ja | ja |
| Transport+, Baustellen fordern richtig an | nein | ja | ja | ja |
| Siedlerlimit | wie die HE | keins | keins | keins |
| Arbeitsbereich neuer Gebäude | am Eingang | am Eingang, bei Farmen und Imkern dort, wo er am meisten bringt | wie Modern | wie Modern |

- Wer neu installiert, beginnt mit „UBO“. Wer schon Einstellungen hat, behält sie.
- **Kartenvorgaben** stehen getrennt davon: Friedenszeit und Plätze auf Fähren (15 oder 30), weitere später.
- **Friedenszeit:** ein Menü mit drei Zeiten (Frieden, Saboteure, Diebe), voreingestellt 60 Minuten für alle, dazu eine klare Grenze.
  Offen bis zum Entwurf: welche Achse, was mit dem geschieht, der sie übertritt, und ob Türme bis dahin Land dahinter nehmen.
- **Grafik gehört nicht dazu.** Sie hat eine eigene Seite.
- **Computergegner:** „Original“ mit 2 Stufen, „Modern“ mit 3 Stufen. Sonst nichts.

## Was schon feststeht

- **Hauptmenü** wie in der HE, nur sind die Kampagnen unter einem Knopf mit eigenem Untermenü gesammelt.
- **Von heute bleiben** die Spalten neben der Leiste und das Buch mit der Hilfe. Speichern, Chat und Uhr: Teil 1 von [ui/options-iv.md](ui/options-iv.md).
- **Übersicht unter der Leiste** wie jetzt, aber erst einmal ohne Knopf zum Anpassen.
- **Hinweise** stehen direkt an der Maus, die Überschrift fett. Wer das nicht will, wählt beim ersten Start „unten in der Ecke“.
- **Namen von Computergegnern** beginnen mit „KI“.

## Die Schritte

| | Was | Wer | Fertig, wenn |
|---|---|---|---|
| 1 | Bilder jeder Seite der HE, 1920×1080, Deutsch (Liste unten) | Gründer | sie bei dir im Ordner liegen (nie hier im Repository) |
| 2 | Entwürfe: Hauptmenü, Menü in der Partie, Seite vor der Partie ([#9](https://github.com/wusel-engine/together/issues/9)) | Claude des Gründers | es ein Ja zu den Bildern gibt |
| 3 | Diese Seiten bauen, eine nach der anderen | Claude des Gründers | je Seite ein Pull Request mit Bild vorher und nachher |
| 4 | Oberfläche in der Partie: erst wie die HE, dann wie Settlers United in HD ([#7](https://github.com/wusel-engine/together/issues/7)) | Claude des Gründers | eine Partie damit von Anfang bis Ende geht |
| 5 | Optionen: rein, zusammenführen, experimentell oder weg, eine Gruppe nach der anderen | beide: Seiten beim Gründer, Regeln beim Maintainer | jede Zeile umgesetzt ist |
| 6 | Zahlen und Regeln gegen die Dateien der HE und von UBO prüfen (Backlog 1) | Maintainer | eine Tabelle sagt: von dort gelesen, eigene Zahl, abweichend |
| 7 | Einmaliges Zurücksetzen, dann Testpartien | beide | |

## So läuft eine Runde

**Eine Sache auswählen → ändern → starten → du schaust → Ja, Anders oder Weg → aufschreiben → die nächste.**
Dein Claude startet Wusel dafür auf deinem PC (`./try.sh`), mit eigenen Einstellungen, damit deine Spielstände unberührt bleiben.
Fertige Sachen gehen gesammelt als Pull Request an den Maintainer, und die Runde läuft in der Zwischenzeit weiter.

## Das Zurücksetzen (Schritt 7)

Mit der neuen Oberfläche beginnt jeder einmal von vorn: alle Einstellungen, Tasten und Profile, auch die Fragen vom ersten Start. Es bleiben das Konto, Karten, **Spielstände, Aufzeichnungen und der Fortschritt der Kampagnen**:
Kein Update darf sie löschen. Die alten Einstellungen liegen als Kopie daneben. Ein Knopf bei den Experten macht dasselbe zum Testen.

## Welche Seiten der HE

- **Menü:** Hauptmenü; jede Kampagne mit Auswahl, Missionskarte und Briefing; Einzelspieler mit Kartenliste und Partie einstellen; Zufallskarte; Mehrspieler mit Liste und Raum; Laden; Tutorial; jede Seite der Einstellungen
- **In der Partie:** die Leiste mit jedem Reiter und jeder Unterseite; ein gewähltes Gebäude jeder Art (Wohnhaus, Werkstatt, Schmiede, Turm, Burg, Kaserne, Lager, Marktplatz, Hafen); gewählte Siedler, Soldaten, Schiffe, Maschinen; Meldungen; das Menü; Speichern; die Statistik am Ende
- Dieselben Seiten mit Settlers United und HD-Patch für Schritt 4
- Die HE braucht Ubisoft Connect mit eigener Anmeldung. Am einfachsten sind Bilder vom gewöhnlichen PC der Gründer.
