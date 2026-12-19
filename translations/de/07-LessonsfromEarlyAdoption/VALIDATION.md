# Validierungsnachweise für Modul 07

**Geprüft:** 2026-12-03. **Umfang:** Nur der englische Quelltext und das neue lokale Python
Beispiel unter `07-LessonsfromEarlyAdoption` . Dieser Nachweis bescheinigt nichts für
andere Module, übersetzte Kopien, externe Server oder Produktionsbereitstellungen.

## Ergebnis

Der ersetzende Python-Server und -Client laufen mit dem offiziellen
`mcp==2.3.0` Paket. **Neun Integrationstests bestanden** nachdem die direkt festgelegten
Abhängigkeiten in einer neuen Umgebung wiederhergestellt wurden. Sie testen tatsächliche
stdio-Unterprozesse und rohe moderne Anfragen, kein simuliertes SDK.

Die drei Geschäftsszenarien dienen der Veranschaulichung. Zuvor behauptete Kunden
ergebnisse und Compliance-Zusicherungen waren in den
Artikeln nicht durch Nachweise belegt und wurden entfernt. Tatsächliche Kundenergebnisse bleiben **UNVERIFIZIERT**.

## Nachweise für Feststellungen und Ersatzlösungen

Die folgenden Links zu Originalquellen sind auf den geprüften Ausgangsstand
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`festgelegt, nicht auf einen sich verändernden Branch.

| Feststellung | Ursprünglicher Nachweis | Lösung und Nachweis |
| --- | --- | --- |
| 07-01: Anwender und zahlenmäßige Ergebnisse ohne Quellenangabe | [Support-Ergebnis](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) behauptet eine Kostenreduktion um 30 % und eine Verbesserung der Konsistenz um 45 %; [Finanzergebnis](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) behauptet um 40 % schnellere Bereitstellungen. Für diese Zahlen werden weder eine Studie noch eine Kundenzuordnung, ein Datensatz oder eine Messmethode angegeben. | **UNVERIFIZIERT**, keine gemessenen Ergebnisse. [README.md](README.md) kennzeichnet die Szenarien nun als erfunden, erhält ihre fachlichen Lehren und erläutert, wie Ergebnisse gemessen werden könnten. Es werden keine ersatzweisen Leistungszahlen behauptet. |
| 07-02: Python-Fragment ist kein ausführbares Beispiel mit dem offiziellen SDK | [Ursprüngliche Importe und Handler](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) verwenden `modelcontextprotocol.create_server`, `ServerConfig`und nicht definierte Anwendungshandler. In der sauberen Umgebung mit dem offiziellen SDK gab `find_spec("modelcontextprotocol")` zurück; `None`; `mcp.server.mcpserver.MCPServer` wurde erfolgreich importiert. | Ersetzt durch [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) und [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), basierend auf dem [offiziellen Registrierungsbeispiel](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), sowie durch echte stdio-Tests. |
| 07-03: Fragment zum Gesundheitswesen und Compliance-Zusicherung fehlt eine ausführbare Grundlage | [Ursprüngliches C# Fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) verwendet `MCPHostClient`, `EncryptionLevel.Medical`und `HIPAACompliantAuthProvider` ohne Paket/Projektimplementierung und behauptet anschließend vollständige HIPAA-Konformität. | Ersetzt durch ein ausgeführtes synthetisches Referenztool für das Gesundheitswesen. Klinischer Nutzen und Compliance bleiben **UNVERIFIZIERT**; es wurde keine klinische oder rechtliche Bewertung durchgeführt. Es wird nicht behauptet, dass das entfernte Fragment kompiliert wurde. |
| 07-04: Finanzfragment fehlt eine ausführbare Implementierung | [Ursprüngliches Java-Fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) verweist auf `org.mcp`, `SOCCompliantAccessControl`und anwendungsspezifische Provider ohne Quelltext oder Build-Manifest. | Ersetzt durch begrenzte Dezimalarithmetik über MCP. Die Tests decken ein bekanntes Ergebnis, Null/Vollwahrscheinlichkeiten und Wiedergewinnung, maximales Exposure, Rundung bei einem halben Cent und ungültige Eingaben ab. Die Java-Kompilierung des alten Fragments ist **UNVERIFIZIERT**; in diesem Modul existierte kein vollständiges Java-Projekt. |
| 07-05: Rekonstruierte Playwright- und Azure-Beispiele sind keine ausführbaren Implementierungen der Herausgeber | [Ursprünglicher Browsercode](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) verwendet `createServer` aus `modelcontextprotocol`; [Azure-Abschnitt](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) stellt verwaltetes Hosting und eine `mcp.microsoft.com/v1` benutzerdefinierte Ressource ohne Implementierung vor. | Ersetzt durch Links zu den Quellen der Herausgeber und konkrete Grenzen der Experimente. Die [Playwright-Quelle](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) nennt ihr tatsächliches Paket. Die [Azure-Quelle](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) unterscheidet Diensttools von Remote-Hosting. Keine der externen Implementierungen wurde ausgeführt. |
| 07-06: Einrichtungsanweisungen enthalten nicht passende Pakete und veraltete Host-Hinweise | [Ursprünglicher Anbieterleitfaden](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) verweist für die VS-Code-Konfiguration auf `settings.json`; die Zeilen 278, 319 und 338 enthalten alte Paketnamen für MarkItDown, Playwright und Dev Box. | [Überarbeiteter Leitfaden](microsoft-mcp-servers.md) verlinkt aktuelle Host-Hinweise und festgelegte Nachweise der Herausgeber. Die korrekt dokumentierten Bezeichnungen sind Python `markitdown-mcp`, npm `@playwright/mcp`und das im Verzeichnis aufgeführte `@microsoft/devbox-mcp`. Die Installation bleibt **UNVERIFIZIERT**; nicht festgelegte Ein-Klick-Befehle wurden entfernt statt stillschweigend ersetzt. |
| 07-07: Alter Foundry-Befehl ist keine aktuelle Anleitung für den Dienst | [Ursprüngliche Foundry-Einrichtung](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installiert die experimentelle Git-basierte Implementierung. | Der [Hinweis des Herausgebers](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) kennzeichnet diese Informationen ausdrücklich als veraltet und verweist auf eine Remote-Vorschau. Der Leitfaden bewahrt nun diese Unterscheidung. Verfügbarkeit der Vorschau und Protokollunterstützung bleiben **UNVERIFIZIERT**. |
| 07-08: Beschreibungen externer Server übertreiben Kompatibilität und Ergebnisse | [Ursprüngliche Übersicht](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) behauptet Auswirkungen in der Praxis ohne Messungen; [Browser-Anekdote](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) behauptet, ein generierter Test sei beim ersten Durchlauf bestanden worden, ohne ein ausführbares Artefakt vorzulegen. | Für jede externe Integration ist nun ausdrücklich eine **UNVERIFIZIERTE** Protokoll/Ausführungsgrenze angegeben. Quellbeschreibungen sind weder Discovery-Ergebnisse noch Sicherheitszertifizierungen oder Nachweise gemessener Produktivität. Die nicht verfügbare Quellenangabe zum SQL-Blog und unbelegte Anekdoten wurden entfernt. |

Dies sind Feststellungen zur Dokumentation und zur Reproduzierbarkeit der Beispiele. Dieser Nachweis
veröffentlicht keine vertraulichen Informationen zu Schwachstellen und behauptet keine umfassende
Sicherheitsbewertung.

## Quellen und Versionsprüfungen

Die [URL der neuesten Spezifikation](https://modelcontextprotocol.io/specification/latest)
leitete während dieser Prüfung auf `2026-07-28.md` weiter. Das
[versionsgebundene Änderungsprotokoll](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definiert zustandslose Anfragen, Discovery, Ergebnismetadaten, Cache-Felder und
Änderungen an Fehlercodes, die in den Tests verwendet werden.

Der offizielle Python-SDK-Tag `v2.3.0` wurde über die Git-Referenz-API von GitHub
zum Commit aufgelöst `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Das installierte Paket meldete die Version `2.3.0`. Links zu Quellen für Registrierung, Prompts,
Discovery und Nutzung finden sich in der [README des Beispiels](samples/python/README.md).
Die Domänen-Fixtures und die Formel sind eigenständig erstellter Lehrcode.

Die Beschreibungen externer Fähigkeiten wurden anhand dieser Quellen der Herausgeber geprüft:

| Repository des Herausgebers | Geprüfte Revision | Quelle |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Verzeichnis](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) und [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Hinweis zur Einstellung](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Die Beschreibungen von Dev Box, SQL und Microsoft 365 Agents Toolkit stammen aus
dem Microsoft-Verzeichnis, nicht aus einer Prüfung ihrer Implementierungen.
Es wird nicht behauptet, dass eine der zehn externen Integrationen ausgeführt wurde.

## Lokale Prüfungen reproduzieren

Vom Repository-Stammverzeichnis aus in PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Beim aufgezeichneten Durchlauf wurde die virtuelle Umgebung im Artefaktspeicher
der Sitzung abgelegt, statt im Repository eingecheckt zu werden. Die Befehle verwendeten
die ausführbare Python-Datei dieser Umgebung mit absolutem Pfad; die obige Variante mit relativem Pfad ist
der gleichwertige Workflow für Mitwirkende.

| Prüfung | Beobachtetes Ergebnis |
| --- | --- |
| Laufzeitumgebung | Windows x64, CPython `3.13.17` |
| Erneute Wiederherstellung der Abhängigkeiten | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Python-Kompilierung | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| Dokumentierter Client | Exit 0; beobachtete Felder unten |
| Markdown-Lint | Exit 0; CLI `0.24.2`, Engine `0.42.2` |

Beobachtete Client-Felder (Auszug, nicht die vollständige Ausgabe):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Die [Integrationstests](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) belegen:

- Tatsächliche Discovery vom Server bei deaktiviertem Caching, gefolgt von typisierten
  Prüfungen der Fähigkeiten, Tools, Ressourcen und Prompts.
- Beide Supportthemen und Markierungen für menschliche Prüfung, die feste Gesundheits-Fixture,
  und das `"12.00"` Ergebnis zum erwarteten Verlust.
- Fünf finanzielle Grenzfälle, darunter Null/Vollverlustgrenzen, maximales
  Exposure und kaufmännisches Runden bei einem halben Cent.
- Explizite Fehler für unbekannte/fehlende Fixture-Argumente und vierzehn ungültige
  Finanzwerte, darunter nicht endliche, negative und außerhalb des Bereichs liegende Werte,
  Eingaben mit zu hoher Genauigkeit, falschem Typ, wissenschaftlicher Notation und abschließendem Zeilenumbruch.
- JSON-RPC für fehlende Ressourcen `-32602`.
- Den vollständigen dokumentierten Client als separaten Prozess.
- Rohe stdio-Discovery und Auflistungen **ohne Initialisierung**, erforderliche Ergebnis
  und Cache-Felder, Metadaten zur Serveridentität und nicht unterstützte Version `-32022`.

Die rohen Anfragen sind unabhängig von der Serialisierung des High-Level-Clients.
Dies ist keine umfassende Prüfung der Protokollkonformität.

## Unabhängige Prüfung mit der Inspector CLI

Am 03.12.2026 meldete die offizielle Inspector CLI die Version `2.17.0` und
listete die Tools des neuen Servers erfolgreich auf und rief sie im **modernen** Modus auf.
Der schreibgeschützte Quellcode-Checkout wurde überprüft bei
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js meldete `v26.14.0`. Dies ist ein Nachweis für diese **aus dem Quellcode gebaute CLI**,
nicht für das veröffentlichte npm-Paket, die Browseroberfläche oder ein Audit des Inspector-Quellbaums.

Beide Aufrufe endeten mit Exit-Code null. `tools/list` gab drei Tools zurück:
`lookup_support_article`, `get_training_case`und `estimate_demo_expected_loss`.
Der Aufruf von `estimate_demo_expected_loss` gab `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`und `formula_version="demo-el-v1"`.

Die folgenden Befehle verwenden dieselbe Python-Umgebung wie oben. Setzen Sie `$node` auf die
ausführbare Node-Datei, `$inspector` auf das
`clients\cli\build\index.js`des Quellcode-Builds und `$artifacts` auf ein vorhandenes privates temporäres
Verzeichnis, das `inspector-client.json` mit `{}`enthält. Konfiguration und Zustand verbleiben
in diesem temporären Verzeichnis, nicht in der Inspector-Konfiguration eines anderen Benutzers.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` bewahrt Dezimaleingaben als Zeichenfolgen, statt sich auf eine
Schlüssel/Wert-Typumwandlung zu verlassen. Jeder Befehl startet einen eigenen stdio-Serverprozess.
Der aufgezeichnete Durchlauf speicherte die vollständigen Ergebnis-JSON-Dateien sowie die zugehörigen
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`und
`module07-inspector-loss.stderr.log` im Artefaktspeicher der Sitzung. Die eingelesenen
Ergebnisse wurden auf genau drei Tools und ein erfolgreiches, synthetisches
Ergebnis zum erwarteten Verlust von `"12.00"`.

geprüft. Dies ergänzt clientübergreifende Nachweise ausschließlich für den lokalen Server. Es verifiziert keine
externen Integrationen, HTTP, UI-Workflows oder vollständige Protokollkonformität.

## Grenzen und laufende Validierung

**UNVERIFIZIERT:** HTTP-Transport und -Header, Remote-OAuth/Autorisierung, Cloud
Bereitstellung, Browser-Workflows, EHR/Datenbankintegrationen, Provider-Aufrufe,
klinische Wirksamkeit, Gültigkeit des Risikomodells, Compliance, Revisionen externer
Server, Ausführung außerhalb von Windows und andere Laufzeitversionen als CPython
`3.13.17`. Nichts davon wurde von den lokalen Fixture-Tests verlangt oder darin getestet.

Abhängigkeiten sind auf direkte Versionen festgelegt, nicht in einer vollständigen transitiven Lockdatei.
Künftige Paketverfügbarkeit und künftige saubere Wiederherstellungen erfordern neue Nachweise.
Das Bestehen dieser Prüfungen belegt keine zukünftige Aktualität oder Sicherheit.

Der Validierungsvertrag besteht aus `requirements-test.txt`, dem obigen pytest
Befehl und dem dokumentierten Client-Befehl. Er wurde an die
für die Root-CI-Koordination verantwortliche Person übermittelt; diese nur das Modul betreffende Änderung bearbeitet keine Root-Workflows
und behauptet nicht, dass diese Workflows ausgeführt wurden.

Englische Änderungen, die eine reguläre automatisierte Neuübersetzung erfordern:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`und
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Es wurden keine Dateien unter `translations/` oder `translated_images/` geändert.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->