# Interviewprotokoll G-02

**Status:** Geführt am 20.11.2026

## 1. Rahmendaten

| Feld | Eintrag |
|---|---|
| Gesprächspartner | G-02 |
| Datum | 20.11.2026 |
| Dauer (Minuten) | 14 |
| Form | Telefonat  |
| Studiengang, Semester | Wirtschaftsinformatik, 3. Semester |
| Aufzeichnung | Nein |
| Leitfaden-Version | interviewleitfaden.md vom 17.11.2026 (überarbeitet: F2, F6a) |

## 2. Antworten

Die Antworten sind sinngemäß aus dem Telefonat zusammengefasst. Kurze wörtliche Zitate stehen in Anführungszeichen.

| Nr. | Frage (Kurzform) | Antwort |
|---|---|---|
| F1 | Vorbereitung auf mehrere Prüfungen | (sinngemäß) Ordnet die Prüfungen von schwer nach leicht. Beschäftigt sich zuerst mit der schwierigsten und bereitet die anderen nebenbei vor. Schwierige Klausuren bekommen mehr Zeit. |
| F2 | Überblick über die eigene Lernzeit, Beispiel | (sinngemäß) Vor Prüfungen etwa vier Stunden pro Tag, nicht am Stück, sondern in Blöcken von einer Stunde mit Pausen dazwischen. |
| F3 | Bisherige Erfassung | „Nein.“ |
| F4 | Was daran stört / warum nicht | (sinngemäß) Ohne App ist ihm das zu aufwendig. |
| F5 | Wann eintragen, warum | (sinngemäß) Direkt nach dem Lernen, weil er dann am effektivsten ist. |
| F6 | Genauigkeit der Zeitangabe | (sinngemäß) Viertelstunden reichen. |
| F6a | Kürzeste und längste Dauer eines Eintrags | (sinngemäß) Kürzester Eintrag eine Viertelstunde, längster Eintrag eine Stunde. |
| F7 | Tätigkeiten außer Lernen | „Nein.“ |
| F8 | Eigene Lernziele | (sinngemäß) G-02 erstellt kurz vor der Prüfung zwei bis drei Lernzettel, um den Stoff noch einmal aufzufrischen. Er nutzt sie ergänzend zum Lernen. |
| F9 | Inhalt einer Wochenübersicht | (sinngemäß) Soll zeigen, wie viel Lernstoff für Module oder Prüfungen noch offen ist, und wie er ihn mit einem festen Ablauf schaffen kann, zum Beispiel drei Stunden pro Tag. |
| F10 | Aktuelle oder frühere Wochen | (sinngemäß) Nur die aktuelle Woche. |
| F11 | Beginn der Lernwoche | (sinngemäß) Kein fester Wochenbeginn, jeder Tag ist ein Lerntag. Am effektivsten lernt er am Wochenende. |
| F12 | Speicherort der Daten | (sinngemäß) Ja, das ist wichtig. Keine weiteren Angaben. |
| – | Reaktion auf die Idee: nutzen / fehlt / unnötig | (sinngemäß) Würde die App nutzen, weil sie hilft, strukturiert statt planlos zu lernen. Zu fehlenden oder unnötigen Funktionen keine Aussage. |
| – | Weitere Punkte der befragten Person | (sinngemäß) Wünscht sich eine Historie, in der man sieht, was man schon erledigt bzw. abgehakt hat. Fortschritt ist ihm wichtig. |

## 3. Eigene Beobachtungen

Keine Beobachtungen festgehalten.

## 4. Member Checking

| Feld | Eintrag |
|---|---|
| Zusammenfassung vorgelesen | nicht festgehalten |
| Von der befragten Person bestätigt | nicht festgehalten |
| Korrekturen | nicht festgehalten |

## 5. Auswertung

| Aussage (Frage-Nr.) | Abgeleitetes Bedürfnis | Betroffene ID | Ergebnis |
|---|---|---|---|
| F1: Module bekommen je nach Schwierigkeit unterschiedlich viel Zeit | Das Lernen für mehrere Module spricht für die Zuordnung der Lernzeit zu einem Modul | REQ-03 | Bestätigt bestehende Anforderung |
| F2: Lernt in Blöcken von einer Stunde, vor Prüfungen etwa vier Stunden pro Tag | Mehrere Einträge pro Tag müssen möglich sein | REQ-02 | Hinweis zur Ausgestaltung |
| F3/F4: Erfasst bisher nichts, ohne App zu aufwendig | Erfassung soll mit wenig Aufwand möglich sein | REQ-02 | Hinweis zur Benutzerfreundlichkeit |
| F5: Eintragen direkt nach dem Lernen | Eintrag muss schnell möglich sein | REQ-02 | Hinweis zur Benutzerfreundlichkeit |
| F6: Viertelstunden reichen | Dauer muss mindestens in Viertelstunden angegeben werden können | REQ-02 | Hinweis zur Ausgestaltung |
| F6a: Einträge zwischen 15 und 60 Minuten | Die Dauergrenzen müssen mindestens 15 bis 60 Minuten zulassen | A2 | Hinweis zur offenen Annahme A2, Grenzen noch nicht entschieden |
| F7: Keine weiteren Tätigkeiten | Für G-02 kein Bedarf an weiteren Kategorien | Kategorien Arbeit, Freizeit, Sonstiges | Kein Änderungsbedarf, Umfang bleibt |
| F8: Nutzt Lernzettel zur Wiederholung vor der Prüfung | Zu eigenen Lernzielen liegt keine Aussage vor. | REQ-04 | Keine Auswirkung auf das Wochenziel |
| F9 – Möchte sehen, welcher Lernstoff noch offen ist und wie er ihn einplanen kann | Offenen Lernstoff überblicken und Lernzeiten dafür planen | – | Außerhalb des Umfangs der ersten Version |
| F10 – Nur die aktuelle Woche | Aktuelle Woche als Startansicht | REQ-05 | Hinweis zur Ausgestaltung |
| F11 – Kein fester Wochenbeginn, Lernschwerpunkt am Wochenende | Wochenbeginn bleibt eine eigene Festlegung | noch zu prüfen | Hinweis zur Ausgestaltung |
| F12 – Speicherort ist wichtig | Ein bevorzugter Speicherort blieb offen. | – | Keine konkrete Anforderung ableitbar |
| Weitere Punkte – Möchte sehen, welchen Lernstoff er bereits erledigt hat | Erledigten Lernstoff in einer Historie anzeigen | – | Außerhalb des Umfangs der ersten Version |

### Zusammenfassung der Auswertung

**Lernzeiterfassung**

G-02 erfasst seine Lernzeit bisher nicht, weil es ihm ohne App zu aufwendig ist. Er möchte direkt nach dem Lernen eintragen. Die Erfassung muss deshalb schnell und einfach sein. Er lernt in Blöcken von einer Stunde, daher müssen mehrere Einträge pro Tag möglich sein.

**Dauergrenzen (A2)**

G-02 nennt Einträge zwischen 15 und 60 Minuten. Die Grenzen aus A2 dürfen diesen Bereich nicht ausschließen. Eine endgültige Mindest- und Höchstdauer lässt sich daraus nicht ableiten. A2 bleibt offen.

**Wochenübersicht und Fortschritt**

G-02 versteht Fortschritt vor allem als erledigten Lernstoff, nicht als gelernte Zeit. Die Planung von Lernstoff liegt außerhalb des Projektumfangs. Daraus folgt aber: Die App muss klar zeigen, dass sie Lernzeit misst. Die Fortschrittsanzeige zum Wochenziel deckt den Wunsch nach sichtbarem Fortschritt teilweise ab. G-02 interessiert sich nur für die aktuelle Woche. Sie sollte daher die Startansicht sein.

**Wochenbeginn**

G-02 möchte sehen, welcher Lernstoff offen ist und welchen er bereits erledigt hat. Die Planung und das Abhaken von Lernstoff liegen außerhalb der ersten Version. Die geplante Wochenübersicht zeigt die erfasste Lernzeit und den Fortschritt zum Wochenziel. G-02 interessiert sich für die aktuelle Woche. Das spricht dafür, sie als Startansicht zu verwenden.

**Speicherung**

Der Speicherort ist G-02 wichtig. Einen bevorzugten Ort oder Grund hat er nicht genannt. Eine konkrete Anforderung lässt sich daraus nicht ableiten.

**Lernziele und weitere Tätigkeiten**

Bei F8 beschrieb G-02 seine Lernzettel zur Wiederholung vor der Prüfung. Ob er sich eigene Lernziele setzt, blieb offen. Weitere Tätigkeiten möchte er nicht erfassen.

**Bearbeiten von Einträgen (E6)**

G-02 hat keinen Wunsch nach nachträglicher Bearbeitung geäußert. Entscheidung E6 ist von diesem Gespräch nicht betroffen.

### Fazit

G-02 möchte seine Lernzeit direkt nach dem Lernen mit wenig Aufwand eintragen. Beim Fortschritt interessiert ihn vor allem, welchen Lernstoff er bereits erledigt hat. Die Planung und das Abhaken von Lernstoff liegen außerhalb des Projektumfangs. Für A2 liefert das Gespräch den Bereich von 15 bis 60 Minuten.

Neue Anforderungskandidaten werden nicht automatisch übernommen. Die Entscheidung und Begründung stehen in [anforderungen.md](../anforderungen.md).

## Vergleich mit G-01
G-01 möchte die Lernzeit in Minuten angeben, G-02 reichen Viertelstunden. Eine Eingabe in Minuten ermöglicht beides. Für die Wochenübersicht ist beiden die aktuelle Woche wichtig. G-01 möchte zusätzlich frühere Wochen ansehen und seine Zeit mit dem Wochenziel vergleichen. G-02 möchte vor allem erkennen, welchen Lernstoff er schon erledigt hat. Dieser Wunsch geht über die geplante Zeiterfassung hinaus.
