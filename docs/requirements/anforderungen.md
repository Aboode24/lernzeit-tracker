# Funktionale Anforderungen

**Status:** Entwurf vom 13.11.2026. Noch nicht durch Gespräche mit anderen Nutzern
überprüft. Die Änderungsanforderung vom 13.11.2026 ist hier noch **nicht** eingearbeitet.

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
| E2 | Es gibt ein Wochenlernziel insgesamt, nicht je Modul. | 13.11.2026 |
| E3 | Die Kategorien sind fest: Lernen, Arbeit, Freizeit, Sonstiges. | 13.11.2026 |
| E4 | Jede Lernaktivität muss einem Modul zugeordnet sein. | 13.11.2026 |
| E5 | Es gibt genau ein Wochenziel. Es gilt für jede angezeigte Woche, bis es geändert wird. Ein geändertes Ziel gilt damit auch für die Anzeige vergangener Wochen. (vorher Annahme A6) | 13.11.2026 |
| E6 | Einträge können nicht bearbeitet werden. Korrektur: löschen und neu eintragen. (vorher Annahme A8) | 13.11.2026 |
| E7 | Module können in der ersten Version nicht gelöscht werden. (vorher Annahme A9) | 13.11.2026 |
| E8 | Die erste Version richtet sich nur an Studierende; Schüler sind keine Zielgruppe. | 17.11.2026 |

## Offene Annahmen

Diese Punkte habe ich noch nicht entschieden. Die Akzeptanzkriterien verwenden sie
vorläufig. Ändert sich eine Annahme, müssen die genannten Kriterien angepasst werden.
Die Nummern A6, A8 und A9 sind entschieden (siehe E5 bis E7) und werden nicht neu vergeben.

| Nr. | Annahme | Betrifft |
|---|---|---|
| A1 | Eine Woche geht von Montag bis Sonntag. | REQ-04, REQ-05 |
| A2 | Die Dauer wird in ganzen Minuten eingegeben, mindestens 1, höchstens 1440 (ein Tag). | REQ-02 |
| A3 | Das Datum darf nicht in der Zukunft liegen, weil Zeiten nachgetragen werden. | REQ-02 |
| A4 | Modulnamen haben 1 bis 50 Zeichen. Leerzeichen am Anfang und Ende zählen nicht. Groß- und Kleinschreibung unterscheidet keine Namen. | REQ-01 |
| A5 | Das Wochenziel wird in ganzen Stunden eingegeben, mindestens 1, höchstens 168. | REQ-04 |
| A7 | In der Übersicht kann zwischen Wochen gewechselt werden. Beim Start wird die aktuelle Woche gezeigt. | REQ-05 |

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

**Story:** Als Lernende möchte ich ein Wochenlernziel festlegen und mit meiner erfassten
Lernzeit vergleichen, um zu erkennen, ob ich genug gelernt habe.

**Priorität:** Must – der Zielvergleich ist der zentrale Nutzen aus der Produktvision.

**Regeln:** Ein Ziel insgesamt (E2), Eingabe nach A5, Gültigkeit nach E5, Woche nach A1.
Für das Ziel zählen nur Einträge der Kategorie Lernen.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-04.1 | – | Ich lege als Wochenziel 20 Stunden fest. | Das Ziel „20 Stunden“ wird angezeigt. |
| AC-04.2 | Das Wochenziel ist 20 Stunden. | Ich gebe als Ziel 0, −3, 169 oder Text ein. | Es erscheint eine Meldung. Das Ziel bleibt 20 Stunden. |
| AC-04.3 | Das Ziel ist 3 Stunden. In der angezeigten Woche sind 75 Minuten Lernen erfasst. | Ich öffne die Wochenübersicht. | Angezeigt wird: gelernt 1:15 Stunden von 3:00 Stunden, noch offen 1:45 Stunden. |
| AC-04.4 | Das Ziel ist 3 Stunden. In der angezeigten Woche sind 200 Minuten Lernen erfasst. | Ich öffne die Wochenübersicht. | Angezeigt wird „Ziel erreicht“. Die offene Zeit ist 0 und nicht negativ. |
| AC-04.5 | Das Ziel ist 3 Stunden. In der Woche sind 75 Minuten Lernen erfasst. | Ich trage in derselben Woche 120 Minuten Arbeit ein. | Der Zielvergleich zeigt weiterhin 1:15 Stunden von 3:00 Stunden. |
| AC-04.6 | Es wurde noch kein Ziel festgelegt. | Ich öffne die Wochenübersicht. | Statt eines Vergleichs erscheint der Hinweis, dass kein Ziel festgelegt ist. Die Summen werden trotzdem gezeigt. |

## REQ-05 Wochenübersicht anzeigen

**Story:** Als Lernende möchte ich für eine Woche die Lernzeit je Modul und die Zeit je
Kategorie sehen, um zu verstehen, wie sich meine erfasste Zeit verteilt.

**Priorität:** Must – beantwortet die Ausgangsfrage „Wo geht meine Zeit hin?“.

**Regeln:** Woche nach A1. Wochenwechsel nach A7.
Beispielwoche: Montag 09.11.2026 bis Sonntag 15.11.2026.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-05.1 | In der Beispielwoche sind erfasst: Mathematik 45 und 30 Minuten, BWL 60 Minuten. | Ich öffne die Übersicht dieser Woche. | Angezeigt wird: Mathematik 75 Minuten, BWL 60 Minuten, Lernen gesamt 135 Minuten. |
| AC-05.2 | Zusätzlich zu AC-05.1 sind erfasst: Arbeit 120 Minuten, Freizeit 90 Minuten. | Ich öffne die Übersicht dieser Woche. | Je Kategorie wird angezeigt: Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0 Minuten. |
| AC-05.3 | Es gibt einen Lerneintrag am Sonntag 15.11.2026 (30 Minuten) und einen am Montag 16.11.2026 (40 Minuten). | Ich öffne die Übersicht der Woche 09.–15.11. und danach die der Woche 16.–22.11. | Die erste Woche zählt nur die 30 Minuten, die zweite nur die 40 Minuten. |
| AC-05.4 | In einer Woche gibt es keine Einträge. | Ich öffne die Übersicht dieser Woche. | Alle Summen sind 0. Es tritt kein Fehler auf. |
| AC-05.5 | Die Übersicht der aktuellen Woche zeigt Mathematik 75 Minuten. | Ich trage für heute 20 Minuten Mathematik ein. | Die Übersicht zeigt ohne Neustart Mathematik 95 Minuten. |

## REQ-06 Daten dauerhaft speichern

**Story:** Als Lernende möchte ich, dass meine Module, Einträge und mein Wochenziel nach
dem Schließen erhalten bleiben, um die App über mehrere Wochen nutzen zu können.

**Priorität:** Must – ohne Speicherung ist kein Wochenvergleich möglich.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-06.1 | Es gibt 2 Module, 3 Einträge und ein Wochenziel von 20 Stunden. | Ich schließe die App normal und starte sie neu. | Module, Einträge und Ziel sind unverändert vorhanden. |
| AC-06.2 | Die App wurde noch nie benutzt, es gibt keine gespeicherten Daten. | Ich starte die App. | Die App startet ohne Fehler mit leeren Listen. |
| AC-06.3 | Ich habe einen Eintrag gelöscht. | Ich schließe die App normal und starte sie neu. | Der gelöschte Eintrag ist weiterhin nicht vorhanden. |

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

Wochenziel je Modul, eigene Kategorien, Einträge bearbeiten, Module löschen, Timer,
Diagramme, Notizen, Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung.

## Stand und offene Aufgaben

Der Entwurf zu Stakeholdern und Nutzerrollen liegt vor.
Offen sind das Use-Case-Diagramm, die Use-Case-Vorlagen,
die nichtfunktionalen Anforderungen und die Auswertung der geplanten Nutzergespräche.
