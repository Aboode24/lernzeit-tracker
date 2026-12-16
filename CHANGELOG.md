# Changelog

Alle wichtigen Änderungen an diesem Projekt werden hier je Release festgehalten.

## [v1.0] – 2026-12-16

Abgabestand: Abschlusskontrolle und Dokumentation des Endstands für die Abgabe am 18.12.2026 (#34). Das
Programm ist gegenüber `v0.9` unverändert.

### Geändert

- Testläufe: Lauf 27 mit der Abschlusskontrolle auf `f2b54e7` (213 von 213 Tests, Ruff
  ohne Befunde, Links und Kodierung aller Dokumente geprüft); Testbericht, Abschnitt 4.4 (#34).
- README, Traceability-Matrix und Testbericht: Release `v0.9` und vorgesehener
  Abgabestand `v1.0` vermerkt (#34).
- KI-Nutzung: Eintrag zur Abschlusskontrolle und zu den Releases (#34).

## [v0.9] – 2026-12-16

*Bis zur Veröffentlichung am 16.12.2026 stand dieser Abschnitt unter „[Unveröffentlicht] –
Vorgesehen für `v0.9`“.* Implementierung von REQ-01 bis REQ-07 mit Tests, gestalterisch
überarbeitete Oberfläche, README, Abnahme, Qualitätsmessung, Testbericht, Traceability,
Reflexion und KI-Nutzung. Tag `v0.9` auf `f2b54e7`.

### Hinzugefügt

- Architekturtest TC-I-ARC-01 für NFR-05: prüft die Importe aller Dateien in `src/`
  gegen die Schichtregeln; meldet 0 Verstöße (#49).
- Fünf weitere Testfälle der Modulverwaltung aus dem Testkonzept (sechs Testmethoden) für
  bestehendes Verhalten:
  Namen mit 1, 2, 49 und 50 Zeichen, Leerzeichen am Rand, eigenen Namen anders schreiben,
  unbekannte Modul-ID, Anlegen und Umbenennen mit 50 Zeichen (#49).
- Längengrenze für Modulnamen nach E14: Namen mit mehr als 50 Zeichen (nach Entfernen der
  Leerzeichen am Rand) werden beim Anlegen und Umbenennen mit einer Meldung abgelehnt;
  dabei wird nichts gespeichert (AC-01.7, AC-01.9; TC-U-NAM-05, TC-I-MOD-09) (#8).
- Integrationstests TC-I-MOD-10 und TC-I-MOD-11: Ein Name mit Leerzeichen am Rand wird
  bereinigt gespeichert (AC-01.10), ein leerer Name wird nicht gespeichert (AC-01.2) (#8).
- Datenbank nach dem Datenmodell: `datenbank.verbindung_oeffnen` öffnet die SQLite-Datei
  und schaltet die Fremdschlüsselprüfung ein; `datenbank.tabellen_anlegen` legt die
  Tabellen `modul`, `aktivitaet` und `wochenziel` mit allen Schlüsseln und
  CHECK-Bedingungen an, auch `length(name) BETWEEN 1 AND 50` für Modulnamen (#23).
- Tests für REQ-06 in einer temporären Datei: neue Datenbank mit leeren Tabellen,
  wiederholtes Anlegen ohne Datenverlust, Module nach Schließen und erneutem Öffnen,
  Datenbankbedingungen und Fremdschlüssel direkt per SQL (TC-I-DB-01, 02, 06 bis 08) sowie
  ein Architekturtest ohne Netzwerkmodule in `src/` (TC-I-ARC-02) (#23).
- Prüfung von Dauer und Datum in `src/logik/aktivitaeten.py`: `dauer_pruefen` nimmt nur
  ganze Minuten aus den Ziffern 0 bis 9 von 1 bis 1440 an (E12, E19);
  `datum_pruefen` nimmt nur ein existierendes Datum im Format TT.MM.JJJJ an, das nicht
  nach dem übergebenen heutigen Tag liegt (E13, E18). Ungültige Eingaben lösen einen
  `ValueError` mit verständlicher deutscher Meldung aus. Noch ohne Speichern und
  Oberfläche (REQ-02.2, REQ-02.3) (#50).
- 23 Unit-Tests TC-U-DAU-01 bis 13 und TC-U-DAT-01 bis 10 aus dem Testkonzept mit den
  Grenzwerten 0, 1, 2, 1439, 1440, 1441 Minuten, gestern, heute, morgen und
  Kalendergrenzen einschließlich Schaltjahr (#50).
- Kalenderwochen nach ISO 8601 in `src/logik/kalenderwoche.py`:
  `wochenbeginn_bestimmen` liefert den Montag der Woche eines Datums,
  `woche_wechseln` den Montag einer früheren oder späteren Woche und
  `kalenderwoche_bestimmen` das Paar aus KW-Jahr und KW-Nummer (E10, E11). Noch ohne
  Anzeige und Wochenübersicht (REQ-05.1) (#51).
- 8 Unit-Tests TC-U-KW-01 bis 08: Wochengrenze Sonntag/Montag, KW 52 und 53/2026,
  KW 1/2027, Wechsel über den Jahreswechsel, Monatswechsel, Schalttag und ein 31.12. in
  KW 1 des Folgejahres; TC-U-KW-06 bis 08 sind mit #51 im Testkonzept ergänzt (#51).
- Aktivität eintragen: `AktivitaetService.eintragen` prüft Datum, Dauer, Kategorie
  (`KATEGORIEN`: Lernen, Arbeit, Freizeit, Sonstiges) und Modul (nur bei Lernen, dann
  Pflicht; L-1 unterscheidet „kein Modul gewählt“ und „noch kein Modul angelegt“),
  speichert erst danach mit `AktivitaetRepository.speichern` und gibt das Datum zurück
  (L-2). Ein nicht vorhandenes Modul wird mit einer Meldung abgelehnt (T-4). Noch ohne
  Liste, Wochensummen und Oberfläche (REQ-02.1, REQ-02.4, REQ-03.1) (#19).
- Tests TC-U-KAT-01, TC-I-AKT-01 bis 16 (alle 10 Kombinationen aus Kategorie und Modul,
  Grenzwerte 1 und 1440 Minuten, nichts gespeichert bei jeder ungültigen Klasse von
  Kategorie, Modul, Datum und Dauer, Lernzeit
  bleibt beim Umbenennen erhalten) und TC-I-DB-09 (Einträge nach Schließen und erneutem
  Öffnen); TC-U-KAT-01 und TC-I-DB-09 sind mit #19 im Testkonzept ergänzt (#19).
- Eintrag löschen: `AktivitaetService.loeschen` und `AktivitaetRepository.loeschen`
  löschen genau den Eintrag mit der übergebenen ID dauerhaft; andere Einträge und Module
  bleiben unverändert. Eine unbekannte oder schon gelöschte ID wird mit einer Meldung
  abgelehnt. Noch ohne Sicherheitsabfrage, Liste und Summen in der Oberfläche (REQ-07.1,
  AC-06.3) (#24).
- Tests TC-I-AKT-17 bis 19 und TC-I-DB-04: Eintrag mit 30 von 45 + 30 Minuten löschen,
  unbekannte und schon gelöschte ID, Eintrag ohne Modul löschen, Löschung bleibt nach
  Schließen und erneutem Öffnen bestehen; TC-I-AKT-19 ist mit #24 im Testkonzept ergänzt
  (#24).
- Wochenziel festlegen, ändern und löschen: `wochenziele.stunden_pruefen` nimmt nur ganze
  Stunden aus den Ziffern 0 bis 9 von 1 bis 168 an (E15, E19); `WochenzielService`
  prüft zusätzlich, dass die Woche durch ihren Montag angegeben ist, und speichert das
  Ziel in Minuten mit `WochenzielRepository` (anlegen oder ersetzen, laden, löschen) für
  vergangene, aktuelle und künftige Wochen, ohne andere Wochen oder Einträge zu ändern
  (E9, E11, E16). Bei ungültiger Eingabe bleibt ein vorhandenes Ziel erhalten. Noch ohne
  Anzeige, Sicherheitsabfrage, Zielvergleich und Oberfläche (REQ-04.1, REQ-04.2, AC-06.4)
  (#21).
- Tests TC-U-ZIE-01 bis 09, TC-I-ZIE-01 bis 15, TC-I-DB-05 und TC-I-DB-10: Grenzwerte 0,
  1, 2, 167, 168, 169 Stunden, alle ungültigen Eingaben aus AC-04.2, alle neun
  Kombinationen aus Wochenart und Aktion, Woche über den Jahreswechsel, Löschen einer
  Aktivität ändert keine Wochenziele, Ziele und Löschung bleiben nach Schließen und
  erneutem Öffnen erhalten; TC-U-ZIE-09, TC-I-ZIE-14, 15 und TC-I-DB-10 sind mit #21 im
  Testkonzept ergänzt (#21).
- Test TC-I-DB-11: CHECK-Bedingungen und Primärschlüssel der Tabelle `wochenziel` direkt
  am implementierten Schema (Grenzwerte 60 und 10080 Minuten, 59, 10140, 90 und 60.5
  Minuten, kein Montag, kein gültiges Datum, falsches Format, zweites Ziel derselben
  Woche) (#21).
- Summen und Liste der Woche: `WochenuebersichtService.berechnen` in
  `src/logik/wochenauswertung.py` stellt für eine Kalenderwoche (Montag bis Sonntag) die
  Lernzeit je Modul (nur Module mit Lernzeit, E22), die Zeit je Kategorie (alle vier,
  auch mit 0), die Lernzeit und die Einträge nach Datum und Reihenfolge des Eintragens
  (E21) zusammen; ein anderer Tag als Montag wird abgelehnt. Dazu die Lesemethoden
  `im_zeitraum_laden`, `lernzeit_je_modul` und `zeit_je_kategorie` im
  `AktivitaetRepository` und die Datenobjekte `Aktivitaet` und `Wochenuebersicht`. Die
  Übersicht liest nur und ändert keine Daten. Noch ohne Zielvergleich (#52) und Anzeige
  in der Oberfläche (#26) (REQ-05.2, REQ-05.3) (#22).
- Tests TC-I-UEB-01 bis 04, 10 bis 15 und TC-I-DB-03: Summen aus AC-05.1 und AC-05.2,
  Wochengrenze Sonntag/Montag, leere Woche, Module ohne Lernzeit, KW 53/2026, Reihenfolge
  der Einträge, kein Montag, neuer Eintrag bei der nächsten Berechnung, Einträge um den
  Jahreswechsel, Module, Einträge und Ziele nach Schließen und erneutem Öffnen;
  TC-I-UEB-14 und 15 sind mit #22 im Testkonzept ergänzt (#22).
- Test TC-I-UEB-16: Nach dem Löschen des Eintrags mit 30 von 45 + 30 Minuten zeigt die
  neu berechnete Wochenübersicht Mathematik und Lernen mit 45 Minuten und nur noch einen
  Eintrag (AC-07.1 auf Logikebene) (#22).
- Test TC-I-UEB-17: Nach dem Umbenennen von „Mathematik“ in „Mathematik 1“ zeigt die
  neu berechnete Wochenübersicht den neuen Namen bei der Lernzeit je Modul und beim
  Eintrag; Summe 45 Minuten und Eintrag bleiben erhalten (AC-01.4 auf Logikebene) (#22).
- Zielvergleich: `WochenuebersichtService.berechnen` lädt das Wochenziel der Woche und
  vergleicht es mit der Lernzeit (nur Kategorie „Lernen“). Neue Funktion
  `wochenauswertung.fehlende_minuten_berechnen` (fehlende Minuten bis zum Ziel, nie
  negativ) und neue Felder `ziel_minuten`, `fehlende_minuten` und `ziel_erreicht` in
  `Wochenuebersicht`; ohne Ziel sind sie leer (`None`), das Ziel einer anderen Woche wird
  nicht übernommen. Das Ziel ist erreicht, sobald die Lernzeit mindestens so groß ist wie
  das Ziel (E20). Noch ohne Anzeige in der Oberfläche (#26) (REQ-04.3) (#52).
- Tests TC-U-VGL-01 bis 03 und TC-I-UEB-05 bis 09: fehlende Minuten unter, genau am und
  über dem Ziel (179, 180, 181, 200 Minuten bei 3 Stunden), nur Lernen zählt, Woche ohne
  Ziel, Lernzeit aller Module zusammen (AC-04.3 bis AC-04.6, AC-04.15, AC-04.22) (#52).
- Oberfläche mit Tkinter und Startmodul: `src/main.py` öffnet `lernzeit.db` im
  Projektordner, legt die Tabellen an und startet das Hauptfenster; Start mit
  `py -3.9 -m src.main` (#25).
- Neues Paket `src/oberflaeche/`: `Hauptfenster` mit den Bereichen „Aktivität eintragen“
  und „Module“, `ModulAnsicht` (Module anlegen, umbenennen, Liste in der Reihenfolge des Anlegens nach E22),
  `AktivitaetAnsicht` (Datum, Dauer, Kategorie, Modul nur bei „Lernen“), `dialoge`
  (Fehlermeldungen) und `formatierung.datum_text_erzeugen` (TT.MM.JJJJ, E18). Die
  Oberfläche prüft selbst nichts fachlich, sie zeigt die Meldungen der Logikschicht
  (REQ-01, REQ-02, REQ-06) (#25).
- Tests TC-I-OBF-01 bis 24 und TC-U-FMT-02 für die Oberfläche und das Startmodul, mit
  echtem, unsichtbarem Tk-Fenster und Datenbank im Arbeitsspeicher (#25).
- Screenshots der grafischen Prüfung in `docs/testing/bilder-25/` (#25).
- Oberfläche für Wochenübersicht, Wochenziel und Löschen: Wochenleiste im `Hauptfenster`
  mit KW und Datumsbereich und den Schaltflächen „◀ Vorherige Woche“ und
  „Nächste Woche ▶“ (ohne Grenze, auch über den Jahreswechsel); neuer Bereich
  „Wochenübersicht“ (Alt+W) mit `WochenzielAnsicht` (Ziel in ganzen Stunden festlegen,
  ändern und nach Sicherheitsabfrage löschen) und `WochenuebersichtAnsicht`
  (Zielvergleich „Gelernt 1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden.“ bzw.
  „Ziel erreicht: …“, Lernzeit je Modul und Zeit je Kategorie in Minuten). In der
  `AktivitaetAnsicht` die Liste der Einträge der angezeigten Woche und „Ausgewählten
  Eintrag löschen“ mit Sicherheitsabfrage; nach dem Speichern zeigt die App die Woche des
  Eintrags (REQ-04, REQ-05, REQ-07, E23) (#26).
- `dialoge.loeschen_bestaetigen` (Ja/Nein-Abfrage mit „Nein“ als Vorauswahl) und
  `formatierung.stunden_text_erzeugen`, `ziel_text_erzeugen` und `woche_text_erzeugen`
  (#26).
- Tests TC-U-FMT-01, 03, 04 und TC-I-OBF-25 bis 52 für Wochenübersicht, Wochenwechsel,
  Wochenziel, Löschen und Neustart mit einer Datei-Datenbank (#26).
- Screenshots der grafischen Prüfung in `docs/testing/bilder-26/` (#26).
- Einheitliche Gestaltung der Oberfläche nach dem neuen
  [Gestaltungskonzept](docs/design/gestaltungskonzept.md): Navigation links mit Logo und
  drei Bereichen (Klasse `Navigation`), Dashboard der Wochenübersicht mit den Kennzahlen
  Gelernt, Ziel und Offen, Fortschrittsbalken mit Prozentangabe und „✓ Ziel erreicht“,
  Karten, einheitliche Tabellen mit Hinweis bei leerer Liste und Scrollleisten nur bei
  Bedarf, Farbmarken für die vier Kategorien, Anzahl der Module, eigenes Anwendungsicon
  und Navigationssymbole. Neue Dateien `src/oberflaeche/gestaltung.py` (Farben, Schriften,
  Abstände, ttk-Stile, Bilder), `src/oberflaeche/bausteine.py` (Karte, Kennzahl, Tabelle,
  Fortschrittsbalken), `src/oberflaeche/navigation.py`, `src/oberflaeche/bilder/` und das
  Hilfsskript `werkzeuge/bilder_erzeugen.py`; in `formatierung` neu
  `kennzahl_text_erzeugen` und `fortschritt_prozent_berechnen`. Keine neue Abhängigkeit
  (#74).
- Tests TC-U-FMT-05, 06 und TC-I-OBF-54 bis 81 für Stile, Kontrast, Icon, Navigation,
  Tastatur, Dashboard, Fortschritt, Tabellen, lange Listen und Namen und die Mindestgröße;
  Testhilfe `fenster_darstellen` (#74).
- Test TC-I-OBF-82: Der Fortschrittsbalken nutzt die ganze Breite, auch wenn die
  Wochenübersicht aktualisiert wird, während ein anderer Bereich sichtbar ist. Vorher war
  er dann nur 240 Pixel lang, sichtbar auf den ersten Screenshots mit 100 % und 114 %;
  korrigiert in `Fortschrittsbalken._zeichnen`, Screenshots neu aufgenommen (#74).
- Bildschirmfotos der grafischen Prüfung in `docs/testing/bilder-74/` (#74).
- Abnahmeprotokoll `docs/testing/akzeptanztests.md` mit einem Abnahmetest je
  Akzeptanzkriterium (AT-AC-01.1 bis AT-AC-07.2, 65 Tests): Vorbedingung, Durchführung,
  erwartetes und tatsächliches Ergebnis, Testdatum, Status, Programmstand und Issue bei
  Fehler. Vom Entwickler persönlich in einer Testkopie auf `cf575d9` durchgeführt
  (11. bis 14.12.2026): alle 65 bestanden, 0 nicht bestanden. AC-04.3 war zunächst aus
  der persönlichen Bedienprüfung #26 P3 vom 09.12.2026 übernommen und wurde am
  14.12.2026 nachgetestet. Geprüft wurden auch AC-06.5 (Offline-Start) und AC-04.9
  (Start in der Folgewoche). Keine Bug-Issues nötig (#28).
- Messung der Qualitätsanforderungen NFR-01, NFR-02, NFR-04 und NFR-05 auf `f9fddde`
  (15. und 16.12.2026), protokolliert in `docs/testing/testlaeufe.md`, Abschnitt „Messung
  der Qualitätsanforderungen“: drei Testpersonen 5,30 / 6,30 / 6,71 s (≤ 60 s);
  Wochenübersicht mit 1.000 Einträgen höchstens 0,239 s (≤ 2 s); 5 von 5 Einträgen nach
  dem Prozessabbruch vorhanden; 0 Verstöße gegen die Importregeln. Alle vier erfüllt;
  kein Index für `aktivitaet.datum` nötig (T-3). Keine Bug-Issues nötig (#29).
- Hilfsskripte `werkzeuge/nfr02_testdaten.py` (genau 1.000 Testeinträge in einer
  Testkopie) und `werkzeuge/nfr02_messung.py` (Zeitmessung der Wochenübersicht) für die
  Messung von NFR-02; sie gehören nicht zur Anwendung (#29).
- Testbericht `docs/testing/testbericht.md`: Testgegenstand und Umgebung, Trennung von
  automatisierten, KI-gestützten und persönlichen Prüfungen, 56 Unit- und 157
  Integrationstestfälle (213 von 213 Tests bestanden), Überdeckung C0/C1 mit Begründung der
  einzigen Lücke, Ruff, Abnahme 65 von 65, Messwerte der Qualitätsanforderungen mit
  Einzelwerten und verworfenen Läufen, Befunde mit Issues, bekannte Einschränkungen, offene
  Nachweise und abschließende Bewertung. Grundlage ist zusätzlich ein neuer
  Kontrolllauf mit Überdeckungsmessung und Ruff auf `63eb065` am 16.12.2026. Den Bericht
  habe ich am 16.12.2026 persönlich geprüft und die Bewertung bestätigt (#30).
- Projektreflexion `docs/reflexion.md` (956 Wörter): Projektverlauf, was gut lief,
  Herausforderungen und eigene Fehler einschließlich der anfangs fehlenden GitHub-Issues,
  was ich anders machen würde, hilfreichste Artefakte, Einsatz von KI und Erkenntnisse für
  künftige Projekte. Die persönlichen Erfahrungen stammen von mir; ChatGPT hat mich bei der
  sprachlichen Formulierung und Strukturierung unterstützt; Claude Code hat Verweise auf die
  Projektdokumente ergänzt. Die Reflexion habe ich am 16.12.2026 persönlich geprüft und
  bestätigt (#32).

### Geändert

- `WochenuebersichtService` erhält im Konstruktor zusätzlich das `WochenzielRepository`,
  wie im Schnittstellenentwurf vorgesehen; die Aufrufe in den Tests sind angepasst (#52).
- Klassendiagramm: Abhängigkeit «use» von `WochenuebersichtService` zu `aktivitaeten`
  ergänzt, weil der Service `KATEGORIEN` und `KATEGORIE_LERNEN` nutzt (#52).
- Schnittstellenentwurf, Klassendiagramm (nur Text), Architekturübersicht,
  Entwurfsprinzipien, Testkonzept, Testläufe (Lauf 21, Ruff-Lauf 20) und Traceability
  um die Oberfläche ergänzt. `Hauptfenster` und `AktivitaetAnsicht` haben bis #26
  Zwischensignaturen ohne Wochenübersicht und Wochenziel (#25).
- `main` erzeugt alle drei Repositories und alle vier Services; `Hauptfenster` und
  `AktivitaetAnsicht` haben die Signaturen aus dem Schnittstellenentwurf. Das
  `Hauptfenster` zeigt die aktuelle Woche schon im Konstruktor. Startgröße 820 × 620,
  Mindestgröße 720 × 560 Pixel (bisher 760 × 540 und 620 × 460); die Eingaben zum
  Eintragen stehen in einem Raster von 2 × 2 Feldern (#26).
- TC-I-OBF-19 (drei Bereiche, Wochenknöpfe) und TC-I-OBF-22 (vier Services) an #26
  angepasst; die Testhilfen erzeugen alle vier Services (#26).
- Klassendiagramm: Attribut `_heute_liefern` des `Hauptfensters` entfernt,
  `ziel_text_erzeugen` und `woche_text_erzeugen` ergänzt, Überschrift „implementiert,
  Stand #26“; Schnittstellenentwurf („Stand seit #26“ mit den Abweichungen und dem
  Quellenkonflikt Minuten/Stunden), Architekturübersicht, Entwurfsprinzipien, Abläufe
  UC-01 und UC-02, Testkonzept, Testläufe (Lauf 22, Ruff-Lauf 21, Nachtrag zu Lauf 21),
  Traceability, README und KI-Nutzung ergänzt (#26).
- Korrektur im Eintrag zu #25: Die Modulliste der `ModulAnsicht` steht in der Reihenfolge
  des Anlegens (E22), nicht alphabetisch; dort stand bis #26 versehentlich
  „alphabetische Liste“ (#26).
- Test TC-I-OBF-53 für AC-04.9 ergänzt: Ein am 02.12.2026 für KW 50 festgelegtes Ziel wird
  beim Start am 07.12.2026 angezeigt, das Ziel von KW 49 bleibt (Datei-Datenbank, nach der
  Implementierung geschrieben) (#26).
- Oberfläche überarbeitet, ohne fachliches Verhalten, Meldungstexte oder Zeitdarstellung
  zu ändern: Die Reiterleiste ist durch die Navigation ersetzt (Alt+A, Alt+W, Alt+M und
  Strg+Tab wirken weiter); die Wochenzielverwaltung steht in der Karte „Fortschritt“ der
  Wochenübersicht (`WochenuebersichtAnsicht.zielbereich`); Eingaben mit Beschriftung
  über dem Feld; Startgröße 980 × 680 Pixel (bisher 820 × 620), Mindestgröße unverändert
  720 × 560. Logik, Speicherung, `datenobjekte.py` und `main.py` sind unverändert (#74).
- Dokumentation zu #74: Gestaltungskonzept (neu), Architekturübersicht, Verteilung,
  Schnittstellenentwurf („Stand seit #74“), Klassendiagramm mit Quelle und SVG (auch
  Verteilungsdiagramm neu erzeugt), Entwurfsprinzipien, Ablauf UC-02, Testkonzept,
  Testläufe (Lauf 24, Ruff-Lauf 23), Traceability, README und KI-Nutzung. In den
  Testläufen und der Traceability ist mein eigener Kontrolllauf nach dem Commit von #26
  (`1f72beb`, vor dem Merge von PR #73) nach meinen Angaben nachgetragen (#74, #26).
- README neu gegliedert: Systemvoraussetzungen, Installation unter Windows (auch Zugang
  zum privaten Repository), Start und Beenden, Bedienung aller drei Bereiche mit Bildern
  aus `bilder-74`, Beispiel einer Woche, Datensicherung, Tests, Ruff, Projektstruktur,
  Dokumentation und häufige Probleme; in einer frischen Kopie geprüft (Lauf 26) (#27).
- Testläufe: Berichtigung zu Ruff-Lauf 23 (Ruff prüft `werkzeuge/` wegen `include` in
  `ruff.toml` nicht mit) und Nachtrag meiner Kontrollläufe und abschließenden Prüfung zu
  #74 nach meinen Angaben; Traceability und KI-Nutzung entsprechend ergänzt (#27, #74).
- Nach dem Review durch ChatGPT: README mit zwei getrennten Ruff-Befehlen (`src tests`
  und zusätzlich `werkzeuge/bilder_erzeugen.py`) und klaren Bedingungen für einen
  vollständig erfolgreichen Testlauf; Nachprüfung mit ZIP-Kopie und frischer
  Ruff-Installation (Lauf 26, Ruff-Lauf 26); ältere Vermerke in der Traceability datiert
  ergänzt (#27).
- KI-Nutzung: Eintrag zum lesenden Gesamt-Audit aller GitHub-Issues vom 10.12.2026
  (Claude Code; Ergebnisdateien außerhalb des Repositorys, keine Änderungen an Code,
  Tests, Datenbank oder GitHub), Stand im Kopf aktualisiert und eine offene eigene
  Prüfung ergänzt; fehlende Einträge zu PR #55 (#47) und PR #56 (#15) als offene
  Klärung vermerkt; datierte Nachträge zu den Merges von PR #67 (#24), PR #68 (#21) und
  PR #76 (#27); die Angabe „acht Tests“ als historischer Stand gekennzeichnet und der
  Stand vom 10.12.2026 (213 von 213) ergänzt; im Abschnitt „KI-Werkzeuge“ die
  angekündigte separate Dokumentation der Skill-Nutzung durch meine Klarstellung ersetzt
  (keine bewusst ausgewählten Skills, normale Prompts, Claude Code im Auto-Modus); offene
  eigene Prüfungen chronologisch sortiert, ohne inhaltliche Änderung; ChatGPT-Nutzung am
  04.12.2026 (#10, #13) und 05.12.2026 (#47, PR #55) nach meinen früheren Unterhaltungen
  nachgetragen, #12 und #15 (PR #56) bleiben als offene Klärung vermerkt; danach auch die
  KI-Nutzung am 05.12.2026 zu #12 (ChatGPT: Entwurf von `use-cases.md`, GitHub-Schritte
  und Commit-Nachrichten; Claude: Use-Case-Diagramm) und zu #15 (Claude Code: Dateien;
  ChatGPT: Prüfung mit drei Korrekturvorschlägen, Prüfkommandos, Commit- und
  PR-Anweisungen) nachgetragen und beide offenen Klärungen als erledigt vermerkt;
  Arbeitsweise mit Claude Code präzisiert (normale Prompts, Auto-Modus, keine Freigabe
  jedes einzelnen Implementierungsschritts) und im Eintrag vom 06.12.2026 auf die späteren
  Nachträge zu #10, #12 und #13 verwiesen; Beteiligung von ChatGPT am Gesamt-Audit
  (Prompt-Formulierung, gemeinsame Auswertung) als eigener Eintrag ergänzt; allgemeine
  Aufgabenteilung der frühen Projektphase nach meiner Angabe ergänzt, einzelne Anteile
  ausdrücklich als nicht rekonstruierbar gekennzeichnet; meine persönliche Gesamtprüfung
  vom 11.12.2026 mit Ergebnis eingetragen, die Punkte zur Gesamtprüfung und zu den
  Einträgen vom 02./03.12.2026 als erledigt vermerkt; meine Entscheidungen zu den
  Kriterien „Prompts“ (sinngemäß, Lücken offengelegt) und „eigene Überprüfungen“
  dokumentiert; offene Arbeiten aus #27, #28, #29 und #74 ausdrücklich als offen
  vermerkt. Bisherige Vermerke bleiben erhalten (#33).
- Traceability-Matrix: Abschnitt „Abnahmetests (#28)“ mit den Ergebnissen je Anforderung,
  Stand, Bezug und Testnachweis ergänzt; die bisherigen Status-Spalten bleiben als Verlauf
  stehen (#28).
- KI-Nutzung: Einträge vom 11., 12. und 14.12.2026 zur Vorbereitung und Dokumentation der
  Abnahmetests (#28), zum aktualisierten Issue-Audit und zur freigegebenen Nachpflege der
  Issue-Checkboxen ergänzt, dazu die Auswertung des Screenshots zu AT-AC-04.3 mit
  ChatGPT; der Punkt „Akzeptanztests (#28)“ als erledigt vermerkt (#28).
- Qualitätsanforderungen: Abschnitt „Messergebnisse (#29)“ und datierter Statusvermerk
  ergänzt; der Wortlaut der Anforderungen ist unverändert (#29).
- Traceability-Matrix: Ergebnisse der NFR-Messung in der Übersicht und im Abschnitt der
  Qualitätsanforderungen; die bisherigen Einträge „offen“ bleiben als Verlauf stehen (#29).
- KI-Nutzung: Einträge vom 15. und 16.12.2026 zu #34 und #29 ergänzt (Claude Code und
  ChatGPT); Nachtrag, dass die Freigaben zu PR #78 und zu den Issues #28, #8 und #20 bis
  #23 am 14.12.2026 erteilt wurden (#29).
- Testkonzept: Ausführungsstand in Abschnitt 12 für Abnahme (65 von 65), Qualität (4 von 4)
  und Systemtests (nicht als eigene Abläufe protokolliert) nachgetragen; Verweis auf den
  Testbericht (#30).
- Datenmodell: Entscheidung T-3 nach der Messung von NFR-02 nachgetragen (vorerst kein
  Index für `aktivitaet.datum`); Tabellen und SQL unverändert (#30).
- KI-Nutzung: Einträge zu #30 (Claude Code und ChatGPT) und zum Abschluss der
  GitHub-Schritte von #29 ergänzt (#30).
- Traceability-Matrix: Abschnitt „Endstand“ mit der Gesamtmatrix REQ-01 bis REQ-07
  (Teilanforderungen, AC, Use Cases, ADR, Entwurf, Code, Testfälle, Abnahme, Issues), allen
  65 Akzeptanzkriterien mit Testfällen und Abnahmeergebnis, dem Endstand der
  Qualitätsanforderungen (NFR-03 entfallen, ersetzt durch REQ-06.3), der entfallenen
  Änderungsanforderung (#9) und dem Ergebnis der Vollständigkeitsprüfung; bisherige
  Abschnitte bleiben als Verlauf (#31).
- README: Entwicklungsstand vom 16.12.2026 mit Abnahme, Qualitätsmessung, Testbericht und
  Traceability; Ruff-Befehl und Projektstruktur um die Messskripte in `werkzeuge/`;
  Abnahmeprotokoll und Testbericht in der Dokumentenübersicht; Projektverlauf ergänzt
  (#31).
- KI-Nutzung: Einträge zu #31 (Claude Code und ChatGPT) ergänzt; Matrix und README am
  16.12.2026 von mir persönlich geprüft und bestätigt (#31).
- README: Projektreflexion im Entwicklungsstand, in der Dokumentenübersicht und im
  Projektverlauf (#32).
- KI-Nutzung: Einträge zu #32 (Claude Code und ChatGPT) ergänzt; Reflexion am 16.12.2026
  von mir persönlich geprüft und bestätigt (#32).
- README: Installationsweg mit bereitgestellter ZIP-Datei verdeutlicht (Variante A
  überspringen, PowerShell direkt im entpackten Projektordner öffnen, Kontrolle mit
  `Test-Path`); zwei Zeilen unter „Häufige Probleme“; nach dem ersten Fremdtest (#27).
- Testläufe: meine persönlichen Prüfungen zu #74 vom 16.12.2026 (Sichtprüfung der Bilder
  01 bis 07, Bedienprüfung zu langen Modulnamen und zur Mindestgröße, Bestätigung der 31
  Testfälle und der sieben Zeilen im Schnittstellenentwurf), mein Ruff-Lauf und der erste
  Fremdtest zu #27 (AK 8 nicht uneingeschränkt bestanden) sowie die technische Prüfung des
  verbesserten ZIP-Wegs. Windows-Benutzername in zwei Konsolenausgaben durch `<Benutzer>`
  ersetzt und gekennzeichnet; Testergebnisse unverändert (#27, #74).
- Testkonzept, Schnittstellenentwurf, Traceability-Matrix und Testbericht: Bestätigungen zu
  #74 und Stand von AK 8 zu #27 nachgetragen; bisherige Vermerke bleiben als Verlauf
  (#27, #74).
- README: Fenstergrößen unter der Mindestgröße (z. B. durch Windows-Snap) als nicht
  unterstützt vermerkt (#74).
- KI-Nutzung: Einträge zu #27 und #74 (Claude Code und ChatGPT); offene Punkte aktualisiert
  (#27, #74).
- Testläufe, Traceability-Matrix, Testbericht und README: zweiter Fremdtest mit T2 auf
  `9084b2e` ohne Hilfe bestanden (AK 8 erfüllt); AK 7 nach allen Nachweisen erfüllt; der
  erste Fremdtest bleibt als Verlauf (#27).

- Quellenabgleich der Anforderungen dokumentiert: neuer Abschnitt „Quellenabgleich“ in
  `anforderungen.md` mit den zugänglichen und fehlenden Quellen und der Herkunft der
  Entscheidungen; in `stakeholder.md` und `mindestumfang.md` „E1 bis E17“ zu „E1 bis E23“
  korrigiert, das Professorenfeedback vom 04.12.2026 als Anforderungsquelle und
  „Datum vorbelegen“ in der Won't-Liste ergänzt. Die fachlichen Anforderungen sind
  unverändert (#10).
- Klassendiagramm: Abhängigkeit «use» von `WochenzielService` zu `kalenderwoche` ergänzt,
  weil die Montagsprüfung `kalenderwoche.wochenbeginn_bestimmen` nutzt (#21).
- TC-U-NAM-03 und TC-I-MOD-05 prüfen jetzt die Eingaben aus dem Testkonzept
  („  Statistik  “; drei Module in der Reihenfolge des Anlegens) und sind damit vollständig
  abgedeckt (#8).
- Dokumentationsstand nach #10, #12 und #13 nachgezogen: Abschnitt „Stand und offene
  Aufgaben“ in `anforderungen.md` aktualisiert, frühere Angaben als historisch
  gekennzeichnet; Use-Case-Zuordnung für REQ-01 (UC-04, UC-05), REQ-04 (UC-06, UC-07,
  UC-02), REQ-05 (zusätzlich UC-03) und REQ-07 (UC-08) in der Traceability-Matrix
  korrigiert; im README die Use-Case-Angabe auf UC-01 bis UC-08 und die Entscheidungen auf
  E1 bis E23 aktualisiert. Die fachlichen Anforderungen sind unverändert
  (#10).
- Modulverwaltung nach ADR-004 umgebaut, ohne das fachliche Verhalten zu ändern:
  Pakete `src/logik/` und `src/speicherung/`, Klassen `ModulService` und
  `ModulRepository` mit der Verbindung im Konstruktor, Datenobjekt `Modul` in
  `src/datenobjekte.py`, Tabelle über `datenbank.tabellen_anlegen`. Ersetzt
  `src/anwendungslogik.py` und `src/speicherung.py`. Die acht bisherigen Tests stehen mit
  unveränderten fachlichen Erwartungen in `tests/test_module.py` (#49).

## [v0.3] – 2026-12-06

Anforderungen, Architektur und Detailentwurf nach dem Feedback vom 04.12.2026
überarbeitet; Coding-Standard und Testkonzept als Grundlage für die Implementierung.

### Hinzugefügt

- Anforderungen nach den beiden Nutzergesprächen überarbeitet: Entscheidungen E9 bis E17
  (unter anderem Wochenziel je Kalenderwoche, Dauer, Datum, Modulnamen, Löschen des
  Wochenziels), Priorisierung mit Kriterien und Rangfolge, Vergleich der Gespräche
  (Konfliktanalyse), methodische Grenzen der Erhebung und Glossar (#10).
- Use-Case-Diagramm als Datei im Repository (#12) und eine Übersicht, welche Anforderungen
  noch keinen Use Case haben.
- Architekturentscheidungen ergänzt: positive und negative Konsequenzen, Vergleich der
  Alternativen in ADR-002, Zuordnung ADR → NFR und Einordnung in die 4+1-Sichten (#14).
- Verteilungsdiagramm (#14).
- Detailentwurf in `docs/design/`: Schnittstellenentwurf, UML-Moduldiagramm, Datenmodell
  mit SQLite-Tabellen und ER-Diagramm, Sequenzdiagramme zu UC-01 und UC-02 mit den
  geplanten Funktionsaufrufen, Entwurfsprinzipien (#15, #16).
- Coding-Standard und Prüfung mit dem Linter Ruff (`ruff.toml`) (#17).
- Erster Programmcode für einen **Teil** von REQ-01: Modulnamen prüfen, Module anlegen,
  umbenennen und laden, doppelte Namen unabhängig von Groß- und Kleinschreibung ablehnen,
  Speicherung in SQLite (#8).
- Acht automatisierte Tests (drei Unit- und fünf Integrationstests) und Protokolle der
  Testläufe und Ruff-Prüfungen (#18, #30).
- Traceability-Matrix: REQ-01 je Akzeptanzkriterium, REQ-02 bis REQ-07 und NFR-01 bis
  NFR-03 als Übersicht (#31).
- Offenlegung der KI-Nutzung fortgeschrieben; Projektregeln und Konfiguration der
  KI-Werkzeuge in `CLAUDE.md` und `docs/agents/` (#33).
- Anforderungen nach dem Feedback vom 04.12.2026 verfeinert: Teilanforderungen in
  Satzschablone, Vor- und Nachbedingungen, Eingaberegeln und Äquivalenzklassen,
  Entscheidungen E18 bis E23; insgesamt 65 Akzeptanzkriterien (#10).
- Acht Use Cases UC-01 bis UC-08 mit neuem Use-Case-Diagramm
  (`use-case-diagramm-vorschau.png`) (#12).
- Qualitätsanforderungen NFR-04 (Wiederherstellbarkeit) und NFR-05 (Modularität) (#13).
- UML-Klassendiagramm nach ADR-004 (geplant, noch nicht implementiert) mit Klassen,
  Funktionsmodulen und Datenobjekten; ersetzt das Moduldiagramm (#15).
- Detailentwurf an ADR-004 und das Klassendiagramm angepasst (#16): Schnittstellenentwurf
  nach Ansichten, Services, Repositories, Funktionsmodulen und Datenobjekten mit
  Umbenennungstabelle; Entscheidungen S-1, S-4 und S-6 als ersetzt markiert;
  Sequenzdiagramme UC-01 und UC-02 mit Objekten als Lebenslinien und Methodenaufrufen,
  UC-01 mit sofortigem Abbruch je Prüfung; Entwurfsprinzipien mit eigenem Abschnitt SRP,
  getrennt nach Entwurf und heutigem Code; Funktionsnamen im Datenmodell (Schema
  unverändert); Spalte „Entwurf“ der Traceability-Matrix; im Komponentendiagramm nutzt
  das `Hauptfenster` die Schnittstelle Wochenuebersicht.
- Coding-Standard nach dem Feedback vom 04.12.2026 ergänzt: Regeln für Klassen und
  Methoden nach ADR-004, kein veränderlicher Zustand auf Modulebene, Modul-Docstrings
  auch in den Unterpaketen, Klassen-Docstrings, vier Kommentararten, Umgang mit
  Ruff-Befunden, Code Smells aus den Folien und Code-Review-Checkliste; `ruff.toml`
  unverändert (#48).
- Testkonzept `docs/testing/testkonzept.md`: Teststufen, Test-First je Issue, Äquivalenzklassen
  und Grenzwerte mit Unterfällen, Kombinationsstrategie, 47 Unit- und 60
  Integrationstestfälle mit IDs (geplant), 10 Systemtests, Abnahmetests für alle 65 AC,
  Messung von NFR-01, NFR-02, NFR-04 und NFR-05, Anweisungs- und Zweigüberdeckung mit
  `coverage.py` (#18).
- ADR-004: Verfeinerung der drei Schichten in Ansichten, Services und Repositories mit
  neutralem Modul `datenobjekte.py`; Vermerk in ADR-002 (#47).

### Geändert

- Projektstruktur mit `src/`, `tests/` und `.gitignore` (#11); Dateinamen für Windows
  korrigiert.
- Wochenziel: je Kalenderwoche ein eigenes, optionales Ziel statt eines einzigen Ziels
  (E9 löst E5 ab).
- Komponentendiagramm in UML mit angebotenen und benötigten Schnittstellen.
- Datenmodell und Sequenzdiagramme von `docs/architecture/` nach `docs/design/` verschoben.
- README: Dokumentenübersicht nach den Artefakten gegliedert.
- Offline-Nutzung von der Qualitätsanforderung NFR-03 zur funktionalen Anforderung REQ-06.3
  mit AC-06.5 verschoben; Verweise in ADRs, Architekturübersicht, Traceability und README
  angepasst (#13).
- Use-Case-Diagramm: bisheriges SVG durch das neue Diagramm als PNG ersetzt (#12).
- Komponentendiagramm mit inneren Teilen je Schicht, Ports und «use»-Abhängigkeiten;
  Verteilungsdiagramm und `verteilung.md` mit den Paketen nach ADR-004;
  Architekturübersicht entsprechend ergänzt (#47).

### Entfallen

- Änderungsanforderung: entfällt laut Mitteilung des Professors vom 01.12.2026.

### Noch nicht umgesetzt

- REQ-01 ist nur teilweise umgesetzt: Die Längengrenze für Modulnamen (E14, AC-01.6 bis
  AC-01.9), der Erhalt der Einträge beim Umbenennen (AC-01.4) und die Oberfläche fehlen.
- REQ-02 bis REQ-07 sind nur entworfen, nicht implementiert.
- Die Anwendung ist noch nicht startbar (keine Oberfläche, kein Startmodul).
- Das Testkonzept liegt vor (#18); seine Testfälle sind bis auf die acht bestehenden Tests
  geplant, nicht ausgeführt. Akzeptanztests, Messung der Qualitätsanforderungen und
  Testbericht fehlen.

## v0.2 – Architektur und technischer Entwurf

- Die Wahl von Python mit Tkinter, der Aufbau in drei Schichten und die lokale Speicherung mit SQLite sind in drei Architekturentscheidungen begründet.
- Das Komponentendiagramm zeigt, wie Oberfläche, Anwendungslogik und Speicherung zusammenarbeiten. Die Aufgaben der geplanten Python-Module sind beschrieben.
- Das Datenmodell beschreibt Module, Aktivitäten und das Wochenlernziel.
- Zwei Sequenzdiagramme zeigen die Abläufe für „Aktivität eintragen“ und „Wochenübersicht anzeigen“.
- Das README verlinkt die Architekturübersicht, das Datenmodell und beide Abläufe.

## v0.1 – Anforderungsstand

### Hinzugefügt

- Produktvision und Mindestumfang der ersten Version als Entwurf.
- Funktionale Anforderungen REQ-01 bis REQ-07 mit Akzeptanzkriterien als Entwurf.
- Dokumentation der KI-Nutzung begonnen.
- Stakeholder und Nutzerrollen dokumentiert.
- Interviewleitfaden, Protokollvorlage und zwei Nutzerinterviews ergänzt. Die Interviewprotokolle sind verlinkt.
- Zwei Anwendungsfälle und das Use-Case-Diagramm ergänzt.
- Messbare Qualitätsanforderungen festgehalten.

### Geändert

- Entscheidungen und Annahmen werden in `anforderungen.md` gepflegt. REQ-07 ist als Must eingestuft.
- Zielgruppe der ersten Version auf Studierende beschränkt (E8). Produktvision, Anforderungen und README entsprechend aktualisiert.
- Stakeholder-Dokumentation und Produktvision mit den Nutzerinterviews verknüpft.
