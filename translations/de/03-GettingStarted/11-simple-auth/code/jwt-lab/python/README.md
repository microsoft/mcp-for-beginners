# Signierte JWT-Claims verstehen

Diese Lektion richtet sich nach der [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Signieren und überprüfen Sie ein lokales Lern-Token, ohne einen MCP-Server zu starten.

## Was Sie lernen

Gängige JWT-Claims erkennen und erklären, was eine Signatur bestätigt.

## Voraussetzungen

Verwenden Sie CPython **3.13.17** und **PyJWT[crypto]==2.15.1**.
In den übrigen MCP-Beispielen wird **mcp==2.3.0**; verwendet; dieses vorbereitende Labor
stellt keinen MCP-Endpunkt bereit.

## Einrichten und ausführen

Führen Sie im aktuellen Verzeichnis Folgendes aus:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Aktivieren Sie unter macOS oder Linux mit `source .venv/bin/activate`.
Das Programm generiert einen kurzlebigen RSA-Schlüssel, signiert ein fünf Minuten gültiges RS256-JWT
und überprüft die Signatur, den Aussteller, die Zielgruppe und den Ablauf, bevor es die Claims ausgibt.
Schlüssel und Token werden nicht auf der Festplatte gespeichert.

Die Ausgabe ist ein Python-Wörterbuch mit `iss` (Aussteller), `aud` (vorgesehene
Zielgruppe), `sub` (Subjekt), `client_id`, `scope`, `iat` (Ausstellungszeitpunkt)sowie
`exp` (Ablaufzeitpunkt). Die Zeitangaben ändern sich bei jedem Durchlauf.

## Was Sie lernen

JSON Web Tokens (JWTs) enthalten Claims: Aussagen darüber, wer ein Token ausgestellt hat und
für wen es bestimmt ist. RS256 ist ein Signaturalgorithmus, der einen privaten Schlüssel
zum Signieren und einen öffentlichen Schlüssel zum Überprüfen verwendet. JWKS ist eine veröffentlichte Sammlung öffentlicher Schlüssel, die
ein Verifizierer zur Prüfung von Signaturen verwenden kann.

Das Signieren von JWTs demonstriert Integrität, nicht einen OAuth-Anmelde- oder Autorisierungsserver.
Der generierte Schlüssel des Beispiels dient nur zu Lernzwecken. Verwenden Sie dieses Labor nicht,
um Tokens für den geschützten Server zu erstellen.
Der [einfache MCP-Server](../../basic/python/README.md) vertraut stattdessen einem
JWKS eines externen Ausstellers und verlangt ein an eine Ressource gebundenes Zugriffstoken.

Führen Sie die [gemeinsam genutzten Python-Tests](../../../../tests/python/README.md) im
Repository-Stammverzeichnis aus, um das Labor und echte Fehlerfälle des HTTP-Verifizierers zu testen.
Interaktive Anmeldung und PKCE sind in diesem Labor nicht implementiert.

Referenz: [PyJWT-Verwendung](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Fehlerbehebung

Wenn Python `jwt` nicht importieren kann oder `cryptography`, aktivieren Sie die virtuelle Umgebung
und führen Sie `python -m pip install -r requirements.txt` in diesem Verzeichnis erneut aus.

## Überprüfen Sie Ihr Verständnis

Implementiert das Signieren eines JWT die OAuth-Anmeldung? Nein. Das Signieren demonstriert die Integrität;
für Anmeldung und Autorisierung sind zusätzliche Mechanismen erforderlich.

## Zusammenfassung

Eine JWT-Signatur schützt Claims vor unbemerkten Änderungen; sie
implementiert keine Anmeldung.

## Wie geht es weiter?

Fahren Sie mit dem [einfachen MCP-Server fort](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->