# Funktionale Anforderungen

**Status:** Entwurf vom 13.11.2026, überarbeitet am 02.12.2026: Wochenziel, Kalenderwoche
und Wochenwechsel nach den Gesprächen G-01 und G-02 (E9 bis E11). Die übrigen Ergebnisse
der Gespräche werden noch eingearbeitet. Laut Professorenvorgabe vom 01.12.2026 entfällt
die Änderungsanforderung.

## Aufbau

- Jede Anforderung hat eine feste ID (`REQ-xx`) und ist als User Story nach der Vorlage
  des Kursbuchs formuliert: *Als ROLLE möchte ich FUNKTION, um NUTZEN zu erreichen.*
- Jedes Akzeptanzkriterium hat eine eigene ID (`AC-xx.y`) und ist als
  *Angenommen – Wenn – Dann* geschrieben. Daraus werden später die Akzeptanztests.
- Priorität nach MoSCoW (Must, Should, Could, Won't). Alle Prioritäten sind von mir bestätigt.
- Rolle in allen Stories: **Lernende** (Studierende, siehe E8).

## Entscheidungen (von mir getroffen)

| Nr. | Entscheidung | Datum |
|---|---|---|
| E1 | Erfasst werden Lernzeiten und andere Aktivitäten. | 12.11.2026 |
| E2 | Es gibt ein Wochenlernziel insgesamt, nicht je Modul. *Präzisiert am 02.12.2026: je Kalenderwoche höchstens ein solches Ziel (E9).* | 13.11.2026 |
| E3 | Die Kategorien sind fest: Lernen, Arbeit, Freizeit, Sonstiges. | 13.11.2026 |
| E4 | Jede Lernaktivität muss einem Modul zugeordnet sein. | 13.11.2026 |
| E5 | ~~Es gibt genau ein Wochenziel. Es gilt für jede angezeigte Woche, bis es geändert wird. Ein geändertes Ziel gilt damit auch für die Anzeige vergangener Wochen. (vorher Annahme A6)~~ **Abgelöst durch E9 am 02.12.2026.** | 13.11.2026 |
| E6 | Einträge können nicht bearbeitet werden. Korrektur: löschen und neu eintragen. (vorher Annahme A8) | 13.11.2026 |
| E7 | Module können in der ersten Version nicht gelöscht werden. (vorher Annahme A9) | 13.11.2026 |
| E8 | Die erste Version richtet sich nur an Studierende; Schüler sind keine Zielgruppe. | 17.11.2026 |
| E9 | Jede Kalenderwoche (E10) kann höchstens ein eigenes Wochenlernziel haben. Es gilt nur für diese Woche. Ein vorhandenes Ziel kann geändert und gelöscht werden. Festlegen, Ändern und Löschen wirken ausschließlich auf die ausgewählte Woche; die Ziele anderer Wochen bleiben unverändert. Nach dem Löschen hat die Woche kein Ziel; die erfassten Aktivitäten bleiben erhalten. Eine neue Kalenderwoche erhält kein automatisch übernommenes Wochenziel. Ein Ziel ist zu Wochenbeginn nur dann vorhanden, wenn es vorher manuell für diese Woche festgelegt wurde (E11). Ersetzt E5. Grund: G-01 lernt in der Vorlesungszeit 3–4 Stunden pro Woche, in der Prüfungsphase mindestens 4 Stunden pro Tag (F2); ein festes Ziel passt nicht zu beiden Phasen. | 02.12.2026 |
| E10 | Eine Woche ist eine Kalenderwoche nach ISO 8601: Sie beginnt am Montag und endet am Sonntag, z. B. KW 49 = 30.11.–06.12.2026. Jede Kalenderwoche wird eindeutig durch das Datum ihres Montags bezeichnet. Auch die KW-Nummer folgt ISO 8601; die Woche 28.12.2026–03.01.2027 ist KW 53 des Jahres 2026. (vorher Annahme A1) Grund: G-01 nennt Montag als Wochenbeginn (F11); G-02 nennt keinen festen Wochenbeginn (F11). | 02.12.2026 |
| E11 | **Anzeigen:** In der Wochenübersicht kann zu vergangenen, zur aktuellen und zu künftigen Kalenderwochen gewechselt werden. Beim Start wird die aktuelle Woche gezeigt. Die Übersicht nennt die KW-Nummer und den Datumsbereich. **Ziele je Wochenart:** Aktuelle Woche – festlegen, ändern, löschen. Künftige Wochen – Ziel im Voraus festlegen, ändern, löschen. Vergangene Wochen – ein vorhandenes Ziel ändern oder löschen; ob ein neues Ziel angelegt werden darf, wenn aktuell keins gespeichert ist, ist offen (OF-1). Aktivitäten für künftige Tage bleiben ausgeschlossen (A3). (vorher Annahme A7) Grund: G-01 möchte frühere Wochen sehen (F10); für G-02 ist die aktuelle Woche wichtig (F10), sie ist die Startansicht; künftige Wochen werden zum Festlegen von Zielen im Voraus benötigt (E9). | 02.12.2026 |

## Offene Annahmen

Diese Punkte habe ich noch nicht entschieden. Die Akzeptanzkriterien verwenden sie
vorläufig. Ändert sich eine Annahme, müssen die genannten Kriterien angepasst werden.
Die Nummern A6, A8 und A9 sind entschieden (siehe E5 bis E7; E5 ist inzwischen durch
E9 abgelöst). Entschiedene Nummern werden nicht neu vergeben.

| Nr. | Annahme | Betrifft |
|---|---|---|
| A2 | Die Dauer wird in ganzen Minuten eingegeben, mindestens 1, höchstens 1440 (ein Tag). | REQ-02 |
| A3 | Das Datum darf nicht in der Zukunft liegen, weil Zeiten nachgetragen werden. | REQ-02 |
| A4 | Modulnamen haben 1 bis 50 Zeichen. Leerzeichen am Anfang und Ende zählen nicht. Groß- und Kleinschreibung unterscheidet keine Namen. | REQ-01 |
| A5 | Das Wochenziel wird in ganzen Stunden eingegeben, mindestens 1, höchstens 168. | REQ-04 |

## Offene fachliche Fragen

Diese Fragen sind bewusst noch nicht entschieden. Bis zur Entscheidung gibt es dazu
kein Akzeptanzkriterium.

| Nr. | Frage | Betrifft |
|---|---|---|
| OF-1 | Darf für eine vergangene Woche, für die aktuell kein Ziel gespeichert ist, ein neues Ziel angelegt werden? Die Frage gilt für beide Fälle: In der Woche wurde nie ein Ziel festgelegt, oder ein früheres Ziel wurde gelöscht. | E11, REQ-04 |
| OF-2 | Muss das Löschen eines Wochenziels vor der Ausführung bestätigt werden? | E9, REQ-04 |

## Entschiedene Annahmen (Historie)

| Nr. | Ursprüngliche Annahme | Entschieden als | Datum |
|---|---|---|---|
| A1 | Eine Woche geht von Montag bis Sonntag. | bestätigt → E10 | 02.12.2026 |
| A7 | In der Übersicht kann zwischen Wochen gewechselt werden. Beim Start wird die aktuelle Woche gezeigt. | bestätigt und erweitert (vergangene, aktuelle und künftige Wochen; Ziele je Wochenart) → E11 | 02.12.2026 |

---

## REQ-01 Modul anlegen und umbenennen

**Story:** Als Lernende möchte ich Module anlegen und umbenennen, um meine Lernzeiten
nach Fächern ordnen zu können.

**Priorität:** Must – ohne Module kann keine Lernzeit eingetragen werden (E4).

**Regeln:** Jeder Modulname ist eindeutig (A4). Module können nicht gelöscht werden (E7).

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-01.1 | Es gibt kein Modul „Mathematik“. | Ich lege ein Modul mit dem Namen „Mathematik“ an. | „Mathematik“ steht in der Modulliste und kann bei einer Lernaktivität ausgewählt werden. |
| AC-01.2 | – | Ich lege ein Modul mit leerem Namen oder nur Leerzeichen an. | Es erscheint eine verständliche Meldung. Es wird kein Modul angelegt. |
| AC-01.3 | Das Modul „Mathematik“ existiert. | Ich lege ein Modul „mathematik“ an. | Es erscheint eine Meldung, dass der Name schon vergeben ist. Die Modulliste bleibt unverändert. |
| AC-01.4 | Das Modul „Mathe“ hat Lernaktivitäten mit zusammen 75 Minuten. | Ich benenne „Mathe“ in „Mathematik 1“ um. | Die Liste zeigt „Mathematik 1“. Die bisherigen Einträge erscheinen unter dem neuen Namen. Die Summe bleibt 75 Minuten. |
| AC-01.5 | Die Module „Mathematik“ und „BWL“ existieren. | Ich benenne „BWL“ in „Mathematik“ um. | Es erscheint eine Meldung. „BWL“ behält seinen Namen. |

## REQ-02 Aktivität eintragen

**Story:** Als Lernende möchte ich eine abgeschlossene Aktivität mit Datum, Dauer und
Kategorie nachtragen, um zu sehen, wofür ich meine Zeit verwendet habe.

**Priorität:** Must – die Einträge sind die Datengrundlage für alle Auswertungen.

**Regeln:** Kategorien nach E3. Dauer nach A2. Datum nach A3.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-02.1 | – | Ich trage ein: Kategorie Arbeit, Datum 12.11.2026, Dauer 120 Minuten. | Der Eintrag erscheint mit genau diesen Werten in der Liste der Einträge. |
| AC-02.2 | – | Ich gebe als Dauer 0, −5, nichts oder Text (z. B. „abc“) ein. | Es erscheint eine verständliche Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.3 | – | Ich gebe als Dauer 1440 Minuten ein. | Der Eintrag wird gespeichert. |
| AC-02.4 | – | Ich gebe als Dauer 1441 Minuten ein. | Es erscheint eine Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.5 | Heute ist der 13.11.2026. | Ich wähle als Datum den 14.11.2026. | Es erscheint eine Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.6 | – | Ich öffne die Auswahl der Kategorie. | Es werden genau vier Kategorien angeboten: Lernen, Arbeit, Freizeit, Sonstiges. |

## REQ-03 Lernaktivität einem Modul zuordnen

**Story:** Als Lernende möchte ich jede Lernaktivität einem Modul zuordnen, um zu sehen,
wie viel ich für welches Fach gelernt habe.

**Priorität:** Must – nur so sind die Summen je Modul vollständig (E4).

**Regeln:** Kategorie Lernen: genau ein vorhandenes Modul ist Pflicht.
Andere Kategorien: kein Modul.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-03.1 | Das Modul „Mathematik“ existiert. | Ich trage ein: Lernen, Modul Mathematik, 12.11.2026, 45 Minuten. | Der Eintrag wird gespeichert und zeigt das Modul „Mathematik“. |
| AC-03.2 | Das Modul „Mathematik“ existiert. | Ich wähle Lernen, aber kein Modul, und speichere. | Es erscheint eine Meldung, dass ein Modul gewählt werden muss. Es wird kein Eintrag gespeichert. |
| AC-03.3 | Es existiert noch kein Modul. | Ich möchte eine Lernaktivität eintragen. | Der Eintrag kann nicht gespeichert werden. Ein Hinweis sagt, dass zuerst ein Modul angelegt werden muss. |
| AC-03.4 | Das Modul „Mathematik“ existiert. | Ich trage eine Aktivität der Kategorie Arbeit, Freizeit oder Sonstiges ein. | Es kann kein Modul gewählt werden. Der gespeicherte Eintrag hat kein Modul. |

## REQ-04 Wochenlernziel festlegen und vergleichen

**Story:** Als Lernende möchte ich für eine Kalenderwoche ein Lernziel festlegen, ändern
oder löschen und es mit meiner erfassten Lernzeit dieser Woche vergleichen, um zu
erkennen, ob ich in dieser Woche genug gelernt habe.

**Priorität:** Must – der Zielvergleich ist der zentrale Nutzen aus der Produktvision.

**Regeln:** Je Kalenderwoche höchstens ein Gesamtziel, nicht je Modul (E2, E9).
Festlegen, Ändern und Löschen wirken nur auf die ausgewählte Woche (E9). Woche nach E10.
Was in vergangenen, aktueller und künftigen Wochen möglich ist: E11 und OF-1.
Bestätigung beim Löschen: OF-2. Eingabe nach A5. Für das Ziel zählen nur Einträge der
Kategorie Lernen.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-04.1 | Heute ist der 02.12.2026. Die Übersicht zeigt KW 49 (30.11.–06.12.2026). Für diese Woche ist kein Ziel festgelegt. | Ich lege als Wochenziel 20 Stunden fest. | Für KW 49 wird das Ziel „20 Stunden“ angezeigt. |
| AC-04.2 | Für die angezeigte Woche ist das Ziel 20 Stunden festgelegt. | Ich gebe als Ziel 0, −3, 169, 2,5, Text (z. B. „abc“) oder nichts ein. | Es erscheint eine verständliche Meldung. Das Ziel dieser Woche bleibt 20 Stunden. |
| AC-04.3 | Für die angezeigte Woche ist das Ziel 3 Stunden festgelegt. In dieser Woche sind 75 Minuten Lernen erfasst. | Ich öffne die Wochenübersicht dieser Woche. | Angezeigt wird: gelernt 1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden. |
| AC-04.4 | Für die angezeigte Woche ist das Ziel 3 Stunden festgelegt. In dieser Woche sind 200 Minuten Lernen erfasst. | Ich öffne die Wochenübersicht dieser Woche. | Angezeigt wird „Ziel erreicht“. Die offene Zeit ist 0 und nicht negativ. |
| AC-04.5 | Für die angezeigte Woche ist das Ziel 3 Stunden festgelegt. In dieser Woche sind 75 Minuten Lernen erfasst. | Ich trage in derselben Woche 120 Minuten Arbeit ein. | Der Zielvergleich zeigt weiterhin 1:15 Stunden von 3:00 Stunden. |
| AC-04.6 | KW 48 (23.–29.11.2026) hat das Ziel 20 Stunden. Für KW 49 ist kein Ziel festgelegt. | Ich öffne die Wochenübersicht von KW 49. | Statt eines Vergleichs erscheint der Hinweis, dass für diese Woche kein Ziel festgelegt ist. Die Summen werden trotzdem gezeigt. Das Ziel von KW 48 wird nicht übernommen. |
| AC-04.7 | Heute ist der 02.12.2026. KW 48 hat das Ziel 20 Stunden, KW 49 das Ziel 25 Stunden. | Ich ändere das Ziel von KW 49 auf 30 Stunden und wechsle danach zu KW 48. | KW 49 zeigt 30 Stunden. KW 48 zeigt weiterhin 20 Stunden. |
| AC-04.8 | Heute ist der 02.12.2026. KW 49 hat das Ziel 25 Stunden. Für KW 50 ist kein Ziel festgelegt. | Ich wechsle zu KW 50 (07.–13.12.2026) und lege 30 Stunden fest. | KW 50 zeigt 30 Stunden. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.9 | Am 02.12.2026 wurde für KW 50 das Ziel 30 Stunden festgelegt. KW 49 hat das Ziel 25 Stunden. Heute ist der 07.12.2026. | Ich starte die App. | Die Übersicht zeigt KW 50 mit dem Ziel 30 Stunden. |
| AC-04.10 | Heute ist der 02.12.2026. KW 48 hat das Ziel 20 Stunden, KW 49 das Ziel 25 Stunden. | Ich wechsle zu KW 48 und ändere deren Ziel auf 15 Stunden. | KW 48 zeigt 15 Stunden. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.11 | KW 49 hat das Ziel 25 Stunden. In KW 49 sind erfasst: Lernen im Modul Mathematik 45 Minuten und Arbeit 120 Minuten. KW 48 hat das Ziel 20 Stunden, KW 50 das Ziel 30 Stunden. | Ich lösche das Wochenziel von KW 49. | Für KW 49 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. Beide Einträge sind weiterhin vorhanden. Die Übersicht von KW 49 zeigt unverändert: Modul Mathematik 45 Minuten, Kategorie Lernen 45 Minuten, Kategorie Arbeit 120 Minuten. KW 48 zeigt weiterhin 20 Stunden, KW 50 weiterhin 30 Stunden. |
| AC-04.12 | Heute ist der 02.12.2026. KW 48 hat das Ziel 20 Stunden, KW 49 das Ziel 25 Stunden. | Ich wechsle zu KW 48 und lösche deren Ziel. | Für KW 48 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.13 | Heute ist der 02.12.2026. KW 49 hat das Ziel 25 Stunden, KW 50 das Ziel 30 Stunden. | Ich wechsle zu KW 50 und ändere deren Ziel auf 35 Stunden. | KW 50 zeigt 35 Stunden. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.14 | Heute ist der 02.12.2026. KW 49 hat das Ziel 25 Stunden, KW 50 das Ziel 30 Stunden. | Ich wechsle zu KW 50 und lösche deren Ziel. | Für KW 50 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.15 | Die Module Mathematik und BWL existieren. In KW 49 sind 45 Minuten Lernen in Mathematik und 30 Minuten Lernen in BWL erfasst. | Ich lege für KW 49 ein Wochenziel von 5 Stunden fest. | Es gibt genau ein gemeinsames Wochenziel für KW 49. Der Zielvergleich berücksichtigt die gesamte Lernzeit beider Module (75 Minuten). Separate Wochenziele je Modul sind nicht möglich. |

## REQ-05 Wochenübersicht anzeigen

**Story:** Als Lernende möchte ich für eine Woche die Lernzeit je Modul und die Zeit je
Kategorie sehen, um zu verstehen, wie sich meine erfasste Zeit verteilt.

**Priorität:** Must – beantwortet die Ausgangsfrage „Wo geht meine Zeit hin?“.

**Regeln:** Woche nach E10. Wochenwechsel zu vergangenen, aktueller und künftigen Wochen
nach E11. Beispielwoche: KW 46, Montag 09.11.2026 bis Sonntag 15.11.2026.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-05.1 | In der Beispielwoche sind erfasst: Mathematik 45 und 30 Minuten, BWL 60 Minuten. | Ich öffne die Übersicht dieser Woche. | Angezeigt wird: Mathematik 75 Minuten, BWL 60 Minuten, Lernen gesamt 135 Minuten. |
| AC-05.2 | Zusätzlich zu AC-05.1 sind erfasst: Arbeit 120 Minuten, Freizeit 90 Minuten. | Ich öffne die Übersicht dieser Woche. | Je Kategorie wird angezeigt: Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0 Minuten. |
| AC-05.3 | Es gibt einen Lerneintrag am Sonntag 15.11.2026 (30 Minuten) und einen am Montag 16.11.2026 (40 Minuten). | Ich öffne die Übersicht der Woche 09.–15.11. und danach die der Woche 16.–22.11. | Die erste Woche zählt nur die 30 Minuten, die zweite nur die 40 Minuten. |
| AC-05.4 | In einer Woche gibt es keine Einträge. | Ich öffne die Übersicht dieser Woche. | Alle Summen sind 0. Es tritt kein Fehler auf. |
| AC-05.5 | Die Übersicht der aktuellen Woche zeigt Mathematik 75 Minuten. | Ich trage für heute 20 Minuten Mathematik ein. | Die Übersicht zeigt ohne Neustart Mathematik 95 Minuten. |
| AC-05.6 | – | Ich wechsle zu der Woche, die den 31.12.2026 enthält. | Angezeigt wird KW 53 mit dem Datumsbereich 28.12.2026–03.01.2027. |

## REQ-06 Daten dauerhaft speichern

**Story:** Als Lernende möchte ich, dass meine Module, Einträge und Wochenziele nach dem
Schließen erhalten bleiben, um die App über mehrere Wochen nutzen zu können.

**Priorität:** Must – ohne Speicherung ist kein Wochenvergleich möglich.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-06.1 | Es gibt 2 Module, 3 Einträge sowie die Wochenziele 20 Stunden für KW 48 und 30 Stunden für KW 50. | Ich schließe die App normal und starte sie neu. | Module, Einträge und beide Wochenziele sind unverändert vorhanden. |
| AC-06.2 | Die App wurde noch nie benutzt, es gibt keine gespeicherten Daten. | Ich starte die App. | Die App startet ohne Fehler mit leeren Listen. |
| AC-06.3 | Ich habe einen Eintrag gelöscht. | Ich schließe die App normal und starte sie neu. | Der gelöschte Eintrag ist weiterhin nicht vorhanden. |
| AC-06.4 | Ich habe das Wochenziel von KW 49 gelöscht. | Ich schließe die App normal und starte sie neu. | Für KW 49 ist weiterhin kein Wochenziel festgelegt. |

## REQ-07 Eintrag löschen

**Story:** Als Lernende möchte ich einen falschen Eintrag löschen, um Tippfehler aus
meinen Summen zu entfernen.

**Priorität:** Must – Einträge können nicht bearbeitet werden (E6). Löschen ist deshalb
der einzige Weg, einen falschen Eintrag zu korrigieren.

**Regeln:** Löschen nur nach Bestätigung. Kein Bearbeiten (E6).

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-07.1 | In der Woche sind Mathematik 45 und 30 Minuten erfasst. | Ich lösche den Eintrag mit 30 Minuten und bestätige. | Der Eintrag ist nicht mehr in der Liste. Die Übersicht zeigt Mathematik 45 Minuten. |
| AC-07.2 | In der Woche sind Mathematik 45 und 30 Minuten erfasst. | Ich wähle Löschen und breche die Bestätigung ab. | Beide Einträge sind noch vorhanden. Die Summe bleibt 75 Minuten. |

---

## Nicht in der ersten Version (Won't)

Wochenziel je Modul, automatische Übernahme des Wochenziels aus der Vorwoche (E9),
eigene Kategorien, Einträge bearbeiten, Module löschen, Timer, Diagramme, Notizen,
Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung.

## Stand und offene Aufgaben

Die Gespräche G-01 und G-02 sind geführt und für Wochenziel, Kalenderwoche und
Wochenwechsel ausgewertet (E9 bis E11). Offen sind die Annahmen A2 bis A5, die Fragen
OF-1 und OF-2, die übrigen Ergebnisse der Gespräche, die Use-Case-Vorlagen und die
Prioritäten der Qualitätsanforderungen.
