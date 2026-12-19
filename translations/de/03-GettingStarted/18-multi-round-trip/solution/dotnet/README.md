# Mehrfach-Rundlauf-Eingabe mit .NET

Diese Lektion orientiert sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lernen Sie `InputRequiredException`, einen zeitlich begrenzten geschützten Zustand und einen SDK
Elicitation-Handler kennen, der eine echte Entscheidung des Benutzers abfragt. Lesen Sie die
[Identitäts- und Replay-Grenzen](../../README.md#protect-continuation-state).

## Voraussetzungen und Einrichtung

Verwenden Sie das .NET SDK 10.0.404 und Python 3.13.17 für den Test-Runner aus der Standardbibliothek.
In diesem Verzeichnis:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` und `ModelContextProtocol.AspNetCore` sind festgelegt auf
2.4.1, ausgerichtet auf `net10.0`. Die Mindestversion des SDK ist 2.0.0; dieses Beispiel verwendet
das neuere Repository-Ziel. Bei der Kompilierung werden Warnungen als Fehler behandelt.

## Führen Sie

```powershell
dotnet run --no-build -- --client
```

Erwarten Sie `input_required: original request has ended`. Geben Sie `brief` wenn
dazu aufgefordert werden, und erwarten Sie anschließend `complete: brief note about MCP`. Wiederholen Sie den Vorgang mit `decline`
oder `cancel`; erwarten Sie keine Notiz. Das SDK gibt den Zustand zurück und führt einen erneuten Versuch erst aus, nachdem der
Handler die Entscheidung des Benutzers zurückgegeben hat.

Für HTTP lassen Sie diesen Server weiterlaufen:

```powershell
dotnet run --no-build -- --http
```

In einem anderen Terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Die Interaktion ist dieselbe. Beenden Sie den Server mit Ctrl+C.

## Überprüfung

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Erwarten Sie fünf erfolgreiche Tests und das `preview_note` Tool. Die Tests starten und beenden
ihre eigenen Server. Inspector überprüft die Erkennung; die SDK-Clienttests prüfen den
vollständigen Rundlauf. Siehe [API-Quellen und Nachweise](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->