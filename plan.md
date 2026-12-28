# Der Plan

Stand 28. Dezember 2026, 23 Uhr. Diese Seite sagt, was drankommt, wer es macht und wo es steht. Die Liste mit den Nummern: [backlog.md](backlog.md).

## Die Themen, das oberste zuerst

| | Thema | Fertig, wenn | Als Nächstes | Wer | Wo |
|---|---|---|---|---|---|
| 0 | **Installation und erster Start** | jeder in fünf Minuten spielt, ohne zu fragen | nach dem Katalog der Oberfläche (30): Online-Setup in ein eigenes Repository (18) | Gründer mit Claude | [#12](https://github.com/wusel-engine/together/issues/12) |
| 1 | **Siedler IV wie das Original:** Menüs und Oberfläche | Hauptmenü und Spiel aussehen und laufen wie in der History Edition | zuerst der Katalog aller Bausteine ([ui/catalog.md](ui/catalog.md)), dann die Liste [ui/next.md](ui/next.md) | Gründer mit Claude | [phase-2.md](phase-2.md), [#9](https://github.com/wusel-engine/together/issues/9), [#7](https://github.com/wusel-engine/together/issues/7) |
| 2 | **Übersicht im Spiel** | man am Haus sieht, was es bringt und was unterwegs ist | fertig, jetzt bitte ausprobieren | Maintainer | |
| 3 | **Computergegner, nur das Wichtigste** | 200 Soldaten nach 60 Minuten beim schweren Römer | übergeben mit 0.5.4890: er baut von selbst nach dem kleinen Plan; danach Angriff mit einer Armee, wenig Waren, Lager an der Kaserne | Maintainer bis dahin, danach Gründer mit Claude | [ai/](ai/README.md), [#10](https://github.com/wusel-engine/together/issues/10) |
| 4 | **Karteneditor, nur das Wichtigste** | man eine Karte bauen und spielen kann, ohne etwas nachzulesen | „links nur auswählen“ und Regeln für Türme sind drin; einmal ausprobieren und sagen, was stört | Kleines der Maintainer, ein großer Umbau ist ein Projekt | |
| 5 | **Technik und Profil** | siehe unten | Profil: Entwurf als Bild | Maintainer | |
| 6 | **Fehler in I bis III** | die bekannten behoben sind | Vorlesen in III, Welt-Kampagne in II und F7 sind drin (0.5.4893); als Nächstes Felder, Wagen und Händler (6) | Kleines der Maintainer, je Spiel ein Projekt | |

**Später:** Ranglisten, Turniere, Werkstatt, Controller, Kampagnen zusammenklicken, alte Karten umwandeln, neue Funktionen für I bis III, 3D.

Der neue Editor von heyo | Felix ([#11](https://github.com/wusel-engine/together/issues/11)) wird vorher angesehen: Was er kann und Wusel nicht, kommt als Vorschlag in Thema 4. Den Code hat der Gründer, also liest ihn dessen Claude.

## Wie wir uns nicht in die Quere kommen

- **Übergeben am 28. Dezember:** Menüs und Oberfläche von IV ändert ab 0.5.4882 nur der Gründer mit seinem Claude; der Katalog kommt vor der Installation. Der Maintainer behebt dort Fehler und sagt vorher Bescheid.
- Der Computergegner von IV geht an den Gründer, sobald der schwere Römer nach Plan draußen ist. Bis dahin und bei allem anderen ändert der Maintainer. Wer etwas aus dem Gebiet des anderen braucht, fragt auf der Leitung.
- Fertiges geht in kleinen Versionen heraus. Pull Requests liest der Maintainer, dann kommen sie in die nächste Version.

## Profil im Spiel: das Minimum

- **Ein Fenster,** in jedem Spiel gleich. Es öffnet sich mit einem Klick auf einen Namen: oben im Hauptmenü, im Raum, bei den Freunden, im Ergebnis nach der Partie.
- **Oben:** Name und Bild. **Darunter** je Spiel eine Zeile: Partien, Siege, gespielte Zeit, liebstes Volk. **Unten:** die letzten fünf Partien und drei Erfolge, die man selbst aussucht.
- **Ohne Konto** gibt es nur das eigene, auf diesem Gerät. **Mit Konto** sieht man auch das der anderen, wenn sie es zeigen.
- **Nicht dabei:** Rangliste, Liga, Titel, Banner, Kurven.
- Erfolge, Freunde und Konto gibt es schon. Neu sind das Zählen der Partien und die Seite.
