# Go ja Ruby viitemärkmed

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Need on viitemärkmed, mitte õpperada. Kursusel pole Go ega Ruby
lahendust, seega pole siin midagi ühise transkripti alusel käivitada. Iga
märkus vastab ühele küsimusele, mida migratsioonitiim kipub esitama, ning viitab
väljalaskele, mis sellele vastuse annab.

> [!NOTE]
> **KINNITAMATA:** Selles laboris ei installitud ega käivitatud Go-d ega Ruby't. Kõik
> alltoodud väited on tsiteeritud või ümber sõnastatud märgistatud lähtekoodist ja
> viidatud väljalaskemärkmetest.

## Go 1.9.0: olekupõhine HTTP lepib vaikselt madalama versiooniga kokku

Go SDK 1.9.0 on parandustele ja tugevdamisele keskenduv väljalase. Selle
[väljalaskemärkmed](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
ütlevad, et „see ei lisa uut protokolliversiooni: `2026-07-28` on jätkuvalt uusim versioon
millega SDK lepib kokku”. 2026-07-28 tugi saabus versioonis
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
ning selles väljalaskes nimetatakse kontrollitav seade:

> Voogedastatava HTTP transpordiga aktsepteeritakse päringuid protokolliversiooniga
> `2026-07-28` ainult siis, kui `StreamableHTTPOptions.Stateless = true`. Kui soovite
> uut protokolli HTTP kaudu kasutada, määrake `Stateless = true`; kui soovite
> säilitada olekupõhised seansid, lepivad teie kliendid kokku versioonis `2025-11-25`.

Väli `Stateless bool` on `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 versioonis v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Selle kommentaar seob selle seanssideta MCP-ga
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
olekuta režiimis aktsepteerib käsitleja ainult `POST`, `GET` ja `DELETE` saavad
`405 Method Not Allowed` (L157, L414-423).

**Miks see selle labori jaoks oluline on.** Olekupõhine Go server ei tõrju kaasaegset
klienti. See vastab ja klient kasutab versiooni 2025-11-25. Python SDK 2.3.0-s on isegi
selle juhtumi kohta kommentaar: server, mis vastab versiooniga `server/discover` aga
ei teata ühestki kaasaegsest versioonist („go-sdk olekupõhine streamable vaikeväärtus teeb
seda”) saab `initialize` varuversiooni (`mcp/client/_probe.py` L104-111). See on
vaikne versiooni alandamine, mille selle labori `require_modern()` kaitse püüab kinni. Kui
migreerite Go HTTP-serveri, määrake `Stateless = true` ja kontrollige jälge, mitte ainult
järku.

## Ruby 1.13.0: tellimusbuss mitme protsessi jaoks

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
lisab ühendatava tellimusbussi
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). See
lahendab skaleerimisprobleemi: `subscriptions/listen` asub
selle protsessi mälus, mis selle vastu võttis, mistõttu teise töötaja või
koopia avaldatud muudatus selleni ei jõudnud. PR nimetab seda „ainsaks allesjäänud
protsessideülese oleku osaks tänapäevases elutsüklis”.

- Edastage Streamable HTTP transpordile buss argumendiga `subscription_bus:`
  märksõna
  ([`streamable_http_transport.rb` L262 versioonis v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  See peab toetama meetodeid `publish` ja `subscribe`, muidu tõstatab transport vea
  `ArgumentError` (L380-382).
- Vaikimisi `MCP::Server::SubscriptionBus` on protsessisisene
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Tellimuste [juhend](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  kirjeldab Redis-toega bussi. SDK-ga ei tarnita ühtegi brokeriadapterit.

**Võrdlus Pythoniga.** Tellimuste
[õppetund](../../19-subscriptions/README.md) kasutab Pythoni
`InMemorySubscriptionBus` ja märgib, et koormuse tasakaalustaja taga olevad koopiad vajavad
jagatud teenusega toetatud `SubscriptionBus` . Ruby PR
ütleb, et see toob üle sama liidese nagu Pythoni `SubscriptionBus` ja TypeScripti
`ServerEventBus`. Kõigis kolmes on kujundusküsimus sama: milline
protsess hoiab voogu ja kuidas jõuab mujal tehtud muudatus selleni?

## Tasemed ei ole funktsioonilubadused

Lehel [SDK-de loend](https://modelcontextprotocol.io/docs/sdk)on Go ja Ruby
mõlemad 1. tasemel. Leht [SDK tasemete kohta](https://modelcontextprotocol.io/community/sdk-tiers)
ütleb, et protokollilaiendused, näiteks Tasks, „pole ühegi taseme jaoks nõutavad”. Kontrollige
vajaliku funktsiooni kohta iga väljalaske märkmeid.

Tagasi [õppetunni ülevaatesse](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->