# Note di riferimento per Go e Ruby

> Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Queste sono note di riferimento, non un percorso. Il corso non ha una soluzione per Go o Ruby,
quindi non c'è nulla da confrontare con la trascrizione condivisa. Ogni nota
risponde a una domanda che un team di migrazione tende a porsi e include un link alla
release che fornisce la risposta.

> [!NOTE]
> **NON VERIFICATO:** Go e Ruby non sono stati installati né eseguiti per questo laboratorio. Ogni
> affermazione riportata di seguito è citata o parafrasata dal codice sorgente con tag e dalle note di release
> a cui rimandano i link.

## Go 1.9.0: la negoziazione HTTP con stato effettua silenziosamente il downgrade

Go SDK 1.9.0 è una release di correzioni e rafforzamento. Le sue
[note di release](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
dicono che «non aggiunge alcuna nuova revisione del protocollo: `2026-07-28` rimane la versione più recente
negoziata dall'SDK». Il supporto per 2026-07-28 è arrivato in
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
e quella release indica l'impostazione da controllare:

> Il trasporto HTTP Streamable accetta richieste alla versione del protocollo
> `2026-07-28` solo quando `StreamableHTTPOptions.Stateless = true`Se vuoi
> esporre il nuovo protocollo tramite HTTP, imposta `Stateless = true`; se vuoi
> mantenere le sessioni con stato, i client negozieranno la versione precedente `2025-11-25`.

Il campo è `Stateless bool` su `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 in v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Il commento lo associa a MCP senza stato
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). In
modalità senza stato, il gestore accetta solo `POST`, e `GET` e `DELETE` ottengono
`405 Method Not Allowed` (L157, L414-423).

**Perché è importante per questo laboratorio.** Un server Go con stato non fa fallire un client
moderno. Risponde e il client finisce per usare 2025-11-25. Python SDK 2.3.0 ha persino
un commento per questo caso: un server che risponde `server/discover` ma
non pubblicizza alcuna versione moderna («l'impostazione predefinita di Go SDK per Streamable con stato fa
questo») ottiene il `initialize` ripiego (`mcp/client/_probe.py` L104-111). Questo è
il downgrade silenzioso che il controllo di questo laboratorio `require_modern()` intercetta. Se
migri un server HTTP Go, imposta `Stateless = true` e controlla una traccia, non solo
la compilazione.

## Ruby 1.13.0: un bus di sottoscrizione per più processi

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
aggiunge un bus di sottoscrizione collegabile
([richiesta di modifica #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Il
problema che risolve riguarda la scalabilità: uno `subscriptions/listen` stream rimane nel
processo che lo ha accettato, quindi una modifica pubblicata da un altro worker o
replica non lo raggiungeva. La richiesta di modifica definisce questo caso «l'ultimo elemento di stato
tra processi rimasto nel ciclo di vita moderno».

- Passa un bus al trasporto HTTP Streamable usando la `subscription_bus:`
  parola chiave
  ([`streamable_http_transport.rb` L262 in v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Deve rispondere a `publish` e `subscribe`, altrimenti il trasporto genera
  `ArgumentError` (L380-382).
- L'impostazione predefinita `MCP::Server::SubscriptionBus` è interna al processo
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- La [guida alle sottoscrizioni](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  illustra un bus basato su Redis. L'SDK non include alcun adattatore per broker.

**Confrontalo con Python.** La
[lezione sulle sottoscrizioni](../../19-subscriptions/README.md) usa quello di Python
`InMemorySubscriptionBus` e osserva che le repliche dietro un bilanciatore del carico hanno bisogno di
un `SubscriptionBus` basato su un servizio di pubblicazione-sottoscrizione condiviso. La richiesta di modifica per Ruby
afferma che porta lo stesso punto di estensione di quello di Python `SubscriptionBus` e TypeScript
`ServerEventBus`. La questione progettuale è la stessa in tutti e tre i casi: quale
processo ospita lo stream e come lo raggiunge una modifica effettuata altrove?

## I livelli non sono promesse sulle funzionalità

Nell' [elenco degli SDK](https://modelcontextprotocol.io/docs/sdk), Go e Ruby sono
entrambi di livello 1. La [pagina sui livelli degli SDK](https://modelcontextprotocol.io/community/sdk-tiers)
afferma che le estensioni del protocollo, come Tasks, «non sono richieste per alcun livello». Controlla
le note di ogni release per verificare la presenza della funzionalità che ti serve.

Torna alla [panoramica della lezione](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->