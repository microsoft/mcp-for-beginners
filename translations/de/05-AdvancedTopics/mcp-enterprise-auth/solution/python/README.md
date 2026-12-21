# Enterprise-Authentifizierung in Python

> Diese Lektion behandelt [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Führen Sie Benutzerdelegierung, die Client-Credentials-Erweiterung und die Enterprise-Managed-
Autorisierung gegen einen lokalen IdP, einen lokalen MCP-Autorisierungsserver und zwei
lokalen MCP-Servern aus. Lesen Sie zuerst die [Lektionsübersicht](../../README.md) zuerst.

> [!CAUTION]
> Dies sind Lehr-Fixtures, kein Produktionscode. Sie signieren Token mit
> flüchtigen ES256-Schlüsseln, die im Arbeitsspeicher generiert werden, verwenden eine feste Uhr und leiten
> „HTTP“-Anfragen über Funktionsaufrufe weiter. Sie veröffentlichen keinen JWKS, rotieren keine
> Schlüssel, speichern Geheimnisse nicht sicher und öffnen keinen Socket. Verwenden Sie in echten Bereitstellungen Ihren Identitätsanbieter und
> die OAuth-Unterstützung des MCP SDK.

## Voraussetzungen und Einrichtung

Verwenden Sie Python 3.13.17. In diesem Verzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS/unter Linux aktivieren Sie mit `source .venv/bin/activate` stattdessen.
Die einzige feste Version ist MCP SDK 2.3.0. Es installiert außerdem PyJWT und `cryptography`, die
von den Fixtures zum Signieren von Token verwendet werden. Um die Tests mit pytest auszuführen, installieren Sie außerdem
`"pytest>=9.2.0,<10"`. Auch der integrierte `unittest` Runner funktioniert.

## Ausführen

```powershell
python -W error demo.py
```

Die Demo führt acht Szenarien aus und gibt einen JSON-Bericht aus. Der Bericht
enthält niemals ein Token. Vergleichen Sie ihn mit der
[erwarteten Ausgabe](../../README.md#expected-output).

Um die HTTP-Transkripte in `../../transcripts`neu zu generieren, führen Sie Folgendes aus:

```powershell
python -W error demo.py --write-transcripts
```

Ein Test vergleicht die eingecheckten Transkripte mit einer frischen Ausgabe. Generieren Sie sie daher neu,
wenn Sie ein Fixture ändern.

## Überprüfen

```powershell
python -W error -m pytest -q
```

Oder ohne pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Es werden 33 bestandene Tests erwartet. Sie benötigen kein Netzwerk: Ein Test deaktiviert Sockets und
führt alle Szenarien aus. Jeder Test endet mit einer Prüfung, die jedes ausgestellte oder
akzeptierte Token anhand von Grenzwerten aus der Konfiguration überprüft. Ein Ablauf, der den
Zugriff erweitert, lässt daher den Test fehlschlagen, der ihn ausgeführt hat. Siehe
[Verhalten überprüfen](../../README.md#verify-the-behavior) für die den Tests zugeordneten
Kriterien.

## Inhalt dieses Verzeichnisses

| Datei | Funktion |
| --- | --- |
| `idp.py` | Enterprise-IdP. Meldet Benutzer an und tauscht anschließend ein ID-Token gegen ein ID-JAG (RFC 8693) gemäß Gruppenrichtlinie. |
| `authorization_server.py` | MCP-Autorisierungsserver mit einem Issuer mit Pfad. Unterstützt `authorization_code` mit PKCE, `refresh_token`, `client_credentials`und den JWT-Bearer-Grant für ID-JAGs. Lehnt Refresh-Token ab, sofern sie nicht konfiguriert sind. |
| `resource_server.py` | HTTP-Schicht des MCP-Servers. Prüft `typ`, `iss`, `aud`, den Gültigkeitsbereich und den `Mcp-Method` und `Mcp-Name` Header und stellt Metadaten für geschützte Ressourcen bereit. |
| `discovery.py` | Erstellt Metadaten-URLs in der Reihenfolge von SEP-2351 und prüft die Metadaten `issuer`. |
| `client.py` | Die drei Clients: Benutzerdelegierung, Dienst und EMA-Agent. Außerdem die RFC-9207-Prüfung, Aushandlung der Erweiterung, Fallback und nach Issuer geordnete Anmeldedaten. |
| `world.py` | Verbindet die Beteiligten zu einer In-Memory-Umgebung, leitet Anfragen anhand von Host und Pfad weiter und weist jeden Host zurück, der ihr nicht gehört. |
| `tokens.py` | Hilfsfunktionen zum Signieren und Überprüfen von JWTs, nur für Lehrzwecke. |
| `wire.py` | Kleine HTTP-artige Anfrage- und Antworttypen. |
| `asgi.py` | Ein ASGI-Adapter, über den die OAuth-Anbieter des MCP SDK die Fixtures prozessintern aufrufen können. |
| `demo.py` | Führt die Szenarien aus, gibt den Bericht aus und erstellt die Transkripte. |
| `test_enterprise_auth.py` | Die Tests. |

## Eine andere Fixture-Einstellung ausprobieren

`world.build_world()` akzeptiert Schlüsselwortargumente, mit denen jeweils eine einzelne Einstellung geändert wird.
Deaktivieren Sie zum Beispiel das ID-JAG-Profil in den Metadaten des Autorisierungsservers
und geben Sie dem EMA-Agenten einen Fallback-Client. Führen Sie im Verzeichnis Folgendes aus:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Erwartete Ausgabe:

```text
200 ['fallback:authorization_code']
```

Ohne `fallback=`löst der Agent `ExtensionUnavailable` aus, bevor er
eine Token-Anfrage sendet. Lesen Sie `build_world` in `world.py` nach, um mehr zu den anderen Einstellungen zu erfahren, zum Beispiel
wie `metadata_location`, `issue_refresh_tokens`, `include_iss`und
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->