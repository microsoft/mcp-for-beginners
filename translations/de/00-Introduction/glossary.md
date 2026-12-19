# MCP-Glossar

Verwenden Sie dieses Glossar, wenn Ihnen ein Begriff unbekannt ist, und kehren Sie dann zurück zum
[Lernleitfaden](../study_guide.md) oder [Einführung](./README.md).
Die Definitionen beschreiben MCP und nicht die Benutzeroberfläche einer bestimmten Hostanwendung.
Die letzten drei Einträge bezeichnen Microsoft-Foundry-Produkte und ein Kursmuster.

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Die unten aufgeführten Protokollverweise wurden am 3. Dezember 2026 überprüft.

## Begriff suchen

[MCP](#model-context-protocol-mcp), [Host](#host), [Client](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Tool](#tool), [Ressource](#resource), [Prompt](#prompt),
[Kontext](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schema](#schema), [SDK](#software-development-kit-sdk),
[Erkennung](#discovery), [Funktion](#capability),
[Anforderungsmetadaten](#request-metadata), [Ergebnistyp](#result-type),
[Zustandslos](#stateless), [Elicitation](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Erweiterung](#extension),
[Aufgabe](#task), [Authentifizierung](#authentication),
[Autorisierung](#authorization), [OAuth](#oauth), [Token](#access-token),
[Bereich](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Prompt-Injection](#prompt-injection), [Tool-Annotation](#tool-annotation),
[Paginierung](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Embedding](#embedding), [Roots](#roots), [Sampling](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-Bridge](#mcp-bridge)

## Model Context Protocol (MCP)

Ein offenes Protokoll zum Austausch von Kontext und zum Aufrufen von Funktionen zwischen
Anwendungen und Servern. MCP standardisiert die Client-/Server-Grenze, nicht die
API, die zum Aufrufen eines Modells verwendet wird. Beginnen Sie mit der [Einführung](./README.md).

## Host

Die Anwendung, die die Benutzeroberfläche, den Modellzugriff, Berechtigungen
und MCP-Clients koordiniert. Ein Editor kann beispielsweise ein Host sein. Der Host entscheidet, ob
ein vom Modell vorgeschlagener Tool-Aufruf gesendet wird; das Modell selbst ist nicht der MCP-Client.

## Client

Eine Protokollkomponente, die von einem Host erstellt wird, um mit einem MCP-Server zu kommunizieren.
Ein Host kann mehrere Clients verwalten, die jeweils einem anderen Server zugeordnet sind.
Erfahren Sie mehr über den Unterschied in den [Grundkonzepten](../01-CoreConcepts/README.md).

## Server

Ein lokaler Prozess oder ein Remotedienst, der MCP-Funktionen wie Tools,
Ressourcen und Prompts bereitstellt. Ein Rechner-Server kann ein `add` Tool anbieten, ohne
ein LLM auszuführen. Probieren Sie den [ersten Server](../03-GettingStarted/01-first-server/README.md).

## Großes Sprachmodell (LLM)

Ein Modell, das Sprache verarbeitet und generiert. Eine Anwendung kann einem LLM
Tool-Beschreibungen bereitstellen und es auffordern, Aufrufe vorzuschlagen. Die Anwendung kontrolliert weiterhin die
Ausführung und welche Ergebnisse mit dem Modell geteilt werden.

## Agent

Ein Anwendungsworkflow, der ein Modell nutzt, um bei der Auswahl von Aktionen zur Erreichung eines Ziels zu helfen.
Ein Agent kann MCP-Tools verwenden, aber MCP definiert weder seinen Planungsablauf noch
erteilt es ihm automatisch die Berechtigung zum Handeln.

## Tool

Ein benannter Vorgang, den ein Client mit strukturierten Argumenten aufrufen kann, etwa
`add(a, b)` oder eine Dokumentsuche. Tools können Nebenwirkungen haben. Ein Eingabeschema
beschreibt zulässige Argumente; es erteilt keine Berechtigung, diese auszuführen.

## Ressource

Daten, die ein Server über einen URI bereitstellt, zum Beispiel ein Dokument oder ein Datenbankschema.
Eine Ressourcenvorlage beschreibt eine Gruppe von URIs mit Parametern. Die Kenntnis eines
Ressourcen-URI gewährt keinen Zugriff auf dessen Inhalte.

## Prompt

Bei der gewöhnlichen KI-Nutzung eine Eingabe oder Anweisung, die einem Modell bereitgestellt wird. Ein **MCP-Prompt**
ist eine vom Server bereitgestellte, wiederverwendbare Nachrichtenvorlage, die ein Client abrufen kann,
gegebenenfalls mit Argumenten. Das Abrufen eines Prompts ruft für sich genommen kein Modell auf.
Vergleichen Sie [Tools, Ressourcen und Prompts](../04-PracticalImplementation/README.md).

## Kontext

Informationen, die einem Modell oder einer Anwendung bei der Ausführung einer Aufgabe helfen, etwa ein
Dokumentauszug oder ein Tool-Ergebnis. Kontext ist nicht automatisch vertrauenswürdig und
setzt Berechtigungen nicht außer Kraft. Erkunden Sie
[expliziten Kontext](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Der Mechanismus, der Protokollnachrichten überträgt. MCP definiert stdio- und Streamable-
HTTP-Bindings; beide übertragen dieselbe grundlegende Nachrichtenlogik. Siehe die offizielle
[Transportübersicht](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardeingabe und -ausgabe, die zum Austausch von Nachrichten mit einem
vom Client gestarteten Unterprozess verwendet werden. Diagnoseprotokolle gehören auf die Standardfehlerausgabe, (`stderr`),
nicht auf die Standardausgabe des Protokolls (`stdout`). Probieren Sie die
[stdio-Lektion](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Der standardmäßige HTTP-Transport für MCP. Jede Nachricht ist eine HTTP-POST-Anfrage an einen MCP-
Endpunkt; eine Antwort kann JSON oder ein auf die Anfrage beschränkter SSE-Stream sein. Eine MCP-Protokollsitzung ist
nicht erforderlich. Probieren Sie
[HTTP-Streaming](../03-GettingStarted/06-http-streaming/README.md).

## Server-Sent Events (SSE)

Ein HTTP-Antwortformat zum Streamen von Ereignissen von einem Server. Streamable HTTP
kann SSE-Framing verwenden; das ist nicht dasselbe wie der veraltete HTTP+SSE-Transport.
Eine SSE-Antwort beweist nicht, dass ein Modell generierten Text streamt.

## JSON-RPC

Ein strukturiertes Nachrichtenformat für Anfragen, Antworten, Fehler und Benachrichtigungen.
MCP verwendet JSON-RPC 2.0. Eine Anfrage hat eine ID, damit ihre Antwort zugeordnet werden kann; eine
Benachrichtigung fordert keine Antwort an.

## Schema

Eine maschinenlesbare Beschreibung einer Datenstruktur. Eingabeschemas für Tools verwenden
JSON Schema, um Argumente wie erforderliche Eigenschaften und Zahlentypen zu beschreiben.
Die Validierung prüft die Struktur, nicht die Berechtigung für einen Vorgang.

## Software Development Kit (SDK)

Eine Bibliothek und unterstützende Tools zur Implementierung eines Clients oder Servers in einer
Programmiersprache. SDK-Paketversionen und MCP-Spezifikationsrevisionen
sind unterschiedliche Bezeichner. Prüfen Sie die Abhängigkeiten des Beispiels und die unterstützte
Protokollrevision separat unter [Erste Schritte](../03-GettingStarted/README.md).

## Erkennung

Das Ermitteln der Versionen und Funktionen, die ein Server über
`server/discover`bekannt gibt. Erkennung ist keine Authentifizierung, und die Bekanntgabe unterstützter Funktionen ist keine
Berechtigung zum Aufrufen eines Tools. Siehe
[Servererkennung](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Funktion

Eine Erklärung, dass ein Client oder Server eine Funktion unterstützt. Clients geben ihre
Funktionen bei jeder Anfrage an; Server geben ihre über die Erkennung bekannt.
Für eine optionale Funktion ist die entsprechende Unterstützung auf beiden Seiten erforderlich.
Siehe die offizielle [Architektur](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Anforderungsmetadaten

Protokollinformationen, die in den Feldern einer Anfrage `_meta` übertragen werden, einschließlich der
Version und der Client-Funktionen. Streamable HTTP spiegelt außerdem ausgewählte Felder
in Headern wider. Metadaten sind kein Nachweis der Identität des Aufrufenden.

## Ergebnistyp

Das `resultType` Feld, das die Art des erfolgreichen Protokollergebnisses angibt,
zum Beispiel `complete` oder `input_required`. Ein JSON-RPC-Fehler ist eine separate Fehler-
Antwort und kein erfolgreiches Ergebnis. Erfahren Sie mehr in der
[Lektion zu Protokollfunktionen](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Zustandslos

Jede Protokollanfrage ist eigenständig, statt von einem früheren
Initialisierungshandshake oder einer Protokollsitzung abzuhängen. Anwendungen können
den Zustand dennoch explizit verwalten, zum Beispiel über autorisierte Handles. Zustandslos bedeutet
nicht, dass jeder Vorgang wiederholbar ist oder bedenkenlos erneut ausgeführt werden kann.

## Elicitation

Eine Möglichkeit für einen Server, im Rahmen einer Antwort zusätzliche Benutzereingaben anzufordern.
Der Host zeigt die Anfrage an und erfasst die genehmigten Eingaben. Im aktuellen
Protokoll wird hierfür das MRTR-Muster verwendet, nicht ein unaufgeforderter Server-Callback.

## Anfragen mit mehreren Roundtrips (MRTR)

Ein Muster, bei dem ein Server `input_required`zurückgibt, der Client die
angeforderten Eingaben erfasst und der Client den Vorgang mit Eingabeantworten
und einem undurchsichtigen Anfragestatus erneut versucht. Die neue Anfrage muss weiterhin autorisiert sein.
Siehe die offizielle [MRTR-Definition](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Erweiterung

Eine optionale Ergänzung zu MCP, für die eine explizite Unterstützung durch Funktionen erforderlich ist.
Erweiterungen sind nicht automatisch in jedem Host oder Server verfügbar.
Beispiele sind Tasks und MCP Apps; siehe die
[Spezifikationsübersicht](https://modelcontextprotocol.io/specification/2026-07-28).

## Aufgabe

In der optionalen Tasks-Erweiterung ein lang laufender Vorgang, der durch ein
Handle dargestellt wird, mit dem ein Client den Fortschritt prüfen und ein Ergebnis abrufen kann.
Dies ist nicht dasselbe wie ein gewöhnlicher Tool-Aufruf oder eine Kursübung.
Lesen Sie die [Grundkonzepte](../01-CoreConcepts/README.md) bevor Sie die Erweiterung verwenden.

## Authentifizierung

Feststellen, wer oder was eine Anfrage stellt. Die Validierung eines Berechtigungsnachweises
kann beispielsweise die Identität eines Aufrufenden feststellen. Dies unterscheidet sich davon, zu entscheiden,
welchen bestimmten Vorgang diese Identität ausführen darf.

## Autorisierung

Festlegen, worauf ein authentifizierter Aufrufender zugreifen oder welche Aktionen er ausführen darf. Wenden Sie sie auf jeden
Vorgang und jede angeforderte Ressource an, nicht nur zum Zeitpunkt des Verbindungsaufbaus.
Beginnen Sie mit [MCP-Sicherheit](../02-Security/README.md).

## OAuth

Ein Framework für delegierten Zugriff mithilfe von Zugriffstoken. Im MCP-
Autorisierungsablauf über HTTP ist der MCP-Server ein geschützter Ressourcenserver, und der MCP-
Client bezieht Token von einem Autorisierungsserver. OAuth allein ist kein Protokoll zur Benutzer-
anmeldung; OpenID Connect ergänzt eine Identitätsebene.
Siehe [MCP-Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
und die [OAuth-Übung](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Zugriffstoken

Ein Berechtigungsnachweis, der einem geschützten Dienst vorgelegt wird. Ein Server muss das
Token validieren, einschließlich Aussteller, vorgesehener Zielgruppe, Ablaufzeit und anwendbarer
Berechtigungen. Protokollieren Sie niemals Token und leiten Sie ein für einen Dienst bestimmtes Token nicht als Abkürzung an
einen anderen Dienst weiter.

## Bereich

Eine benannte Berechtigung, die im Rahmen eines Autorisierungsablaufs angefordert oder gewährt wird.
Ein Bereich schränkt den Zugriff ein; er ersetzt keine Prüfungen der konkreten Daten oder des
Vorgangs. Fordern Sie nur die erforderlichen Berechtigungen an.

## Proof Key for Code Exchange (PKCE)

Ein OAuth-Schutz, der den Austausch eines Autorisierungscodes an ein vom Client
generiertes Geheimnis namens Code-Verifier bindet. Die Autorisierungsanfrage sendet
eine daraus abgeleitete Challenge; die Tokenanfrage weist den Besitz des Verifiers nach.
Die MCP-Autorisierung verwendet die S256-Challenge-Methode.

## JSON Web Token (JWT)

Ein Format zur Darstellung von Claims, das häufig für Zugriffstoken verwendet wird. Ein signiertes JWT
ist nicht allein deshalb vertrauenswürdig, weil es decodiert werden kann: Prüfen Sie seine Signatur, den Aussteller,
die Zielgruppe, die Ablaufzeit und die anwendbaren Berechtigungen, bevor Sie es akzeptieren.
Siehe [Einfache Authentifizierung](../03-GettingStarted/11-simple-auth/README.md).

## Client-ID-Metadatendokument (CIMD)

Ein OAuth-Client-Metadatendokument, das über eine HTTPS-URL abgerufen wird, die als Client-ID dient.
Der Autorisierungsserver validiert das Dokument und die darin registrierten Weiterleitungs-
adressen. Das Dokument beschreibt einen Client; es gewährt keinen Zugriff auf Daten.
Siehe [MCP-Autorisierung](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamische Clientregistrierung (DCR)

Ein OAuth-Mechanismus zur programmgesteuerten Registrierung eines Clients. DCR ist in
MCP 2026-07-28 veraltet; neue Integrationen sollten je nach Bedarf Client-ID-Metadatendokumente
oder eine Vorabregistrierung verwenden. Das
[Vergleichsbeispiel](../02-Security/samples/cimd-dcr-auth/README.md)
behält einen veralteten Pfad zu Lernzwecken bei, nicht als Standard für neue Arbeiten.

## Prompt-Injection

Nicht vertrauenswürdige Inhalte, die versuchen, ein Modell oder eine Anwendung von den vorgesehenen
Anweisungen abzubringen. Eine abgerufene Seite oder ein Tool-Ergebnis kann solche
Inhalte enthalten. Behandeln Sie externen Text als Daten und setzen Sie Berechtigungen außerhalb des Modells durch.
Entdecken Sie [Sicherheitskontrollen](../02-Security/mcp-security-controls.md).

## Tool-Annotation

Metadatenhinweise zu einem Tool, etwa `readOnlyHint`, `destructiveHint`, oder
`idempotentHint`. Hinweise helfen einem Client, Aufrufe zu erklären oder zu verarbeiten; sie sind keine
Sicherheitsdurchsetzung und kein Beleg dafür, dass ein Tool sicher ist.

## Paginierung

Die Rückgabe eines begrenzten Teils einer Liste mit einem Cursor für die nächste Seite.
Sie begrenzt die Antwortgröße und ermöglicht Clients, den Rest gezielt abzurufen.
Probiere [Paginierung](../04-PracticalImplementation/pagination/README.md).

## Retrieval-Augmented Generation (RAG)

Ein Anwendungsmuster, bei dem relevante Informationen abgerufen und einem
Modell vor der Antwortgenerierung bereitgestellt werden. MCP kann Abruf-Tools oder Daten
bereitstellen, definiert oder garantiert aber nicht die Qualität einer RAG-Pipeline.
Entdecke die [Datenbank- und RAG-Labs](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Eine numerische Repräsentation von Inhalten, die für Vorgänge wie die Ähnlichkeitssuche
verwendet wird. Ähnlichkeit ist kein Beweis für Korrektheit oder Zugriffsberechtigung auf ein Ergebnis.
Probiere [semantische Suche](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Ein veraltetes MCP-Feature zur Beschreibung relevanter Speicherortangaben im Dateisystem.
Roots dienten der Information und waren keine Zugriffskontrollgrenze. Übergebe bei neuen Entwicklungen
genehmigte Pfade über Tool-Argumente, Ressourcen-URIs oder die Serverkonfiguration
und setze den Zugriff unabhängig davon durch.

## Sampling

Ein veraltetes MCP-Feature, über das ein Server ein Modell beim Client zur Generierung
auffordern konnte. Das bedeutet nicht, dass die gewöhnliche Modellgenerierung veraltet ist.
Verwende für neue serverseitige Integrationen eine ausdrücklich autorisierte
API eines Modellanbieters; siehe [direkte Generierung durch den Anbieter](../05-AdvancedTopics/mcp-sampling/README.md).
Das offizielle [Verzeichnis veralteter Features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
unterscheidet veraltete von entfernten Features.

## Foundry Toolkit

Microsoft Foundry Toolkit für Visual Studio Code: eine Erweiterung zum Erstellen
und Testen von Agents, Modellen und MCP-Servern in deinem Editor. Es ist ein
Entwicklungstool, kein MCP-Endpunkt, kann aber Startcode
für eine [Foundry Toolbox](#foundry-toolbox)generieren. Es ist keine [MCP-Bridge](#mcp-bridge).
Probiere die [Lektion zum Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
oder lies die [Learn-Übersicht](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Ein verwalteter MCP-Endpunkt in einem Microsoft-Foundry-Projekt. Er bietet Agents einen
Endpunkt für zahlreiche Tools, etwa MCP-Server, OpenAPI, A2A und Websuche,
und benötigt Azure (kostenpflichtige Ressourcen). Ein Tool mit der Kennzeichnung `require_approval=always`
verhindert nicht `tools/call`; der Code des Agents muss zuerst den Nutzer fragen.
Die Kompatibilität mit MCP 2026-07-28 wurde nicht getestet
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Vergleiche [Foundry Toolkit](#foundry-toolkit) und [MCP bridge](#mcp-bridge), oder
lies die [Toolbox-Übersicht](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

In diesem Kurs bietet der Host-Code einem Foundry-Agent die Tools eines MCP-Servers
als Funktionstools an. Der Host prüft eine Zulassungsliste, bittet dich um die Genehmigung jedes
Aufrufs, führt ihn mit einem MCP-Client aus und gibt das Ergebnis zurück. Es ist ein Kurs-
muster, kein Microsoft-Produkt, und unterscheidet sich von
[Foundry Toolbox](#foundry-toolbox) und [Foundry Toolkit](#foundry-toolkit).
Siehe [Lektion 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
und [Funktionsaufrufe in Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Weiterlernen

Zurück zum [fünfstufigen Lernpfad](../study_guide.md#five-stage-learning-path)
oder [den Kernkonzepten](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->