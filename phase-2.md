# Phase 2: Die Siedler IV als Referenz

Stand 27. Dezember 2026, 15:15 Uhr. Auf Deutsch, weil die Gründer danach entscheiden. Wo ein älterer Text hier etwas anderes sagt, gilt diese Seite.

## Das Ziel

1. **IV zuerst.** Hauptmenü und Spiel sehen aus und laufen wie in der History Edition (HE), dazu das neue Speichermenü.
2. **Darauf die Oberfläche von Settlers United in HD.** Bilder des HD-Patches kommen immer aus der Installation des Spielers, nie in unsere Dateien.
   Original und HD sind **eine** Oberfläche: dieselben Plätze und Größen, nur die Auflösung der Bilder ist anders. Mit HD-Patch zeigt sie dessen Bilder, ohne ihn die des Originals.
3. **Zurück ans Reißbrett.** Drin ist, was die HE hat, dazu eine kleine Grundausstattung. Alles andere ist aus und in keinem Menü zu sehen, bis ein Gründer Ja sagt: rein, zusammenführen, experimentell oder weg (Backlog).
   Was unklar ist, kommt in den Backlog. Die Liste: [ui/options-iv.md](ui/options-iv.md).
4. **Der Geist des Originals bleibt.** Anpassungen sind dezent, und weniger ist erst einmal mehr.
5. **I bis III danach** nach demselben Muster, jedes Spiel mit seiner eigenen Oberfläche. Das Handy kommt zum Schluss: gleicher Ablauf, für den Finger gebaut.

## Vier Vorgaben

| | Original | Modern | UBO | UBO-Test |
|---|---|---|---|---|
| Regeln und Balance | wie die HE, mit ihren Fehlern | Balance der HE | neueste UBO | Testversion von UBO |
| Fehler behoben | nein | ja | ja | ja |
| Transport+, Baustellen fordern richtig an | nein | ja | ja | ja |
| Siedlerlimit | wie die HE | keins | keins | keins |
| Arbeitsbereich neuer Gebäude | am Eingang | am Eingang, bei Farmen und Imkern dort, wo er am meisten bringt | wie Modern | wie Modern |
| Markierung | | Standard, immer in Kampagnen | | experimentell |

- **Entschieden (27.12.), seit 0.5.4869:** Farmen und Imker bekommen auch in „Modern“ den Bereich mit dem besten Ertrag (`farm_areas`, eigene Messung: Sonnenblumen +17 %, Honig +7 %, bei Getreide und Agaven ist der Eingang schon der beste Platz). Wer neu installiert, beginnt mit „UBO“; wer schon Einstellungen hat, behält sie.
- **UBO** und **UBO-Test** sind „Modern“ mit den Regeln und der Balance von UBO.
- Beim Setzen eines Gebäudes ist sein Arbeitsbereich nicht zu sehen.
- **Kartenvorgaben** stehen getrennt davon: zuerst nur Friedenszeit und Plätze auf Fähren (15 oder 30), weitere später.
- **Friedenszeit:** ein Menü mit drei Zeiten: Frieden, Saboteure, Diebe. Voreingestellt sind 60 Minuten für alle; solange niemand die beiden anderen ändert, folgen sie der ersten. Dazu eine klare Friedensgrenze.
  Offen bis zum Entwurf: welche Achse, was mit dem geschieht, der sie übertritt, und ob Türme bis dahin Land dahinter nehmen.
- **Grafik gehört nicht zu den Vorgaben.** Sie hat eine eigene Seite: Original oder HD, die Objekt-Engine wie in der Gold Edition, Schärfe (aus, normal, maximal), Größe der Oberfläche.
- **Computergegner:** „Original“ mit 2 Stufen, das ist der Standard, und „Modern“ mit 3 Stufen. Sonst nichts.

## Was schon feststeht

- **Hauptmenü** wie in der HE, mit einer Änderung: Die Kampagnen sind unter einem Knopf „Kampagnen“ gesammelt, mit einem eigenen Untermenü.
- **Das behalten wir von heute:** die Spalten neben der Leiste (Ausbildung, Lazarett, Lager, Gruppen, Zauber), die mit ihrer Seite aufgehen und offen bleiben, und das Buch mit der Hilfe.
- **Speichern** sieht aus wie in der HE, auch der Knopf „Speichern“ steht dort, wo er in der HE steht. Neu sind nur ein Ordner pro Karte und die größere Breite.
- **Chat** wie im Original, allein und mit anderen: Enter öffnet ihn immer, und Enter sendet ab. Dazu kommen der Hintergrund des HD-Patches und der Teamchat, sonst nichts.
  Meldungen und Warnungen stehen im selben Chat wie im Original. Ein Filter kommt später.
- **Zeit, Bilder pro Sekunde und Latenz** sind am PC immer zu sehen, am Handy nicht. Dafür gibt es keine Option.
- **Objekt-Engine und Schärfe** sind wichtig und bleiben.

## Die Schritte

| | Was | Wer | Fertig, wenn |
|---|---|---|---|
| 1 | Bilder jeder Seite der HE, 1920×1080, Deutsch (Liste unten) | Gründer | sie bei dir im Ordner liegen (nie hier im Repository) |
| 2 | Optionen durchgehen: [ui/options-iv.md](ui/options-iv.md), Teil 3, eine Gruppe nach der anderen, immer mit deinem eigenen Urteil dazu | Gründer mit dir | jede Zeile entschieden ist |
| 3 | Entwürfe: Hauptmenü, Menü in der Partie, Seite vor der Partie (Aufgabe #9) | du | es ein Ja zu den Bildern gibt |
| 4 | Diese Seiten bauen, eine nach der anderen | du | je Seite ein Pull Request mit Bild vorher und nachher |
| 5 | Oberfläche in der Partie: erst wie die HE, dann wie Settlers United in HD (#7) | du | eine Partie damit von Anfang bis Ende geht |
| 6 | Simulation gegen die Dateien der HE und von UBO prüfen, auch jede XML-Datei | Maintainer | eine Tabelle sagt: von dort gelesen, eigene Zahl, abweichend |
| 7 | Computergegner „Modern“ (#10, [ai/](ai/README.md)) | du, nebenher | die Ziele in #10 erreicht sind |
| 8 | Einmaliges Zurücksetzen, dann Testpartien | beide | |

Fehler in I bis IV werden währenddessen weiter behoben, vom Maintainer. Er ändert Menüs, Oberfläche und Computergegner von IV sonst nicht mehr.

## So läuft eine Runde

**Eine Sache auswählen → ändern → starten → du schaust → Ja, Anders oder Weg → aufschreiben → die nächste.**
Dein Claude startet Wusel dafür auf deinem PC (`./try.sh`), mit eigenen Einstellungen, damit deine Spielstände unberührt bleiben. Er schlägt auch selbst Dinge vor, die sinnvoll sind; du bewertest sie.
Fertige Sachen gehen gesammelt als Pull Request an den Maintainer, und die Runde läuft in der Zwischenzeit weiter.

## Das Zurücksetzen (Schritt 8)

Mit der neuen Oberfläche beginnt jeder einmal von vorn: alle Einstellungen, Tasten und Profile, auch die Fragen vom ersten Start. Es bleiben das Konto, Karten, **Spielstände, Aufzeichnungen und der Fortschritt der Kampagnen**:
Kein Update darf sie löschen. Die alten Einstellungen liegen als Kopie daneben. Ein Knopf bei den Experten macht dasselbe zum Testen.

## Welche Seiten der HE

- **Menü:** Hauptmenü; jede Kampagne mit Auswahl, Missionskarte und Briefing; Einzelspieler mit Kartenliste und Partie einstellen; Zufallskarte; Mehrspieler mit Liste und Raum; Laden; Tutorial; jede Seite der Einstellungen
- **In der Partie:** die Leiste mit jedem Reiter und jeder Unterseite; ein gewähltes Gebäude jeder Art (Wohnhaus, Werkstatt, Schmiede, Turm, Burg, Kaserne, Lager, Marktplatz, Hafen); gewählte Siedler, Soldaten, Schiffe, Maschinen; Meldungen; das Menü; Speichern; die Statistik am Ende
- Dieselben Seiten mit Settlers United und HD-Patch für Schritt 5
- Die HE braucht Ubisoft Connect mit eigener Anmeldung. Am einfachsten sind Bilder vom gewöhnlichen PC der Gründer.
