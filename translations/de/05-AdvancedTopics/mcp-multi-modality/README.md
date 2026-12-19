# Multimodale MCP-Inhalte zurückgeben

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Verwenden Sie Python **3.13.17** und `mcp` **2.3.0**, festgelegt in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stufe 5 · Fortgeschritten · Geschätzte Dauer: 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie [Modul 09](../../09-CaseStudy/README.md),
ab und bereiten Sie anschließend die [lokale Testumgebung](../README.md#run-and-validate).
Multimodale Inhalte kombinieren Formate wie Text, Bilder und Audio.
Ein MIME-Typ identifiziert ein Inhaltsformat, zum Beispiel `image/png`.
Server-Side Request Forgery (SSRF) veranlasst einen Server, ein nicht vorgesehenes
Netzwerkziel abzurufen.
Puls-Code-Modulation (PCM) stellt Ton als Folge digitaler Abtastwerte dar.

## Lernziele

- Bild- und/Audioübertragung von der Modellanalyse oder -generierung unterscheiden.
- Mehrere typisierte Inhaltsblöcke von einem Tool zurückgeben.
- MIME-Typen beibehalten und Nutzlastgröße und Herkunft validieren.
- Eine barrierefreie Textalternative für nicht-textuelle Ausgaben entwerfen.

## Beispiel ausführen

Das `media_preview` Tool in [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
liefert ein tatsächliches `CallToolResult` zurück, das Text, ein base64-kodiertes PNG und
eine kurze PCM-WAV-Datei enthält. Das SDK serialisiert `mimeType` und das erforderliche
`resultType: "complete"` Feld.

Das Medium ist ausdrücklich **synthetisch**: ein Ein-Pixel-Bild und 0,1 Sekunden
Stille. Es handelt sich nicht um eine Behauptung von Bildverständnis, Spracherkennung oder Live-
Anbietergenerierung. Der begleitende Text beschreibt genau, was zurückgegeben wurde.

Führen Sie in `05-AdvancedTopics`, folgenden Befehl aus:

```powershell
python -m pytest tests\test_advanced.py -q
```

Der offizielle SDK-Client ruft das Tool auf; der Test decodiert das zurückgegebene Bild
und WAV, prüft die PNG-Signatur und liest die Anzahl der Audioframes. Um
den Server interaktiv zu erkunden, konfigurieren Sie Ihren MCP-Host so, dass er
`samples\advanced_server.py` mit derselben Python-Umgebung startet.
Rechnen Sie mit der Pass-/Fail-Zusammenfassung von pytest; ein erfolgreicher Test bestätigt die
Nutzlasten dieser Fixture, nicht dass ein Modell sie versteht. Wenn `mcp` nicht importiert werden kann,
aktivieren Sie die Umgebung aus der [Moduleinrichtung](../README.md#run-and-validate).

## Analyse- und Generierungsgrenzen

MCP-Inhaltsblöcke transportieren typisierte Daten. Ein Anbieter muss weiterhin Bild-
analyse, Transkription oder Synthese durchführen. Verwenden Sie eine konfigurierte Bereitstellung, die
die Modalität und ihre dokumentierte API unterstützt. Gehen Sie nicht davon aus, dass irgendein Chat- oder
Responses-Modell Audio- oder Bildgenerierung unterstützt.

Die [Lektion zu direkten Anbietern](../mcp-sampling/README.md) zeigt die Isolierung von Anmeldedaten
und die Anbietereinbindung anhand eines getesteten Textgenerierungstools. Wenden Sie
diese Grenzen beim Hinzufügen eines Medienanbieters an: Testen Sie die genaue Anforderungsstruktur,
Modell-/Bereitstellungsfunktionen, Antwortkonvertierung und Fehlerbehandlung. Das lokale
Beispiel testet keine Live-Bild- oder Audioanalyse und -generierung; dafür
ist ein konfigurierter Anbieter erforderlich.

## Sicherheit und Benutzerfreundlichkeit

Unterstützte MIME-Typen auf eine Zulassungsliste setzen und/Nutzlasten vor der Verarbeitung decodieren und validieren.
Grenzwerte für kodierte Größe, dekodierte Abmessungen, Audiodauer und Anbieterkosten
festlegen. Laden Sie keine beliebigen Pfade und folgen Sie keinen vom Modell bereitgestellten Medien-URLs ohne
Autorisierung und SSRF-Schutzmaßnahmen. Scannen oder isolieren Sie nicht vertrauenswürdige Codecs entsprechend
Ihrer Bereitstellung.

Eingebetteten Text und transkribierte Sprache als nicht vertrauenswürdige Eingaben behandeln. Sie können
Anweisungen enthalten, aber diese Anweisungen setzen die Anwendungsrichtlinien nicht außer Kraft.
Vertrauliche Medien aus Protokollen heraushalten und vor dem Senden an einen
externen Anbieter die Einwilligung einholen. Eine aussagekräftige Textalternative zurückgeben und die Quellenangabe
und Zeitstempel, sofern zutreffend, beibehalten.

## Übung

Ersetzen Sie das synthetische Bild durch eine lokale Fixture auf der Zulassungsliste. Fügen Sie ein Größenlimit
und Tests für eine ungültige Nutzlast und einen ungültigen MIME-Typ hinzu. Entwerfen Sie anschließend ein
anbietergestütztes Transkriptionstool mit expliziten Anforderungen an Datenaufbewahrung und Genehmigung
; kennzeichnen Sie es nicht als verifiziert, bevor Sie die Live-API getestet haben.

## Prüfung und Zusammenfassung

Bedeutet der Empfang eines PNG-Inhaltsblocks, dass ein Modell das Bild interpretiert hat? Nein.
MCP transportiert die typisierten Inhalte; ein separates Modell oder ein Anbieter führt
die Analyse durch. Die Fixture enthält ein synthetisches Pixel, Stille und eine Text-
alternative, die sie beschreibt.

## Wie geht es weiter?

**Zurück:** [Integration](../mcp-integration/README.md) ·
**Weiter:** [expliziter Kontext](../mcp-root-contexts/README.md).
Zur Auffrischung der Autorisierung lesen Sie erneut die [OAuth-Lektion aus Stufe 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->