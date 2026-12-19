# Zustandsloser Kern mit .NET

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erfahren Sie mehr über echte Discovery, Metadaten pro Anfrage, explizite Handles sowie replikaübergreifende
Autorisierung. Lesen Sie die [Lektion und den Warnhinweis zur nur lokal gültigen Identität](../../README.md)
bevor Sie den HTTP-Modus ausführen.

## Voraussetzungen und Einrichtung

Verwenden Sie das .NET SDK 10.0.404 und Python 3.13.17 für den Test-Runner der Standardbibliothek.
In diesem Verzeichnis:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` und `ModelContextProtocol.AspNetCore` sind auf
2.4.1 festgelegt und zielen auf `net10.0`. Die Mindestversion des SDK ist 2.0.0; dieses Beispiel verwendet
das neuere Ziel des Repositorys. Bei der Kompilierung werden Warnungen als Fehler behandelt.

## Ausführen

```powershell
dotnet run --no-build -- --client
```

Erwarten Sie `Discovered 2026-07-28`, beide Toolnamen und ein Ergebnis mit `guide`.
Der Client legt die Revision fest und führt eine echte Discovery ohne Rückgriff auf Legacy-Verhalten durch.

Für HTTP lassen Sie diesen Server laufen:

```powershell
dotnet run --no-build -- --http
```

In einem anderen Terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Erwarten Sie ein JSON-Ergebnis mit `guide`. Die Tests überprüfen, dass das Erstellen und
die Fortsetzung unterschiedliche Replikate verwenden. Beenden Sie den Server mit Ctrl+C.

## Überprüfen

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Erwarten Sie fünf bestandene Tests und zwei aufgeführte Tools. Die Tests starten und beenden ihre
eigenen Server. Angaben zur API-Herkunft und zu den Grenzen der Belege finden Sie in der [Lektion](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->