# Lernzeit-Tracker

Einzelprojekt im Modul Software Engineering (HS Flensburg, WS 2026/27).

Der Lernzeit-Tracker hilft Studierenden, ihre Lernzeiten pro Modul zu erfassen
und ihren Fortschritt beim Wochenlernziel zu sehen.

## Stand

**12.11.2026 – Projektstart.** Es gibt noch keinen Programmcode.
Vorhanden sind die Produktvision und der Mindestumfang als Entwurf.

**18.11.2026 – Anforderungen in Arbeit.** Die funktionalen Anforderungen
und der Entwurf zu den Stakeholdern liegen vor. Zwei Nutzergespräche
sind geplant. Interviewleitfaden und Protokollvorlage sind vorbereitet.

**24.11.2026 – Technischer Entwurf dokumentiert.** Die beiden Nutzergespräche
vom 20.11.2026 sind ausgewertet. Die Architekturentscheidungen, das Datenmodell
und die Abläufe für das Eintragen einer Aktivität und die Wochenübersicht sind
dokumentiert.

**03.12.2026 – Anforderungen überarbeitet, Modulverwaltung teilweise umgesetzt.**

- Die Anforderungen REQ-01 bis REQ-07 mit 56 Akzeptanzkriterien sind nach den
  Nutzergesprächen überarbeitet. Die früheren Annahmen sind entschieden (E10 bis E17).
  Für jede Kalenderwoche kann optional ein eigenes Wochenziel festgelegt werden (E9). Priorisierung, Vergleich der
  beiden Gespräche, Grenzen der Erhebung und ein Glossar sind dokumentiert
  ([anforderungen.md](docs/requirements/anforderungen.md),
  [stakeholder.md](docs/requirements/stakeholder.md)).
- Programmcode gibt es bisher nur für einen Teil der Modulverwaltung (REQ-01) in `src/`:
  Modulnamen prüfen, Module anlegen, umbenennen und laden sowie doppelte Namen ablehnen,
  mit Speicherung in SQLite. Eine Oberfläche gibt es noch nicht, und die Längengrenze für
  Modulnamen (E14) ist noch nicht umgesetzt. REQ-02 bis REQ-07 sind noch nicht
  implementiert.
- In `tests/` gibt es acht automatisierte Tests (drei Unit- und fünf Integrationstests).
  Sie bestanden zuletzt am 03.12.2026 unter Python 3.9
  ([Testläufe](docs/testing/testlaeufe.md)). REQ-01 ist damit noch nicht vollständig
  nachgewiesen.
- Der Detailentwurf ist vervollständigt: Datenmodell mit SQLite-Tabellen und
  ER-Diagramm, Sequenzdiagramme zu UC-01 und UC-02 mit den geplanten Funktionen,
  Entwurfsprinzipien, Zuordnung zu den 4+1-Sichten und ein Coding-Standard. Ein Linter
  ist noch nicht eingerichtet.
- *Ergänzt am 03.12.2026:* Der Linter Ruff ist eingerichtet (`ruff.toml`). Der erste
  Ruff-Lauf hat fünf Formatierungsbefunde gemeldet
  ([Testläufe](docs/testing/testlaeufe.md#statische-prüfung-mit-ruff)). Der vorhandene
  Code ist nach dem Coding-Standard überarbeitet (Kopfkommentare, Docstrings,
  Typangaben). Danach meldet Ruff keine Befunde mehr, und alle acht Tests bestehen
  weiterhin (lokale Prüfung auf meinem PC vor dem Commit).

## Technischer Entwurf

Der Lernzeit-Tracker ist als lokale Windows-App für Studierende geplant.
Für die Oberfläche ist Python mit Tkinter vorgesehen. Module, Aktivitäten
und die Wochenziele werden lokal in SQLite gespeichert.

- [Architekturübersicht, Komponentendiagramm und geplante Python-Module](docs/architecture/uebersicht.md)
- [Verteilungsdiagramm](docs/architecture/verteilung.md)
- [Schnittstellenentwurf](docs/design/schnittstellen.md)
- [UML-Moduldiagramm](docs/design/moduldiagramm.md)
- [Datenmodell](docs/design/datenmodell.md)
- [Ablauf beim Eintragen einer Aktivität](docs/design/ablauf-uc-01.md)
- [Ablauf beim Anzeigen der Wochenübersicht](docs/design/ablauf-uc-02.md)
- [Entwurfsprinzipien und Muster](docs/design/entwurfsprinzipien.md)
- [Coding-Standard](docs/coding-standard.md)

## Dokumente

| Datei | Inhalt |
|---|---|
| [docs/requirements/vision.md](docs/requirements/vision.md) | Produktvision |
| [docs/requirements/mindestumfang.md](docs/requirements/mindestumfang.md) | Mindestumfang der ersten Version |
| [docs/ki-nutzung.md](docs/ki-nutzung.md) | Offenlegung der KI-Unterstützung |
| [CHANGELOG.md](CHANGELOG.md) | Änderungen je Release |

## Installation, Start, Bedienung

Folgt, sobald lauffähiger Code existiert.

## Entwicklung: Tests und Codeprüfung

Die Befehle werden im Projektordner mit Python 3.9 ausgeführt.

Automatisierte Tests:

```powershell
py -3.9 -m unittest discover -s tests -t . -v
```

Codeprüfung mit dem Linter Ruff ([Coding-Standard](docs/coding-standard.md)):

```powershell
py -3.9 -m pip install ruff==0.17.6
py -3.9 -m ruff check src tests
```

Ruff ist nur ein Werkzeug für die Entwicklung. Zum Ausführen der Anwendung wird es nicht
gebraucht. Die Einstellungen stehen in `ruff.toml`.

