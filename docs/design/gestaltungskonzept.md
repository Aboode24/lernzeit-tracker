# Gestaltungskonzept der Oberfläche

Stand: 10.12.2026 · Issue #74 · Lernzeit-Tracker

Dieses Konzept beschreibt die gestalterische Überarbeitung der Oberfläche aus #25 und #26.
Sie ist eine eigene Projektverbesserung. Die einzelnen Gestaltungsmerkmale sind **keine
Vorgabe des Professors**; vorgegeben sind nur die Rahmenbedingungen, die weiter gelten:
Python 3.9, Tkinter, die Drei-Schichten-Architektur nach
[ADR-004](../architecture/adr-004-verfeinerung-der-schichten.md), der
[Coding-Standard](../coding-standard.md) und die fachlichen Anforderungen. Die
Gestaltungsrichtung (helles Dashboard mit dunkelblauer Navigation) und die Farbpalette
stammen aus meinem Auftrag zu #74; die Ausarbeitung hat Claude Code vorgeschlagen (siehe
[KI-Nutzung](../ki-nutzung.md)). *Ergänzt am 10.12.2026:* Den Auftrag habe ich mit ChatGPT
erstellt; ChatGPT hat das Gestaltungskonzept und die Farbpalette vorgeschlagen.

## Ziel und Abgrenzung

- **Ziel:** Die Anwendung soll wie eine eigenständige Windows-Desktop-Anwendung wirken:
  einheitlich in allen drei Bereichen, mit klarer Navigation, einem Dashboard für die Woche
  und gut lesbaren, einheitlichen Bedienelementen (Akzeptanzkriterien von #74).
- **Unverändert:** alle fachlichen Funktionen, Regeln E1 bis E23, Meldungstexte,
  Zeitdarstellung (Einträge und Summen in Minuten, Zielvergleich in Stunden und Minuten,
  Zieleingabe in ganzen Stunden), Logik, Speicherung und Datenbank.
- **Nicht Teil von #74:** neue fachliche Funktionen (z. B. „Zur aktuellen Woche“, Module
  löschen, Einträge bearbeiten), Benutzeranleitung (#27), Abnahmetests (#28), Messung von
  NFR-01 und NFR-02 (#29), Installer oder EXE-Datei.

## Ausgangslage (vorher)

Die Bilder in [`../testing/bilder-26/`](../testing/bilder-26/) zeigen den Stand nach #26:
Windows-Standarddesign von ttk (`vista`), Reiter oben, blaue Kopfzeile, Rahmen mit Titel
(`Labelframe`) und Listen ohne Hervorhebung. Der Zielvergleich steht nur als Satz da. Für
die Überarbeitung vermerkt waren (siehe [Schnittstellenentwurf](schnittstellen.md)):
Scrollleisten in den Summenlisten, lange Modulnamen bis 50 Zeichen und die Bedienbarkeit bei
kleiner Fenstergröße.

## Gestaltungsgrundsätze

1. **Klare Hierarchie:** Navigation links, Woche oben, Inhalt in Karten. Wichtige Werte
   groß, Erklärungen klein und grau.
2. **Ein System für alles:** Farben, Schriftgrößen, Abstände und Stile stehen an einer
   Stelle (`gestaltung.py`); Ansichten verwenden nur benannte Stile.
3. **Nicht nur Farbe:** Zustände haben immer auch Text oder Form: „Ziel erreicht“ mit
   Häkchen, aktiver Bereich hell hinterlegt mit Markierungsbalken, deaktivierte Knöpfe grau *und*
   nicht bedienbar, Kategorien mit Namen.
4. **Exakte Werte bleiben:** Grafische Elemente (Balken, Farbmarken) ergänzen die Zahlen,
   ersetzen sie aber nie.
5. **Ruhig und funktional:** keine Animationen, keine dekorativen Knöpfe ohne Funktion,
   keine zusätzlichen Bibliotheken.

## Farben

Die Farbwerte aus dem Auftrag sind übernommen. Angepasst habe ich nur Farben, auf denen Text
steht, damit das Kontrastverhältnis nach WCAG 2.1 mindestens 4,5 : 1 erreicht (berechnet mit
der WCAG-Formel für die relative Leuchtdichte).

| Rolle | Farbe | Verwendung | Kontrast |
|---|---|---|---|
| Navigation | `#14243C` | linke Leiste | Weiß 15,6 : 1; `#C9D5E8` 10,5 : 1 |
| Akzent (Fläche) | `#4479ED` | Fortschrittsbalken, Markierung des aktiven Bereichs, Kartenstreifen | nur Fläche, kein Text |
| Akzent (Text und Knopf) | `#2F62D6` | Hauptschaltflächen, Prozentwert | Weiß auf `#2F62D6` 5,5 : 1 (statt 4,0 : 1 bei `#4479ED`) |
| Hintergrund | `#F3F6FB` | Fenster und Seiten | – |
| Karten und Eingaben | `#FFFFFF` | Karten, Felder, Tabellen | – |
| Haupttext | `#17283E` | Text | 14,9 : 1 auf Weiß |
| Sekundärtext | `#5B6B82` | Beschriftungen, Hinweise | 5,0 : 1 auf `#F3F6FB` (vorgeschlagenes `#65748A` nur 4,4 : 1) |
| Rahmen | `#DFE6EF` | Karten, Tabellenränder | – |
| Erfolg | `#0E7C5A` | „Ziel erreicht“, Erfolgsmeldungen | 5,2 : 1 auf Weiß |
| Fehler und Löschen | `#C62828` | Löschknöpfe | 5,6 : 1 auf Weiß |
| Warnung (Fläche) | `#E8913A` | Farbmarke „Arbeit“, Streifen der Kennzahl „Noch offen“ | nur Fläche, kein Text |

Kategorien erhalten feste Farbmarken: Lernen Blau `#4479ED`, Arbeit Orange `#E8913A`,
Freizeit Türkis `#14A38B`, Sonstiges Grau `#8A97AB`. Die Marke steht immer neben dem Namen.

## Schrift und Abstände

- **Schrift:** Segoe UI (Windows-Systemschrift), sonst die Standardschrift von Tk. Grundgröße
  10 pt statt bisher 9 pt.
- **Größen:** Seitentitel in der Navigation 13 pt fett; Kartentitel 11 pt fett; Kennzahlen
  18 pt fett; Beschriftungen und Hinweise 9 pt; Woche 12 pt fett.
- **Abstände:** Raster von 4 Pixeln: 4 (klein), 8 (normal), 12 (zwischen Karten und Rand
  der Seiten), 16 (Innenabstand der Karten links und rechts). Tabellenzeilen 26 Pixel hoch.
  *Seit 10.12.2026:* Rand der Seiten 12 statt 16 Pixel, damit die Listen in der kleinsten
  Fenstergröße mehr Zeilen zeigen (siehe „Fenstergröße und Tastatur“).

## Komponenten

| Komponente | Gestaltung | Umsetzung |
|---|---|---|
| Karte | weiße Fläche, 1 Pixel Rahmen `#DFE6EF`, Titel 11 pt fett; rechts in der Titelzeile Platz für einen Knopf oder eine Anzahl | `bausteine.karte_erzeugen`, `bausteine.kopf_ergaenzen` |
| Kennzahl | Karte mit farbigem Streifen oben, Titel, großer Wert, Erklärung | `bausteine.kennzahl_erzeugen` |
| Fortschrittsbalken | abgerundeter Balken, Füllung höchstens 100 %, Blau bzw. Grün bei erreichtem Ziel, ohne Ziel leer | `bausteine.Fortschrittsbalken` (Canvas) |
| Langer Satz | bricht an der Breite um, statt abgeschnitten zu werden | `bausteine.umbrechen` |
| Tabelle | Kopfzeile grau, Zeilen abwechselnd hinterlegt, Auswahl hellblau, Scrollleisten erscheinen nur bei Bedarf, Hinweis bei leerer Liste, Spalte für Namen mindestens so breit wie der längste Name | `bausteine.Tabelle` (Treeview) |
| Hauptschaltfläche | blau gefüllt, weiße Schrift | Stil `Primaer.TButton` |
| Schaltfläche | weiß mit Rahmen | Stil `TButton` |
| Löschen | weiß, rote Schrift und roter Rahmen; nie die Hauptschaltfläche | Stil `Gefahr.TButton` |
| Eingabefelder | weiß, Rahmen grau, beim Fokus blau, deaktiviert grau | Stile `TEntry`, `TCombobox` |

**Zustände:** Fokus (blauer Rahmen bzw. Fokusrahmen), Überfahren mit der Maus (heller
Hintergrund), gedrückt (dunkler), deaktiviert (grau, nicht bedienbar), ausgewählt
(hellblaue Zeile). Die Werte stehen als `map` in `gestaltung.py`.

**Technik:** Das Windows-Design `vista` von ttk ignoriert eigene Hintergrundfarben bei
Schaltflächen und Feldern. Deshalb verwendet die Anwendung das mitgelieferte ttk-Design
`clam` und färbt es ein. Das ist Teil der Standardbibliothek; es kommt keine neue
Abhängigkeit hinzu. Die Ja/Nein- und Meldungsfenster bleiben Windows-Systemdialoge.

## Aufbau des Fensters

```
┌────────────┬─────────────────────────────────────────────────┐
│ [Logo]     │ ◀ Vorherige Woche   KW 50: 07.12.–13.12.2026   ▶ │  Wochenleiste
│ Lernzeit-  ├─────────────────────────────────────────────────┤
│ Tracker    │                                                 │
│            │   Inhalt des aktiven Bereichs (Karten)          │
│ ▌Aktivität │                                                 │
│  Wochen-   │                                                 │
│  übersicht │                                                 │
│  Module    │                                                 │
│            │                                                 │
│ Alt+A …    │                                                 │
└────────────┴─────────────────────────────────────────────────┘
```

- **Navigation (links, `#14243C`):** Logo, Name, drei Bereiche mit Symbol und Text,
  Tastaturhinweis. Der aktive Bereich ist hell hinterlegt, in weißer Schrift und links blau
  markiert. *Seit 10.12.2026* nicht mehr fett: Fette Schrift ist breiter, und „Aktivität
  eintragen“ wurde in der 176 Pixel breiten Leiste abgeschnitten (gefunden auf dem
  Bildschirmfoto, abgesichert mit TC-I-OBF-79).
- **Bereichswechsel:** Die drei Bereiche liegen weiter in einem `ttk.Notebook`; seine
  Reiterleiste ist ausgeblendet, die Navigation wählt die Seite. So bleiben Alt+A, Alt+W,
  Alt+M (Unterstreichung des ersten Buchstabens) und Strg+Tab erhalten, und die Navigation
  zeigt auch nach einem Wechsel per Tastatur den richtigen Bereich an.
- **Wochenleiste:** oben über allen Bereichen, weil Einträge, Summen und Ziel dieselbe
  Woche zeigen (E11, E23). KW und Datumsbereich stehen zusammen in einem Text
  (`woche_anzeige`), wie bisher.
- **Startbereich:** weiterhin „Aktivität eintragen“, weil NFR-01 die Zeit vom Öffnen des
  Formulars bis zum gespeicherten Eintrag misst. Die Wochenübersicht ist beim Start schon
  mit der aktuellen Woche gefüllt.

## Die drei Bereiche

**Aktivität eintragen:** Karte „Neue Aktivität“ mit Beschriftung über den Feldern (Datum,
Dauer, Kategorie, Modul in zwei Spalten), Hinweis zur Modulpflicht, blaue Hauptschaltfläche
„Speichern“. Darunter die Erfolgsmeldung und die Karte „Einträge der angezeigten Woche“ als
Tabelle mit Scrollleiste und Hinweis bei leerer Woche; der rot umrandete Knopf
„Ausgewählten Eintrag löschen“ steht rechts in der Titelzeile der Karte. Verhalten wie bisher (Datum heute, Dauer nach dem Speichern leer, Modul
nur bei Lernen, keine automatische Modulauswahl).

**Wochenübersicht (Dashboard):**

1. drei Kennzahlen: „Gelernt“, „Wochenziel“, „Noch offen“ (z. B. 1:35 h, 3:00 h, 1:25 h;
   ohne Ziel „–“);
2. Karte für Fortschritt und Ziel: oben der bisherige Satz des Zielvergleichs (z. B. „Ziel
   erreicht: gelernt 3:20 Stunden von 3:00 Stunden, noch offen 0:00 Stunden.“) mit dem
   Prozentwert rechts daneben, darunter der Balken; nach einer Trennlinie die
   Zielverwaltung: Beschriftung „Ziel in ganzen Stunden (1 bis 168)“ und rechts das
   gespeicherte Ziel, darunter Feld, „Ziel speichern“ und „Ziel löschen“ (nur mit Ziel
   bedienbar);
3. „Lernzeit je Modul“ und „Zeit je Kategorie“ als Tabellen nebeneinander, Minuten wie
   bisher, Kategorien mit Farbmarke, alle vier Kategorien auch mit 0 Minuten. Die
   Kategorien behalten ihre schmale Breite, die Modulliste erhält den übrigen Platz.

*Geändert am 10.12.2026:* Im ersten Entwurf stand die Zielverwaltung in einer eigenen Karte
„Wochenziel festlegen“ am unteren Rand, und die Fortschrittskarte hatte eine eigene
Überschrift. Auf den Bildschirmfotos in der kleinsten Fenstergröße zeigten die beiden
Summenlisten dann nur noch ihre Kopfzeile. Fortschritt und Ziel stehen deshalb in einer
Karte, und der Satz des Zielvergleichs ersetzt die Überschrift.

**Module:** Karte „Neues Modul anlegen“ (Feld und Hauptschaltfläche), Karte „Vorhandene
Module“ mit der Anzahl rechts in der Titelzeile („Noch keine Module“, „1 Modul“,
„26 Module“), Scrollleiste und Hinweis ohne Module, Karte „Ausgewähltes Modul umbenennen“. Reihenfolge des Anlegens (E22), kein Löschen (E7).

## Fortschrittsanzeige

Der fachliche Zielvergleich (Lernzeit, Ziel, offene Zeit, erreicht) kommt unverändert aus dem
`WochenuebersichtService`. Die Oberfläche leitet daraus nur einen Prozentwert für die Anzeige
ab (`formatierung.fortschritt_prozent_berechnen`):

| Fall | Balken | Prozent | Text |
|---|---|---|---|
| kein Ziel | leer, grau | „–“ | „Für diese Woche ist kein Wochenziel festgelegt.“ |
| Ziel, 0 Minuten | leer | 0 % | Zielvergleich |
| teilweise, z. B. 95 von 180 Minuten | 53 % blau | 53 % | Zielvergleich |
| genau erreicht | voll, grün | ✓ 100 % | „Ziel erreicht: …“ |
| überschritten, z. B. 200 von 180 | voll, grün (nicht über 100 %) | ✓ 111 % | „Ziel erreicht: …“ mit der echten Lernzeit |

Gerundet wird kaufmännisch. Damit der Balken nicht „100 %“ zeigt, obwohl das Ziel nach E20
noch nicht erreicht ist (z. B. 1799 von 1800 Minuten), zeigt die Anzeige unter dem Ziel
höchstens 99 %; mit Lernzeit über 0 Minuten mindestens 1 %. Ohne Ziel wird nicht geteilt.
Nach jeder Änderung (Speichern, Löschen, Ziel ändern oder löschen, Wochenwechsel) wird die
Anzeige wie bisher über `Hauptfenster.woche_anzeigen` neu aufgebaut.

## Fenstergröße und Tastatur

- Startgröße 980 × 680 Pixel; kleinste Größe weiterhin **720 × 560**. Die Navigation ist
  176 Pixel breit (im Entwurf 190 Pixel; damit passte die Wochenleiste in der kleinsten
  Größe nicht). In der kleinsten Größe bleiben alle Bedienelemente und Beschriftungen ganz
  sichtbar; die Listen zeigen mindestens drei Zeilen, die Kategorienliste alle vier, und
  lange Sätze brechen um (TC-I-OBF-70, TC-I-OBF-79).
- Lange Modulnamen (bis 50 Zeichen, E14) werden nicht abgeschnitten: Die Namensspalte ist
  mindestens so breit wie der längste angezeigte Name. In der Startgröße passen Namen mit
  50 Zeichen ohne Scrollen; in der kleinsten Größe erscheint in „Einträge der angezeigten
  Woche“ und „Lernzeit je Modul“ eine waagerechte Scrollleiste, die Minuten stehen dann
  rechts außerhalb und sind über die Scrollleiste erreichbar.
- Tastatur: Alt+A, Alt+W, Alt+M, Strg+Tab und Strg+Umschalt+Tab wie bisher; Tab-Reihenfolge
  in der Reihenfolge der Felder; Eingabetaste in den Feldern speichert bzw. legt an;
  Navigationsknöpfe mit Tab erreichbar und mit Leertaste auslösbar.

## Anwendungsicon und Symbole

Eigenes Icon: dunkelblaues, abgerundetes Quadrat mit einem aufgeschlagenen Buch und einer
kleinen Uhr (Lernen und Zeit). Dazu drei weiße Symbole für die Navigation (Stift, Balken,
Bücherstapel). Alle Bilder hat Claude Code mit dem Skript
[`werkzeuge/bilder_erzeugen.py`](../../werkzeuge/bilder_erzeugen.py) aus einfachen
geometrischen Formen berechnet (nur Standardbibliothek, keine fremden Vorlagen, keine
Schriftsymbole). Sie liegen in `src/oberflaeche/bilder/`. Das Icon wird mit `iconphoto`
in mehreren Größen gesetzt (Fenster und, soweit Windows es übernimmt, Taskleiste). Die
Bilder werden über den Pfad der Quelldatei gefunden, unabhängig vom Arbeitsverzeichnis.

## Änderungen

- **09.12.2026 (#74):** Konzept vor der Umsetzung erstellt.
- **10.12.2026 (#74):** nach der grafischen Prüfung angepasst: Navigation 176 Pixel und
  aktiver Bereich nicht fett; Zielverwaltung in der Fortschrittskarte; Löschknopf und Anzahl
  der Module in der Titelzeile; Rand der Seiten 12 Pixel; Farbtabelle berichtigt (eine
  Textfarbe `#B45309` gibt es im Code nicht).
- **10.12.2026 (Abschluss #74):** Herkunft von Gestaltungsrichtung und Farbpalette
  (Vorschlag von ChatGPT im Auftrag) im Kopf ergänzt. Der Fortschrittsbalken nutzt jetzt
  auch nach einer Aktualisierung in einem anderen Bereich die ganze Breite (Korrektur in
  `bausteine.Fortschrittsbalken`, TC-I-OBF-82); die Gestaltung selbst ist unverändert.
- **10.12.2026 (Nachtrag mit #27):** Ich habe das Gestaltungskonzept nach meiner
  abschließenden Prüfung persönlich bestätigt (P5 in
  [Testläufe, Lauf 25](../testing/testlaeufe.md#eigene-kontrollläufe-und-abschließende-persönliche-prüfung-zu-74-10122026-nach-meinen-angaben)). Das Konzept selbst ist
  unverändert.
