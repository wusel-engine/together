# Backlog

**Es gibt eine Liste, diese hier.** Keine zweite in anderen Dateien, Issues oder Nachrichten. Was zurückgestellt ist oder nicht drinsteht, nimmt nur ein Mensch wieder auf.

Vier Teile: **1. Allgemeines**, **2. Siedler I bis III**, **3. Siedler IV**, **4. 3D** für alle Spiele. In jedem Teil zuerst die Fehler, dann was geplant ist, von oben nach unten.
**Reihenfolge des Maintainers:** Teil 1, Version, Teil 2, Version, Teil 4, Version; danach Teil 3, soweit abgesprochen. Teil 3 macht der Owner mit seinem Claude. Eine Version geht erst hinaus, wenn der Owner es für genau diese sagt.

Fertiges verschwindet, Nummern bleiben. Neue Versionen: höchstens eine am Tag, außer etwas Ernstes ist kaputt. Rückmeldungen: erst alle lesen und Gleiches zusammenfassen, Unklares beim Tester nachfragen. Dann:
- **Ernstes** (Absturz, kaputter Spielstand, startet nicht): sofort.
- **Andere Fehler**: ohne Rückfrage in die nächste Version.
- **Neues, Wünsche, Geschmack**: einmal am Tag als kurze Liste mit Empfehlung in „approvals“. Gebaut wird erst nach einem Ja, eines von Owner oder Maintainer genügt; ohne Antwort wird es nicht gebaut, eine Frist gibt es nicht.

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
| 54 | Startseite aufgeräumter und alle Seiten für alle vier Spiele gleich. „Modern“ heißt überall „Wusel“ |
| 60 | „Meine Meldungen“: eine einfache Liste mit Empfangen, In Arbeit, Veröffentlicht |
| 43 | Kleinere Updates und Downloads: nur der Unterschied zur vorigen Version, Bilder fürs Mischen nur bei Bedarf |
| 52 | Anleitung zum Mitmachen für Spieler mit KI-Programm, deutsch und englisch |
| – | Ein Balance-Team für Siedler IV aufbauen und je einen Maintainer für Siedler I, II und III finden, ohne Termin (**Owner und Maintainer**) |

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

**Paket 0: Kleine Fehler**

| Nr. | Was man sieht |
|---|---|
| B6 | Neue Spezialisten kommen ungefragt zur Auswahl dazu, wenn gerade fertig gewordene desselben Berufs gewählt sind |
| B5 | Wer im Netzwerk nach einem Abbruch zurückkommt, heißt „player 3“ statt beim Namen |
| B2 | Ein sehr langer Missionstext läuft aus seinem Kasten |
| B9 | Mit dem Mausrad weggelassene Einheiten kommen nicht zurück, wenn eine der noch gewählten stirbt |
| B14 | Start mit `--host`: Leere Plätze zählen bei der Frage nach Cheats mit |
| 55 (F17) | Fortschritt der Missionen übernehmen, auch aus Settlers United |

**Paket 1: Grafik**

| Nr. | Was man sieht |
|---|---|
| F1 | Eine Zeile „Grafik“ mit Original, HD und HD scharf; HD scharf ist die Vorgabe |
| F2 | Kein sichtbares Nachladen und keine Ruckler in der Partie |
| – | Wo zwei Böden aufeinandertreffen, gehen sie ausgefranst ineinander über statt mit geraden Schnitten (**Maintainer**) |

**Paket 2: Regeln, alles in einer Version**

| Nr. | Was man sieht |
|---|---|
| F4 | „Original“ und „Wusel“ haben dieselben Regeln, verschieden sind nur Transport und Balance |
| F5 | Die Pfeile für 50 und das Weiterzählen beim Halten fallen weg |
| F25 | Nur planieren: den Boden einer Baustelle ebnen und später bauen (eine Frage dazu ist noch offen) |
| B18 | Alle Bogenschützen schießen gleich schnell, kein Volk ist darin besser |
| F33 | Die Balance heißt „Wusel (Preseason)“ statt „UBO“, später „Wusel (Season 1)“ und so weiter; „UBO-Test“ entfällt |
| B8 | Wege und staubiger oder steiniger Boden aus dem Editor bleiben für immer; unter Gebäuden wird Boden zu Staub, und der bleibt; selbst gelaufene Steinwege werden ungenutzt wieder zu Staub; auf Staub und Stein läuft man schneller |
| P4b | Umwandlungszauber legen die Ware immer neben das Lager |
| B13, B15, P4 | Zuerst am Original messen: wovon der Zauberpreis steigt; steht der erste Turm genau auf dem Startplatz; wie weit Priester zum Zaubern laufen; wie schnell die Kaserne ausbildet |
| B7 | Restliche Fehler des Originals (wartet auf die Tester: ihre drei wichtigsten) |

**Ab hier wird noch besprochen, es kann sich etwas ändern.**

| Paket | Nr. | Was |
|---|---|---|
| 3 Leiste und Fenster (30) | F7 bis F11 | Eine Leiste oben; Menü für die Grafik mit F9; Fenster der Partie wie das neue Hauptmenü; Chatfenster größer ziehen; Verlassen überall geprüft |
| | B3, B4 | F9 schaltet weiter, statt das Menü zu schließen; die Liste der Nachrichten rückt weiter, während man ältere liest |
| | B10 bis B12 | „Alle Einstellungen“ und „Simulation öffnen“ in kleinerer, anderer Schrift; Anzeigen über der Partie etwas zu klein; in der Übersicht passen deutsche Namen nicht in eine Zeile |
| 4 Texte | F12, 59 (F13) | **Beschlossen:** Überall dieselben Wörter, „Computer“ statt „KI“; Hilfetexte mit den Zahlen der gewählten Balance, auch bei den Zaubern |
| 5 Spielstände und Bedienung | F20 bis F23, F27 | Mehrere automatische Spielstände; alte Spielstände erneuern; fehlende Tasten aus Settlers United; Ausgabe des Spiels prüfen; Lager mit einem Knopf einstellen |
| | F34 | **Beschlossen:** Fähre aller Völker: aussteigen mit dem Knopf und einem Zielpunkt, sie fährt hin, legt an und lädt dort aus; einsteigen bleibt Draufklicken |
| | B19 | **Beschlossen, zusammen damit:** Zu Fähre und Manakopter laufen nur so viele, wie hineinpassen; beim Draufzeigen mit gewählten Truppen zeigt ein Schild wie bei den Minen, wie viele passen und wer mitkommt |
| | B17 | **Beschlossen, zusammen damit:** Steht die Fähre zu weit vom Ufer, laufen alle Gewählten hin statt nur so viele, wie hineinpassen |
| 6 Völker | F32, F31 | Das Dunkle Volk als vollwertiges Volk (Konzept beschlossen); später Gastvölker aus III, experimentell |
| 7 Computerspieler und große Karten | 21, F24, F28, B16 | Nach den Römern auf Schwer die anderen Völker, Schiffe und Handel; Leicht und Normal bleiben nicht stecken; sehr große Karten; kurzes Ruckeln (0,3 s), wenn ein großer Spieler aufgibt |
| 8 Aussehen | F14, F15 | Völker und Böden nur im Aussehen tauschen, nur bei einem selbst |
| 9 Handy | 41 | Oberfläche lesbar und für den Finger geordnet |
| 10 Online | 16 (F18), F26, F29 | Ranglisten und Turniere; sehen, wer die Partie bremst; auf die Karte zeichnen |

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
