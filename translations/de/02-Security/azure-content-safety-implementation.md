# Implementierung von Azure Content Safety mit MCP

Diese Lektion orientiert sich an der [MCP-Spezifikation 2026-07-28][mcp-spec].
Beachten Sie die aktuellen [Autorisierungsanforderungen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und [offiziellen bewährten Sicherheitspraktiken](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Es beschreibt ein Integrationsmuster, keine ausführbare Azure-SDK-Implementierung.
Mit dem begleitenden lokalen Autorisierungsbeispiel werden keine Azure-Ressourcen bereitgestellt.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Designreferenz für Fortgeschrittene. **Geschätzte Zeit:** 20 Minuten,
ohne Einrichtung.

**Voraussetzungen:** Lesen Sie [Konzepte zur Azure Content Safety](./azure-content-safety.md)
und absolvieren Sie die [Sicherheitslektion](./README.md). **Middleware** ist Code, der
als Teil der Anfrageverarbeitung ausgeführt wird; ein **Klassifikator** analysiert Inhalte auf
potenzielle Risiken. Das Ergebnis eines Klassifikators erteilt keine Autorisierung. Siehe die
[erweiterten Begriffe](./README.md#terms-for-the-advanced-references) für OAuth-
Anfragebegriffe. Diese Seite beschreibt, wo Prüfungen hingehören; sie ist keine ausführbare
Azure SDK-Implementierung. Verwenden Sie den verlinkten Azure-Schnellstart für die Einrichtung des Dienstes.

## Lernziele

Nach der Lektüre dieser Designreferenz kannst du:

- Platzieren Sie die Inhaltsprüfung und Autorisierung in einem Anfragefluss.
- Beschreiben Sie, was zu tun ist, wenn bei einer erforderlichen Prüfung eine Zeitüberschreitung auftritt.

> **Behandeltes OWASP MCP-Risiko**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Um die MCP-Sicherheit gegen Prompt Injection, Tool Poisoning und andere KI-spezifische Schwachstellen zu stärken, wird die Integration von Azure Content Safety dringend empfohlen. Diese Implementierungsanleitung entspricht dem [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integration mit dem MCP-Server

Um Azure Content Safety in Ihren MCP-Server zu integrieren, fügen Sie den Content-Safety-Filter als Middleware in Ihre Anforderungsverarbeitungspipeline ein:

1. Initialisiere den Filter beim Serverstart.
2. Authentifiziere jede Anfrage, validiere Scopes und Argumente und prüfe deren
   `Host`, `Origin`, reservierten `_meta`, sowie gespiegelte HTTP-Header.
3. Prüfe nicht vertrauenswürdige Inhalte vor der Ausführung von Tools. Halte Berechtigungen für Vorgänge
   unabhängig von der Entscheidung des Inhaltsklassifikators.
4. Prüfe ausgehende Inhalte, bevor du sie zurückgibst, einschließlich Inhalten, die
   aus nachgelagerten Tools stammen. Bewahre die dem Protokoll zugehörige `resultType` Hülle.
5. Erfasse redigierte Sicherheitsereignisse und benachrichtige bei Richtlinienverstößen, ohne
   Tokens, personenbezogene Daten oder unverarbeitete sensible Inhalte zu protokollieren.
6. Schlägt die Prüfung fehl, stoppe die geschützte Aktion und gib eine klare
   Fehlermeldung zurück. Fahre niemals fort, als wäre eine Sicherheitsprüfung erfolgreich gewesen.

MCP `2026-07-28` hat keinen Initialisierungs-Handshake und keine Protokollsitzung. Verwenden Sie
`server/discover` und explizite Argumente oder an den Principal gebundene Handles. Für
MRTR autorisieren Sie bei jedem Wiederholungsversuch erneut und prüfen den Inhalt; verifizieren Sie geschützte
`requestState` bevor Sie es verwenden. Siehe die
[Checkliste zum Anforderungsmodell](./README.md#secure-the-current-request-model).

Die Inhaltsprüfung kann helfen, unsichere oder adversariale Texte zu erkennen, aber sie kann nicht
die Erkennung von Tool-Poisoning, Datenexfiltration oder schädlichen Inhalten garantieren.
Verwenden Sie Prüfungen der Tool-Integrität, Zugriffskontrollen und die Ausgabeverarbeitung als separate
Schutzmaßnahmen.

## Fehlerpfad prüfen

Angenommen, beim Inspektionsdienst tritt eine Zeitüberschreitung auf, bevor ein Tool eine Aktion ausführt
die laut deiner Richtlinie geprüft werden muss. Stoppe diese Aktion und gib einen
expliziten Fehler zurück, anstatt die Zeitüberschreitung als erfolgreiches Ergebnis zu behandeln. Wiederhole den Vorgang nur
nachdem eine neue Anfrage autorisiert wurde und die Prüfung erfolgreich war.

## Best Practices für die Integration von Azure Content Safety

1. **Benutzerdefinierte Blocklisten**: Erstellen Sie benutzerdefinierte Blocklisten speziell für MCP-Injektionsmuster
2. **Anpassung des Schweregrads**: Passen Sie die Schwellenwerte für den Schweregrad an Ihren spezifischen Anwendungsfall und Ihre Risikotoleranz an
3. **Umfassende Abdeckung**: Wenden Sie Sicherheitsprüfungen für Inhalte auf alle Eingaben und Ausgaben an
4. **Zwischenspeicherung**: Prüfergebnisse nach Inhalt, Richtlinie/Modellversion und
   Mandantengrenze. Beachten Sie `ttlMs`/`cacheScope` für MCP-Ergebnisse; verwenden Sie nicht erneut zwischengespeicherte Inhalte oder Autorisierungsentscheidungen eines anderen Principals.
   bei Zeitüberschreitung oder Nichtverfügbarkeit des Dienstes; geben Sie einen eindeutigen Fehler zurück
5. **Fehlerverhalten**: Fail-closed-Verhalten bei Vorgängen, die eine Prüfung erfordern
   wenn der Dienst eine Zeitüberschreitung erreicht oder nicht verfügbar ist; geben Sie einen eindeutigen Fehler zurück
6. **Benutzerfeedback**: Geben Sie Nutzern klares Feedback, wenn Inhalte aufgrund von Sicherheitsbedenken blockiert werden
7. **Kontinuierliche Verbesserung**: Aktualisieren Sie Blocklisten und Muster regelmäßig auf Grundlage neu auftretender Bedrohungen

Klassifikatoren verhindern nicht zuverlässig jede Prompt-Injection. Behandle akzeptierte
Inhalte als nicht vertrauenswürdig, setze das Prinzip der geringsten Privilegien durch und sperre den Dateisystemzugriff nach
dem Auflösen von Symlinks in einer Sandbox ab und behalte menschliche Freigaben für sensible Aktionen bei.

## Zusätzliche Ressourcen

### OWASP MCP Sicherheitsrichtlinien
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Umfassende OWASP MCP Top 10 mit Azure-Implementierung
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detaillierte Muster zur Abmilderung von Prompt-Injection
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Hands-on Camp 3: I/O Security behandelt Content Safety

### Azure Dokumentation
- [Azure Content Safety Übersicht](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields Dokumentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Schnellstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Fazit

Inhalte als separate Ebene überprüfen und geschützte Aktionen stoppen, wenn eine erforderliche
Prüfung fehlschlägt. Anfragen weiterhin autorisieren und den Toolzugriff einschränken.

## Was kommt als Nächstes

- Zurück: [Konzepte von Azure Content Safety](./azure-content-safety.md)
- Zurück zu: [Sicherheitslektion](./README.md)
- Setzen Sie den zentralen Lernpfad fort: [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->