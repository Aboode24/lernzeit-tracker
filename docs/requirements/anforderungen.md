# Funktionale Anforderungen

**Status:** Entwurf vom 13.11.2026, überarbeitet am 02.12.2026: Wochenziel, Kalenderwoche
und Wochenwechsel nach den Gesprächen G-01 und G-02 (E9 bis E11). Die übrigen Ergebnisse
der Gespräche werden noch eingearbeitet. Am 03.12.2026 wurden die Annahmen A2 bis A5 und
die Fragen OF-1 und OF-2 entschieden (E12 bis E17) und die Priorisierung mit Kriterien und
Rangfolge ergänzt. Laut Professorenvorgabe vom 01.12.2026 entfällt die Änderungsanforderung.
*Ergänzt am 03.12.2026: Die Unterschiede zwischen G-01 und G-02 sind im Abschnitt
„Unterschiede zwischen den Gesprächen (Konfliktanalyse)“ eingeordnet. Damit sind die
Ergebnisse der Gespräche zu den funktionalen Anforderungen eingearbeitet (siehe „Stand und
offene Aufgaben“).* *Ergänzt am 03.12.2026: Glossar.*

## Aufbau

- Jede Anforderung hat eine feste ID (`REQ-xx`) und ist als User Story nach der Vorlage
  des Kursbuchs formuliert: *Als ROLLE möchte ich FUNKTION, um NUTZEN zu erreichen.*
- Jedes Akzeptanzkriterium hat eine eigene ID (`AC-xx.y`) und ist als
  *Angenommen – Wenn – Dann* geschrieben. Daraus werden später die Akzeptanztests.
- Priorität nach MoSCoW (Must, Should, Could, Won't). Innerhalb von Must gibt es eine
  Rangfolge nach fachlicher Bedeutung (siehe Abschnitt „Priorisierung“). Alle Prioritäten
  sind von mir bestätigt.
- Rolle in allen Stories: **Lernende** (Studierende, siehe E8).

## Glossar

Die Begriffe gelten für alle Anforderungsdokumente. Sie fassen nur zusammen, was in den
Entscheidungen E1 bis E17 und den Anforderungen bereits festgelegt ist.

| Begriff | Bedeutung im Lernzeit-Tracker | Grundlage |
|---|---|---|
| Aktivität | Eine abgeschlossene Tätigkeit mit Datum, Dauer und Kategorie. Erfasst werden Lernzeiten und andere Aktivitäten. Die Dauer wird in ganzen Minuten angegeben (1 bis 1440); das Datum ist heute oder ein vergangener Tag. Eine Aktivität der Kategorie Lernen heißt Lernaktivität. | E1, E3, E12, E13 |
| Eintrag | Eine gespeicherte Aktivität. Ein Eintrag kann nicht bearbeitet werden; zur Korrektur wird er gelöscht und neu eingetragen. | E6 |
| Kategorie | Die Art einer Aktivität. Es gibt vier feste Kategorien: Lernen, Arbeit, Freizeit, Sonstiges. | E3 |
| Modul | Ein Modul des Studiums, für das gelernt wird. Jede Lernaktivität ist einem Modul zugeordnet. Der Name hat nach Entfernen der Leerzeichen am Anfang und Ende 1 bis 50 Zeichen und ist unabhängig von Groß- und Kleinschreibung eindeutig. Module können in der ersten Version nicht gelöscht werden. | E4, E7, E14 |
| Lernwoche | Eine Kalenderwoche nach ISO 8601 von Montag bis Sonntag. Sie wird durch das Datum ihres Montags bezeichnet; auch die KW-Nummer folgt ISO 8601. In den Anforderungen auch „Woche“ oder „Kalenderwoche“. | E10 |
| Wochenziel | Das Lernziel für eine Lernwoche in ganzen Stunden (1 bis 168), insgesamt und nicht je Modul. Jede Lernwoche hat höchstens ein eigenes Ziel; es wird nicht automatisch in eine neue Woche übernommen. Was in vergangenen, aktueller und künftigen Wochen möglich ist, regeln E11 und E16. Gelöscht wird nur nach bestätigter Sicherheitsabfrage. Auch „Wochenlernziel“. | E2, E9, E11, E15, E16, E17 |
| Lernende | Die einzige Nutzerrolle: Studierende, die die Anwendung bedienen. Sie ist die Rolle in allen User Stories und der Akteur der Use Cases. | E8; [Nutzerrollen](stakeholder.md#nutzerrollen) |
| Fortschritt | Die erfasste Lernzeit einer Lernwoche im Vergleich zu ihrem Wochenziel. Es zählen nur Einträge der Kategorie Lernen. Erledigter oder offener Lernstoff ist nicht gemeint (V-2). | E2, E9; REQ-04 |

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
| E9 | Jede Kalenderwoche (E10) kann höchstens ein eigenes Wochenlernziel haben. Es gilt nur für diese Woche. Ein vorhandenes Ziel kann geändert und gelöscht werden. Festlegen, Ändern und Löschen wirken ausschließlich auf die ausgewählte Woche; die Ziele anderer Wochen bleiben unverändert. Nach dem Löschen hat die Woche kein Ziel; die erfassten Aktivitäten bleiben erhalten. Eine neue Kalenderwoche erhält kein automatisch übernommenes Wochenziel. Ein Ziel ist zu Wochenbeginn nur dann vorhanden, wenn es vorher manuell für diese Woche festgelegt wurde (E11). Ersetzt E5. Grund: G-01 lernt in der Vorlesungszeit 3–4 Stunden pro Woche, in der Prüfungsphase mindestens 4 Stunden pro Tag (F2); ein festes Ziel passt nicht zu beiden Phasen. *Ergänzt am 03.12.2026: Gelöscht wird erst nach einer bestätigten Sicherheitsabfrage (E17). Nach dem Löschen kann für die Woche wieder ein Ziel angelegt werden (E11, E16).* | 02.12.2026 |
| E10 | Eine Woche ist eine Kalenderwoche nach ISO 8601: Sie beginnt am Montag und endet am Sonntag, z. B. KW 49 = 30.11.–06.12.2026. Jede Kalenderwoche wird eindeutig durch das Datum ihres Montags bezeichnet. Auch die KW-Nummer folgt ISO 8601; die Woche 28.12.2026–03.01.2027 ist KW 53 des Jahres 2026. (vorher Annahme A1) Grund: G-01 nennt Montag als Wochenbeginn (F11); G-02 nennt keinen festen Wochenbeginn (F11). | 02.12.2026 |
| E11 | **Anzeigen:** In der Wochenübersicht kann zu vergangenen, zur aktuellen und zu künftigen Kalenderwochen gewechselt werden. Beim Start wird die aktuelle Woche gezeigt. Die Übersicht nennt die KW-Nummer und den Datumsbereich. **Ziele je Wochenart:** Aktuelle Woche – festlegen, ändern, löschen. Künftige Wochen – Ziel im Voraus festlegen, ändern, löschen. Vergangene Wochen – ein Ziel neu anlegen, wenn aktuell keins gespeichert ist (E16), sowie ein vorhandenes Ziel ändern oder löschen. Aktivitäten für künftige Tage bleiben ausgeschlossen (E13). (vorher Annahme A7; aktualisiert am 03.12.2026 nach E13 und E16) Grund: G-01 möchte frühere Wochen sehen (F10); für G-02 ist die aktuelle Woche wichtig (F10), sie ist die Startansicht; künftige Wochen werden zum Festlegen von Zielen im Voraus benötigt (E9). | 02.12.2026 |
| E12 | Die Dauer einer Aktivität wird in ganzen Minuten eingegeben, mindestens 1, höchstens 1440 (ein Tag) je Eintrag. (vorher Annahme A2) | 03.12.2026 |
| E13 | Aktivitäten dürfen nur für heute oder vergangene Tage eingetragen werden. (vorher Annahme A3) | 03.12.2026 |
| E14 | Modulnamen haben nach Entfernen der Leerzeichen am Anfang und Ende 1 bis 50 Zeichen. Doppelte Namen werden unabhängig von Groß- und Kleinschreibung abgelehnt. (vorher Annahme A4) | 03.12.2026 |
| E15 | Ein Wochenziel besteht aus 1 bis 168 ganzen Stunden. Leerzeichen am Anfang und Ende werden entfernt. Dezimalzahlen, Text und leere Eingaben werden abgelehnt. (vorher Annahme A5) | 03.12.2026 |
| E16 | Für eine vergangene Woche, für die aktuell kein Ziel gespeichert ist, darf ein neues Wochenziel angelegt werden. Das gilt auch, wenn dort zuvor ein Ziel gelöscht wurde. (vorher offene Frage OF-1) | 03.12.2026 |
| E17 | Vor dem Löschen eines Wochenziels muss eine Sicherheitsabfrage bestätigt werden. Wird sie abgebrochen, bleibt das Ziel unverändert. (vorher offene Frage OF-2) | 03.12.2026 |

## Offene Annahmen

Derzeit gibt es keine offenen Annahmen. Alle bisherigen Annahmen sind entschieden; ihr
ursprünglicher Wortlaut steht in der Historie unten. Entschiedene Nummern werden nicht
neu vergeben. Die Nummern A6, A8 und A9 sind entschieden (siehe E5 bis E7; E5 ist
inzwischen durch E9 abgelöst).

## Offene fachliche Fragen

Derzeit gibt es keine offenen fachlichen Fragen. OF-1 und OF-2 sind entschieden
(siehe Historie).

## Entschiedene Annahmen und Fragen (Historie)

| Nr. | Ursprünglicher Wortlaut | Entschieden als | Datum |
|---|---|---|---|
| A1 | Eine Woche geht von Montag bis Sonntag. | bestätigt → E10 | 02.12.2026 |
| A2 | Die Dauer wird in ganzen Minuten eingegeben, mindestens 1, höchstens 1440 (ein Tag). | bestätigt → E12 | 03.12.2026 |
| A3 | Das Datum darf nicht in der Zukunft liegen, weil Zeiten nachgetragen werden. | bestätigt → E13 | 03.12.2026 |
| A4 | Modulnamen haben 1 bis 50 Zeichen. Leerzeichen am Anfang und Ende zählen nicht. Groß- und Kleinschreibung unterscheidet keine Namen. | bestätigt → E14 | 03.12.2026 |
| A5 | Das Wochenziel wird in ganzen Stunden eingegeben, mindestens 1, höchstens 168. | bestätigt und präzisiert (Leerzeichen, Dezimalzahlen, Text, leere Eingabe) → E15 | 03.12.2026 |
| A7 | In der Übersicht kann zwischen Wochen gewechselt werden. Beim Start wird die aktuelle Woche gezeigt. | bestätigt und erweitert (vergangene, aktuelle und künftige Wochen; Ziele je Wochenart) → E11 | 02.12.2026 |
| OF-1 | Darf für eine vergangene Woche, für die aktuell kein Ziel gespeichert ist, ein neues Ziel angelegt werden? Die Frage gilt für beide Fälle: In der Woche wurde nie ein Ziel festgelegt, oder ein früheres Ziel wurde gelöscht. | ja → E16 | 03.12.2026 |
| OF-2 | Muss das Löschen eines Wochenziels vor der Ausführung bestätigt werden? | ja → E17 | 03.12.2026 |

## Unterschiede zwischen den Gesprächen (Konfliktanalyse)

Grundlage: Kursbuch Kap. 2.7.2, Abschnitt „Conflict resolution“ mit Tab. 2.4 (S. 72–73).
Das Kursbuch unterscheidet drei Konfliktebenen: Sachkonflikt (*Structural/Objective*:
fehlende, unklare oder falsche Information), Interessenkonflikt (*Conflict of Interests*:
unterschiedliche Ziele oder Wünsche) und Wertkonflikt (*Value Conflict*). Als Strategien
nennt es Verhandlung (*Negotiation*), kreative Lösung (*Creative solution*) und
Entscheidung durch eine dafür zuständige Person (*Using authority to decide*). Nach
Tab. 2.4 werden Sachkonflikte durch Klärung im Gespräch gelöst; bei Interessenkonflikten
sind alle drei Strategien geeignet; bei Wertkonflikten ist eine Entscheidung durch eine
zuständige Person nicht geeignet.

Nach dem Kursbuch entsteht ein Interessenkonflikt schon dann, wenn Stakeholder
unterschiedliche Interessen, Ziele oder Präferenzen zum Ergebnis haben, etwa zu
Prioritäten oder Funktionen. Ein Konflikt setzt also nicht voraus, dass sich Anforderungen
gegenseitig ausschließen. Ich unterscheide deshalb:

- **Unterschiedliche Bedürfnisse:** Nur eine Person wünscht etwas und die andere sagt
  nichts Gegenteiliges, oder eine Lösung erfüllt beide Wünsche ohne Abstriche.
- **Potenzieller Konflikt:** Die Interessen unterscheiden sich und konkurrieren zum
  Beispiel um Umfang, Priorität oder Entwicklungszeit, schließen sich aber nicht
  grundsätzlich aus (Interessenkonflikt im Sinn des Kursbuchs).
- **Unvereinbare Anforderungen:** Beide Anforderungen können nicht gleichzeitig erfüllt
  werden.

| Thema | G-01 | G-02 | Unterschied bzw. Konflikttyp | Lösungsstrategie und Begründung | Entscheidung |
|---|---|---|---|---|---|
| Wochenbeginn | Die Woche beginnt am Montag (F11). | Kein fester Wochenbeginn; am effektivsten lernt er am Wochenende (F11). | Kein Konflikt. G-02 nennt keinen anderen Wochenbeginn und stellt damit keine gegenteilige Anforderung. Offen war nur eine Festlegung. | Keine Konfliktlösung nötig. Den Wochenbeginn habe ich festgelegt: Kalenderwoche nach ISO 8601, Montag bis Sonntag. Das entspricht G-01 und widerspricht G-02 nicht. | E10 |
| Aktuelle und frühere Wochen | Die aktuelle Woche ist am wichtigsten, frühere Wochen möchte er auch sehen (F10). | Er möchte ausschließlich die aktuelle Woche sehen (F10). | Unterschiedliche, vereinbare Bedürfnisse, kein unvereinbarer Konflikt. Beiden ist die aktuelle Woche wichtig. G-01 braucht zusätzlich frühere Wochen; die Möglichkeit, die Woche zu wechseln, zwingt G-02 nicht, sie zu nutzen. | Eine Lösung erfüllt beide Bedürfnisse: Beim Start wird die aktuelle Woche gezeigt, zu anderen Wochen kann gewechselt werden. Inhaltlich entspricht das einer Lösung, die den Gegensatz auflöst (*Creative solution*). Sie wurde aber von mir festgelegt und nicht gemeinsam mit G-01 und G-02 erarbeitet. | E11 |
| Minuten oder Viertelstunden | Er gibt die Dauer in Minuten an (F6). | Viertelstunden reichen ihm (F6). | Kein Konflikt. „Reichen“ beschreibt die mindestens nötige Genauigkeit. Jede Viertelstunde lässt sich in Minuten angeben (15, 30, 45, 60). | Keine Konfliktlösung nötig. Die Eingabe in ganzen Minuten erfüllt beide Angaben. | E12 |
| Dauer eines Eintrags | Einträge zwischen 25 und 50 Minuten (F6a). | Einträge zwischen 15 und 60 Minuten (F6a). | Kein Konflikt. Die Bereiche überschneiden sich: 25–50 Minuten liegen innerhalb von 15–60 Minuten. Beide beschreiben übliche Längen, keine Grenzen, die andere Längen ausschließen. | Keine Konfliktlösung nötig. Aus den Gesprächen folgt nur, dass 15 bis 60 Minuten zulässig sein müssen. Die Grenzen 1 und 1440 Minuten sind meine eigene Entscheidung und nicht aus den Gesprächen abgeleitet; beide Bereiche liegen darin. | E12 |
| Verständnis von Fortschritt | Soll-Ist-Vergleich der Lernzeit mit dem Ziel und ein deutlicher Hinweis bei zu wenig Lernzeit (F9). | Er möchte sehen, welcher Lernstoff offen ist und wie er ihn einplanen kann (F9), und welchen Lernstoff er erledigt hat (weitere Punkte). | Potenzieller Konflikt, keine unvereinbaren Anforderungen. G-01 interessiert sich für den zeitbasierten Zielvergleich, G-02 für offenen und erledigten Lernstoff. Beide verstehen unter „Fortschritt“ also Unterschiedliches. Die beiden Bedürfnisse sind nicht grundsätzlich unvereinbar. | Umfangsentscheidung durch mich als Entwickler (*Using authority to decide*; nach Tab. 2.4 bei Interessenkonflikten geeignet). Lernstoffplanung liegt bewusst außerhalb der Produktvision und des MVP (V-2). Was Fortschritt im Lernzeit-Tracker bedeutet, legt REQ-04 fest: erfasste Lernzeit im Vergleich zum Wochenziel. Eine zusätzliche Klärung mit G-02 ist nicht dokumentiert. Die Abgrenzung ist deshalb meine Entscheidung über den Umfang, kein Nachweis für die Lösung eines Sachkonflikts. | REQ-04, V-2 |
| Weitere Tätigkeiten | Fitness; außerdem Ernährung und Gewicht (F7). | Keine weiteren Tätigkeiten (F7). | Kein Konflikt. G-02 braucht keine weiteren Tätigkeiten; das schließt die Erfassung für andere nicht aus. | Keine Konfliktlösung nötig. Fitness passt in die festen Kategorien. Ernährung und Gewicht sind keine Zeiterfassung. | E1, E3, V-3 |

**Ergebnis:** Zwischen G-01 und G-02 gibt es keine unvereinbaren Anforderungen. Die
meisten Unterschiede sind unterschiedliche Bedürfnisse, die sich gemeinsam erfüllen lassen.
Beim Fortschritt besteht ein potenzieller Konflikt; ihn habe ich durch eine
Umfangsentscheidung abgegrenzt (V-2). Eine Verhandlung zwischen beiden fand nicht statt.
Alle Festlegungen habe ich als Entwickler getroffen. Sie wurden nicht mit G-01 und G-02 abgestimmt (siehe
[Methodische Grenzen der Erhebung](stakeholder.md#methodische-grenzen-der-erhebung)).

## Priorisierung

Alle sieben Anforderungen sind Must. Jede ist ein notwendiger Teil des Nutzens aus der
Produktvision: Module anlegen, Zeiten eintragen und speichern, die Woche auswerten, mit
dem Ziel vergleichen und falsche Einträge korrigieren. Weil eine Einteilung in Gruppen
allein keine Abwägung erzwingt, gibt es innerhalb von Must eine Rangfolge nach
fachlicher Bedeutung. Should-Anforderungen gibt es nicht. Ein optionaler Could-Kandidat
und die Ausschlüsse stehen am Ende der Datei.

| Kriterium | Leitfrage |
|---|---|
| Nutzen für die Zielgruppe | Wie stark hilft die Anforderung Studierenden? Belege aus den Gesprächen G-01 und G-02. |
| Bedeutung für die Produktvision | Wie direkt trägt sie zum Nutzen bei, der in der Produktvision beschrieben ist? |
| Abhängigkeiten | Welche Anforderungen setzt sie voraus, welche bauen auf ihr auf? |
| Entwicklungsaufwand | Vorläufige eigene Einschätzung vor der Umsetzung: gering, mittel oder hoch. |

| Rang | Anforderung | Nutzen für die Zielgruppe | Bedeutung für die Vision | Abhängigkeiten | Aufwand (vorläufig) |
|---|---|---|---|---|---|
| 1 | REQ-04 Wochenlernziel | G-01 möchte sehen, wie viel Lernzeit er sich vorgenommen hat und ob er sein Ziel erreicht hat (F9). G-02 versteht Fortschritt dagegen als erledigten Lernstoff (F9, weitere Punkte); das ist kein Beleg für einen zeitbasierten Zielvergleich (siehe V-2). | zentral: „wie weit sie von ihrem Ziel entfernt sind“ | braucht REQ-02, REQ-03, REQ-05 und REQ-06 | hoch |
| 2 | REQ-05 Wochenübersicht | G-01 möchte sehen, was und wie viel er gelernt hat (F9). Für beide ist die aktuelle Woche am wichtigsten (F10). | zentral: „wie sich ihre Zeit verteilt“ | braucht REQ-02 und REQ-03 | mittel bis hoch |
| 3 | REQ-02 Aktivität eintragen | G-02 erfasst bisher nichts, weil es ihm zu aufwendig ist, und möchte direkt nach dem Lernen eintragen (F3–F5). G-01 gibt die Dauer in Minuten an (F6). | Datengrundlage aller Auswertungen | keine; für Lernaktivitäten REQ-03 | mittel |
| 4 | REQ-06 Daten speichern | G-01 möchte, dass seine Daten nicht verloren gehen (F12). Auch G-02 nennt den Speicherort wichtig (F12). | ohne Speicherung kein Vergleich über Wochen | Grundlage aller anderen Anforderungen | gering bis mittel |
| 5 | REQ-03 Modulzuordnung | Beide lernen für mehrere Module (G-01 F1, G-02 F1). | beantwortet „für welches Fach“ aus dem Problem | braucht REQ-01 und REQ-02 | gering bis mittel |
| 6 | REQ-01 Module | kein eigener Wunsch in den Gesprächen; Voraussetzung für REQ-03 | unterstützende Funktion: Voraussetzung für die Zuordnung der Lernzeit zu Modulen | Voraussetzung für REQ-03 (E4) | gering (Logik bereits umgesetzt) |
| 7 | REQ-07 Eintrag löschen | in den Gesprächen nicht angesprochen | sichert korrekte Summen | braucht REQ-02 | gering |

**Fachliche Priorität und Umsetzungsreihenfolge sind verschieden.** Die Rangfolge zeigt,
was für die Zielgruppe am wichtigsten ist. Umgesetzt wird nach den Abhängigkeiten:
REQ-01 → REQ-02 → REQ-03 → REQ-05 → REQ-04 → REQ-07. REQ-06 entsteht dabei mit jeder
Funktion, weil alle Daten direkt in der Datenbank gespeichert werden (ADR-003); ihre
Akzeptanzkriterien werden gesondert nachgewiesen.

---

## REQ-01 Modul anlegen und umbenennen

**Story:** Als Lernende möchte ich Module anlegen und umbenennen, um meine Lernzeiten
nach Fächern ordnen zu können.

**Priorität:** Must, Rang 6 – ohne Module kann keine Lernzeit eingetragen werden (E4).
REQ-01 ist eine unterstützende Funktion; ihr Nutzen entsteht zusammen mit REQ-03. Deshalb
steht REQ-01 fachlich weit hinten, wird aber zuerst umgesetzt.

**Regeln:** Länge und Eindeutigkeit der Modulnamen nach E14. Module können nicht gelöscht werden (E7).

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-01.1 | Es gibt kein Modul „Mathematik“. | Ich lege ein Modul mit dem Namen „Mathematik“ an. | „Mathematik“ steht in der Modulliste und kann bei einer Lernaktivität ausgewählt werden. |
| AC-01.2 | – | Ich lege ein Modul mit leerem Namen oder nur Leerzeichen an. | Es erscheint eine verständliche Meldung. Es wird kein Modul angelegt. |
| AC-01.3 | Das Modul „Mathematik“ existiert. | Ich lege ein Modul „mathematik“ an. | Es erscheint eine Meldung, dass der Name schon vergeben ist. Die Modulliste bleibt unverändert. |
| AC-01.4 | Das Modul „Mathe“ hat Lernaktivitäten mit zusammen 75 Minuten. | Ich benenne „Mathe“ in „Mathematik 1“ um. | Die Liste zeigt „Mathematik 1“. Die bisherigen Einträge erscheinen unter dem neuen Namen. Die Summe bleibt 75 Minuten. |
| AC-01.5 | Die Module „Mathematik“ und „BWL“ existieren. | Ich benenne „BWL“ in „Mathematik“ um. | Es erscheint eine Meldung. „BWL“ behält seinen Namen. |
| AC-01.6 | – | Ich lege ein Modul mit einem Namen aus genau 50 Zeichen an. | Das Modul wird mit diesem Namen angelegt. |
| AC-01.7 | – | Ich lege ein Modul mit einem Namen aus 51 Zeichen an. | Es erscheint eine verständliche Meldung. Es wird kein Modul angelegt. |
| AC-01.8 | Das Modul „BWL“ existiert. | Ich benenne „BWL“ in einen Namen aus genau 50 Zeichen um. | Das Modul trägt den neuen Namen. |
| AC-01.9 | Das Modul „BWL“ existiert. | Ich benenne „BWL“ in einen Namen aus 51 Zeichen um. | Es erscheint eine verständliche Meldung. „BWL“ behält seinen Namen. |
| AC-01.10 | Es gibt kein Modul „Statistik“. | Ich lege ein Modul mit dem Namen „  Statistik  “ (Leerzeichen am Anfang und Ende) an. | Das Modul wird als „Statistik“ ohne diese Leerzeichen angelegt. |

## REQ-02 Aktivität eintragen

**Story:** Als Lernende möchte ich eine abgeschlossene Aktivität mit Datum, Dauer und
Kategorie nachtragen, um zu sehen, wofür ich meine Zeit verwendet habe.

**Priorität:** Must, Rang 3 – die Einträge sind die Datengrundlage für alle Auswertungen.
G-02 erfasst seine Lernzeit bisher nicht, weil es ihm zu aufwendig ist, und möchte direkt
nach dem Lernen eintragen (F3–F5).

**Regeln:** Kategorien nach E3. Dauer nach E12. Datum nach E13.

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-02.1 | – | Ich trage ein: Kategorie Arbeit, Datum 12.11.2026, Dauer 120 Minuten. | Der Eintrag erscheint mit genau diesen Werten in der Liste der Einträge. |
| AC-02.2 | – | Ich gebe als Dauer 0, −5, nichts oder Text (z. B. „abc“) ein. | Es erscheint eine verständliche Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.3 | – | Ich gebe als Dauer 1440 Minuten ein. | Der Eintrag wird gespeichert. |
| AC-02.4 | – | Ich gebe als Dauer 1441 Minuten ein. | Es erscheint eine Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.5 | Heute ist der 13.11.2026. | Ich wähle als Datum den 14.11.2026. | Es erscheint eine Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.6 | – | Ich öffne die Auswahl der Kategorie. | Es werden genau vier Kategorien angeboten: Lernen, Arbeit, Freizeit, Sonstiges. |
| AC-02.7 | – | Ich gebe als Dauer 1 Minute ein. | Der Eintrag wird gespeichert. |
| AC-02.8 | – | Ich gebe als Dauer 2,5 oder 2.5 ein. | Es erscheint eine verständliche Meldung. Es wird kein Eintrag gespeichert. |
| AC-02.9 | Heute ist der 13.11.2026. | Ich wähle als Datum den 13.11.2026. | Der Eintrag wird gespeichert. |

## REQ-03 Lernaktivität einem Modul zuordnen

**Story:** Als Lernende möchte ich jede Lernaktivität einem Modul zuordnen, um zu sehen,
wie viel ich für welches Fach gelernt habe.

**Priorität:** Must, Rang 5 – nur so sind die Summen je Modul vollständig (E4). Beide
Befragten lernen für mehrere Module (G-01 F1, G-02 F1).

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

**Priorität:** Must, Rang 1 – der Zielvergleich ist der zentrale Nutzen aus der
Produktvision. G-01 möchte sehen, wie viel Lernzeit er sich vorgenommen hat und ob er
sein Ziel erreicht hat (F9).

**Regeln:** Je Kalenderwoche höchstens ein Gesamtziel, nicht je Modul (E2, E9).
Festlegen, Ändern und Löschen wirken nur auf die ausgewählte Woche (E9). Woche nach E10.
Was in vergangenen, aktueller und künftigen Wochen möglich ist: E11 und E16.
Löschen nur nach bestätigter Sicherheitsabfrage (E17). Eingabe nach E15. Für das Ziel
zählen nur Einträge der Kategorie Lernen.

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
| AC-04.11 | KW 49 hat das Ziel 25 Stunden. In KW 49 sind erfasst: Lernen im Modul Mathematik 45 Minuten und Arbeit 120 Minuten. KW 48 hat das Ziel 20 Stunden, KW 50 das Ziel 30 Stunden. | Ich lösche das Wochenziel von KW 49 und bestätige die Sicherheitsabfrage. | Für KW 49 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. Beide Einträge sind weiterhin vorhanden. Die Übersicht von KW 49 zeigt unverändert: Modul Mathematik 45 Minuten, Kategorie Lernen 45 Minuten, Kategorie Arbeit 120 Minuten. KW 48 zeigt weiterhin 20 Stunden, KW 50 weiterhin 30 Stunden. |
| AC-04.12 | Heute ist der 02.12.2026. KW 48 hat das Ziel 20 Stunden, KW 49 das Ziel 25 Stunden. | Ich wechsle zu KW 48, lösche deren Ziel und bestätige die Sicherheitsabfrage. | Für KW 48 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.13 | Heute ist der 02.12.2026. KW 49 hat das Ziel 25 Stunden, KW 50 das Ziel 30 Stunden. | Ich wechsle zu KW 50 und ändere deren Ziel auf 35 Stunden. | KW 50 zeigt 35 Stunden. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.14 | Heute ist der 02.12.2026. KW 49 hat das Ziel 25 Stunden, KW 50 das Ziel 30 Stunden. | Ich wechsle zu KW 50, lösche deren Ziel und bestätige die Sicherheitsabfrage. | Für KW 50 erscheint der Hinweis, dass kein Wochenziel festgelegt ist. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.15 | Die Module Mathematik und BWL existieren. In KW 49 sind 45 Minuten Lernen in Mathematik und 30 Minuten Lernen in BWL erfasst. | Ich lege für KW 49 ein Wochenziel von 5 Stunden fest. | Der Zielvergleich zeigt: gelernt 1:15 Stunden von 5:00 Stunden, noch offen 3:45 Stunden. Die Lernzeit beider Module wird also gemeinsam gezählt. Ein eigenes Wochenziel je Modul wird nicht angeboten. |
| AC-04.16 | Für die angezeigte Woche ist kein Ziel festgelegt. | Ich lege als Wochenziel 1 Stunde fest. | Das Ziel „1 Stunde“ wird für diese Woche angezeigt. |
| AC-04.17 | Für die angezeigte Woche ist kein Ziel festgelegt. | Ich lege als Wochenziel 168 Stunden fest. | Das Ziel „168 Stunden“ wird für diese Woche angezeigt. |
| AC-04.18 | Für die angezeigte Woche ist kein Ziel festgelegt. | Ich gebe als Wochenziel „ 20 “ (mit Leerzeichen am Anfang und Ende) ein. | Das Ziel „20 Stunden“ wird für diese Woche angezeigt. |
| AC-04.19 | Heute ist der 02.12.2026. Für KW 47 (16.–22.11.2026) wurde nie ein Ziel festgelegt. KW 48 hat das Ziel 20 Stunden. | Ich wechsle zu KW 47 und lege 10 Stunden fest. | KW 47 zeigt 10 Stunden. KW 48 zeigt weiterhin 20 Stunden. |
| AC-04.20 | Heute ist der 02.12.2026. Das Ziel von KW 48 wurde gelöscht; für KW 48 ist aktuell kein Ziel gespeichert. KW 49 hat das Ziel 25 Stunden. | Ich wechsle zu KW 48 und lege 18 Stunden fest. | KW 48 zeigt 18 Stunden. KW 49 zeigt weiterhin 25 Stunden. |
| AC-04.21 | KW 49 hat das Ziel 25 Stunden. | Ich wähle für KW 49 Löschen und breche die Sicherheitsabfrage ab. | KW 49 zeigt weiterhin das Ziel 25 Stunden. |

## REQ-05 Wochenübersicht anzeigen

**Story:** Als Lernende möchte ich für eine Woche die Lernzeit je Modul und die Zeit je
Kategorie sehen, um zu verstehen, wie sich meine erfasste Zeit verteilt.

**Priorität:** Must, Rang 2 – beantwortet die Ausgangsfrage „Wo geht meine Zeit hin?“.
G-01 möchte sehen, was und wie viel er gelernt hat (F9). Für beide Befragten ist die
aktuelle Woche am wichtigsten (G-01 F10, G-02 F10).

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

**Priorität:** Must, Rang 4 – ohne Speicherung ist kein Wochenvergleich möglich. G-01
möchte, dass seine Daten nicht verloren gehen (F12); auch G-02 nennt den Speicherort
wichtig (F12).

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-06.1 | Es gibt 2 Module, 3 Einträge sowie die Wochenziele 20 Stunden für KW 48 und 30 Stunden für KW 50. | Ich schließe die App normal und starte sie neu. | Module, Einträge und beide Wochenziele sind unverändert vorhanden. |
| AC-06.2 | Die App wurde noch nie benutzt, es gibt keine gespeicherten Daten. | Ich starte die App. | Die App startet ohne Fehler mit leeren Listen. |
| AC-06.3 | Ich habe einen Eintrag gelöscht. | Ich schließe die App normal und starte sie neu. | Der gelöschte Eintrag ist weiterhin nicht vorhanden. |
| AC-06.4 | Ich habe das Wochenziel von KW 49 gelöscht. | Ich schließe die App normal und starte sie neu. | Für KW 49 ist weiterhin kein Wochenziel festgelegt. |

## REQ-07 Eintrag löschen

**Story:** Als Lernende möchte ich einen falschen Eintrag löschen, um Tippfehler aus
meinen Summen zu entfernen.

**Priorität:** Must, Rang 7 – Einträge können nicht bearbeitet werden (E6). Löschen ist
deshalb der einzige Weg, einen falschen Eintrag zu korrigieren. In den Gesprächen wurde
das Korrigieren von Einträgen nicht angesprochen; deshalb der letzte Rang.

**Regeln:** Löschen nur nach Bestätigung. Kein Bearbeiten (E6).

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-07.1 | In der Woche sind Mathematik 45 und 30 Minuten erfasst. | Ich lösche den Eintrag mit 30 Minuten und bestätige. | Der Eintrag ist nicht mehr in der Liste. Die Übersicht zeigt Mathematik 45 Minuten. |
| AC-07.2 | In der Woche sind Mathematik 45 und 30 Minuten erfasst. | Ich wähle Löschen und breche die Bestätigung ab. | Beide Einträge sind noch vorhanden. Die Summe bleibt 75 Minuten. |

---

## Optionaler Kandidat (Could)

Nicht Teil des MVP. Wird nur umgesetzt, wenn nach allen Must-Anforderungen Zeit bleibt.
Dafür gibt es kein Akzeptanzkriterium.

| Nr. | Kandidat | Herkunft | Entscheidung |
|---|---|---|---|
| V-1 | Optionale visuelle Hervorhebung eines noch nicht erreichten Wochenziels, z. B. in Rot | G-01 wünscht sich bei zu wenig Lernzeit einen deutlich sichtbaren Hinweis (F9). Die Information „noch offen“ liefert bereits REQ-04 (AC-04.3). | Could, 03.12.2026 |

## Nicht in der ersten Version (Won't)

Wochenziel je Modul, automatische Übernahme des Wochenziels aus der Vorwoche (E9),
eigene Kategorien, Einträge bearbeiten, Module löschen, Timer, Diagramme, Notizen,
Karteikarten, KI-Funktionen, mehrere Benutzer, Cloud-Speicherung.

Außerhalb des MVP liegen außerdem diese Themen aus den Gesprächen. Sie sind keine
Anforderungen an den Lernzeit-Tracker:

| Nr. | Thema | Herkunft | Entscheidung |
|---|---|---|---|
| V-2 | Lernstoffplanung, Aufgaben abhaken und Lernstoffhistorie | G-02 beschreibt Fortschritt als erledigten Lernstoff (F9, weitere Punkte). Die App erfasst Zeit, keinen Lernstoff. | Won't, 03.12.2026 |
| V-3 | Ernährung und Gewicht | G-01 nennt sie als weitere Themen (F7). Das sind keine Zeiterfassungsdaten. | Won't, 03.12.2026 |

## Stand und offene Aufgaben

Die Gespräche G-01 und G-02 sind geführt und für Wochenziel, Kalenderwoche und
Wochenwechsel ausgewertet (E9 bis E11). Die bisherigen Annahmen und offenen Fragen sind
entschieden (E10 bis E17). ~~Offen sind die übrigen Ergebnisse der Gespräche, die
Use-Case-Vorlagen und die Prioritäten der Qualitätsanforderungen.~~

*Aktualisiert am 03.12.2026:* Die Ergebnisse der Gespräche zu den funktionalen
Anforderungen sind eingearbeitet: E9 bis E12, Priorisierung, V-1 bis V-3 und die
Konfliktanalyse. Offen sind die Use-Case-Vorlagen und die Prioritäten der
Qualitätsanforderungen. Dabei sind die Hinweise aus den Gesprächen zu Qualitätsanforderungen
zu berücksichtigen, z. B. Eintragen mit wenig Aufwand direkt nach dem Lernen (G-02 F3–F5).
