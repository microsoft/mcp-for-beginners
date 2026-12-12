# Note de referință pentru Go și Ruby

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acestea sunt note de referință, nu un parcurs. Cursul nu are o soluție Go sau Ruby
și, prin urmare, nu există nimic aici de rulat în raport cu transcrierea comună. Fiecare
notă răspunde la o întrebare pe care echipele de migrare tind să o pună și include un link către
versiunea care oferă răspunsul.

> [!NOTE]
> **NEVERIFICAT:** Go și Ruby nu au fost instalate și nici rulate pentru acest laborator. Fiecare
> afirmație de mai jos este citată sau parafrazată din sursa etichetată și din notele versiunii
> la care trimite linkul.

## Go 1.9.0: negocierea HTTP cu stare face în liniște downgrade

Go SDK 1.9.0 este o versiune de remedieri și consolidare. Notele
[versiunii](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
spun că „nu adaugă nicio revizie nouă a protocolului: `2026-07-28` rămâne cea mai recentă versiune
negociată de SDK”. Suportul pentru 2026-07-28 a fost adăugat în
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
iar acea versiune indică setarea de verificat:

> Transportul HTTP cu streaming acceptă solicitări la versiunea de protocol
> `2026-07-28` numai atunci când `StreamableHTTPOptions.Stateless = true`. Dacă vrei
> să expui noul protocol prin HTTP, setează `Stateless = true`; dacă vrei să
> păstrezi sesiunile cu stare, clienții tăi vor negocia o versiune inferioară, până la `2025-11-25`.

Câmpul `Stateless bool` este activat în `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 din v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Comentariul său îl leagă de MCP fără sesiuni
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). În
modul fără stare, handlerul acceptă doar `POST`, iar `GET` și `DELETE` obțin
`405 Method Not Allowed` (L157, L414-423).

**De ce contează pentru acest laborator.** Un server Go cu stare nu respinge un
client modern. Răspunde, iar clientul ajunge la 2025-11-25. Python SDK 2.3.0 are chiar
un comentariu despre acest caz: un server care răspunde `server/discover` dar
nu anunță nicio versiune modernă („comportamentul implicit cu streaming și stare din go-sdk face
asta”) primește varianta `initialize` de rezervă (`mcp/client/_probe.py` L104-111). Acesta este
downgrade-ul silențios pe care îl `require_modern()` detectează verificarea acestui laborator. Dacă
migrezi un server HTTP Go, setează `Stateless = true` și verifică o trasă, nu doar
compilarea.

## Ruby 1.13.0: o magistrală de abonări pentru mai multe procese

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
adaugă o magistrală de abonări conectabilă
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problema
pe care o rezolvă ține de scalare: un `subscriptions/listen` flux există în
procesul care l-a acceptat, așa că o modificare publicată de un alt worker sau de o altă replică
nu ajungea niciodată la el. PR-ul numește acest lucru „ultima componentă rămasă a
stării dintre procese în ciclul de viață modern”.

- Transmite o magistrală transportului HTTP cu streaming folosind `subscription_bus:`
  cuvântul-cheie
  ([`streamable_http_transport.rb` L262 din v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Trebuie să răspundă la `publish` și `subscribe`, altfel transportul generează
  `ArgumentError` (L380-382).
- Valoarea implicită `MCP::Server::SubscriptionBus` funcționează în cadrul procesului
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Ghidul [despre abonări](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  schițează o magistrală susținută de Redis. SDK-ul nu include niciun adaptor de broker.

**Compară cu Python.** Lecția
[despre abonări](../../19-subscriptions/README.md) folosește varianta Python
`InMemorySubscriptionBus` și menționează că replicile din spatele unui echilibrator de sarcină au nevoie de
o `SubscriptionBus` susținută de un serviciu partajat de publicare-abonare. PR-ul Ruby
spune că adaptează același punct de extensie ca varianta Python `SubscriptionBus` și cea TypeScript
`ServerEventBus`. În toate trei, întrebarea de proiectare este aceeași: ce
proces deține fluxul și cum ajunge la el o modificare făcută în altă parte?

## Nivelurile nu sunt promisiuni privind funcționalitățile

În [lista SDK-urilor](https://modelcontextprotocol.io/docs/sdk), Go și Ruby sunt
ambele de nivel 1. Pagina despre [nivelurile SDK-urilor](https://modelcontextprotocol.io/community/sdk-tiers)
spune că extensiile de protocol precum Tasks „nu sunt obligatorii pentru niciun nivel”. Consultă
notele fiecărei versiuni pentru funcționalitatea de care ai nevoie.

Revino la [prezentarea generală a lecției](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->