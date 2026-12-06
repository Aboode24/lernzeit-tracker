# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

### Required documents

Read the ones relevant to the topic:

- **Requirements** (`docs/requirements/`):
  - `anforderungen.md`: requirements (REQ-xx), acceptance criteria (AC-xx.y), decisions (E*) and open assumptions (A*)
  - `use-cases.md`
  - `qualitaetsanforderungen.md`
- **Architecture** (`docs/architecture/`):
  - `uebersicht.md`
  - ADRs named `adr-NNN-<slug>.md` (currently `adr-001-technologiewahl.md`, `adr-002-schichtenarchitektur.md`, `adr-003-datenspeicherung.md`, `adr-004-verfeinerung-der-schichten.md`). Read the ADRs that touch the area you're about to work in. New ADRs go into the same folder with the same naming scheme (next: `adr-005-...`). This repo does **not** use `docs/adr/`.
- **Design** (`docs/design/`):
  - `schnittstellen.md`: public functions of all modules with types, exceptions and REQ mapping
  - `klassendiagramm.md`: UML class diagram after ADR-004; only the module management is implemented so far (#49), everything else is planned (source: `diagramme_erzeugen.py`; replaced `moduldiagramm.md` on 05.12.2026)
  - `datenmodell.md`: SQLite tables, columns, constraints, ER diagram and which rules SQLite or the Python code checks
  - `ablauf-uc-01.md` and `ablauf-uc-02.md`: sequence diagrams using the functions from `schnittstellen.md`
  - `entwurfsprinzipien.md`: design principles and the three-layer pattern, with code references
- **Coding standard** (`docs/coding-standard.md`): PEP 8 based rules for `src/` and `tests/`; follow it when writing code

If a required document is missing, or a reference in it points to a file that doesn't exist, **tell the user explicitly** before continuing. Name the missing path and what it affects. Don't create or rewrite the document without the user's consent (see the project rules in `CLAUDE.md`).

### Optional

- **`GLOSSARY.md`** at the repo root. If it doesn't exist, **proceed silently**. Don't flag its absence and don't suggest creating it upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates it lazily when terms actually get resolved, and only after the user consents.

## File structure

Single-context repo:

```
/
├── .gitignore
├── GLOSSARY.md (optional)
├── src/                      (layout after ADR-004; since #49 only module management)
│   ├── __init__.py
│   ├── datenobjekte.py       (dataclass Modul)
│   ├── logik/
│   │   ├── __init__.py
│   │   └── module.py         (ModulService, modulname_pruefen)
│   └── speicherung/
│       ├── __init__.py
│       ├── datenbank.py      (tabellen_anlegen; only table modul so far)
│       └── modul_repository.py (ModulRepository)
├── tests/
│   ├── __init__.py
│   ├── test_architektur.py   (TC-I-ARC-01, NFR-05 import rules)
│   └── test_module.py
└── docs/
    ├── architecture/
    │   ├── adr-001-technologiewahl.md
    │   ├── adr-002-schichtenarchitektur.md
    │   ├── adr-003-datenspeicherung.md
    │   ├── uebersicht.md
    │   └── verteilung.md
    ├── design/
    │   ├── schnittstellen.md
    │   ├── klassendiagramm.md
    │   ├── datenmodell.md
    │   ├── ablauf-uc-01.md
    │   ├── ablauf-uc-02.md
    │   └── entwurfsprinzipien.md
    ├── coding-standard.md
    └── requirements/
        └── anforderungen.md
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-002 (Schichtenarchitektur), but worth reopening because…_
