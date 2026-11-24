# Datenmodell des Lernzeit-Trackers

| Tabelle | Felder | Zweck |
|---|---|---|
| Modul | Modul-ID, Name | Speichert die Module, für die Lernzeit erfasst wird. |
| Aktivität | Aktivitäts-ID, Datum, Dauer in Minuten, Kategorie, Modul-ID (optional) | Speichert einen einzelnen Zeiteintrag. |
| Wochenziel | Ziel-ID, Ziel in Minuten | Speichert das aktuell festgelegte Wochenlernziel. |

## Beziehungen und Regeln

- Zu einem Modul können mehrere Lernaktivitäten gehören. Bei der Kategorie
  „Lernen“ muss jede Aktivität auf genau ein vorhandenes Modul verweisen.
- Bei „Arbeit“, „Freizeit“ und „Sonstiges“ bleibt die Modul-ID leer.
- Es gibt höchstens ein Wochenziel. Es gilt für die gesamte Lernzeit
  über alle Module hinweg. Der Wert kann geändert werden.
- Für die Wochenübersicht wählt die App die Aktivitäten anhand ihres
  Datums aus. Zum Wochenziel zählen nur Einträge der Kategorie „Lernen“.

## Beispiel

Für dieselbe Woche sind 45 Minuten „Lernen“ im Modul Datenbanksysteme
und 30 Minuten „Freizeit“ eingetragen. Beide Aktivitäten erscheinen in
der Wochenübersicht. Bei einem Wochenlernziel von 120 Minuten sind
45 Minuten erreicht und 75 Minuten offen.
