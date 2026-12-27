# Phase 2: Die Siedler IV als Referenz

Stand 27. Dezember 2026, 15 Uhr. Auf Deutsch, weil die Gründer danach entscheiden. Wo ein älterer Text hier etwas anderes sagt, gilt diese Seite.

## Das Ziel

1. **IV zuerst.** Hauptmenü und Spiel sehen aus und laufen wie in der History Edition (HE), dazu das neue Speichermenü.
2. **Darauf die Oberfläche von Settlers United in HD.** Bilder des HD-Patches kommen immer aus der Installation des Spielers, nie in unsere Dateien.
   Original und HD sind **eine** Oberfläche: dieselben Plätze und Größen, nur die Auflösung der Bilder ist anders. Mit HD-Patch zeigt sie dessen Bilder, ohne ihn die des Originals.
3. **Wenige Optionen.** In der Partie nur, was wirklich wichtig ist. Jede weitere braucht eine Begründung.
4. **I bis III danach** nach demselben Muster, jedes Spiel mit seiner eigenen Oberfläche. Das Handy kommt zum Schluss: gleicher Ablauf, für den Finger gebaut.

## Vier Vorgaben

| | Original | Modern | Modern-UBO | Modern-UBO-Test |
|---|---|---|---|---|
| Regeln und Balance | wie die HE, mit ihren Fehlern | Balance der HE | neueste UBO | Testversion von UBO |
| Fehler behoben | nein | ja | ja | ja |
| Transport+, Baustellen fordern richtig an | nein | ja | ja | ja |
| Siedlerlimit | wie die HE | keins | keins | keins |
| Arbeitsbereich neuer Gebäude | am Eingang | am Eingang | am Eingang, bei Farmen und Imkern auf Ertrag optimiert wie in UBO | wie UBO |
| Markierung | | Standard, immer in Kampagnen | | experimentell |

- **Offen:** Ob Farmen auch in „Modern“ die optimierten Bereiche bekommen, und welche der drei modernen Vorgaben für neue Spieler ausgewählt ist (Vorschlag: „Modern“).
- Beim Setzen eines Gebäudes ist sein Arbeitsbereich nicht zu sehen.
- **Kartenvorgaben** stehen getrennt davon: zuerst nur Friedenszeit und Plätze auf Fähren (15 oder 30), weitere später.
- **Friedenszeit:** ein Menü mit drei Zeiten: Frieden, Saboteure, Diebe. Voreingestellt sind 60 Minuten für alle; solange niemand die beiden anderen ändert, folgen sie der ersten. Dazu eine klare Friedensgrenze.
  Offen bis zum Entwurf: welche Achse, was mit dem geschieht, der sie übertritt, und ob Türme bis dahin Land dahinter nehmen.
- **Grafik gehört nicht zu den Vorgaben.** Sie wird an einer Stelle eingestellt: Original oder HD, Schärfe (aus, normal, maximal), Bilder pro Sekunde, Größe der Oberfläche.
- **Computergegner:** „Original“ mit 2 Stufen, das ist der Standard, und „Modern“ mit 3 Stufen. Sonst nichts.

## Die Schritte

| | Was | Wer | Fertig, wenn |
|---|---|---|---|
| 1 | Bilder jeder Seite der HE, 1920×1080, Deutsch (Liste unten) | Gründer | sie bei dir im Ordner liegen (nie hier im Repository) |
| 2 | Optionen durchgehen: [ui/options-iv.md](ui/options-iv.md), Ort für Ort | Gründer mit dir | jede Zeile entschieden ist |
| 3 | Entwürfe: Hauptmenü, Menü in der Partie, Seite vor der Partie (Aufgabe #9) | du | es ein Ja zu den Bildern gibt |
| 4 | Diese Seiten bauen, eine nach der anderen | du | je Seite ein Pull Request mit Bild vorher und nachher |
| 5 | Oberfläche in der Partie: erst wie die HE, dann wie Settlers United in HD (#7) | du | eine Partie damit von Anfang bis Ende geht |
| 6 | Simulation gegen die Dateien der HE und von UBO prüfen, auch jede XML-Datei | Maintainer | eine Tabelle sagt: von dort gelesen, eigene Zahl, abweichend |
| 7 | Computergegner „Modern“ (#10, [ai/](ai/README.md)) | du, nebenher | die Ziele in #10 erreicht sind |
| 8 | Einmaliges Zurücksetzen, dann Testpartien | beide | |

Fehler in I bis IV werden währenddessen weiter behoben, vom Maintainer. Er ändert Menüs, Oberfläche und Computergegner von IV sonst nicht mehr.

## Das Zurücksetzen (Schritt 8)

Mit der neuen Oberfläche beginnt jeder einmal von vorn: alle Einstellungen, Tasten und Profile, auch die Fragen vom ersten Start. Es bleiben das Konto, Karten, **Spielstände, Aufzeichnungen und der Fortschritt der Kampagnen**:
Kein Update darf sie löschen. Die alten Einstellungen liegen als Kopie daneben. Ein Knopf bei den Experten macht dasselbe zum Testen.

## Welche Seiten der HE

- **Menü:** Hauptmenü; jede Kampagne mit Auswahl, Missionskarte und Briefing; Einzelspieler mit Kartenliste und Partie einstellen; Zufallskarte; Mehrspieler mit Liste und Raum; Laden; Tutorial; jede Seite der Einstellungen
- **In der Partie:** die Leiste mit jedem Reiter und jeder Unterseite; ein gewähltes Gebäude jeder Art (Wohnhaus, Werkstatt, Schmiede, Turm, Burg, Kaserne, Lager, Marktplatz, Hafen); gewählte Siedler, Soldaten, Schiffe, Maschinen; Meldungen; das Menü; Speichern; die Statistik am Ende
- Dieselben Seiten mit Settlers United und HD-Patch für Schritt 5
- Die HE braucht Ubisoft Connect mit eigener Anmeldung. Am einfachsten sind Bilder vom gewöhnlichen PC der Gründer.
