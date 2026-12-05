# Lernzeit-Tracker

## Projektregeln

Diese Regeln sind verbindlich und gehen den Empfehlungen der Skills vor.

- Das Projekt ist eine benotete Einzelarbeit im Modul Software Engineering an der
  Hochschule Flensburg. Mein Ziel ist die Note 1,0.
- Die offiziellen Professorenvorgaben (Aufgabenstellung) haben Vorrang vor den
  Empfehlungen der Skills.
- Ich möchte selbst programmieren und meinen gesamten Code verstehen.
- Unterstütze mich Schritt für Schritt und erkläre Entscheidungen in einfachem Deutsch.
- Verändere Code, Dokumentation und GitHub-Issues nur nach meiner ausdrücklichen Zustimmung.
- Erstelle keine zusätzlichen Issues, Labels oder Meilensteine ohne meine Zustimmung.
  Die vier Triage-Labels needs-triage, needs-info, ready-for-agent und ready-for-human
  sind für die Einrichtung der Skills genehmigt.
- Keine automatischen Commits, Pushes oder Merges.
- Behalte Python, Tkinter, SQLite und die bestehende Drei-Schichten-Architektur bei
  (`docs/architecture/adr-001-technologiewahl.md`, `adr-002-schichtenarchitektur.md`,
  `adr-003-datenspeicherung.md`, `docs/architecture/uebersicht.md`).
- Arbeite nach dem Test-First-Prinzip, soweit es fachlich sinnvoll ist.
- Verknüpfe Anforderungen, Akzeptanzkriterien, GitHub-Issues, Implementierung und Tests
  nachvollziehbar (IDs REQ-xx und AC-xx.y aus `docs/requirements/anforderungen.md`).
- Erfinde keine Interviewergebnisse, Anforderungen, Testergebnisse oder Professorenaussagen.
- Überprüfe deine eigenen Ergebnisse systematisch auf Fehler, Widersprüche und fehlende
  Anforderungen.
- Weise auf notwendige Ergänzungen in `docs/ki-nutzung.md` hin.
- Vermeide unnötige Erweiterungen und komplexe Lösungen. Beachte den bestehenden
  Projektfahrplan (geplante Meilensteine v0.3 am 05.12., v0.9 am 12.12., v1.0 am 16.12.2026)
  und die Abgabefrist am 18.12.2026.

- Der Programmcode liegt in `src/`, die automatisierten Tests in `tests/`.
  Testbefehl: `py -3.9 -m unittest discover -s tests -t . -v`.
  Linter: `py -3.9 -m ruff check src tests` (Ruff 0.17.6, Einstellungen in `ruff.toml`).
- Laut Professorenvorgabe vom 01.12.2026 entfällt die Änderungsanforderung.
  Sie ist nicht Bestandteil der Bewertung. Git-Evolution und Traceability
  bleiben erforderlich.

## Agent skills

### Issue tracker

Issues liegen in GitHub Issues von Aboode24/lernzeit-tracker (über `gh`). See `docs/agents/issue-tracker.md`.

### Triage labels

Standard-Vokabular mit fünf Rollen (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context; ADRs liegen in `docs/architecture/`, Entwurfsdokumente (Schnittstellen,
Klassendiagramm, Datenmodell, Abläufe, Entwurfsprinzipien) in `docs/design/`, der
Coding-Standard in `docs/coding-standard.md`. See `docs/agents/domain.md`.
