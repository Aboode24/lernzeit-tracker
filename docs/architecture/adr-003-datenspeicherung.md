# ADR-003 – Lokale Datenspeicherung mit SQLite

**Status:** Angenommen; zuletzt aktualisiert am 04.12.2026 (Bezug zu NFR-04; Verweis NFR-03 → REQ-06.3); davor am 03.12.2026 (Wochenziele je
Kalenderwoche nach E9, E10 und E16; vorher ein einziges Wochenziel nach dem
abgelösten E5)

## Ausgangslage (ergänzt am 03.12.2026)

Die App speichert Module, Aktivitäten und Wochenziele dauerhaft (REQ-06). Für die
Wochenübersicht werden die Zeiten einer Kalenderwoche je Modul und je Kategorie
summiert (REQ-05). Jedes Wochenziel gilt für genau eine Kalenderwoche (E9, E10). Die
App läuft ohne Netzwerk (REQ-06.3; bis 04.12.2026 NFR-03).

## Entscheidung

Ich speichere Module, Aktivitäten und die Wochenziele in einer lokalen
SQLite-Datenbank. Die Python-App greift über das Modul `sqlite3` darauf zu.
*(Geändert am 03.12.2026 nach E9; vorher: „Module, Aktivitäten und das Wochenziel“.)*

### Wochenziele (ergänzt am 03.12.2026)

- Ein Wochenziel gehört zu genau einer Kalenderwoche. Die Woche wird durch das Datum
  ihres Montags bezeichnet (E10). Dieses Montagsdatum ist der vorgesehene Schlüssel.
  Die Datenbank soll absichern, dass es je Kalenderwoche höchstens ein Wochenziel gibt
  (E9). Die Tabellendefinition steht im
  [Datenmodell](../design/datenmodell.md#wochenziel).
- Ein Wochenziel wird nur gespeichert, wenn es für diese Woche festgelegt wird. Für eine
  neue Woche wird kein Ziel automatisch angelegt und keins aus der vorherigen Woche
  übernommen (E9). Ein im Voraus festgelegtes Ziel einer künftigen Woche bleibt
  gespeichert und gilt, sobald diese Woche beginnt (E9, E11).
- Für vergangene, die aktuelle und künftige Wochen kann ein Wochenziel angelegt,
  geändert und gelöscht werden (E9, E11, E16). Ändern und Löschen betreffen nur die
  gewählte Woche; nach dem Löschen kann dort wieder ein Ziel angelegt werden (E16).
  Weitere zeitliche Beschränkungen gibt es nicht.
- Gelöscht wird erst, nachdem die Sicherheitsabfrage in der Oberfläche bestätigt wurde
  (E17, [ADR-002](adr-002-schichtenarchitektur.md)).
- Das Wochenziel wird in ganzen Stunden eingegeben (E15) und in Minuten gespeichert
  (meine Festlegung vom 01.12.2026). Die Anwendungslogik rechnet um.

### Wochenübersicht (ergänzt am 03.12.2026)

Die Datenspeicherung liefert für eine angefragte Woche (Montag bis Sonntag, E10) die
Summen je Modul und je Kategorie als Datenbankabfrage. Die Anwendungslogik bestimmt die
Woche, ruft die Abfragen auf und berechnet den Zielvergleich
([ADR-002](adr-002-schichtenarchitektur.md)).

Welche Tabellen und Abfragen bereits umgesetzt sind, steht im Datenmodell unter
[Stand der Umsetzung](../design/datenmodell.md#stand-der-umsetzung).

## Alternative und Begründung

Eine JSON-Datei wäre für wenige Einträge ebenfalls geeignet. Für die
Wochenübersicht müsste ich die Einträge in Python nach Datum filtern
und die Lernzeiten je Modul addieren. Mit SQLite kann ich beides in
einer Datenbankabfrage erledigen. Dafür muss ich die Tabellen und ihre
Beziehungen vor der Umsetzung festlegen.

## Konsequenzen (ergänzt am 03.12.2026)

**Positiv:**

- SQLite ermöglicht es, die Einträge einer Woche effizient zu filtern und je Modul und
  Kategorie zu summieren (REQ-05). Das unterstützt NFR-02. Ob die Grenze von zwei
  Sekunden eingehalten wird, ist damit noch nicht nachgewiesen.
- Die Daten bleiben nach einem Neustart erhalten (REQ-06). Es ist kein Server und kein
  Netzwerk nötig (REQ-06.3; bis 04.12.2026 NFR-03).
- `sqlite3` gehört zur Python-Standardbibliothek; es ist kein zusätzliches Paket nötig.
- Die Datenbank kann absichern, dass es je Kalenderwoche höchstens ein Wochenziel gibt.

**Negativ:**

- Tabellen, Schlüssel und Beziehungen muss ich vor der Umsetzung festlegen.
- Die Datenbankdatei ist nicht im Texteditor lesbar. Zum Prüfen brauche ich eine
  Abfrage oder einen Test.
- Ändert sich der Tabellenaufbau später, muss eine vorhandene Datenbankdatei angepasst
  oder neu angelegt werden.

## Bezug zu den Anforderungen

REQ-06 verlangt, dass gespeicherte Daten nach einem Neustart erhalten
bleiben. Die lokale Datenbank unterstützt außerdem den Offline-Betrieb
aus REQ-06.3 (bis 04.12.2026 NFR-03).

*Ergänzt am 03.12.2026:* Weitere Bezüge: REQ-04 und REQ-05 sowie E9, E10, E15 und E16.
NFR-02 wird durch die Datenbankabfragen unterstützt; der Nachweis steht noch aus.

*Ergänzt am 04.12.2026:* NFR-04 (Wiederherstellbarkeit) wird direkt unterstützt: Jede
Änderung wird als abgeschlossene SQLite-Transaktion in die Datenbankdatei geschrieben
(Coding-Standard, Abschnitt 8). Der Nachweis steht noch aus.

## Geplante Prüfung

Ich trenne die Internetverbindung, starte die App und erfasse 30 Minuten
Lernzeit für ein vorhandenes Modul. Danach schließe ich die App und
öffne sie erneut. In der Wochenübersicht muss der Eintrag weiterhin
mit 30 Minuten zur Lernzeit des Moduls beitragen.

*Ergänzt am 03.12.2026:* Zusätzlich lege ich für zwei Kalenderwochen unterschiedliche
Wochenziele fest und lösche das Ziel einer dritten Woche. Nach dem Neustart sind beide
Ziele unverändert vorhanden; die dritte Woche hat kein Ziel (AC-06.1, AC-06.4). Beide
Prüfungen sind noch nicht durchgeführt.

## Änderungen

- **03.12.2026 (Konsistenzrunde vor `v0.3`):** Den Hinweis „Die konkrete
  Tabellendefinition folgt im Datenmodell“ durch einen Verweis auf das inzwischen
  vorhandene Datenmodell ersetzt. Den Umsetzungsstand vom 03.12.2026 („bisher nur die
  Tabelle für Module“) durch einen Verweis auf den Stand der Umsetzung im Datenmodell
  ersetzt, damit er nur an einer Stelle gepflegt wird. Die Entscheidung ist unverändert.
- **04.12.2026:** Die Offline-Nutzung ist nach dem Professorenfeedback REQ-06.3 mit
  AC-06.5; die Verweise auf NFR-03 sind angepasst. Bezug zu NFR-04 ergänzt. Die
  Entscheidung ist unverändert.
