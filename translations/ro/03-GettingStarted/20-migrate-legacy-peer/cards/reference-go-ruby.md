# Note de referință pentru Go și Ruby

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acestea sunt note de referință, nu un modul. Cursul nu are nicio
soluție Go sau Ruby, așa că nu există nimic aici de rulat împotriva transcrierii comune. Fiecare
notă răspunde la o întrebare pe care o pune de obicei o echipă de migrare, cu un link către
versiunea care oferă răspunsul.

> [!NOTE]
> **NEVERIFICAT:** Nici Go, nici Ruby nu au fost instalate sau rulate pentru acest laborator. Fiecare
> afirmație de mai jos este citată sau parafrazată din sursa etichetată și din notele de versiune
> către care trimite linkul.

## Go 1.9.0: HTTP cu stare negociază în mod discret o versiune inferioară

Go SDK 1.9.0 este o versiune axată pe remedieri și întărirea securității. Notele sale de
[versiune](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
spun că „nu adaugă nicio revizie nouă de protocol: `2026-07-28` rămâne cea mai nouă versiune
pe care o negociază SDK-ul”. Suportul pentru 2026-07-28 a fost adăugat în
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
iar acea versiune precizează setarea de verificat:

> Transportul HTTP cu fluxuri acceptă cereri la versiunea de protocol
> `2026-07-28` numai atunci când `StreamableHTTPOptions.Stateless = true`. Dacă vrei
> să expui noul protocol prin HTTP, setează `Stateless = true`; dacă vrei să
> păstrezi sesiunile cu stare, clienții tăi vor negocia o versiune inferioară până la `2025-11-25`.

Câmpul este `Stateless bool` în `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 în v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Comentariul său îl leagă de MCP fără stare
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). În
modul fără stare, handlerul acceptă numai `POST`, iar `GET` și `DELETE` primesc
`405 Method Not Allowed` (L157, L414-423).

**De ce contează pentru acest laborator.** Un server Go cu stare nu dă eroare pentru un
client modern. Răspunde, iar clientul ajunge la 2025-11-25. Python SDK 2.3.0 are chiar
un comentariu pentru acest caz: un server care răspunde `server/discover` dar
nu anunță nicio versiune modernă („comportamentul implicit cu fluxuri și stare din go-sdk face
asta”) primește versiunea de `initialize` rezervă (`mcp/client/_probe.py` L104-111). Aceasta este
retrogradarea silențioasă pe care o detectează `require_modern()` verificarea din acest laborator. Dacă
migrați un server HTTP Go, setați `Stateless = true` și verificați o urmă de execuție, nu doar
compilarea.

## Ruby 1.13.0: un autobuz de abonamente pentru mai multe procese

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
adaugă un autobuz de abonamente conectabil
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problema
pe care o rezolvă ține de scalare: un `subscriptions/listen` flux rămâne în
procesul care l-a acceptat, așa că o modificare publicată de un alt worker sau
replică nu ajungea niciodată la el. PR-ul numește aceasta „ultima componentă rămasă
a stării între procese în ciclul de viață modern”.

- Transmite un autobuz transportului HTTP cu fluxuri folosind cuvântul-cheie `subscription_bus:`
  «keyword»
  ([`streamable_http_transport.rb` L262 în v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Acesta trebuie să răspundă la `publish` și `subscribe`, altfel transportul generează
  `ArgumentError` (L380-382).
- Implementarea implicită `MCP::Server::SubscriptionBus` funcționează în cadrul unui singur proces
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Ghidul [abonamentelor](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  prezintă un autobuz susținut de Redis. SDK-ul nu include niciun adaptor pentru broker.

**Compară cu Python.** Lecția despre
[abonamente](../../19-subscriptions/README.md) folosește în Python
`InMemorySubscriptionBus` și menționează că replicile aflate în spatele unui echilibrator de sarcină au nevoie de
un `SubscriptionBus` susținut de un serviciu pub-sub partajat. PR-ul Ruby
spune că adaptează aceeași interfață ca cea din Python `SubscriptionBus` și TypeScript
`ServerEventBus`. În toate trei, întrebarea de proiectare este aceeași: care
proces păstrează fluxul și cum ajunge la el o modificare făcută în altă parte?

## Nivelurile nu sunt promisiuni privind funcționalitățile

În [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk), Go și Ruby sunt
ambele de nivel 1. Pagina despre [nivelurile SDK-urilor](https://modelcontextprotocol.io/community/sdk-tiers)
spune că extensiile de protocol, precum Tasks, „nu sunt obligatorii pentru niciun nivel”. Verifică
notele fiecărei versiuni pentru funcționalitatea de care ai nevoie.

Revino la [prezentarea generală a lecției](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->