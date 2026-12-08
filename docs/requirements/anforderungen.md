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
*Ergänzt am 04.12.2026 nach dem Professorenfeedback: Teilanforderungen, Vor- und
Nachbedingungen, Eingaberegeln mit Äquivalenzklassen, E18 bis E23 und acht neue
Akzeptanzkriterien (AC-01.11, AC-01.12, AC-02.10 bis AC-02.12, AC-04.22, AC-05.7, AC-05.8).
Die Offline-Nutzung (bisher NFR-03) ist als REQ-06.3 mit AC-06.5 aufgenommen.*

## Aufbau

- Jede Anforderung hat eine feste ID (`REQ-xx`) und ist als User Story nach der Vorlage
  des Kursbuchs formuliert: *Als ROLLE möchte ich FUNKTION, um NUTZEN zu erreichen.*
- Jedes Akzeptanzkriterium hat eine eigene ID (`AC-xx.y`) und ist als
  *Angenommen – Wenn – Dann* geschrieben. Daraus werden später die Akzeptanztests.
- Priorität nach MoSCoW (Must, Should, Could, Won't). Innerhalb von Must gibt es eine
  Rangfolge nach fachlicher Bedeutung (siehe Abschnitt „Priorisierung“). Alle Prioritäten
  sind von mir bestätigt.
- Rolle in allen Stories: **Lernende** (Studierende, siehe E8).
- *Ergänzt am 04.12.2026:* Jede Story ist in **Teilanforderungen** `REQ-xx.y` unterteilt
  („Das System muss …“). Jede Teilanforderung nennt ihre Akzeptanzkriterien.
- Jede Story nennt **Vorbedingungen** und **Nachbedingungen** bei Erfolg sowie bei Fehler
  oder Abbruch.
- Der Abschnitt „Eingaberegeln und Äquivalenzklassen“ legt fest, wie das System auf
  gültige und ungültige Eingaben reagiert. Er ist die Grundlage der Testfälle.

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
| E18 | Das Datum wird im Format TT.MM.JJJJ mit zwei Stellen für Tag und Monat eingegeben, z. B. 01.02.2026. Leere Eingaben, andere Formate (z. B. 2026-11-12 oder 1.2.2026) und Tage, die es nicht gibt (z. B. 31.02.2026), werden abgelehnt. | 04.12.2026 |
| E19 | In allen Eingabefeldern werden Leerzeichen am Anfang und Ende entfernt. Dauer und Wochenziel sind ganze Zahlen, die nur aus den Ziffern 0 bis 9 bestehen; Vorzeichen, Dezimal- und Tausendertrennzeichen werden abgelehnt. Führende Nullen sind erlaubt, z. B. 045 = 45. | 04.12.2026 |
| E20 | Ein Wochenziel ist erreicht, sobald die Lernzeit der Woche mindestens so groß ist wie das Ziel. Die offene Zeit ist dann 0. | 04.12.2026 |
| E21 | Die Liste der Einträge zeigt die Einträge der angezeigten Woche mit Datum, Dauer, Kategorie und Modul. Sie ist nach Datum aufsteigend sortiert, bei gleichem Datum in der Reihenfolge des Eintragens. | 04.12.2026 |
| E22 | Die Modulliste zeigt die Module in der Reihenfolge des Anlegens. Unter „Lernzeit je Modul“ erscheinen nur Module mit Lernzeit in der angezeigten Woche. | 04.12.2026 |
| E23 | Nach dem Speichern eines Eintrags zeigt die Übersicht die Woche dieses Eintrags. | 04.12.2026 |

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

## Eingaberegeln und Äquivalenzklassen

*Ergänzt am 04.12.2026.* Die Tabelle legt für jede Eingabe fest, welche Werte gültig und
welche ungültig sind. Alle Werte einer Klasse führen zum gleichen Verhalten. Grenzwerte
werden zusammen mit ihren direkten Nachbarn getestet; jeder Testfall enthält höchstens eine
ungültige Klasse (Folien Qualitätssicherung II, Folien 10–17). Geprüft wird jeweils die
Eingabe ohne Leerzeichen am Anfang und Ende (E19).

| Eingabe | Gültige Klassen | Ungültige Klassen (Verhalten: Meldung, nichts gespeichert) | Grenzwerte | Regel |
|---|---|---|---|---|
| Modulname | NAME-G1: 1 bis 50 Zeichen, kein anderes Modul trägt den Namen (ohne Rücksicht auf Groß- und Kleinschreibung) | NAME-U1: leer oder nur Leerzeichen; NAME-U2: mehr als 50 Zeichen; NAME-U3: Name eines anderen Moduls | 0, 1, 2, 49, 50, 51 Zeichen | E14 |
| Dauer | DAU-G1: ganze Zahl von 1 bis 1440, führende Nullen erlaubt (045 = 45) | DAU-U1: leer; DAU-U2: keine ganze Zahl aus Ziffern (z. B. abc, 2,5, 2.5, −5, +45); DAU-U3: 0; DAU-U4: mehr als 1440 | 0, 1, 2, 1439, 1440, 1441 | E12, E19 |
| Datum | DAT-G1: vergangener Tag; DAT-G2: heute | DAT-U1: leer; DAT-U2: nicht im Format TT.MM.JJJJ; DAT-U3: Tag existiert nicht; DAT-U4: Tag nach heute | gestern, heute, morgen; 28.02. und 29.02. in einem Jahr ohne Schalttag | E13, E18 |
| Kategorie und Modul | MOD-G1: Lernen mit vorhandenem Modul; MOD-G2: Arbeit, Freizeit oder Sonstiges ohne Modul | MOD-U1: Lernen ohne Modul, obwohl Module existieren; MOD-U2: Lernen, es existiert kein Modul | – | E3, E4 |
| Wochenziel (Stunden) | ZIEL-G1: ganze Zahl von 1 bis 168, führende Nullen erlaubt | ZIEL-U1: leer; ZIEL-U2: keine ganze Zahl aus Ziffern (z. B. abc, 2,5, −3); ZIEL-U3: 0; ZIEL-U4: mehr als 168 | 0, 1, 2, 167, 168, 169 | E15, E19 |
| Lernzeit gegen Wochenziel | VGL-1: weniger als das Ziel; VGL-2: genau das Ziel; VGL-3: mehr als das Ziel; VGL-4: kein Ziel festgelegt | – | Ziel − 1, Ziel, Ziel + 1 Minute | REQ-04, E20 |

---

## REQ-01 Modul anlegen und umbenennen

**Story:** Als Lernende möchte ich Module anlegen und umbenennen, um meine Lernzeiten
nach Fächern ordnen zu können.

**Priorität:** Must, Rang 6 – ohne Module kann keine Lernzeit eingetragen werden (E4).
REQ-01 ist eine unterstützende Funktion; ihr Nutzen entsteht zusammen mit REQ-03. Deshalb
steht REQ-01 fachlich weit hinten, wird aber zuerst umgesetzt.

**Regeln:** Länge und Eindeutigkeit der Modulnamen nach E14. Module können nicht gelöscht werden (E7).
*Ergänzt am 04.12.2026:* Reihenfolge der Modulliste nach E22. Ein Modul darf beim
Umbenennen die Schreibweise seines eigenen Namens ändern; E14 betrifft nur andere Module.

**Vorbedingung:** Die App ist gestartet. Für das Umbenennen existiert das Modul.

**Nachbedingungen:** Erfolg: Das Modul ist mit dem bereinigten Namen gespeichert und
erscheint in der Modulliste und in der Modulauswahl. Fehler: Es erscheint eine Meldung; die
Modulliste bleibt unverändert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-01.1 | Das System muss der Lernenden ermöglichen, ein Modul mit einem Namen nach E14 anzulegen. | AC-01.1, AC-01.2, AC-01.3, AC-01.6, AC-01.7, AC-01.10 |
| REQ-01.2 | Das System muss der Lernenden ermöglichen, ein vorhandenes Modul nach E14 umzubenennen. Die Einträge bleiben dem Modul zugeordnet. | AC-01.4, AC-01.5, AC-01.8, AC-01.9, AC-01.11, AC-01.12 |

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
| AC-01.11 | Das Modul „BWL“ existiert. | Ich benenne „BWL“ in einen leeren Namen oder einen Namen nur aus Leerzeichen um. | Es erscheint eine verständliche Meldung. „BWL“ behält seinen Namen. |
| AC-01.12 | Das Modul „Mathe“ existiert. | Ich benenne „Mathe“ in „MATHE“ um. | Das Modul heißt „MATHE“. |

## REQ-02 Aktivität eintragen

**Story:** Als Lernende möchte ich eine abgeschlossene Aktivität mit Datum, Dauer und
Kategorie nachtragen, um zu sehen, wofür ich meine Zeit verwendet habe.

**Priorität:** Must, Rang 3 – die Einträge sind die Datengrundlage für alle Auswertungen.
G-02 erfasst seine Lernzeit bisher nicht, weil es ihm zu aufwendig ist, und möchte direkt
nach dem Lernen eintragen (F3–F5).

**Regeln:** Kategorien nach E3. Dauer nach E12. Datum nach E13.
*Ergänzt am 04.12.2026:* Datumsformat nach E18, Eingaben nach E19, Anzeige nach dem
Speichern nach E23.

**Vorbedingung:** Die App ist gestartet. Für Lernaktivitäten gilt zusätzlich REQ-03.

**Nachbedingungen:** Erfolg: Der Eintrag ist gespeichert; die Übersicht zeigt die Woche
des Eintrags mit aktualisierten Summen. Fehler: Es erscheint eine Meldung; es wird nichts
gespeichert; die angezeigte Woche bleibt unverändert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-02.1 | Das System muss der Lernenden ermöglichen, eine abgeschlossene Aktivität mit Datum, Dauer und einer der vier Kategorien einzutragen. | AC-02.1, AC-02.6 |
| REQ-02.2 | Das System muss die Dauer nach E12 und E19 prüfen und eine ungültige Dauer mit einer Meldung ablehnen. | AC-02.2, AC-02.3, AC-02.4, AC-02.7, AC-02.8, AC-02.11 |
| REQ-02.3 | Das System muss das Datum nach E13 und E18 prüfen und ein ungültiges Datum mit einer Meldung ablehnen. | AC-02.5, AC-02.9, AC-02.10 |
| REQ-02.4 | Nach dem Speichern muss das System die Woche des Eintrags anzeigen (E23). | AC-02.12, AC-05.5 |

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
| AC-02.10 | Heute ist der 13.11.2026. | Ich gebe als Datum nichts, „31.02.2026“, „2026-11-12“ oder „1.2.2026“ ein. | Es erscheint eine verständliche Meldung mit dem erwarteten Format TT.MM.JJJJ. Es wird kein Eintrag gespeichert. |
| AC-02.11 | – | Ich gebe als Dauer „ 45 “ (mit Leerzeichen am Anfang und Ende) ein. | Der Eintrag wird mit 45 Minuten gespeichert. |
| AC-02.12 | Heute ist der 02.12.2026. Die Übersicht zeigt KW 49 (30.11.–06.12.2026). | Ich trage eine Aktivität mit dem Datum 20.11.2026 ein. | Die Übersicht zeigt KW 47 (16.–22.11.2026) mit dem neuen Eintrag. |

## REQ-03 Lernaktivität einem Modul zuordnen

**Story:** Als Lernende möchte ich jede Lernaktivität einem Modul zuordnen, um zu sehen,
wie viel ich für welches Fach gelernt habe.

**Priorität:** Must, Rang 5 – nur so sind die Summen je Modul vollständig (E4). Beide
Befragten lernen für mehrere Module (G-01 F1, G-02 F1).

**Regeln:** Kategorie Lernen: genau ein vorhandenes Modul ist Pflicht.
Andere Kategorien: kein Modul.

**Vorbedingung:** Die App ist gestartet.

**Nachbedingungen:** Erfolg: Ein Lerneintrag ist mit genau einem Modul gespeichert, ein
Eintrag einer anderen Kategorie ohne Modul. Fehler: Es erscheint eine Meldung; es wird
nichts gespeichert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-03.1 | Das System muss bei der Kategorie Lernen genau ein vorhandenes Modul verlangen und bei den anderen Kategorien keine Modulauswahl zulassen. | AC-03.1, AC-03.2, AC-03.3, AC-03.4 |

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
*Ergänzt am 04.12.2026:* Eingaben nach E19; „Ziel erreicht“ nach E20.

**Vorbedingung:** Die Übersicht zeigt die gewünschte Woche. Zum Ändern und Löschen hat
diese Woche ein Ziel.

**Nachbedingungen:** Erfolg: Nur die ausgewählte Woche hat das neue Ziel bzw. kein Ziel
mehr; Ziele anderer Wochen und alle Einträge sind unverändert. Fehler oder Abbruch der
Sicherheitsabfrage: Das bisherige Ziel bleibt unverändert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-04.1 | Das System muss der Lernenden ermöglichen, für die angezeigte Woche ein Ziel nach E15 festzulegen oder zu ändern (E9, E11, E16). | AC-04.1, AC-04.2, AC-04.7, AC-04.8, AC-04.10, AC-04.13, AC-04.16 bis AC-04.20 |
| REQ-04.2 | Das System muss das Ziel der angezeigten Woche erst nach bestätigter Sicherheitsabfrage löschen (E17). | AC-04.11, AC-04.12, AC-04.14, AC-04.21 |
| REQ-04.3 | Das System muss die Lernzeit der Woche mit ihrem Ziel vergleichen und gelernte Zeit, Ziel und offene Zeit oder „Ziel erreicht“ anzeigen; ohne Ziel einen Hinweis (E20). | AC-04.3 bis AC-04.6, AC-04.9, AC-04.15, AC-04.22 |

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
| AC-04.22 | Für die angezeigte Woche ist das Ziel 3 Stunden festgelegt. In dieser Woche sind genau 180 Minuten Lernen erfasst. | Ich öffne die Wochenübersicht dieser Woche. | Angezeigt wird „Ziel erreicht“. Die offene Zeit ist 0. |

## REQ-05 Wochenübersicht anzeigen

**Story:** Als Lernende möchte ich für eine Woche die Lernzeit je Modul und die Zeit je
Kategorie sehen, um zu verstehen, wie sich meine erfasste Zeit verteilt.

**Priorität:** Must, Rang 2 – beantwortet die Ausgangsfrage „Wo geht meine Zeit hin?“.
G-01 möchte sehen, was und wie viel er gelernt hat (F9). Für beide Befragten ist die
aktuelle Woche am wichtigsten (G-01 F10, G-02 F10).

**Regeln:** Woche nach E10. Wochenwechsel zu vergangenen, aktueller und künftigen Wochen
nach E11. Beispielwoche: KW 46, Montag 09.11.2026 bis Sonntag 15.11.2026.
*Ergänzt am 04.12.2026:* Liste der Einträge nach E21, Module nach E22.

**Vorbedingung:** Die App ist gestartet.

**Nachbedingungen:** Die gewählte Woche wird angezeigt; gespeicherte Daten bleiben
unverändert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-05.1 | Das System muss beim Start die aktuelle Woche anzeigen, KW-Nummer und Datumsbereich nennen und den Wechsel zur vorherigen und nächsten Woche ermöglichen, auch über einen Jahreswechsel (E10, E11). | AC-04.9, AC-05.6, AC-05.7 |
| REQ-05.2 | Das System muss für die angezeigte Woche die Lernzeit je Modul und die Zeit je Kategorie anzeigen (E22). | AC-05.1 bis AC-05.5 |
| REQ-05.3 | Das System muss die Einträge der angezeigten Woche nach E21 auflisten. | AC-02.1, AC-05.8 |

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-05.1 | In der Beispielwoche sind erfasst: Mathematik 45 und 30 Minuten, BWL 60 Minuten. | Ich öffne die Übersicht dieser Woche. | Angezeigt wird: Mathematik 75 Minuten, BWL 60 Minuten, Lernen gesamt 135 Minuten. |
| AC-05.2 | Zusätzlich zu AC-05.1 sind erfasst: Arbeit 120 Minuten, Freizeit 90 Minuten. | Ich öffne die Übersicht dieser Woche. | Je Kategorie wird angezeigt: Lernen 135, Arbeit 120, Freizeit 90, Sonstiges 0 Minuten. |
| AC-05.3 | Es gibt einen Lerneintrag am Sonntag 15.11.2026 (30 Minuten) und einen am Montag 16.11.2026 (40 Minuten). | Ich öffne die Übersicht der Woche 09.–15.11. und danach die der Woche 16.–22.11. | Die erste Woche zählt nur die 30 Minuten, die zweite nur die 40 Minuten. |
| AC-05.4 | In einer Woche gibt es keine Einträge. | Ich öffne die Übersicht dieser Woche. | Alle Summen sind 0. Es tritt kein Fehler auf. |
| AC-05.5 | Die Übersicht der aktuellen Woche zeigt Mathematik 75 Minuten. | Ich trage für heute 20 Minuten Mathematik ein. | Die Übersicht zeigt ohne Neustart Mathematik 95 Minuten. |
| AC-05.6 | – | Ich wechsle zu der Woche, die den 31.12.2026 enthält. | Angezeigt wird KW 53 mit dem Datumsbereich 28.12.2026–03.01.2027. |
| AC-05.7 | Die Übersicht zeigt KW 53 (28.12.2026–03.01.2027). | Ich wechsle zur nächsten Woche und danach zwei Wochen zurück. | Zuerst wird KW 1 (04.–10.01.2027) angezeigt, danach KW 52 (21.–27.12.2026). |
| AC-05.8 | In der Beispielwoche wurden nacheinander eingetragen: 12.11. Lernen Mathematik 30 Minuten, 10.11. Arbeit 60 Minuten, 12.11. Freizeit 45 Minuten. | Ich öffne die Übersicht dieser Woche. | Die Liste zeigt in dieser Reihenfolge: 10.11. Arbeit 60 Minuten; 12.11. Lernen Mathematik 30 Minuten; 12.11. Freizeit 45 Minuten. |

## REQ-06 Daten dauerhaft speichern

**Story:** Als Lernende möchte ich, dass meine Module, Einträge und Wochenziele nach dem
Schließen erhalten bleiben, um die App über mehrere Wochen nutzen zu können.

**Priorität:** Must, Rang 4 – ohne Speicherung ist kein Wochenvergleich möglich. G-01
möchte, dass seine Daten nicht verloren gehen (F12); auch G-02 nennt den Speicherort
wichtig (F12).

*Ergänzt am 04.12.2026:* REQ-06 ist eine Eigenschaft des Systems und keine eigene
Bedienhandlung; sie hat deshalb keine Vorbedingung. **Nachbedingung:** Nach jedem
erfolgreichen Speichern, Ändern oder Löschen und einem Neustart sind die Daten unverändert
vorhanden. Die Daten liegen nur lokal auf dem Rechner; die App braucht keine
Netzwerkverbindung. *Die Offline-Nutzung war bisher als NFR-03 geführt; sie beschreibt
Systemverhalten und ist deshalb seit dem 04.12.2026 Teil von REQ-06 (REQ-06.3, AC-06.5).*

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-06.1 | Das System muss jede gespeicherte Änderung an Modulen, Einträgen und Wochenzielen sofort dauerhaft speichern. | AC-06.1, AC-06.3, AC-06.4 |
| REQ-06.2 | Das System muss beim ersten Start ohne gespeicherte Daten fehlerfrei mit leeren Listen starten. | AC-06.2 |
| REQ-06.3 | Das System muss ohne Netzwerkverbindung vollständig nutzbar sein und alle Daten lokal speichern. | AC-06.5 |

| ID | Angenommen | Wenn | Dann |
|---|---|---|---|
| AC-06.1 | Es gibt 2 Module, 3 Einträge sowie die Wochenziele 20 Stunden für KW 48 und 30 Stunden für KW 50. | Ich schließe die App normal und starte sie neu. | Module, Einträge und beide Wochenziele sind unverändert vorhanden. |
| AC-06.2 | Die App wurde noch nie benutzt, es gibt keine gespeicherten Daten. | Ich starte die App. | Die App startet ohne Fehler mit leeren Listen. |
| AC-06.3 | Ich habe einen Eintrag gelöscht. | Ich schließe die App normal und starte sie neu. | Der gelöschte Eintrag ist weiterhin nicht vorhanden. |
| AC-06.4 | Ich habe das Wochenziel von KW 49 gelöscht. | Ich schließe die App normal und starte sie neu. | Für KW 49 ist weiterhin kein Wochenziel festgelegt. |
| AC-06.5 | Die Netzwerkverbindung des Rechners ist deaktiviert. Das Modul „Mathematik“ existiert. | Ich starte die App, trage für heute 30 Minuten Lernen im Modul Mathematik ein und öffne die Übersicht der aktuellen Woche. | Die App startet ohne Fehlermeldung, der Eintrag wird gespeichert und erscheint in der Übersicht. |

## REQ-07 Eintrag löschen

**Story:** Als Lernende möchte ich einen falschen Eintrag löschen, um Tippfehler aus
meinen Summen zu entfernen.

**Priorität:** Must, Rang 7 – Einträge können nicht bearbeitet werden (E6). Löschen ist
deshalb der einzige Weg, einen falschen Eintrag zu korrigieren. In den Gesprächen wurde
das Korrigieren von Einträgen nicht angesprochen; deshalb der letzte Rang.

**Regeln:** Löschen nur nach Bestätigung. Kein Bearbeiten (E6).

**Vorbedingung:** Die angezeigte Woche enthält den Eintrag.

**Nachbedingungen:** Erfolg: Der Eintrag ist gelöscht; Liste, Summen und Zielvergleich sind
aktualisiert. Abbruch der Bestätigung: Alle Einträge und Summen sind unverändert.

| ID | Teilanforderung | AC |
|---|---|---|
| REQ-07.1 | Das System muss einen ausgewählten Eintrag erst nach bestätigter Sicherheitsabfrage löschen. | AC-07.1, AC-07.2 |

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
*Ergänzt am 04.12.2026:* Datum mit dem heutigen Tag vorbelegen.

Außerhalb des MVP liegen außerdem diese Themen aus den Gesprächen. Sie sind keine
Anforderungen an den Lernzeit-Tracker:

| Nr. | Thema | Herkunft | Entscheidung |
|---|---|---|---|
| V-2 | Lernstoffplanung, Aufgaben abhaken und Lernstoffhistorie | G-02 beschreibt Fortschritt als erledigten Lernstoff (F9, weitere Punkte). Die App erfasst Zeit, keinen Lernstoff. | Won't, 03.12.2026 |
| V-3 | Ernährung und Gewicht | G-01 nennt sie als weitere Themen (F7). Das sind keine Zeiterfassungsdaten. | Won't, 03.12.2026 |

## Stand und offene Aufgaben

*Die Absätze bis zum 04.12.2026 in diesem Abschnitt sind historisch und bleiben
inhaltlich unverändert. Der aktuelle Stand steht im Absatz vom 06.12.2026, ergänzt durch
den Quellenabgleich vom 08.12.2026.*

*Historisch:* Die Gespräche G-01 und G-02 sind geführt und für Wochenziel, Kalenderwoche und
Wochenwechsel ausgewertet (E9 bis E11). Die bisherigen Annahmen und offenen Fragen sind
entschieden (E10 bis E17). ~~Offen sind die übrigen Ergebnisse der Gespräche, die
Use-Case-Vorlagen und die Prioritäten der Qualitätsanforderungen.~~

*Historisch – aktualisiert am 03.12.2026:* Die Ergebnisse der Gespräche zu den funktionalen
Anforderungen sind eingearbeitet: E9 bis E12, Priorisierung, V-1 bis V-3 und die
Konfliktanalyse. Offen sind die Use-Case-Vorlagen und die Prioritäten der
Qualitätsanforderungen. Dabei sind die Hinweise aus den Gesprächen zu Qualitätsanforderungen
zu berücksichtigen, z. B. Eintragen mit wenig Aufwand direkt nach dem Lernen (G-02 F3–F5).

*Historisch – aktualisiert am 04.12.2026:* Nach dem Professorenfeedback sind die Stories in
Teilanforderungen unterteilt und um Vor- und Nachbedingungen, Eingaberegeln mit
Äquivalenzklassen und Grenzwerten sowie E18 bis E23 ergänzt. Die Offline-Nutzung (bisher
NFR-03) ist in REQ-06 aufgenommen; NFR-03 wird im nächsten Schritt aus den
Qualitätsanforderungen entfernt. Offen sind weiterhin die
Use-Case-Vorlagen und die Prioritäten der Qualitätsanforderungen.

*Aktueller Stand (06.12.2026, #10):* Die beiden am 04.12.2026 noch offenen Punkte sind
erledigt:

- **Use-Case-Vorlagen (#12):** [use-cases.md](use-cases.md) beschreibt UC-01 bis UC-08
  nach der Kursbuchvorlage. Jede Teilanforderung mit einer Bedienhandlung ist dort im
  Abschnitt [Abdeckung der Anforderungen](use-cases.md#abdeckung-der-anforderungen) einem
  Use Case zugeordnet; REQ-06 ist eine Systemeigenschaft ohne Use Case.
- **Qualitätsanforderungen (#13):** [qualitaetsanforderungen.md](qualitaetsanforderungen.md)
  enthält NFR-01, NFR-02, NFR-04 und NFR-05 mit Priorität und Begründung. NFR-03 ist dort
  entfernt; die Offline-Nutzung ist REQ-06.3 mit AC-06.5, und die Nummer NFR-03 wird nicht
  neu vergeben.

Offene Annahmen und offene fachliche Fragen gibt es derzeit nicht (siehe oben). Der Stand
der Umsetzung und der Tests je Akzeptanzkriterium steht nicht hier, sondern in der
[Traceability-Matrix](../traceability.md). ~~Eine dokumentierte Prüfung dieses Dokuments
gegen die Quellen (Gespräche G-01 und G-02, Professorenfeedback vom 04.12.2026) liegt
noch nicht vor.~~ *Erledigt am 08.12.2026, siehe Quellenabgleich.*

### Quellenabgleich (08.12.2026, #10)

Erstellt mit KI-Unterstützung (Claude Code, siehe [KI-Nutzung](../ki-nutzung.md)).
Abgeglichen wurden dieses Dokument, [stakeholder.md](stakeholder.md) und
[mindestumfang.md](mindestumfang.md) mit den Quellen, die tatsächlich zugänglich waren.

| Quelle | Art | Zugang beim Abgleich |
|---|---|---|
| G-01, Sprachaufnahme vom 20.11.2026 und Transkript | Original | nicht verfügbar, nicht geprüft |
| G-01, zusätzliches Gespräch zu F6a | Original | nicht vorhanden; Datum und Umstände nicht dokumentiert |
| [Protokoll G-01](erhebung/interview-G-01.md) | sinngemäße Zusammenfassung mit Auswertung | geprüft |
| [Protokoll G-02](erhebung/interview-G-02.md) | sinngemäße Zusammenfassung mit Auswertung; einzige Aufzeichnung, weil das Telefoninterview nicht aufgezeichnet wurde | geprüft |
| Professorenfeedback vom 04.12.2026 | mündliches Feedback | Aufnahme, Transkript oder eigene Mitschrift nicht im Repository; nur die Verweise in diesem Dokument, in [qualitaetsanforderungen.md](qualitaetsanforderungen.md) und in [ADR-001](../architecture/adr-001-technologiewahl.md) sowie die KI-Zusammenfassung in der nächsten Zeile |
| `Etappe1_Professorenfeedback_Auswertung.md` (nicht im Repository) | KI-generierte Zusammenfassung des Professorenfeedbacks; **kein Original** | verwendet; ihre Aussagen konnten nicht am Original überprüft werden |
| Aufgabenstellung WS 2026/27 | Original (PDF, nicht im Repository) | geprüft, Abschnitt 3.1 (S. 2) |

| Festlegung | Quelle | Art der Festlegung |
|---|---|---|
| E1 bis E8 | vor den Gesprächen getroffen | eigene Entscheidungen |
| E9 | G-01 F2 | Gesprächsaussage als Begründung; die Regel ist meine Entscheidung |
| E10 (vorher A1) | G-01 F11; G-02 F11 nennt keinen festen Wochenbeginn | eigene Festlegung, die G-01 entspricht und G-02 nicht widerspricht |
| E11 (vorher A7) | G-01 F10, G-02 F10 | eigene Lösung; künftige Wochen folgen aus E9, nicht aus den Gesprächen |
| E12 (vorher A2) | G-01 F6, F6a; G-02 F6, F6a | Die Gespräche belegen nur ganze Minuten bzw. Viertelstunden und 15 bis 60 Minuten; die Grenzen 1 und 1440 sind meine Entscheidung |
| E13 bis E17 (vorher A3 bis A5, OF-1, OF-2) | keine Gesprächsaussage | eigene Entscheidungen |
| E18 bis E23, Teilanforderungen, Vor- und Nachbedingungen, Eingaberegeln | Anlass: Professorenfeedback vom 04.12.2026 (Original nicht zugänglich) | Inhalt der Regeln ist meine Entscheidung |
| REQ-06.3 Offline-Nutzung (vorher NFR-03) | Professorenfeedback vom 04.12.2026 (Original nicht zugänglich) | Einordnung als funktionale Anforderung |
| REQ-06 dauerhaft speichern | G-01 F12; G-02 F12 nennt den Speicherort wichtig | Gesprächsaussage als Begründung |
| V-1, V-2, V-3 | G-01 F9; G-02 F9 und weitere Punkte; G-01 F7 | eigene Umfangsentscheidungen |

**Ergebnis:** Zwischen den Protokollen und den Anforderungen wurde kein fachlicher
Widerspruch gefunden. Korrigiert wurden nur veraltete Verweise in stakeholder.md und
mindestumfang.md. **Grenzen:** Geprüft wurde gegen die Protokolle, nicht gegen die
Originale von G-01. Aussagen des Professors konnten nicht gegen ein Original geprüft
werden; belegt ist nur, dass die genannten Änderungen nach dem Feedback vorgenommen wurden.
