# MCP-stdio-Serverlösungen

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nach der [stdio-Lektion](../README.md), wählen Sie eine Lösung. Jeder Leitfaden erklärt
deren Laufzeitvoraussetzungen und wie man sie ausführt. Stdio (Standardeingabe und -ausgabe)
verbindet einen Client mit einem lokalen Prozess. Verwenden Sie Streamable HTTP für einen separat
gehosteten Server; das veraltete HTTP+SSE ist deprecated.

Laufzeit auswählen:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Die Lösungen demonstrieren Tools über stdio. Stdio benötigt keinen lokalen HTTP-Listener,
ersetzt jedoch keine sichere Tool-Implementierung oder Autorisierung. Befolgen Sie die
Anweisungen jedes Leitfadens für einen Client, der das Zielprotokoll unterstützt.

## Was kommt als Nächstes?

Fahren Sie fort mit [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->