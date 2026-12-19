# Fallstudie: Veröffentlichen in sozialen Netzwerken von einem Agenten mit einem entfernten MCP-Server

> **Haftungsausschluss:** Mehrere Dienste und Open-Source-Projekte können in soziale Netzwerke veröffentlichen, und ein Team könnte auch die API jedes Netzwerks direkt integrieren. Das untenstehende Szenario wird als ein ausgearbeitetes Beispiel dafür bereitgestellt, wie ein **schreibfähiger entfernter MCP-Server** entworfen und genutzt werden kann. Publora ist ein kommerzieller Dienst mit einem kostenlosen Tarif; die hier beschriebenen Muster gelten für jeden MCP-Server, der irreversible Aktionen im Auftrag eines Benutzers durchführt.

## Übersicht

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Dauer:** 20–40 Minuten, ohne die Kontoeinrichtung.
Schließen Sie den [Dokumentationsfall](./docs-mcp/README.md) ab und überprüfen Sie
[die Sicherheit](../02-Security/README.md). Dies ist eine papierbasierte Übung; sie
erfordert weder ein Publora-Konto noch Zugriff auf ein soziales Netzwerk.

Ein *schreibfähiges* Tool ändert Daten oder führt eine externe Aktion aus. Ein Entwurf ist
nicht dasselbe wie eine verbindlich vorgeschriebene Freigabestufe. *Idempotenz* bedeutet, dass eine Wiederholung
derselben Anfrage gemäß einem dokumentierten Vertrag nur einmal die beabsichtigte Wirkung hat.
OAuth ist eine Möglichkeit für Nutzer, einer Anwendung eingeschränkten Zugriff zu gewähren, ohne
ein Passwort weiterzugeben. PKCE (Proof Key for Code Exchange) trägt zum Schutz eines
OAuth-Autorisierungscodes vor dem Abfangen bei.

## Lernziele

- Unterscheide einen Entwurf von einer serverseitig durchgesetzten Freigabegrenze.
- Erkenne sicheres Verhalten, wenn der Ausgang einer Veröffentlichungsanfrage ungewiss ist.

Die nachstehend aufgeführten Produktfunktionen sind dem Anbieter zuzuschreiben, wie in dessen
[README in Revision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Der Quellcode-Snapshot und der gehostete Dienst unterscheiden sich. Das gehostete Protokoll, die Veröffentlichung,
das Wiederholungs- und Testverhalten wurden hier nicht verifiziert; ebenso wenig
ist hier eine der beiden Versionen als MCP-2026-07-28-Implementierung bestätigt.

Ein Agent könnte einen Beitrag für mehrere Netzwerke entwerfen, von denen jedes über eine eigene API und
Medienregeln verfügt. Ein Veröffentlichungstool kann den nächsten Schritt ausführen, doch ein fehlerhafter Aufruf
kann Inhalte öffentlich machen. Dieser Fall konzentriert sich auf Schutzmaßnahmen für diesen Schreibvorgang.

## Szenario

Ein kleines Developer-Relations-Team entwirft Beiträge in einem Agenten (Claude, VS Code, Cursor — der Client ist egal). Sie wollen, dass der Agent:

- sieht, welche Social-Media-Konten das Team verbunden hat,
- einen Beitrag entwirft und als Entwurf für eine menschliche Freigabe speichert,
- ein Bild anhängt,
- ihn für mehrere Netzwerke zu einem gewählten Zeitpunkt plant,
- und später berichtet, wie er sich entwickelt hat.

Wichtig ist, dass der Agent *nicht* versehentlich veröffentlichen darf, während noch experimentiert wird.

## Eingesetzte Werkzeuge

- [Publora MCP Server](https://github.com/publora/mcp-server) — der Anbieter
  dokumentiert einen gehosteten Streamable-HTTP-Dienst mit Tools zum Veröffentlichen, Planen,
  für Medien und Konten. In der aktuellen README steht, dass LinkedIn-Analysen
  über seine REST-API verfügbar sind, **nicht** über ein gehostetes MCP. Registry-Einträge und
  Toolnamen sind kein Beleg für Protokollkonformität oder sichere Autorisierung.

## Konzeptioneller Arbeitsablauf

Die folgende Abfolge beschreibt einen vorgesehenen Arbeitsablauf, keine verifizierte gehostete
Ausführung. Prüfe die aktuellen Tool-Schemas und Berechtigungen, bevor du dich auf
einen Vorgang verlässt. Verbinde für diese Lektion kein Konto und veröffentliche keinen Beitrag.

1. **Server verbinden.** Der Anbieter dokumentiert die Browseranmeldung für unterstützte
   OAuth-Clients und API-Schlüssel für andere Umgebungen. Die Headless-Ausführung bedeutet nicht zwangsläufig, dass OAuth nicht unterstützt wird.
   Prüfen Sie die tatsächlichen Fähigkeiten des Clients und des Servers; halten Sie Zugangsdaten aus eingecheckter Konfiguration heraus.
   und des Servers; halten Sie Zugangsdaten aus eingecheckter Konfiguration heraus.
2. **Verbindungen auflisten.** Der Agent ruft `list_connections` auf und erhält die verbundenen Konten mit ihren Kennungen.
3. **Entwurf erstellen.** Der Agent ruft `create_post` *ohne* einen geplanten Zeitpunkt auf. Der Beitrag wird als Entwurf gespeichert – nichts wird veröffentlicht.
4. **Medien anhängen.** Öffentliche Bild-URLs werden im selben Aufruf übergeben; der Server lädt sie herunter und validiert sie.
5. **Planen.** Nachdem ein Mensch genehmigt hat, `update_post` setzt den Status auf geplant und gibt einen Zeitpunkt im ISO-8601-Format an.
6. **Messen.** Entdecken Sie die verfügbaren Statistiktools für Ihr Netzwerk.
   Der Anbieter dokumentiert `post_stats` für unterstützte Mastodon- und Bluesky-Konten;
   verwenden Sie dessen REST-API-Dokumentation für LinkedIn-Analysen, statt anzunehmen
   dass das ältere `linkedin_post_stats` MCP-Tool im gehosteten Dienst noch existiert.

## Beispiel-Aufforderung

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid-Flussdiagramm

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Technische Umsetzung

Die folgenden Lektionen sind Designanforderungen, die in einer schreibfähigen
Integration zu bewerten sind, keine Behauptungen, dass nicht ausgeführtes Verhalten des Anbieters verifiziert wurde.

### Offene Entdeckung, authentifizierte Ausführung

Eine Implementierung kann Tool-Schemas öffentlich zugänglich machen und für die Ausführung eine Autorisierung verlangen
oder beides schützen. Gehen Sie nicht davon aus, dass Publora
anonyme `tools/list`: Der veröffentlichte Quellcode-Snapshot prüft vor der Verarbeitung von
MCP-Anfragen
([Quelle](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Für eine Implementierung des aktuellen Protokolls verwenden Sie Metadaten pro Anfrage und
`server/discover`, nicht einen `initialize` Handshake. Für OAuth-geschützte Vorgänge,
halten Sie sich an die Anforderungen der aktuellen Spezifikation für die `401` Challenge, Metadaten für geschützte Ressourcen,
und die Discovery des Autorisierungsservers. Eine offene Discovery ist eine Entscheidung zur Bereitstellung
und keine Erlaubnis, ein Tool aufzurufen.

### Registrierung: dynamische Client-Registrierung und was sie ersetzt

Der Anbieter dokumentiert die Browser-OAuth-Anmeldung, aber gehostete Metadaten, PKCE,
das Verhalten von Aktualisierungstokens und Registrierungsmechanismen wurden hier nicht verifiziert.
Untersuchen Sie die tatsächlichen Metadaten der geschützten Ressource sowie den für die Autorisierung zuständigen
Server, bevor Sie einen Registrierungsablauf auswählen.

Dynamische Clientregistrierung (DCR) ermöglicht einem Client, sich bei einem Autorisierungs
server zu registrieren. In MCP 2026-07-28 ist dies als veraltetes Kompatibilitätsverhalten zu behandeln.
Die empfohlene Alternative ist ein Client-ID-Metadatendokument (CIMD): der Client
hostet seine Metadaten unter einer HTTPS-URL, die als seine `client_id`.
wird ebenfalls unterstützt. Clients validieren den Aussteller der Autorisierungsantwort, verwenden PKCE,
und fordern Token für die vorgesehene Ressource an. Prüfen Sie den tatsächlichen Server, bevor Sie
davon ausgehen, dass er CIMD unterstützt.

### Werkzeug-Anmerkungen sind keine Dekoration

Gib deiner Implementierung aussagekräftige Tooltitel und passende Hinweise:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, und `openWorldHint`.

Clients können diese Hinweise beim Anzeigen von Bestätigungsoptionen verwenden. Sie sind
nicht vertrauenswürdige Hinweise und keine Durchsetzung von Autorisierung oder Genehmigung; ein Server muss
seine eigenen Regeln durchsetzen. Prüfen Sie die aktuellen Prüfanforderungen jedes Connector-Verzeichnisses
anstatt von einer allgemeingültigen Richtlinie auszugehen.

### Identifikatoren nicht erfindbar machen

Kopieren Sie Plattformkennungen aus `list_connections` statt sie zu erraten.
Validieren Sie auf Ihrem Server diese Kennungen und ihre Zuordnung, bevor Sie einen Beitrag ändern
oder veröffentlichen. Das Ablehnungsverhalten auf Anbieterseite wurde hier nicht überprüft.

Unbekannte oder nicht autorisierte Bezeichner zurückweisen, statt auf Grundlage eines geratenen Werts zu handeln.

### Vor Veröffentlichen scheitern, mit einer umsetzbaren Meldung

Einige Netzwerke erfordern Medien. Prüfen Sie plattformspezifische Anforderungen, bevor
Sie die Planung vornehmen, und geben Sie einen Fehler zurück, der die fehlende Anforderung identifiziert.

Zum Beispiel ist „Instagram erfordert Medien – füge ein Bild oder Video hinzu“ aussagekräftiger
als eine allgemeine `400` Fehlermeldung.

### Wiederholungen sicher machen

Gehen Sie nicht davon aus, dass `create_post` oder `update_post` einen akzeptiert oder durchsetzt
Idempotenzschlüssel: Ihr Verhalten beim Hosting wurde nicht überprüft. Ermitteln Sie die aktuellen
Schemas und lesen Sie den Retry-Vertrag des Anbieters. Wenn ein Timeout den Ausgang einer Veröffentlichung
unklar lässt, prüfen Sie den vorhandenen Beitrag, bevor Sie es erneut versuchen, statt einen weiteren
zu erstellen.

Wenn Sie einen Server kontrollieren, akzeptieren Sie einen Idempotenzschlüssel, verknüpfen Sie ihn mit dem Aufrufer und
der Anfrage, weisen Sie eine widersprüchliche Wiederverwendung zurück und geben Sie bei identischen
Wiederholungsversuchen das aufgezeichnete Ergebnis zurück. Testen Sie doppelte und gleichzeitige Anfragen mit einem injizierten Veröffentlichungsanbieter
bevor Sie sich auf diese Garantie verlassen.

### Einen Weg bieten, der nichts veröffentlicht

Verwenden Sie beim Testen von Schreib- eine vom Anbieter dokumentierte Sandbox oder einen injizierten Publisher
pfaden. Eine erfundene Zielzeichenfolge ist keine Sicherheitsgrenze; gehen Sie nicht davon aus, dass sie
eine Veröffentlichung verhindert.

Bei einem Server, den Sie kontrollieren, trennen Sie Testzugangsdaten und Zieladressen von
der Produktion, testen Sie Genehmigungen und die Behandlung doppelter Anfragen und stellen Sie sicher, dass der
Publisher keine Anfrage mit einem echten Konto erhalten hat. Führen Sie Mutationstests nicht bloß
durch, um herauszufinden, ob es einen undokumentierten No-op gibt.

## Üben und überprüfen

Verwenden Sie das obige Szenario, um einen dreistufigen Vorschlag zu formulieren: Zeigen Sie den Entwurf und
das Veröffentlichungsziel einer Person, dokumentieren Sie die Genehmigung und planen Sie anschließend die Veröffentlichung der genehmigten Inhalte.
Nehmen wir nun an, dass beim Planungsaufruf eine Zeitüberschreitung auftritt. Führen Sie nicht blind einen zweiten Schreibvorgang aus:
Prüfen Sie zunächst den vorhandenen Beitrag und die Wiederholungsbedingungen des Anbieters. Ein Prompt
allein erzwingt keine Genehmigung; eine Richtlinienebene oder separate Zugangsdaten müssen
diese durchsetzen.

Wenn eine schreibgeschützte Discovery-Anfrage fehlschlägt, überprüfen Sie die Authentifizierung des Anbieters und
die Protokolldokumentation. Prüfen Sie Berechtigungen nicht, indem Sie etwas auf einem echten
Konto veröffentlichen. Wenn keine dokumentierte Sandbox vorhanden ist, führen Sie diese Übung nur theoretisch durch.

## Zusammenfassung

- Der Veröffentlichungsschritt wurde vom Browser in dieselbe Unterhaltung verlagert, in der die Inhalte geschrieben werden, und die Gewohnheit, zunächst mit Entwürfen zu arbeiten, bindet weiterhin einen Menschen ein. Man sollte genau benennen, worum es sich dabei handelt: Ein Entwurf ist eine Konvention, keine Grenze. Mit denselben Zugangsdaten kann man Beiträge planen oder veröffentlichen. Wer eine echte Freigabeschranke benötigt, muss sie daher außerhalb der Tool-Oberfläche durchsetzen – mit getrennten Zugangsdaten oder einer Richtlinienebene vor dem Server.
- Netzwerkspezifische Unterschiede – Anforderungen an Medien, Threading und Antwortsteuerung – werden einmalig auf dem Server statt in jedem Agenten behandelt, der mit ihm kommuniziert.
- Der Anbieter dokumentiert mehrere Client-Integrationen. Ob eine bestimmte
  Integration die Erkennung des aktuellen Protokolls oder CIMD unterstützt, muss unabhängig überprüft
  werden; keines von beiden wurde hier verifiziert.

## Verweise

- [Publora MCP-Server (Quelle)](https://github.com/publora/mcp-server)
- [Publora API- und MCP-Dokumentation](https://docs.publora.com)
- [MCP-Registry-Eintrag: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-Spezifikation — Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-Spezifikation — Tools und Anmerkungen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Was kommt als Nächstes

- Vorheriger optionaler Fall: [API Management](./apimsample.md)
- Zurück zu: [Übersicht über Fallstudien](./README.md)
- Nach den Fällen: [Fortgeschrittene Themen](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->