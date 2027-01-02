# Backlog

**Es gibt eine Liste, diese hier.** Keine zweite in anderen Dateien, Issues oder Nachrichten. Was zurückgestellt ist oder nicht drinsteht, nimmt nur ein Mensch wieder auf.

Vier Teile: **1. Allgemeines**, **2. Siedler I bis III**, **3. Siedler IV**, **4. 3D** für alle Spiele. In jedem Teil zuerst die Fehler, dann was geplant ist, von oben nach unten.
**Reihenfolge des Maintainers:** Teil 1, Version, Teil 2, Version, Teil 4, Version; danach Teil 3, soweit abgesprochen. Teil 3 macht der Owner mit seinem Claude. Diese drei Versionen bringt der Maintainer selbst heraus und berichtet nach jeder (Owner, 2. Januar 2027).

Fertiges verschwindet, Nummern bleiben. Neue Versionen: höchstens eine am Tag, außer etwas Ernstes ist kaputt. Rückmeldungen: erst alle lesen und Gleiches zusammenfassen, Unklares beim Tester nachfragen. Dann:
- **Ernstes** (Absturz, kaputter Spielstand, startet nicht): sofort.
- **Andere Fehler**: ohne Rückfrage in die nächste Version.
- **Neues, Wünsche, Geschmack**, was noch nicht auf der Liste steht: in seinem Teil unter „Pending“. Gebaut wird davon nichts, bis die Liste durch ist (Owner, 2. Januar 2027).

## 1. Allgemeines (Maintainer)

**Zuallererst**

| Nr. | Was |
|---|---|
| – | GitHub: Das Konto `wusel-engine` wird eine Organisation, Name und Adressen bleiben (Samstag, 2. Januar, sobald beide zugestimmt haben) (**Owner und Maintainer**) |

**Installer, zuerst**

| Nr. | Was |
|---|---|
| 54 | Installieren, Spiel wählen, Ordner finden und Einrichten sehen gleich aus. Kopien der Spiele und Zwischenspeicher liegen überall gleich, Altes wird einmal neu angelegt |

**Fehler**

| Spiel | Was man sieht |
|---|---|
| Alle | Eine gelöschte Karte kommt beim nächsten Start aus der eigenen Kopie zurück |
| Alle | Zufallskarte: Bei den Startwaren fehlen „Minimal“ und „Minimal+“ |
| Alle | Fehler melden: die Stelle im Bild einkreisen, und nach dem Abschicken geht die Partie gleich weiter |

**Hauptmenü und weiter**

| Nr. | Was |
|---|---|
| – | **Spielstände von selbst, in allen vier Spielen:** Jede Partie wird laufend gespeichert, man spielt jederzeit weiter. 30 Tage, Favoriten für immer; ab 5 GB je Spiel fragt Wusel, was gelöscht wird. Aufzeichnungen brauchen wenig Platz (kommt nach dem Installer, vor dem neuen Hauptmenü) |
| 54 | Startseite aufgeräumter und alle Seiten für alle vier Spiele gleich. „Modern“ heißt überall „Wusel“ |
| 54 | Die alten Hauptmenüs entfallen komplett, auch Code und Tests |
| – | Ersteinrichtung fragt auch: Vollbild oder Fenster |
| 60 | „Meine Meldungen“: eine einfache Liste mit Empfangen, In Arbeit, Veröffentlicht |
| 43 | Kleinere Updates und Downloads: nur der Unterschied zur vorigen Version, Bilder fürs Mischen nur bei Bedarf |
| 52 | Anleitung zum Mitmachen für Spieler mit KI-Programm, deutsch und englisch |
| – | Ein Balance-Team für Siedler IV aufbauen und je einen Maintainer für Siedler I, II und III finden, ohne Termin (**Owner und Maintainer**) |

**Version 0.6**

| Nr. | Was |
|---|---|
| 61 | Einmal alles aufräumen: Code, alte Reste, versteckte Schalter und Einstellungen; dabei alles schneller machen |
| 61 | Keine alten Formate mehr: Alles aus 0.5 (Spielstände, Aufzeichnungen, Einstellungen, Fortschritt) wird einmal umgewandelt, danach gilt nur noch das neue |

**Zurückgestellt**

| Nr. | Was |
|---|---|
| 33 | Karten der 16 Bundesländer |
| 20 | Wer hat einen Mac und startet Wusel einmal? |

## 2. Siedler I bis III (Maintainer)

**Fehler**

| Spiel | Was man sieht |
|---|---|
| III | „Quest of the Amazons“ wird nicht erkannt, wenn die Missionen der Erweiterung fehlen |
| III | Nur die GOG-Ausgabe: Missionen sprechen nur auf Deutsch |
| II | Unvollständige Kopie des Spiels: Beschriftungen und Logo fehlen, und niemand sagt es |
| II | Tablet: etwa 37 Bilder je Sekunde (waren 14), Ziel sind 60 |
| I | Bei schmalem Fenster liegt „Suche einen Platz …“ über der Uhr |
| II, III | Andere Sprachen der GOG-Ausgaben: II auf Polnisch startet keine Karte, III auf Deutsch kennt Kartennamen nicht |
| I bis III | Die Grafik ist auch mit „Original“ die beste, und es gibt keinen Regler für die Schärfe |

**Geplant**

| Nr. | Was |
|---|---|
| 53 | Widelands wie eine Erweiterung von II: Oberfläche, Bilder und Namen von II, erweitert, wo es mehr gibt |
| 48 | II in den Bildern von III und IV: Hauptgebäude neu gezeichnet, näher am Original; zuerst Entwürfe |
| 56 | Lektionen für II, wie es sie für IV gibt |

## 3. Siedler IV (Owner mit Claude)

Die Nummer des Pakets ist die Reihenfolge. Gebaut wird jedes erst, wenn der Owner es sagt. 0 bis 4, 6 und 8 sind beschlossen, 5, 7 und 9 werden noch im Einzelnen geplant.

**Paket 0: Kleine Fehler**

| Nr. | Was man sieht |
|---|---|
| B6 | Neue Spezialisten kommen ungefragt zur Auswahl dazu, wenn gerade fertig gewordene desselben Berufs gewählt sind |
| B5 | Wer im Netzwerk nach einem Abbruch zurückkommt, heißt „player 3“ statt beim Namen |
| B2 | Ein sehr langer Missionstext läuft aus seinem Kasten |
| B9 | Mit dem Mausrad weggelassene Einheiten kommen nicht zurück, wenn eine der noch gewählten stirbt |
| B14 | Start mit `--host`: Leere Plätze zählen bei der Frage nach Cheats mit |
| – | HD-Patch: Gebäude sind ungleich scharf (Kaserne der Römer, ihre bewegten Teile); am Fluss und im Gras sieht man Nähte; alle Gebäude durchsehen |
| 55 (F17) | Fortschritt der Missionen übernehmen, auch aus Settlers United |

**Paket 1: Grafik**

| Nr. | Was man sieht |
|---|---|
| F1 | Eine Zeile „Grafik“ mit Original, HD und HD scharf; HD scharf ist die Vorgabe |
| F2 | Kein sichtbares Nachladen und keine Ruckler in der Partie |

**Paket 2: Regeln und Balance, alles in einer Version**

| Nr. | Was man sieht |
|---|---|
| F4 | „Original“ und „Wusel“ haben dieselben Regeln, verschieden sind nur Transport und Balance |
| F5 | Die Pfeile für 50 und das Weiterzählen beim Halten fallen weg |
| F25 | Nur planieren: den Boden einer Baustelle ebnen und später bauen, in Original und Wusel |
| F33 | Die Balance heißt „Wusel (Preseason)“ statt „UBO“, später „Wusel (Season 1)“ und so weiter; „UBO-Test“ entfällt |
| F37 | Die Kampfkraft beginnt für alle immer bei 25 %, egal wie viele Spieler, in Original und Wusel; Missionen und Karten mit eigenem Wert bleiben |
| B18 | Alle Bogenschützen schießen gleich schnell, kein Volk ist darin besser |
| B8 | Wege und staubiger oder steiniger Boden aus dem Editor bleiben für immer; unter Gebäuden wird Boden zu Staub, und der bleibt; selbst gelaufene Steinwege werden ungenutzt wieder zu Staub; auf Staub und Stein läuft man schneller |
| P4b | Umwandlungszauber legen die Ware immer neben das Lager |
| B13, B15, P4 | Zuerst am Original messen: wovon der Zauberpreis steigt; steht der erste Turm genau auf dem Startplatz; wie weit Priester zum Zaubern laufen; wie schnell die Kaserne ausbildet |
| B7 | Restliche Fehler des Originals (wartet auf die Tester: ihre drei wichtigsten) |

**Paket 3: Leiste und Fenster (30)**

| Nr. | Was man sieht |
|---|---|
| F7 | Eine Leiste oben: Simulation und Cheats zusammen, mit klareren Wörtern |
| F8, B3 | F9 öffnet und schließt ein Menü für die Grafik, darin lässt sie sich mischen |
| F9 | Alle Fenster der Partie im Aussehen des neuen Hauptmenüs, für bis zu 24 Spieler. Neben der kleinen Karte: Monitor (Einstellungen) und Computer (Speichern, Auftrag, Mitspieler, Verlassen). „Fehler melden“ auf F1, die Hilfe in der Partie entfällt. Die Oberfläche „Original“ wird noch gezeichnet |
| F9 | Statistik in der Leiste wie bisher, aufgefrischt mit Kurven; die große, verschiebbare als Extra. Das Gegnerteam ist als Ganzes immer zu sehen |
| F10 | Chat: größer ziehen, Enter öffnet und schickt ab, Tab wechselt „Alle“ und „Team“, `/w Name` flüstert |
| F10 | Signale an Verbündete auch mit `<`; beim Halten ein Rad mit mehr Signalen; höchstens 10 in 10 Sekunden |
| F11 | Verlassen überall geprüft |
| B4 | Die Liste der Nachrichten rückt weiter, während man ältere liest |
| B10 bis B12 | „Alle Einstellungen“ und „Simulation öffnen“ in kleinerer, anderer Schrift; Anzeigen über der Partie etwas zu klein; in der Übersicht passen deutsche Namen nicht in eine Zeile |

**Paket 4: Texte, Spielstände und Bedienung**

| Nr. | Was man sieht |
|---|---|
| F12, 59 (F13) | Überall dieselben Wörter, „Computer“ statt „KI“; Hilfetexte mit den Zahlen der gewählten Balance, auch bei den Zaubern |
| F21 | Alte Spielstände: einmal fragen, ob sie erneuert oder verworfen werden |
| F22 | Fehlende Tasten aus Settlers United |
| F23 | Ausgabe und Patchstand des Spiels prüfen, nur als Hinweis |
| F34 | Fähre aller Völker: aussteigen mit dem Knopf und einem Zielpunkt, sie fährt hin, legt an und lädt dort aus; einsteigen bleibt Draufklicken |
| B19, B17 | Zu Fähre und Manakopter laufen nur so viele, wie hineinpassen, auch weit vom Ufer; beim Draufzeigen zeigt ein Schild, wie viele passen und wer mitkommt |

**Paket 5: RTS-Oberfläche, dann Handy** (wird als Nächstes geplant)

| Nr. | Was man sieht |
|---|---|
| F16 | Eine dritte Oberfläche neben „Wusel“ (Vorgabe) und „Original“, bedient wie ein heutiges Strategiespiel, nur bei einem selbst. Danach wird die normale Oberfläche der Partie nicht mehr viel verändert |
| 41 | Handy: lesbar und für den Finger geordnet |

**Paket 6: Computerspieler und große Karten**

| Nr. | Was man sieht |
|---|---|
| F24 | Leicht und Normal bleiben nicht stecken und setzen Geologen, Pioniere und andere Spezialisten sinnvoll ein. Ihre Vorteile („Bonus“ am Anfang samt Schalter, Minen, Kampfkraft) fallen weg, sobald sie ohne sie etwa gleich stark sind |
| 21 | Schwer: baut ein Contributor; bis dahin ist es nur bei den Römern wählbar |
| F35 | Für „Schwer (Wusel)“ eine einstellbare Grenze an Soldaten bis zum Ende des Friedens, danach wächst er im selben Tempo weiter |
| F36 | Computer führen besser Krieg (zuerst ein Konzept) |
| F28 | Sehr große Karten mit vielen Computerspielern |
| B16 | Kurzes Ruckeln (0,3 s), wenn ein großer Spieler aufgibt |

**Paket 7: Online** (Einzelheiten werden noch geplant)

| Nr. | Was man sieht |
|---|---|
| F26 | Im Netzwerk sehen, wer die Partie bremst, mit Namen |
| F29 | Auf die Karte zeichnen, für Verbündete |
| 16 (F18) | Ranglisten und Turniere mit Seasons und fester Balance |
| F19 | Geheime Partien: Der Gastgeber kann festlegen, dass sich Spielstände und Aufzeichnungen erst öffnen lassen, wenn alle Teams dabei sind oder die Partie zu Ende ist; von selbst aus |

**Paket 8: Aussehen, nur bei einem selbst**

| Nr. | Was man sieht |
|---|---|
| F14, F15 | Völker und Böden nur im Aussehen tauschen |

**Paket 9: Völker, in einer Version**

| Nr. | Was man sieht |
|---|---|
| F32 | Das Dunkle Volk als vollwertiges Volk (Konzept beschlossen) |
| F31 | Gastvölker aus III: Römer (S3), Ägypter (S3), Asiaten (S3), Amazonen (S3), experimentell (Einzelheiten werden noch geplant) |

## 4. 3D, alle Spiele (Maintainer)

**Fehler**

| Spiel | Was man sieht |
|---|---|
| II | Wege sehen nicht aus wie in II, Eselwege sind nicht zu erkennen |
| II | Ruinen zeigen beim Drehen falsche Flächen; den Siedlern fehlt der Mund |
| IV | Bogenschützen sehen aus wie Jäger; am Packesel hängt ein dünner dunkler Strich |

**Geplant**

| Nr. | Was |
|---|---|
| 57 | Siedler III |
| 37 | Leichter fürs Handy |
| 58 | Tag und Nacht, richtige Wellen auf dem Meer |
