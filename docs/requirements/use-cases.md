# Anwendungsfälle

![Use-Case-Diagramm des Lernzeit-Trackers](use-case-diagramm-vorschau.png)

*Überarbeitet am 04.12.2026 nach dem Professorenfeedback:* Die Use Cases decken jetzt alle
Bedienhandlungen der Anforderungen ab. Jeder Use Case ist nach der Vorlage des Kursbuchs
(Tab. 2.2, S. 49–50) beschrieben. UC-01 und UC-02 behalten ihre IDs; UC-03 bis UC-08 sind neu.

**Gemeinsam für alle Use Cases:**

- Akteur ist immer die **Lernende** (E8). Weitere Akteure gibt es nicht; die Datenbank ist
  Teil des Systems.
- Die **Häufigkeit** ist eine eigene Annahme und wurde in den Gesprächen nicht erhoben.
- Die **Priorität** folgt der Priorität der Anforderung.
- Bei einer ungültigen Eingabe zeigt das System eine verständliche Meldung, speichert nichts
  und lässt die angezeigte Woche unverändert. Wird eine Sicherheitsabfrage abgebrochen,
  bleibt alles unverändert.
- Die Sicherheitsabfrage beim Löschen steht als Schritt in UC-07 und UC-08, der Abbruch als
  alternativer Ablauf. Sie ist kein eigener Use Case, weil sie kein eigenes Ziel der
  Lernenden ist (Entscheidung vom 04.12.2026).
- REQ-06 (Daten dauerhaft speichern) ist eine Eigenschaft des Systems ohne eigene
  Bedienhandlung und deshalb kein Use Case.

| UC | Name | Anforderungen | Beziehung |
|---|---|---|---|
| UC-01 | Aktivität eintragen | REQ-02.1–02.4, REQ-03.1 | – |
| UC-02 | Wochenübersicht anzeigen | REQ-04.3, REQ-05.1–05.3 | Erweiterungspunkt „Woche wechseln“ |
| UC-03 | Woche wechseln | REQ-05.1 | «extend» UC-02 |
| UC-04 | Modul anlegen | REQ-01.1 | – |
| UC-05 | Modul umbenennen | REQ-01.2 | – |
| UC-06 | Wochenziel festlegen oder ändern | REQ-04.1 | – |
| UC-07 | Wochenziel löschen | REQ-04.2 | – |
| UC-08 | Eintrag löschen | REQ-07.1 | – |

## UC-01 – Aktivität eintragen

| Feld | Inhalt |
|---|---|
| Beschreibung | Eine abgeschlossene Aktivität mit Datum, Dauer und Kategorie nachtragen; eine Lernaktivität mit Modul. |
| Akteur | Lernende |
| Auslöser | Die Lernende möchte eine abgeschlossene Tätigkeit erfassen. |
| Vorbedingungen | Die App ist gestartet. |
| Nachbedingungen | Erfolg: Der Eintrag ist gespeichert; die Übersicht zeigt die Woche des Eintrags mit dem neuen Eintrag und aktualisierten Summen (E23). Fehler: Es ist nichts gespeichert; die angezeigte Woche ist unverändert. |
| Hauptszenario | 1. Die Lernende gibt Datum und Dauer ein und wählt eine Kategorie. 2. Bei der Kategorie Lernen wählt sie ein vorhandenes Modul. 3. Sie wählt „Speichern“. 4. Das System prüft Datum (E13, E18), Dauer (E12, E19) und Modulzuordnung (E4). 5. Das System speichert den Eintrag. 6. Das System zeigt die Woche des Eintrags mit dem Eintrag in der Liste und den aktualisierten Summen. |
| Alternative Szenarien | **1a** Kategorie Arbeit, Freizeit oder Sonstiges: Ein Modul kann nicht gewählt werden; weiter mit 3 (AC-03.4). **2a** Es existiert noch kein Modul: Das System weist darauf hin, dass zuerst ein Modul angelegt werden muss (UC-04); es wird nichts gespeichert (AC-03.3). **4a** Die Dauer ist ungültig: Meldung, nichts gespeichert; weiter mit 1 (AC-02.2, AC-02.4, AC-02.8). **4b** Das Datum ist leer, nicht im Format TT.MM.JJJJ, kein gültiger Tag oder liegt nach heute: Meldung, nichts gespeichert; weiter mit 1 (AC-02.5, AC-02.10). **4c** Lernen ohne gewähltes Modul: Meldung, dass ein Modul gewählt werden muss; weiter mit 2 (AC-03.2). |
| Priorität | Must (REQ-02 Rang 3, REQ-03 Rang 5) |
| Häufigkeit | mehrmals täglich (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | Aktivitäten werden nach dem Ende nachgetragen; einen Timer gibt es nicht (Won't). |
| Abhängigkeiten | UC-04 (für Lernaktivitäten muss ein Modul existieren); REQ-06 |
| Akzeptanzkriterien | AC-02.1 bis AC-02.12, AC-03.1 bis AC-03.4, AC-05.5 |

## UC-02 – Wochenübersicht anzeigen

| Feld | Inhalt |
|---|---|
| Beschreibung | Die erfasste Zeit einer Kalenderwoche ansehen und die Lernzeit mit dem Wochenziel vergleichen. |
| Akteur | Lernende |
| Auslöser | Die App wird gestartet, oder die Lernende möchte eine Woche prüfen. |
| Vorbedingungen | Die App ist gestartet. |
| Nachbedingungen | Die Übersicht der Woche ist angezeigt; die gespeicherten Daten sind unverändert. |
| Hauptszenario | 1. Das System bestimmt die anzuzeigende Woche; beim Start ist es die aktuelle Woche (E11). 2. Das System zeigt KW-Nummer und Datumsbereich (E10). 3. Das System zeigt die Lernzeit je Modul (E22) und die Zeit je Kategorie für alle vier Kategorien. 4. Das System listet die Einträge der Woche (E21). 5. Das System zeigt gelernte Zeit, Wochenziel und offene Zeit. |
| Alternative Szenarien | **3a** Die Woche hat keine Einträge: Alle Summen sind 0 (AC-05.4). **5a** Für die Woche ist kein Ziel festgelegt: Hinweis statt Vergleich; die Summen bleiben sichtbar; das Ziel einer anderen Woche wird nicht übernommen (AC-04.6). **5b** Die Lernzeit ist mindestens so groß wie das Ziel: „Ziel erreicht“, offene Zeit 0 (E20; AC-04.4, AC-04.22). |
| Priorität | Must (REQ-04 Rang 1, REQ-05 Rang 2) |
| Häufigkeit | täglich (Annahme) |
| Erweiterungen | Erweiterungspunkt „Woche wechseln“ nach Schritt 5: UC-03 |
| Includes / erweiterte Use Cases | – / – |
| Annahmen | – |
| Abhängigkeiten | REQ-06 |
| Akzeptanzkriterien | AC-02.1, AC-04.3 bis AC-04.6, AC-04.9, AC-04.15, AC-04.22, AC-05.1 bis AC-05.5, AC-05.8 |

## UC-03 – Woche wechseln

| Feld | Inhalt |
|---|---|
| Beschreibung | Eine vergangene oder künftige Woche in der Übersicht anzeigen. |
| Akteur | Lernende |
| Auslöser | Die Lernende wählt „vorherige Woche“ oder „nächste Woche“. |
| Vorbedingungen | Die Wochenübersicht ist angezeigt (UC-02). |
| Nachbedingungen | Die gewählte Woche ist wie in UC-02 angezeigt; die gespeicherten Daten sind unverändert. |
| Hauptszenario | 1. Die Lernende wählt die vorherige oder die nächste Woche. 2. Das System bestimmt diese Kalenderwoche (E10, E11). 3. Das System zeigt die Übersicht dieser Woche wie in UC-02, Schritte 2 bis 5. |
| Alternative Szenarien | **2a** Jahreswechsel: Nach KW 53/2026 folgt KW 1/2027 (AC-05.6, AC-05.7). |
| Priorität | Must (REQ-05) |
| Häufigkeit | wöchentlich (Annahme) |
| Erweiterungen / Includes | – / – |
| Erweiterte Use Cases | erweitert UC-02 am Erweiterungspunkt „Woche wechseln“ |
| Annahmen | – |
| Abhängigkeiten | UC-02 |
| Akzeptanzkriterien | AC-05.6, AC-05.7 |

## UC-04 – Modul anlegen

| Feld | Inhalt |
|---|---|
| Beschreibung | Ein Modul des Studiums anlegen, damit Lernzeit ihm zugeordnet werden kann. |
| Akteur | Lernende |
| Auslöser | Die Lernende möchte für ein neues Modul Lernzeit erfassen. |
| Vorbedingungen | Die App ist gestartet. |
| Nachbedingungen | Erfolg: Das Modul ist mit dem Namen ohne Leerzeichen am Anfang und Ende gespeichert und steht in der Modulliste und in der Modulauswahl (E22). Fehler: Die Modulliste ist unverändert. |
| Hauptszenario | 1. Die Lernende gibt einen Modulnamen ein. 2. Sie wählt „Anlegen“. 3. Das System entfernt die Leerzeichen am Anfang und Ende und prüft den Namen (E14, E19). 4. Das System speichert das Modul. 5. Das System zeigt die aktualisierte Modulliste. |
| Alternative Szenarien | **3a** Der Name ist leer oder länger als 50 Zeichen: Meldung, die Modulliste bleibt unverändert (AC-01.2, AC-01.7). **3b** Ein Modul mit diesem Namen existiert schon, auch in anderer Schreibweise: Meldung, die Modulliste bleibt unverändert (AC-01.3). |
| Priorität | Must (REQ-01 Rang 6) |
| Häufigkeit | selten, meist zu Semesterbeginn (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | Module werden nicht gelöscht (E7). |
| Abhängigkeiten | – (Voraussetzung für Lernaktivitäten in UC-01) |
| Akzeptanzkriterien | AC-01.1, AC-01.2, AC-01.3, AC-01.6, AC-01.7, AC-01.10 |

## UC-05 – Modul umbenennen

| Feld | Inhalt |
|---|---|
| Beschreibung | Den Namen eines vorhandenen Moduls ändern; die Einträge bleiben dem Modul zugeordnet. |
| Akteur | Lernende |
| Auslöser | Die Lernende möchte einen Modulnamen korrigieren. |
| Vorbedingungen | Mindestens ein Modul existiert. |
| Nachbedingungen | Erfolg: Das Modul trägt den neuen Namen; Einträge und Summen sind unverändert und erscheinen unter dem neuen Namen. Fehler: Das Modul behält seinen bisherigen Namen. |
| Hauptszenario | 1. Die Lernende wählt ein Modul. 2. Sie gibt den neuen Namen ein und bestätigt. 3. Das System entfernt die Leerzeichen am Anfang und Ende und prüft den Namen (E14, E19). 4. Das System speichert den neuen Namen. 5. Das System zeigt Modulliste und Übersicht mit dem neuen Namen. |
| Alternative Szenarien | **3a** Der Name ist leer oder länger als 50 Zeichen: Meldung, der alte Name bleibt (AC-01.9, AC-01.11). **3b** Ein anderes Modul trägt diesen Namen, auch in anderer Schreibweise: Meldung, der alte Name bleibt (AC-01.5). Ändert die Lernende nur die Schreibweise des eigenen Namens, ist das erlaubt (AC-01.12). |
| Priorität | Must (REQ-01 Rang 6) |
| Häufigkeit | selten (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | – |
| Abhängigkeiten | UC-04 |
| Akzeptanzkriterien | AC-01.4, AC-01.5, AC-01.8, AC-01.9, AC-01.11, AC-01.12 |

## UC-06 – Wochenziel festlegen oder ändern

| Feld | Inhalt |
|---|---|
| Beschreibung | Für die angezeigte Woche ein Lernziel in ganzen Stunden festlegen oder ein vorhandenes ändern. |
| Akteur | Lernende |
| Auslöser | Die Lernende möchte für eine Woche planen oder ihr Ziel anpassen. |
| Vorbedingungen | Die Übersicht zeigt die gewünschte Woche (UC-02, gegebenenfalls UC-03). Erlaubt sind vergangene, aktuelle und künftige Wochen (E11, E16). |
| Nachbedingungen | Erfolg: Nur die angezeigte Woche hat das neue Ziel; Ziele anderer Wochen und alle Einträge sind unverändert (E9). Fehler: Das bisherige Ziel bleibt unverändert. |
| Hauptszenario | 1. Die Lernende gibt die Stunden ein. 2. Sie wählt „Ziel speichern“. 3. Das System entfernt die Leerzeichen am Anfang und Ende und prüft die Eingabe (E15, E19). 4. Das System speichert das Ziel nur für diese Woche. 5. Das System zeigt das Ziel und den aktualisierten Zielvergleich. |
| Alternative Szenarien | **3a** Die Eingabe ist ungültig: Meldung, das bisherige Ziel bleibt (AC-04.2). **4a** Die Woche hatte schon ein Ziel: Es wird ersetzt (AC-04.7, AC-04.10, AC-04.13). |
| Priorität | Must (REQ-04 Rang 1) |
| Häufigkeit | etwa einmal pro Woche (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | Ein Ziel wird nie automatisch aus einer anderen Woche übernommen (E9). |
| Abhängigkeiten | UC-02 |
| Akzeptanzkriterien | AC-04.1, AC-04.2, AC-04.7, AC-04.8, AC-04.10, AC-04.13, AC-04.16 bis AC-04.20 |

## UC-07 – Wochenziel löschen

| Feld | Inhalt |
|---|---|
| Beschreibung | Das Ziel der angezeigten Woche entfernen. |
| Akteur | Lernende |
| Auslöser | Die Lernende möchte das Ziel einer Woche entfernen. |
| Vorbedingungen | Die Übersicht zeigt eine Woche, für die ein Ziel festgelegt ist. |
| Nachbedingungen | Erfolg: Die Woche hat kein Ziel; Einträge und Ziele anderer Wochen sind unverändert. Abbruch: Das Ziel bleibt unverändert. |
| Hauptszenario | 1. Die Lernende wählt „Ziel löschen“. 2. Das System zeigt eine Sicherheitsabfrage (E17). 3. Die Lernende bestätigt. 4. Das System löscht das Ziel dieser Woche. 5. Das System zeigt den Hinweis, dass kein Ziel festgelegt ist, und die unveränderten Summen. |
| Alternative Szenarien | **3a** Die Lernende bricht die Sicherheitsabfrage ab: Das Ziel bleibt unverändert (AC-04.21). |
| Priorität | Must (REQ-04 Rang 1) |
| Häufigkeit | selten (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | Nach dem Löschen kann wieder ein Ziel festgelegt werden (E16, UC-06). |
| Abhängigkeiten | UC-06 |
| Akzeptanzkriterien | AC-04.11, AC-04.12, AC-04.14, AC-04.21 |

## UC-08 – Eintrag löschen

| Feld | Inhalt |
|---|---|
| Beschreibung | Einen falschen Eintrag entfernen. Bearbeiten ist nicht möglich; korrigiert wird durch Löschen und neu Eintragen (E6). |
| Akteur | Lernende |
| Auslöser | Die Lernende entdeckt einen falschen Eintrag. |
| Vorbedingungen | Die angezeigte Woche enthält den Eintrag. |
| Nachbedingungen | Erfolg: Der Eintrag ist gelöscht; Liste, Summen und Zielvergleich sind aktualisiert. Abbruch: Alle Einträge und Summen sind unverändert. |
| Hauptszenario | 1. Die Lernende wählt den Eintrag in der Liste. 2. Sie wählt „Löschen“. 3. Das System zeigt eine Sicherheitsabfrage. 4. Die Lernende bestätigt. 5. Das System löscht den Eintrag. 6. Das System zeigt Liste, Summen und Zielvergleich der Woche aktualisiert. |
| Alternative Szenarien | **4a** Die Lernende bricht die Sicherheitsabfrage ab: Der Eintrag bleibt; die Summen sind unverändert (AC-07.2). |
| Priorität | Must (REQ-07 Rang 7) |
| Häufigkeit | gelegentlich (Annahme) |
| Erweiterungen / Includes / erweiterte Use Cases | – / – / – |
| Annahmen | – |
| Abhängigkeiten | UC-01 |
| Akzeptanzkriterien | AC-07.1, AC-07.2 |

## Use-Case-Diagramm

- Systemgrenze „Lernzeit-Tracker“, Akteur „Lernende“.
- Der Akteur ist mit UC-01, UC-02 und UC-04 bis UC-08 verbunden.
- UC-03 erweitert UC-02 («extend») am Erweiterungspunkt „Woche wechseln“, wenn die
  Lernende eine andere Woche wählt.
- «include» wird nicht verwendet: Das einzige gemeinsame Verhalten, die Sicherheitsabfrage
  in UC-07 und UC-08, ist ein einzelner Schritt ohne eigenes Ziel und steht deshalb im
  jeweiligen Ablauf.

## Abdeckung der Anforderungen

*Stand 04.12.2026:* Jede Teilanforderung mit einer Bedienhandlung ist einem Use Case
zugeordnet.

| Anforderung | Use Case |
|---|---|
| REQ-01.1 Modul anlegen | UC-04 |
| REQ-01.2 Modul umbenennen | UC-05 |
| REQ-02.1 bis REQ-02.4 Aktivität eintragen, prüfen, Woche anzeigen | UC-01 |
| REQ-03.1 Modulzuordnung | UC-01 |
| REQ-04.1 Wochenziel festlegen oder ändern | UC-06 |
| REQ-04.2 Wochenziel löschen | UC-07 |
| REQ-04.3 Zielvergleich | UC-02 |
| REQ-05.1 Woche anzeigen und wechseln | UC-02, UC-03 |
| REQ-05.2 Summen je Modul und Kategorie | UC-02 |
| REQ-05.3 Liste der Einträge | UC-02 |
| REQ-06.1 bis REQ-06.3 Daten speichern, Erststart, Offline-Nutzung | kein Use Case (Systemeigenschaft); Prüfung über AC-06.1 bis AC-06.5 |
| REQ-07.1 Eintrag löschen | UC-08 |

## Änderungen

- **03.12.2026 (Konsistenzrunde vor `v0.3`):** Abschnitt „Abdeckung der Anforderungen“
  mit zwei Use Cases und offenen Punkten ergänzt.
- **04.12.2026 (Professorenfeedback):** Vorlagen nach Kursbuch Tab. 2.2 für UC-01 und UC-02
  vervollständigt; UC-03 bis UC-08 ergänzt; Diagramm erweitert. Die am 03.12.2026
  vorgemerkten Punkte sind erledigt: Der Wechsel zur Woche des Eintrags steht in UC-01,
  Schritt 6 (E23, vorher Entwurfsentscheidung L-2), und das leere oder ungültige Datum in
  UC-01, 4b (E18, AC-02.10). Der bisherige Wortlaut von UC-01 und UC-02 ist in der
  Git-Historie erhalten.
