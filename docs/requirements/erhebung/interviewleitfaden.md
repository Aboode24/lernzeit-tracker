# Interviewleitfaden: Nutzergespräche zum Lernzeit-Tracker

**Status:** Entwurf vom 17.11.2026, am selben Tag überarbeitet (F2 neutraler, F6a ergänzt).
~~Noch kein Gespräch geführt.~~

*Ergänzt am 03.12.2026:* Am 20.11.2026 wurden mit diesem Leitfaden die Gespräche G-01 und
G-02 geführt ([Protokoll G-01](interview-G-01.md), [Protokoll G-02](interview-G-02.md)).
Beide Protokolle nennen als verwendete Fassung den Leitfaden vom 17.11.2026 (überarbeitet:
F2, F6a). Bei dieser Aktualisierung wurden Ziele und Fragen nicht verändert. Die in
Abschnitt 2 genannten offenen Annahmen sind inzwischen entschieden: A1 → E10, A2 → E12,
A3 → E13, A5 → E15, A7 → E11 (siehe [anforderungen.md](../anforderungen.md)).

**Bezug:** Kursbuch Kap. 2.7.1 „Elicitation“, Abschnitt „Interviews“ (S. 58–63;
*Seitenangabe am 03.12.2026 korrigiert, vorher S. 25–28*);
Folien Woche 2 „Requirements“, Abschnitt Erhebung.

## 1. Vorbereitung (sechs Schritte nach Kursbuch)

| Schritt | Für dieses Projekt |
|---|---|
| 1. Teilnehmer identifizieren | G-01 und G-02: zwei Studierende (STK-02), siehe [stakeholder.md](../stakeholder.md) |
| 2. Teilnehmer kennenlernen | Studiengang und Semester zu Beginn kurz erfragen; keine Namen notieren |
| 3. Vorarbeiten sichten | [vision.md](../vision.md) und [anforderungen.md](../anforderungen.md) vorher lesen, damit ich weiß, welche Annahmen ich prüfen will |
| 4. Ziele festlegen | siehe Abschnitt 2 |
| 5. Erwartete Ergebnisse festlegen | siehe Abschnitt 3 |
| 6. Leitfaden erstellen | Abschnitt 4 |

**Interviewart:** semi-strukturiert. Der Leitfaden gibt die Themen vor; interessanten
Nebenthemen darf ich folgen. Das Kursbuch empfiehlt diese Art für die Erhebung von
Anforderungen.

**Dauer:** ca. 25–30 Minuten je Gespräch.

## 2. Ziele der Gespräche

1. Verstehen, wie Studierende ihr Lernen vor mehreren Prüfungen organisieren und erfassen.
2. Probleme mit der bisherigen Art der Erfassung sammeln.
3. Die offenen Annahmen A1, A2, A3, A5 und A7 sowie die Entscheidungen E1 bis E3 an echten
   Antworten prüfen.
4. Hinweise auf Qualitätsanforderungen sammeln, zum Beispiel Zeitaufwand beim Eintragen und
   Speicherort der Daten.

## 3. Erwartete Ergebnisse

- Liste von Bedürfnissen und Problemen, je Gesprächspartner getrennt.
- Je geprüfter Annahme: bestätigt, widersprochen oder keine Aussage.
- Kandidaten für neue oder geänderte Anforderungen. **Diese werden nicht automatisch
  übernommen**, sondern von mir entschieden und dokumentiert.

## 4. Leitfaden

### Einleitung (ca. 3 Minuten)

- Ziel erklären: „Ich entwickle im Modul Software Engineering eine kleine App zum Erfassen
  von Lernzeiten. Ich möchte verstehen, wie du dein Lernen organisierst.“
- Begründen, warum die Person gefragt wird: Sie studiert und bereitet sich auf mehrere
  Prüfungen vor.
- Verwendung erklären: Die Antworten werden ohne Namen notiert und als Teil der
  Projektdokumentation im Repository abgelegt, das der Lehrende einsehen kann.
- Teilnahme ist freiwillig; Fragen dürfen übersprungen werden.
- Aufzeichnung nur, wenn die Person ausdrücklich einwilligt.
- Kurz erfragen: Studiengang, Semester.

### Hauptteil (ca. 20 Minuten)

Zuerst offene Fragen, am Ende einige geschlossene Fragen zum Konkretisieren. Meine eigene
App-Idee stelle ich **erst ganz am Ende** vor, damit sie die Antworten nicht lenkt.

| Nr. | Frage | Typ | Prüft |
|---|---|---|---|
| F1 | Wie bereitest du dich vor, wenn mehrere Prüfungen anstehen? | offen | Vision (Problem) |
| F2 | Wie gut weißt du in einer Prüfungsphase, wie viel Zeit du für welches Fach aufgewendet hast? Kannst du ein Beispiel erzählen? | offen | Vision (Problem) |
| F3 | Wie hältst du bisher fest, wie viel du lernst, falls überhaupt? | offen | REQ-02, bisherige Lösungen |
| F4 | Was gefällt dir daran nicht, oder warum machst du es nicht? | offen | Probleme, NFR (Bedienbarkeit) |
| F5 | Wenn du eine Lernzeit festhalten würdest: Wann würdest du sie eintragen, und warum? | offen | A3, REQ-02 |
| F6 | Wie genau müsste die Zeitangabe für dich sein? | offen | A2 |
| F6a | Nachfrage: Was wäre die kürzeste Zeit, die du als eigenen Eintrag festhalten würdest, und was die längste an einem Stück? | offen | A2 (Dauergrenzen) |
| F7 | Welche Tätigkeiten außer Lernen würdest du gern sehen, wenn überhaupt? | offen | E1, E3 (Kategorien) |
| F8 | Setzt du dir Lernziele? Wenn ja, wie sehen sie aus? | offen | REQ-04, E2, A5 |
| F9 | Was müsste eine Wochenübersicht zeigen, damit sie dir etwas nützt? | offen | REQ-05 |
| F10 | Schaust du eher auf die aktuelle Woche oder auch auf frühere Wochen? Warum? | offen | A7 |
| F11 | An welchem Tag beginnt für dich eine Lernwoche? | geschlossen (Montag / Sonntag / anderer Tag) | A1 |
| F12 | Wo sollen solche Daten für dich gespeichert sein, und warum? | offen | REQ-06, NFR (Datenschutz) |

Bei F6a nenne ich **keine Zahlen** vor, damit die Antwort nicht in Richtung meiner
Annahme A2 gelenkt wird. Die Dauergrenzen bleiben offen, bis ich entschieden habe.

**Nachfragen** bei kurzen Antworten: „Kannst du ein Beispiel nennen?“, „Was meinst du mit …?“

**Vermeiden:** Suggestivfragen, die eine Antwort nahelegen. Beispiel, wie ich *nicht* frage:
„Ein Wochenziel wäre doch hilfreich, oder?“

### Vorstellung der Idee (ca. 3 Minuten)

- Mindestumfang kurz beschreiben (Module, Einträge, Wochenziel, Wochenübersicht).
- Fragen: „Was davon würdest du nutzen? Was fehlt dir? Was brauchst du nicht?“

### Abschluss (ca. 2 Minuten)

- „Gibt es etwas, das ich nicht gefragt habe, das dir aber wichtig ist?“
- **Member Checking:** meine Zusammenfassung der wichtigsten Punkte vorlesen und bestätigen
  oder korrigieren lassen.
- Dank; fragen, ob die Person später einen Prototyp kurz ansehen würde.

## 5. Hinweise zur Durchführung

- **Allein statt zu zweit:** Das Kursbuch empfiehlt zwei Interviewer (einer fragt, einer
  protokolliert). Im Einzelprojekt führe ich die Gespräche allein. Ausgleich: nach jedem
  Themenblock kurz zusammenfassen und notieren; Aufzeichnung nur mit Einwilligung.
- **Aufzeichnungen** (Empfehlung) nicht ins Repository legen. Dort landen nur die
  anonymisierten Notizen in der [Vorlage](interview-vorlage.md).
- **Redeanteil:** Die befragte Person soll am meisten sprechen.
