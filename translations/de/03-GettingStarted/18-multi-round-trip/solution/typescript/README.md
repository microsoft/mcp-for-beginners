# Eingabe mit mehreren Roundtrips in TypeScript

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lernen Sie typisierte Elicitation-Hilfsfunktionen, signierten Zustand, explizite Benutzereingabe und einen erneuten Versuch
mit einer neuen ID. Lesen Sie die [Identitäts- und Replay-Grenzen](../../README.md#protect-continuation-state).

## Voraussetzungen und Einrichtung

Verwenden Sie Node.js 26.14.0 und Python 3.13.17 für den Test-Runner der Standardbibliothek.
In diesem Verzeichnis:

```powershell
npm ci
npm run build
```

Modularer Client/Server/Core-Pakete sind auf 2.4.0 festgelegt, der Node-Adapter auf
2.1.2, Zod auf 4.6.7 und TypeScript auf 6.0.3. Die Mindestversion des modularen SDKs
ist 2.0.0; dieses Beispiel verwendet das neuere Ziel des Repositorys.

Die `cross-spawn` override legt den Upstream-Release-Commit 7.1.1 fest
`f408280b07671b1c24d22c7282259016da80403a`, gemäß der Konvention des Repositorys
für die gepatchte Abhängigkeit zum Starten von Windows-Prozessen. npm überprüft die
Archivintegrität der Sperrdatei; eine Umgehung von TLS ist nicht erforderlich.

## Führen Sie

```powershell
npm run client
```

Erwarten Sie `input_required: original request has ended`. Geben Sie `brief` ein, wenn Sie
dazu aufgefordert werden. Das `complete:` Inhaltsarray enthält `brief note about MCP`.
Wiederholen Sie den Vorgang mit `decline` oder `cancel`; erwarten Sie ein Fehlerergebnis ohne Hinweis.

Lassen Sie für HTTP diesen Server laufen:

```powershell
npm start -- --http
```

In einem anderen Terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Die Interaktion ist dieselbe. Beenden Sie den Server mit Ctrl+C.

## Überprüfen

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Erwarten Sie fünf erfolgreiche Tests und das `preview_note` Tool. Die Tests starten und beenden
ihre eigenen Server. Inspector überprüft die Erkennung; die SDK-Client-Tests prüfen
den vollständigen Roundtrip. Siehe [API-Quellen und Nachweise](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->