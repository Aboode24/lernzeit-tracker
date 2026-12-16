# Projektreflexion – Lernzeit-Tracker

Stand: 16.12.2026

*Hinweis zur Entstehung:* Die persönlichen Erfahrungen, Bewertungen und Erkenntnisse in dieser Reflexion stammen von mir. ChatGPT hat mich bei der sprachlichen Formulierung und Strukturierung unterstützt. Claude Code hat den Text inhaltlich unverändert übernommen, die Verweise auf die Projektdokumente ergänzt und die sachlichen Angaben mit der Dokumentation und der Git-Historie abgeglichen (#32, siehe [KI-Nutzung](ki-nutzung.md)).

Belege zum Projektverlauf: [CHANGELOG](../CHANGELOG.md), [Testläufe](testing/testlaeufe.md), [Testbericht](testing/testbericht.md), [Traceability-Matrix](traceability.md).

## 1. Projektverlauf

Im Rahmen des Moduls Software Engineering habe ich den Lernzeit-Tracker entwickelt, eine Desktop-Anwendung zur Erfassung und Auswertung von Lernzeiten und weiteren Aktivitäten. Das Ziel war es, nicht nur eine funktionierende Anwendung zu erstellen, sondern auch den gesamten Softwareentwicklungsprozess von der Anforderungsanalyse über die Architektur und Implementierung bis zur Qualitätssicherung nachvollziehbar zu gestalten.

Das Projekt begann im November 2026 mit der Definition der Projektvision, der Anforderungen und der Zielgruppe. Anschließend führte ich Nutzergespräche durch, konkretisierte die Anforderungen und entwickelte die Architektur weiter. Im Dezember lag der Schwerpunkt auf der testgetriebenen Implementierung, der Gestaltung der Benutzeroberfläche, den Abnahmetests und der abschließenden Dokumentation.

## 2. Was lief gut?

Besonders gut funktionierte die konsequente Test-First-Entwicklung anhand klar definierter [Akzeptanzkriterien](requirements/anforderungen.md). Dadurch konnte ich für jede Anforderung überprüfen, ob die erwartete Funktion tatsächlich umgesetzt wurde. Die Anzahl der automatisierten Tests stieg im Projektverlauf von zunächst acht auf insgesamt 213. Am Ende bestanden alle 213 [automatisierten Tests](testing/testlaeufe.md) sowie alle 65 von mir durchgeführten persönlichen [Abnahmetests](testing/akzeptanztests.md). Auch die vier gültigen [Qualitätsanforderungen](requirements/qualitaetsanforderungen.md) wurden erfolgreich überprüft. Die vollständige [Anweisungs- und Zweigüberdeckung](testing/testbericht.md#5-überdeckung) der Logik und Speicherung zeigt zudem, dass diese Bereiche systematisch getestet wurden.

Eine weitere Stärke war die klare Schichtenarchitektur. Insbesondere durch [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) wurden die Programmlogik, die Speicherung und die Benutzeroberfläche sauber voneinander getrennt. Dadurch konnte beispielsweise die Benutzeroberfläche im Rahmen von Issue #74 überarbeitet werden, ohne Änderungen an der fachlichen Programmlogik vornehmen zu müssen. Die Architektur hat mir gezeigt, welchen praktischen Nutzen eine klare Trennung von Verantwortlichkeiten hat.

Auch die strukturierte Zusammenarbeit mit KI hat gut funktioniert. Zu Beginn der Vorlesung wurde eine strukturierte System-Prompt-Vorlage im Zusammenhang mit dem Buch Make It Stick von Brown, Roediger und McDaniel vorgestellt. Die darin verwendeten Prinzipien, beispielsweise klare Rollen, Grundregeln, Eingabevorgaben, Ausgabeformate und Prüfregeln, habe ich auf meine Projektarbeit übertragen.

Mit der Datei [CLAUDE.md](../CLAUDE.md), klar formulierten Aufgaben und verbindlichen Freigabeschritten konnte ich die KI-Unterstützung gezielt einsetzen und ihre Ergebnisse systematisch kontrollieren.

## 3. Herausforderungen und eigene Fehler

Eine der größten Herausforderungen war der frühe Technologiewechsel von C#/WPF zu Python/Tkinter. Dadurch mussten bereits getroffene technische Entscheidungen und Teile der Dokumentation überarbeitet werden. Ein eigener Fehler war, dass im [Stakeholder-Dokument](requirements/stakeholder.md) unter STK-04 zunächst weiterhin C#/WPF genannt wurde. Dies zeigte mir, wie wichtig es ist, bei technischen Änderungen auch alle abhängigen Dokumente zu berücksichtigen.

Eine weitere Herausforderung entstand durch das Professorenfeedback vom 04.12.2026. Die Anforderungen mussten genauer unterteilt und Teile der Architektur, des Coding-Standards und der Testplanung überarbeitet werden. Obwohl dies unter dem engen Zeitplan zusätzlichen Aufwand verursachte, verbesserte es die Struktur und Nachvollziehbarkeit des Projekts.

Ein wesentlicher organisatorischer Fehler war außerdem, dass ich zu Beginn nicht konsequent mit GitHub-Issues gearbeitet habe. Ich wollte möglichst schnell erste Ergebnisse sehen. Deshalb entstanden unter anderem die Pull Requests #5 bis #7 ohne zugehöriges Issue.

Am 28.11.2026 erkannte ich, dass mir dadurch der Überblick über offene Aufgaben und deren Zuordnung zu den Anforderungen fehlte. Daraufhin legte ich nachträglich 27 Issues sowie Labels und Meilensteine an. Seit dieser Umstellung wurden die weiteren Pull Requests systematisch den jeweiligen Issues zugeordnet. Dies verbesserte die Projektorganisation erheblich.

## 4. Was würde ich anders machen?

Bei einem zukünftigen Projekt würde ich bereits zu Beginn eine vollständige Projektorganisation mit GitHub-Issues, Meilensteinen, Akzeptanzkriterien und verbindlichen Arbeitsregeln einrichten. Dadurch könnte ich den Fortschritt von Anfang an besser verfolgen und nachträgliche organisatorische Arbeiten vermeiden.

Außerdem würde ich die [Systemtests ST-01 bis ST-10](testing/testkonzept.md#7-system--und-abnahmetests-manuell) als eigenständige Testabläufe durchführen und protokollieren. Im aktuellen Projekt wurden ihre enthaltenen Akzeptanzkriterien durch die Abnahmetests geprüft, jedoch nicht als separate Systemtestabläufe dokumentiert.

Auch die Gestaltung der Benutzeroberfläche und die Überprüfung der [Installationsanleitung](../README.md#installation-unter-windows) durch eine fremde Person würde ich früher einplanen. Dadurch wäre ausreichend Zeit vorhanden, um mögliche Bedienungsprobleme zu erkennen und zu korrigieren.

## 5. Welche Artefakte haben mir am meisten geholfen und warum?

Die [Anforderungen mit ihren Akzeptanzkriterien](requirements/anforderungen.md) und das [Testkonzept](testing/testkonzept.md) waren besonders hilfreich. Sie legten fest, welche Funktionen umgesetzt werden mussten und anhand welcher Kriterien ich ihre korrekte Umsetzung überprüfen konnte. Dadurch wurde der Projektfortschritt messbar.

Auch [ADR-004](architecture/adr-004-verfeinerung-der-schichten.md) und die Datei [CLAUDE.md](../CLAUDE.md) hatten einen großen praktischen Nutzen. ADR-004 stellte die klare Trennung der Architekturschichten sicher. Die Datei CLAUDE.md definierte dagegen verbindliche Regeln für die Zusammenarbeit mit Claude Code, beispielsweise die testgetriebene Umsetzung, die Dokumentation und die Freigabe von Änderungen.

Die [Traceability-Matrix](traceability.md) half mir insbesondere in der Abschlussphase. Durch sie konnte ich nachvollziehen, welche Anforderungen durch Architekturentscheidungen, Entwurfsdokumente, Programmcode und Testfälle abgedeckt waren. Sie erleichterte außerdem das Erkennen fehlender Nachweise.

## 6. Einsatz von KI und eigene Verantwortung

ChatGPT unterstützte mich hauptsächlich bei der Projektplanung, der Formulierung von Arbeitsaufträgen und der Gegenprüfung von Ergebnissen. Claude und später Claude Code unterstützten mich stärker bei der technischen Dokumentation, der Implementierung und den automatisierten Tests.

Trotz dieser Unterstützung waren eigene Prüfungen unverzichtbar. Die Nutzergespräche, die 65 persönlichen Abnahmetests und meine persönlichen Prüfungen im Rahmen der Qualitätsmessungen führte ich selbst durch.

Bei der Überarbeitung der Benutzeroberfläche entdeckte ich beispielsweise einen [Fehler im Fortschrittsbalken](testing/testbericht.md#9-gefundene-fehler-und-befunde), den Claude Code zunächst übersehen hatte. Außerdem musste ich eine verfrühte Fertigmeldung im CHANGELOG korrigieren und darauf achten, dass keine unbelegten Aussagen in die Dokumentation aufgenommen wurden.

Diese Erfahrungen haben mir gezeigt, dass KI die Umsetzung erheblich beschleunigen kann, aber keine eigenständige fachliche Kontrolle ersetzt. Ein vollständiges persönliches Code-Review ist im Projekt nicht dokumentiert. Die KI-Nutzung und ihre Grenzen sind in [docs/ki-nutzung.md](ki-nutzung.md) ausführlicher festgehalten.

## 7. Erkenntnisse für zukünftige Projekte

Aus dem Projekt nehme ich insbesondere mit, dass eine gute Projektorganisation und klare Akzeptanzkriterien langfristig Zeit sparen. Eine nachvollziehbare Architektur erleichtert spätere Änderungen, während systematische Tests die Qualität der Software überprüfbar machen.

Bei zukünftigen Projekten möchte ich diese Methoden von Anfang an konsequent anwenden. Gleichzeitig möchte ich weiterhin strukturierte KI-Unterstützung nutzen, jedoch immer in Verbindung mit eigenen Entscheidungen, persönlichen Prüfungen und klaren Freigaberegeln. Ebenso wichtig ist für mich, Fehler und offene Punkte ehrlich zu dokumentieren, statt einen nicht belegten Projektfortschritt zu behaupten.
