# Menüs und Oberfläche von IV

Gehört dem Gründer mit seinem Claude; der Maintainer behebt dort Fehler und sagt vorher Bescheid. Was wann drankommt, steht im [Backlog](../backlog.md) (30, 44, 41).

- [guidelines.md](guidelines.md): Regeln für jede Seite
- [options-iv.md](options-iv.md): jede Option über das Original hinaus, mit der Entscheidung dazu
- [originals.md](originals.md): was die Originale zeigen, gemessen und gesehen
- [draft/](draft/): Entwürfe zum Anklicken (Menü der Partie, Profil)

## Das Ziel

1. **Erst wie die History Edition (HE):** Hauptmenü und Partie sehen so aus und laufen so, dazu das neue Speichermenü.
2. **Dann wie Settlers United in HD:** dieselben Plätze und Größen, nur feinere Bilder. Die kommen immer aus der Installation des Spielers, nie in unsere Dateien.
3. **Weniger ist mehr.** Drin ist, was die HE hat, dazu die Grundausstattung aus [options-iv.md](options-iv.md). Abgeschaltet wird erst mit dem einmaligen Zurücksetzen, und der Code bleibt.

## Entschieden

| | Original | Modern | UBO | UBO-Test |
|---|---|---|---|---|
| Regeln und Balance | wie die HE, mit ihren Fehlern | Balance der HE | neueste UBO | Testversion von UBO |
| Fehler behoben; Transport+, Baustellen fordern richtig an | nein | ja | ja | ja |
| Siedlerlimit | wie die HE | keins | keins | keins |
| Arbeitsbereich neuer Gebäude | am Eingang | am Eingang, bei Farmen und Imkern dort, wo er am meisten bringt | wie Modern | wie Modern |

- Neu installiert beginnt mit „UBO“; wer schon Einstellungen hat, behält sie. Grafik gehört nicht zu den Vorgaben.
- Kartenvorgaben stehen getrennt: Friedenszeit und Plätze auf Fähren (15 oder 30).
- Friedenszeit: ein Menü mit drei Zeiten (Frieden, Saboteure, Diebe), voreingestellt 60 Minuten, dazu eine klare Grenze.
- Computergegner: „Original“ mit 2 Stufen, „Modern“ mit 3. Ihre Namen beginnen mit „KI“.
- Kampagnen liegen unter einem Knopf mit eigenem Untermenü.
- Die Spalten neben der Leiste und das Buch mit der Hilfe bleiben. Hinweise stehen an der Maus, wer will, stellt sie unten in die Ecke.
- Speichern in einem breiten Fenster mit schlichter Liste wie in der Gold Edition; der Entwurf für das Profil hat ein Ja.
- **Zurücksetzen:** Mit der neuen Oberfläche beginnt jeder einmal mit neuen Einstellungen, Tasten und Profilen. Konto, Karten, Spielstände, Aufzeichnungen und Fortschritt der Kampagnen bleiben; die alten Einstellungen liegen als Kopie daneben.
- **Wörter, überall gleich:** Gebäude (nie Haus) · Wohnhaus · Baustelle · Träger · Arbeiter · Soldat Stufe 1 bis 3 · Waren · Lagerplatz · Arbeitsbereich · Effizienz · Kampfkraft · Gruppe.

## Ansehen

    wusel-engine <map> --shot out.png --size 1920x1080 --center X,Y      # a picture without a window
    WUSEL_DEBUG_CLICKS="40,300;r60,40"      # clicks before the picture; r: with the right button
    WUSEL_DEBUG_HOVER="120,400"             # the pointer rests there
    WUSEL_DEBUG_CONTEXT=BUILDING_SAWMILL    # opens this building's panel
    cargo run -p wusel-menu --example pictures -- out/ result paper de      # pages of our own menu with sample data
    cargo run -p wusel-skin-original --example catalog -- out/catalog       # every building block in the look of each game

Die Leiste liegt in `crates/wusel-engine/src/ui/`: `match_page.rs` (Menü der Partie), `news.rs` (Meldungen und Chat), `panels.rs` (alle Seiten), `told.rs` (das „?“).
Ein Bild mit der Grafik des Spiels kommt nie in dieses Repository.
