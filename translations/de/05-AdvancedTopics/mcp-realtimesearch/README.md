# Kontextbezogene Echtzeitsuche entwerfen

Diese Lektion zielt auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17** und `mcp` **2.3.0**. Finden Sie die `httpx` Version in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md)
und die [Lektion zur Websuche](../web-search-mcp/README.md)ab. Für die Live-Suche ist
ein SerpAPI-Konto erforderlich; die Tests mit simulierten Antworten kommen ohne dieses aus.
Semantisches Ranking vergleicht Bedeutungen; hybrides Ranking kombiniert semantische und
stichwortbasierte Signale.
Serverseitige Anforderungsfälschung (SSRF) veranlasst einen Server, ein unbeabsichtigtes
Netzwerkziel aufzurufen.

## Lernziele

- Binden Sie einen Suchanbieter über aktuelle MCP-Tools ein.
- Unterscheiden Sie Abfragezeitpunkt, Veröffentlichungszeitpunkt, Verzögerung bei der Indexierung und Quellenautorität.
- Erstellen Sie mehrstufige, kontextbezogene Suchen mit expliziten Eingaben.
- Bewerten Sie Latenz, Abdeckung, Herkunftsnachweis, Kosten und Widerstandsfähigkeit gegen Prompt-Injection.

## Beispiel ausführen

Verwenden Sie den [Websuchserver](../../../../05-AdvancedTopics/web-search-mcp/server.py) und den
[Client](../../../../05-AdvancedTopics/web-search-mcp/client.py) stattdessen. Sie ermöglichen allgemeine, Nachrichten-, Produkt- und Antwortbelegabrufe über SerpAPI und verwenden dabei moderne
Sucherkennung und das offizielle MCP-SDK.
Folgen Sie

der Anleitung zur Sucheinrichtung [um einen Anbieterschlüssel bereitzustellen,](../web-search-mcp/README.md) ohne ihn ins Repository zu committen. Führen Sie im
ohne ihn ins Repository zu committen. Führen Sie im `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Der Host startet seinen eigenen stdio-Server. Er ruft `initialize()` oder
gibt vor, dass eine MCP-Protokollsitzung den Recherchekontext des Benutzers speichert.

## Suchpipeline

Beginnen Sie mit einer Nutzerfrage und expliziten Einschränkungen, etwa Thema, Datumsbereich
und zulässigen Quellentypen. Rufen Sie ein geeignetes, zugelassenes Suchtool auf,
prüfen Sie die zurückgegebenen Belege und stellen Sie nur dann eine verfeinerte Abfrage, wenn
die erste Ergebnismenge eine konkrete Lücke aufweist.

Halten Sie Abfrage, Abrufzeitpunkt, Quell-URL, verfügbares Veröffentlichungsdatum
und die Aussage fest, die jede Quelle belegt. Die Reihenfolge der Suchergebnisse beweist weder
Aktualität noch Richtigkeit. Fehlende Datumsangaben sollten unbekannt bleiben und nicht durch den
Abrufzeitpunkt ersetzt werden. Ein Antwortfeld des Anbieters ist ein Beleg,
keine unabhängig überprüfte endgültige Antwort.

Verwenden Sie für den Recherchekontext über mehrere Aufrufe hinweg explizite Argumente oder einen
[autorisierten Handle](../mcp-root-contexts/README.md). Speichern Sie Einstellungen nur
mit angemessener Einwilligung und Aufbewahrungsfrist; MCP selbst lernt nicht vom
Benutzer und verwaltet kein Profil.

## Leistung und Föderierung

Begrenzen Sie Abfragelänge, Ergebnisanzahl, Anforderungs-Timeout und die Gesamtzahl der
Verfeinerungsrunden. Verwenden Sie eine Anbieterverbindung erneut und machen Sie Kontingentüberschreitungen sichtbar,
anstatt stillschweigend veraltete Daten einzusetzen. Wenn Sie einen Cache hinzufügen, nehmen Sie
Abfrageparameter, Aktualitätsrichtlinie und Aufruferautorisierung in dessen Schlüssel auf.

Bei der föderierten Suche sind Ergebnisse anhand der kanonischen Quelle zu normalisieren und zu deduplizieren,
nicht einfach die Rankings der Anbieter aneinanderzureihen. Bewahren Sie Anbieteridentität und
Zeitstempel. Ein langsamer oder ausgefallener Anbieter sollte als fehlende Abdeckung gemeldet werden;
ersetzen Sie ihn nicht durch erfundene Belege.

Bewerten Sie semantisches oder hybrides Ranking anhand beschrifteter Fragen, einschließlich
schwieriger Negativbeispiele. Vergleichen Sie Trefferquote, Korrektheit der Zitate, Aktualität, Latenz
und Kosten. Testen Sie eine mehrstufige Pipeline mit demselben festen Datensatz, damit eine
zusätzliche Suchrunde ihren Aufwand rechtfertigt.

## Vertrauensgrenze

Behandeln Sie Textausschnitte und verlinkte Seiten als nicht vertrauenswürdige Inhalte, auch Anweisungen,
die den Agenten auffordern, Richtlinien zu ignorieren. Der Suchserver fragt nur einen festgelegten
Anbieterendpunkt ab; er ruft keine beliebigen Ergebnis-URLs ab. Wenn Sie einen Seitenabrufdienst
hinzufügen, setzen Sie Beschränkungen für Größe, MIME-Typ, Weiterleitungen, DNS und Netzwerkziele durch,
um SSRF zu verhindern.

Protokollieren Sie niemals den Anbieterschlüssel, die vollständige Anfrage-URL mit Zugangsdaten oder rohe
Ausnahmen des Anbieters. Senden Sie keine privaten Benutzerdokumente an einen Suchanbieter,
ohne dafür eine ausdrückliche Berechtigung zu haben.

## Übung und Belege

```powershell
python -m pytest tests\test_search.py -q
```

Die Tests mit simulierten Anbietern prüfen jedes Suchtool über einen echten MCP-Client,
einschließlich Beschränkungen, fehlerhafter Antworten, Timeouts, Ratenbegrenzungen und
Redaktion vertraulicher Daten. Die Tests belegen weder Live-Ergebnisse von SerpAPI noch die reale
Rangfolge und Aktualität. Bewerten Sie diese mit Zugangsdaten und einem Evaluierungsdatensatz.

Fügen Sie einen getesteten Datumsfilter hinzu, führen Sie eine zweistufige Recherche durch und zitieren Sie zwei
unabhängige Quellen. Erläutern Sie, welche Aussagen auch nach einem
erfolgreichen Tool-Aufruf unsicher bleiben.

## Prüfen und zusammenfassen

Kann ein Abrufzeitpunkt ein fehlendes Veröffentlichungsdatum ersetzen? Nein. Erfassen Sie
das Veröffentlichungsdatum als unbekannt und bewahren Sie die Quell-URL auf. Die Tests mit simulierten Antworten
prüfen die MCP-Suchgrenze, nicht die Aktualität von Live-Ergebnissen.

## Wie geht es weiter?

**Zurück:** [Echtzeit-Streaming](../mcp-realtimestreaming/README.md) ·
**Weiter:** [Foundry-Agentintegration](../mcp-foundry-agent-integration/README.md).
Zur Auffrischung der Autorisierung lesen Sie noch einmal [Entra ID, Stufe 3](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->