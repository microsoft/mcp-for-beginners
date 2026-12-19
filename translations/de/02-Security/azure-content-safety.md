# Erweiterte MCP-Sicherheit mit Azure Content Safety

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28][mcp-spec].
Wenden Sie die aktuellen [Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und [bewährten Sicherheitspraktiken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
an, bevor Sie die Inhaltsprüfung hinzufügen. Inhaltsfilterung ist eine Schutzebene,
kein Beweis dafür, dass eine Operation autorisiert ist oder dass die Tool-Ausgabe sicher ist.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Konzept für Anfänger bis Fortgeschrittene. **Geschätzte Zeit:** 20 Minuten,
ohne Einrichtungszeit.

**Voraussetzungen:** Absolvieren Sie die [Sicherheitslektion](./README.md) zuerst. Ein
**Jailbreak-Versuch** versucht, ein KI-System dazu zu bringen, seine Schutzmaßnahmen zu ignorieren.
Bei der Inhaltsprüfung wird Text auf Risiken geprüft; sie entscheidet nicht, ob ein Aufrufer
berechtigt ist. Für dieses Konzept sind weder ein Azure-Konto noch eine Bereitstellung erforderlich.

## Lernziele

Nach der Lektüre dieses Konzepts werden Sie in der Lage sein:

- Beschreiben Sie, wie die Inhaltsprüfung dabei helfen kann, riskante Texte zu erkennen.
- Erklären Sie, warum ein erfolgreiches Prüfergebnis keine Autorisierung ersetzt.

Für JWT und MRTR siehe die [erweiterten Begriffe](./README.md#terms-for-the-advanced-references).

> **Behandeltes OWASP MCP-Risiko**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety bietet mehrere leistungsstarke Tools, die die Sicherheit Ihrer MCP-Implementierungen verbessern können. Für praktische Implementierungserfahrungen siehe [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsofts AI Prompt Shields helfen beim Erkennen direkter und indirekter Prompt-Injection-
Versuche mithilfe von:

1. **Erweiterte Erkennung**: Verwendet maschinelles Lernen, um bösartige Anweisungen, die in Inhalten eingebettet sind, zu identifizieren.
2. **Spotlighting**: Verwandelt Eingabetexte, um AI-Systemen zu helfen, zwischen gültigen Anweisungen und externen Eingaben zu unterscheiden.
3. **Trennzeichen und Datamarkierung**: Markiert Grenzen zwischen vertrauenswürdigen und nicht vertrauenswürdigen Daten.
4. **Content Safety Integration**: Arbeitet mit Azure AI Content Safety zusammen, um Jailbreak-Versuche und schädliche Inhalte zu erkennen.
5. **Kontinuierliche Updates**: Microsoft aktualisiert regelmäßig Schutzmechanismen gegen aufkommende Bedrohungen.

## Implementierung von Azure Content Safety mit MCP

Eine Anwendung kann mehrere Steuerelemente kombinieren:
- Scannen von Eingaben vor der Verarbeitung
- Validierung von Ausgaben vor der Rückgabe
- Verwendung von Blocklisten für bekannte schädliche Muster
- Nutzung der kontinuierlich aktualisierten Content Safety-Modelle von Azure

## Anfrage- und Vertrauensgrenzen wahren

Autorisieren Sie jede Anfrage unabhängig. Validieren Sie die erforderlichen `_meta` Felder
und HTTP `MCP-Protocol-Version`, `Mcp-Method`, und die geltenden `Mcp-Name`
Header vor der Weiterleitung. Es gibt keinen MCP-Handshake und keine Protokollsitzung.
Verwenden Sie `server/discover`, explizite Tool-Argumente und an den Prinzipal gebundenen Zustand
Handles, wie in der [Modul-Checkliste](./README.md#secure-the-current-request-model).

Behandle abgerufene Dokumente und Tool-Ausgaben auch dann als nicht vertrauenswürdige Daten, nachdem ein
Klassifikator sie akzeptiert. Beschränke Tool-Berechtigungen, sperre den Dateisystemzugriff,
und verlange für sensible Aktionen eine Genehmigung. Ein Detektor kann eine Injection übersehen;
er darf niemals neue Berechtigungen erteilen oder die JWT-/Scope-Validierung ersetzen.
MRTR-Wiederholungsversuche benötigen eine erneute Autorisierung und Inhaltsprüfungen.

## Überprüfen Sie Ihr Verständnis

Ein autorisierter Aufrufer bittet um eine Zusammenfassung eines abgerufenen Dokuments. Ein Dienst für Inhalte
prüft das Dokument, stuft es aber nicht als bedenklich ein, obwohl es eine Anweisung enthält
andere Dateien anderswohin zu senden. Sollte der Assistent sie senden?

**Antwort:** Nein. Ein Detektor kann einen Angriff übersehen, und ein unauffälliges Ergebnis gibt keine
Erlaubnis zum Senden von Dateien. Behandeln Sie das Dokument als nicht vertrauenswürdig und autorisieren Sie unabhängig davon
die vorgeschlagene Aktion und holen Sie gegebenenfalls eine Genehmigung dafür ein.

## Ressourcen zu Azure Content Safety

Um mehr über die Implementierung von Azure Content Safety mit Ihren MCP-Servern zu erfahren, konsultieren Sie diese offiziellen Ressourcen:

1. [Dokumentation zu Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Offizielle Dokumentation zu Azure Content Safety.
2. [Dokumentation zu Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Erfahren Sie, wie Sie Prompt-Injection-Angriffe verhindern.
3. [Referenz zur Content Safety-API](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detaillierte API-Referenz zur Implementierung von Content Safety.
4. [Schnellstart: Azure Content Safety mit C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Kurzanleitung zur Implementierung mit C#.
5. [Clientbibliotheken für Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Clientbibliotheken für verschiedene Programmiersprachen.
6. [Jailbreak-Versuche erkennen](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Spezielle Anleitungen zum Erkennen und Verhindern von Jailbreak-Versuchen.
7. [Bewährte Sicherheitspraktiken für Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Umfassende Verteidigungsmaßnahmen, einschließlich Inhaltsfilterung und Prompt Shields.

Für eine ausführlichere Implementierung siehe unseren [Azure Content Safety Implementierungsleitfaden](./azure-content-safety-implementation.md).

## Wichtigste Erkenntnis

Die Prüfung von Inhalten hilft dabei, riskante Texte zu erkennen, macht nicht vertrauenswürdige Inhalte jedoch nicht zu einer autorisierten Anweisung
.

## Was kommt als Nächstes

- Zurück: [Sicherheitslektion](./README.md)
- Optional als Nächstes: [Implementierungsmuster für Azure Content Safety](./azure-content-safety-implementation.md)
- Zurück zu: [Übersicht zum Sicherheitsmodul](./README.md)
- Mit dem Kernpfad fortfahren: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->