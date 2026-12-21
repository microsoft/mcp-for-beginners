# Go- und Ruby-Referenzhinweise

> Diese Lektion bezieht sich auf [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dies sind Referenzhinweise, kein Lernpfad. Der Kurs enthält keine Go- oder Ruby-
Lösung, daher gibt es hier nichts, womit sich das gemeinsame Transkript ausführen ließe. Jeder
Hinweis beantwortet eine Frage, die sich ein Migrationsteam typischerweise stellt, mit einem Link zur
Version, die sie beantwortet.

> [!NOTE]
> **NICHT VERIFIZIERT:** Weder Go noch Ruby wurde für dieses Lab installiert oder ausgeführt. Jede
> Aussage unten ist aus der markierten Quelle und den Versionshinweisen, auf die sie verlinkt,
> zitiert oder sinngemäß wiedergegeben.

## Go 1.9.0: Zustandsbehaftetes HTTP handelt unauffällig eine niedrigere Version aus

Go SDK 1.9.0 ist eine Version mit Fehlerbehebungen und Härtungsmaßnahmen. In den
[Versionshinweisen](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
heißt es: „Es wird keine neue Protokollrevision hinzugefügt: `2026-07-28` bleibt die neueste Version,
die das SDK aushandelt“. Unterstützung für 2026-07-28 kam in
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
hinzu, und diese Version nennt die zu prüfende Einstellung:

> Der Transport für streambares HTTP akzeptiert Anfragen mit der Protokollversion
> `2026-07-28` nur dann `StreamableHTTPOptions.Stateless = true`. Wenn du
> das neue Protokoll über HTTP bereitstellen möchtest, setze `Stateless = true`; wenn du
> zustandsbehaftete Sitzungen beibehalten möchtest, handeln deine Clients herunter bis zu `2025-11-25`.

Das Feld ist `Stateless bool` auf `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 in v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Sein Kommentar verknüpft es mit sitzungslosem MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Im
zustandslosen Modus akzeptiert der Handler nur `POST`, und `GET` und `DELETE` erhalten
`405 Method Not Allowed` (L157, L414-423).

**Bedeutung für dieses Lab.** Ein zustandsbehafteter Go-Server schlägt bei einem modernen
Client nicht fehl. Er antwortet, und der Client landet bei 2025-11-25. Python SDK 2.3.0 enthält sogar
einen Kommentar zu diesem Fall: Ein Server, der mit `server/discover` antwortet, aber
keine moderne Version bewirbt („Das zustandsbehaftete streambare Standardverhalten von go-sdk macht
dies“) erhält den `initialize` Rückfall (`mcp/client/_probe.py` L104-111). Das ist
die stille Herabstufung, die der Schutzmechanismus dieses Labs `require_modern()` abfängt. Wenn du
einen Go-HTTP-Server migrierst, setze `Stateless = true` und prüfe eine Ablaufverfolgung, nicht nur
den Build.

## Ruby 1.13.0: ein Subscription-Bus für mehr als einen Prozess

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
fügt einen steckbaren Subscription-Bus hinzu
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Das
Problem, das er löst, betrifft die Skalierung: Ein `subscriptions/listen` Stream lebt in
dem Prozess, der ihn angenommen hat, sodass eine Änderung, die von einem anderen Worker oder
Replikat veröffentlicht wurde, ihn nie erreichte. Im PR wird dies als „das letzte verbleibende Stück
prozessübergreifenden Zustands im modernen Lebenszyklus“ bezeichnet.

- Übergib dem Streamable-HTTP-Transport einen Bus mit dem `subscription_bus:`
  Schlüsselwort
  ([`streamable_http_transport.rb` L262 in v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Er muss auf `publish` und `subscribe`antworten, andernfalls löst der Transport
  `ArgumentError` (L380-382).
- Der Standard `MCP::Server::SubscriptionBus` ist prozessintern
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Der [Leitfaden zu Abonnements](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  skizziert einen Redis-gestützten Bus. Im SDK wird kein Brokeradapter mitgeliefert.

**Vergleich mit Python.** Die
[Lektion zu Abonnements](../../19-subscriptions/README.md) verwendet Pythons
`InMemorySubscriptionBus` und merkt an, dass Replikate hinter einem Load Balancer
ein `SubscriptionBus` benötigen, das von einem gemeinsamen Publish-Subscribe-Dienst unterstützt wird. Im Ruby-PR
heißt es, dass dieselbe Schnittstelle wie bei Pythons `SubscriptionBus` und TypeScripts
`ServerEventBus`portiert wird. Die Designfrage ist in allen drei Fällen dieselbe: Welcher
Prozess hält den Stream, und wie erreicht ihn eine andernorts vorgenommene Änderung?

## Tiers sind keine Feature-Versprechen

Auf der [SDK-Liste](https://modelcontextprotocol.io/docs/sdk)sind Go und Ruby
beide Tier 1. Auf der [Seite zu den SDK-Tiers](https://modelcontextprotocol.io/community/sdk-tiers)
heißt es, dass Protokollerweiterungen wie Tasks „für kein Tier erforderlich sind“. Prüfe
die Versionshinweise jeder Version auf das Feature, das du benötigst.

Zurück zur [Lektionsübersicht](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->