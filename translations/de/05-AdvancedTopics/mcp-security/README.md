# Eine fortschrittliche MCP-Anwendung absichern

Diese Lektion richtet sich nach [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die Python-Beispiele verwenden **3.13.17** und `mcp` **2.3.0**. Das abgesicherte Java-Beispiel
verwendet Java **25.0.5.1+2**, Spring AI **2.1.0**, und das MCP Java SDK **2.2.0**.
Siehe die [Python-Versionsvorgaben](../../../../05-AdvancedTopics/requirements.txt) sowie das
[OAuth-Beispiel](../mcp-oauth2-demo/README.md) für die vollständige Einrichtung.

**Phase 5 · Fortgeschritten · Geschätzte 60–120 Minuten**, ohne Einrichtung, Downloads
und Cloud-Bereitstellung. Schließen Sie zuerst [Sicherheit in Modul 02](../../02-Security/README.md),
[einfache Authentifizierung](../../03-GettingStarted/11-simple-auth/README.md),
und die [OAuth](../mcp-oauth2-demo/README.md) und
[Entra ID](../mcp-security-entra/README.md) Lektionen in Phase 3 ab.

Eine Autorisierungsentscheidung klärt, ob ein authentifizierter Aufrufer eine Operation ausführen darf.
Eine Einwilligung dokumentiert die Erlaubnis einer Person; sie ersetzt nicht
die Autorisierungsprüfung des Servers. Serverseitige Anfragenfälschung (SSRF) tritt auf,
wenn ein Angreifer einen Server dazu bringt, ein unbeabsichtigtes Netzwerkziel abzurufen.
Websiteübergreifende Anfragenfälschung (CSRF) bringt einen Browser dazu, eine unerwünschte
Anfrage mit den bereits vorhandenen Zugangsdaten eines Nutzers zu senden.
Eine Anfrage mit mehreren Kommunikationsrunden (MRTR) ermöglicht einem Server, Eingaben anzufordern, bevor der Client
den Vorgang mit einer Antwort erneut versucht.

## Lernziele

- Authentifizierung, Autorisierung, Einwilligung und Modellsicherheit voneinander trennen.
- Aktuelle OAuth-Discovery- und Anforderungen an ressourcengebundene Tokens anwenden.
- Confused-Deputy-Verhalten, Token-Passthrough, SSRF und den Missbrauch von Handles verhindern.
- Die Tool-Ausführung begrenzen und abgerufene Anweisungen als nicht vertrauenswürdige Daten behandeln.
- Betriebsüberwachung und Lieferkettenkontrollen planen, ohne deren Abdeckung zu übertreiben.

## Die Vertrauensgrenzen identifizieren

Ein MCP-Host enthält Client-Komponenten, die mit Servern kommunizieren. Ein Modell kann
einen Tool-Aufruf vorschlagen, aber Host und Server bleiben für die Richtlinien verantwortlich.
Tool-Beschreibungen, Prompts und Ausgabeannotationen sind keine Autorisierung.
Authentifizieren Sie den Aufrufer, prüfen Sie die Berechtigungen für den Vorgang und validieren Sie dessen
Argumente, holen Sie die erforderliche Zustimmung ein und führen Sie ihn erst dann aus.

Bei stdio startet der Host einen lokalen Prozess und stellt Anmeldedaten über
dessen Umgebung oder einen Secret-Mechanismus bereit. HTTP-OAuth-Flows sind nicht der
Authentifizierungsmechanismus für stdio. Ein lokaler Prozess benötigt dennoch Dateisystemisolierung,
geringstmögliche Berechtigungen und eine geprüfte Startkonfiguration.

## HTTP-Autorisierungscheckliste

Verwenden Sie die normative
[Autorisierungsspezifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
zusammen mit den
[bewährten Sicherheitspraktiken](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Grenze | Erforderliches Implementierungsverhalten |
| --- | --- |
| Ressourcenerkennung | RFC-9728-Metadaten und eine öffentliche 401-Challenge |
| Ausstellerermittlung | RFC 8414 validieren/OpenID-Connect-Ausstellermetadaten |
| Browserablauf | PKCE S256, state und exakt registrierte Weiterleitungs-URIs |
| Token-Ziel | RFC 8707 `resource` für die kanonische MCP-Ressource |
| Autorisierungsantwort | Den erwarteten Aussteller binden; vorhandene Angaben validieren `iss` |
| Angekündigte `iss` Unterstützung | Fehlende Angaben zurückweisen `iss` wenn die Unterstützung angekündigt ist |
| Tokenvalidierung | Signatur, Aussteller, Zielgruppe, Ablaufzeit, Scopes oder Rollen |
| Anmeldedatenspeicherung | Anmeldedaten nach Autorisierungsserver-Aussteller isolieren |
| Clientregistrierung | CIMD oder Vorabregistrierung; DCR ist veraltet |

Verwenden Sie für interaktive Clients den Authorization-Code-Flow mit PKCE S256. Senden Sie
RFC 8707 `resource` sowohl in Autorisierungsanfragen als auch in Tokenanfragen. Erfassen Sie den
erwarteten Aussteller zusammen mit der PKCE-Transaktion und vergleichen Sie jede vorhandene Antwort
`iss` durch exakten Zeichenfolgenvergleich, bevor Sie den Code einlösen. Wenn die Metadaten festlegen, dass
`authorization_response_iss_parameter_supported: true`, weisen Sie das Fehlen von
`iss` ebenfalls zurück. Validieren Sie das Token und die vorgangsspezifischen Berechtigungen bei jeder
Ressourcenanfrage, nicht nur während der Discovery.

Client-ID-Metadatendokumente bevorzugen (CIMD) sofern unterstützt, oder
Vorregistrierung. Verwenden Sie Client-Anmeldedaten nach einem Wechsel des Ausstellers nicht erneut.

CIMD macht beliebige HTTPS-Metadaten nicht sicher. Begrenzen Sie Abrufgröße und -dauer,
validieren Sie Weiterleitungen, lösen Sie Zieladressen auf und validieren Sie sie erneut und blockieren Sie
private, Loopback-, linklokale und Cloud-Metadatenziele, sofern sie nicht ausdrücklich
durch eine separate Richtlinie für die lokale Entwicklung autorisiert sind. Wenden Sie dieselben SSRF-
Schutzmaßnahmen auf Ressourcenmetadaten, Aussteller-Metadaten und toolgesteuerte URL-Abrufe an.

Öffentliche Clients können kein Client-Geheimnis aufbewahren. Vertrauliche Clients müssen
ihre Zugangsdaten schützen, vorzugsweise mithilfe einer verwalteten Identität oder eines sicheren Zugangsdaten-
Speichers. Verwenden Sie nicht die Fähigkeit eines Modells, ein Geheimnis zu wiederholen, zur Authentifizierung.

## Keine Token-Weitergabe

Der MCP-Server muss Tokens ablehnen, die nicht für seine eigene Ressourcen-Zielgruppe ausgestellt wurden.
Akzeptieren Sie kein Token, das für Microsoft Graph oder Foundry bestimmt ist, und leiten Sie es
unverändert weiter. Beschaffen Sie separate nachgelagerte Anmeldedaten über einen ausdrücklich
autorisierten Austausch, delegierten Flow oder eine Workload-Identität. Erzwingen Sie sowohl die
Autorisierung des MCP-Vorgangs als auch die Autorisierung der nachgelagerten API.

Wenn Sie als OAuth-Proxy fungieren, holen Sie **die Zustimmung pro Client ein, bevor Sie** mit dem Start
des Upstream-Ablaufs fortfahren. Verknüpfen Sie die Zustimmung mit dem Benutzer, der Client-ID, den Scopes und der genauen
Weiterleitungs-URI. Das vorhandene Zustimmungs-Cookie eines Upstream-Anbieters berechtigt keinen
neu registrierten MCP-Client. Verwenden Sie CSRF-Schutz, einen einmalig verwendbaren state-Parameter und sichere
Cookies sowie Framing-Schutzmaßnahmen für die Browser-Zustimmung.

## Zustandslos heißt nicht erlaubnisfrei

Im aktuellen Kern gibt es keine Protokollsitzung und keinen Initialisierungshandshake.
Jede Anfrage enthält Version und Fähigkeiten in `_meta`; das HTTP-Routing verwendet
`Mcp-Method` und `Mcp-Name` wo erforderlich. Diese Felder sind nicht vertrauenswürdige Metadaten,
keine Identität. Autorisieren Sie niemals anhand eines Clientnamens, einer Verbindungs-ID oder einer gespeicherten
Sitzung.

Das [Kontextbeispiel](../../../../05-AdvancedTopics/samples/advanced_server.py) zeigt explizite
vom Server ausgestellte Handles mit Ablauf, Widerruf und Besitzerprüfungen. Seine Betriebssystembenutzer-
bindung gilt nur für lokales stdio. Ein Remote-Server muss Handles an den
validierten Prinzipal binden und jede Verwendung anhand eines gemeinsamen Speichers erneut autorisieren. Schutz vor Erraten
allein ist keine Autorisierung.

MRTR `requestState` ist vom Angreifer kontrolliert, wenn es vom Client zurückgegeben wird.
Schützen Sie den Zustand, der die Geschäftslogik beeinflusst, durch Integritäts-, Principal-, Vorgangs-
Parameter- und Ablaufzeitbindung. Erzwingen Sie serverseitig die einmalige Verwendung für
einmalige Aktionen. Verstehen Sie die Formularabfrage nicht als Ersatz für
Authentifizierung oder Genehmigung eines Seiteneffekts.

## Lokale Transportsteuerungen

Der [HTTP-Fixture-Server](../../../../05-AdvancedTopics/samples/http_server.py) bindet an `127.0.0.1`
und aktiviert explizite Host- und Origin-Allowlists. Er stellt nur arithmetische Funktionen bereit
und ist **nicht** ein abgesicherter Produktionsendpunkt. Loopback- und Origin-Prüfungen
erschweren DNS-Rebinding; sie ersetzen keine Authentifizierung.

Verwenden Sie die [OAuth-Begrüßung](../mcp-oauth2-demo/README.md) für den geschützten lokalen
Maschinen-zu-Maschinen-Ablauf. Seine Tests prüfen die tatsächliche Tokenausstellung und die Zurückweisung falscher
Ressourcen, Aussteller- und Zielgruppenprüfungen sowie Tool-Aufrufe mit dem offiziellen SDK.
Es handelt sich nicht um einen Autorisierungsserver für den Produktionseinsatz oder eine Implementierung der Browseranmeldung.

## Sicherheit von Modellen und Tools

Behandle Such-Snippets, Dokumente, Tool-Ausgaben und Agentenargumente als
nicht vertrauenswürdige Daten. Halte Anweisungen getrennt, bewahre die Herkunft und erlaube nur
Tools und Ziele auf der Allowlist. Verlange eine ausdrückliche Genehmigung für sensible Aktionen.
Begrenze Eingabegröße, Ausgabegröße, Parallelität, Ausführungszeit und Anbieterkosten.
Verwende Prozess/Container-Isolierung für ausführbare Workloads; stelle weder eine
uneingeschränkte Shell noch ein Datei-Schreibwerkzeug als Anfängerbeispiel bereit.

Microsoft Prompt Shields und Azure AI Content Safety können zusätzliche Erkennungs
signale hinzufügen; sie belegen nicht, dass Prompt-Injection abgewehrt wird, und ersetzen keine Autorisierungs
grenze. Testen Sie falsch-positive und falsch-negative Ergebnisse, Ausfälle und Datenaufbewahrungsanforderungen
, bevor Sie sie aktivieren. Hier wird keine Live-Integration von Content Safety
behauptet.

## Überwachung und Lieferkette

Schreiben Sie stdio-Protokolle nach stderr und verwenden Sie OpenTelemetry oder Ihre genehmigte Telemetrie
Pipeline für Bereitstellungen. Schwärzen Sie Token, API-Schlüssel in Abfragezeichenfolgen und personenbezogene
Inhalte sowie rohe Provider-Ausnahmen. Erfassen Sie Vorgangsnamen und sichere Status
codes, Zeitdauern, Korrelationskennungen und Richtlinienentscheidungen. Beschränken Sie den Zugriff auf
Telemetriedaten und legen Sie die Aufbewahrungsdauer bewusst fest.

Fixieren Sie Abhängigkeiten, prüfen Sie Upstream-Releases, führen Sie native Abhängigkeitsscans durch,
und bewahren Sie getestete Lockfiles auf, wenn das Ökosystem sie verwendet. Ein bestandener Unit-Test
belegt nicht die Abdeckung eines Abhängigkeitsscans. Prüfen Sie gemeldete
Sicherheitsbefunde über den vertraulichen Sicherheitsprozess des Repositorys.

## Übung und Belege

Von `05-AdvancedTopics`, führen Sie aus:

```powershell
python -m pytest tests -q
```

Untersuchen Sie die gezielten Tests zu falschen Eigentümern,/abgelaufenen Handles, ungültigem Host und
Origin, Protokollversionsfehlern, Provider-Ausfällen und ausdrücklicher Foundry-
Genehmigung. Führen Sie die separaten Java-Beispieltests wie dokumentiert in ihrem Verzeichnis aus.
Diese Prüfungen sind weder ein Penetrationstest noch eine Sicherheitsfreigabe.
Diese Prüfungen testen weder Entra in einer Live-Umgebung noch externes OAuth, Azure-Bereitstellungen oder
Sicherheitsdienste; dafür sind konfigurierte Ressourcen und Anmeldedaten erforderlich.

## Überprüfen und zusammenfassen

Ist ein OAuth-Token für eine andere API ausreichend, um diese MCP-Ressource aufzurufen? Nein.
Prüfen Sie die vorgesehene Zielgruppe des Tokens und die Berechtigung für jeden Vorgang.
Discovery-Metadaten und ein vom Client bereitgestellter Bezeichner sind kein Identitätsnachweis.

## Wie geht es weiter

**Zurück:** [Skalierung](../mcp-scaling/README.md) ·
**Weiter:** [Websuche](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->