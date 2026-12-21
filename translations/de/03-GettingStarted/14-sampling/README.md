# Wohin Lektion 3.14 weitergeführt wurde: einen Nutzer oder ein Modell fragen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Die eigenständigen Beispiele für Blog-Zusammenfassungen und Produktbeschreibungen wurden
entfernt. Sampling ist gemäß SEP-2577 veraltet, selbst wenn seine Nutzlast
über eine Anfrage mit mehreren Roundtrips (MRTR). Neue Implementierungen sollten
die direkten APIs der Modellanbieter verwenden. Siehe das [Register veralteter Funktionen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
und das [Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Was hat das ersetzt?

Wählen Sie die passende Zeile für Ihr Vorhaben:

| Sie möchten … | Weiter zu | Warum |
| --- | --- | --- |
| **Einen Nutzer fragen** nach einem fehlenden, nicht sensiblen Wert | [3.18 Anfragen mit mehreren Roundtrips](../18-multi-round-trip/README.md) | Der Server gibt ein `input_required` Ergebnis mit einer Elicitation-Anfrage zurück, und der Client wiederholt die Anfrage mit der Antwort des Nutzers. Beispiele für Python, TypeScript und C# sind ausführbar. |
| **Ein Modell bitten** Text auf Ihrem Server generieren zu lassen | [5.6 Ein Modell direkt aufrufen](../../05-AdvancedTopics/mcp-sampling/README.md) | Der Server verwaltet die Anbieterkonfiguration, Kostenlimits und Zugangsdaten. Dies ersetzt auch den entfernten direkten LLM-Vergleich. |
| **Ein Modell fragen** von Ihrem Client oder Host aus | [3.3 LLM-Clients](../03-llm-client/README.md) | Der Client verwaltet die Zugangsdaten des Anbieters, die Modellauswahl und die Tool-Freigabe. Die Beispiele umfassen Python, TypeScript, C#, Java und Rust. |
| **Dem Server Kontext bereitstellen**, etwa, welches Dokument verwendet werden soll | [3.17 zustandsloser Kern](../17-stateless-core/README.md) und [5.4 expliziter Kontext](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Verwenden Sie Argumente aus einer Zulassungsliste, Ressourcen-URIs und an den Aufrufer gebundene Handles statt einer Roots-Funktion. |

Bewahren Sie den Fortsetzungsstatus undurchsichtig auf und geben Sie ihn unverändert zurück. Zustandsintegrität und
Ablaufzeit ersetzen weder die Autorisierung des Aufrufers noch verhindern sie doppelte Schreibvorgänge:
Autorisieren Sie jeden erneuten Versuch und verwenden Sie für Änderungen eine dauerhafte Idempotenz, die an den Aufrufer gebunden ist.
Die [gemeinsamen Python-Prüfungen](../tests/python/README.md#protocol-and-security-checks)
decken weiterhin Manipulation, Ablauf, die Bindung der Anfrage an den/Aufrufer und die Replay-Prüfung mit einem
ausschließlich auf Elicitation ausgelegten Test-Fixture ab.

Dieser Pfad bleibt als Ersatzhinweis für vorhandene Lesezeichen bestehen. Eine Sampling-
Aufgabe oder ein ausführbares Sampling-Beispiel gibt es hier nicht mehr.

## Wie geht es weiter?

Weiter mit [MCP Apps](../15-mcp-apps/README.md) oder zurück zum
[Lernpfad](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->