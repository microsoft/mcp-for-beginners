# Go ir Ruby informacinės pastabos

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai informacinės pastabos, o ne mokymosi takelis. Kurse nėra Go ar Ruby
sprendimo, todėl nėra ko palyginti su bendra transkripcija. Kiekviena
pastaba atsako į klausimą, kurį gali užduoti migravimo komanda, ir pateikia nuorodą į
tai atsakančią versiją.

> [!NOTE]
> **NEPATVIRTINTA:** Šioje laboratorinėje užduotyje nebuvo įdiegta ir paleista nei Go, nei Ruby. Visi
> toliau pateikti teiginiai cituojami arba perfrazuojami iš versijų žymomis pažymėto šaltinio ir su juo susietų
> versijų pastabų.

## Go 1.9.0: būseną išsaugantis HTTP tyliai pasirenka žemesnę versiją

Go SDK 1.9.0 versijoje ištaisytos klaidos ir sustiprintas patikimumas. Jos
[versijos pastabose](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
teigiama: „nauja protokolo versija nepridedama: `2026-07-28` naujausia versija tebėra
ta, dėl kurios SDK susitaria“. 2026-07-28 palaikymas atsirado
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
o toje versijoje nurodytas nustatymas, kurį reikia patikrinti:

> Srautinis HTTP transportas priima užklausas, kuriose nurodyta protokolo versija
> `2026-07-28` tik tada, kai `StreamableHTTPOptions.Stateless = true`Jei norite
> naudoti naują protokolą per HTTP, nustatykite `Stateless = true`; jei norite
> išlaikyti būseną turinčias sesijas, jūsų klientai susiderės žemesnę versiją iki `2025-11-25`.

Laukas yra `Stateless bool` nustatytas į `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 versijoje v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Jo komentare nurodoma, kad tai susiję su MCP be sesijų
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Veikiant
būsenos neturinčiu režimu, apdorojimo komponentas priima tik `POST`, o `GET` ir `DELETE` gauna
`405 Method Not Allowed` (L157, L414-423).

**Kodėl tai svarbu šiai laboratorinei užduočiai.** Būseną išsaugantis Go serveris neatmeta šiuolaikinio
kliento. Jis atsako, o klientas naudoja 2025-11-25 versiją. Python SDK 2.3.0 netgi
turi komentarą apie šį atvejį: serveris, kuris atsako, `server/discover` bet
nenurodo jokios šiuolaikinės versijos („go-sdk numatytasis būseną išsaugantis srautinis režimas taip
daro“) pasirenka `initialize` atsarginę versiją (`mcp/client/_probe.py` L104-111). Būtent
tokį tylų perėjimą prie žemesnės versijos `require_modern()` aptinka šios laboratorinės užduoties apsauga. Jei
perkeliate Go HTTP serverį, nustatykite `Stateless = true` ir patikrinkite seką, o ne vien
tai, ar pavyko sukurti programą.

## Ruby 1.13.0: prenumeratų magistralė, skirta daugiau nei vienam procesui

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
prideda prijungiamą prenumeratų magistralę
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Ji sprendžia
mastelio didinimo problemą: `subscriptions/listen` srautas veikia
jį priėmusiame procese, todėl kito darbininko ar
replikos paskelbtas pakeitimas jo nepasiekdavo. PR tai vadina „vienintele likusia
kelių procesų būsenos dalimi šiuolaikiniame gyvavimo cikle“.

- Perduokite magistralę srautiniam HTTP transportui naudodami `subscription_bus:`
  raktažodinį argumentą
  ([`streamable_http_transport.rb` L262 versijoje v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Ji turi palaikyti `publish` ir `subscribe`, antraip transportas iškelia
  `ArgumentError` (L380-382).
- Numatytoji `MCP::Server::SubscriptionBus` veikia tame pačiame procese
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Prenumeratų [vadove](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  parodyta Redis pagrįsta magistralė. SDK nepateikiamas joks tarpininko adapteris.

**Palyginkite su Python.** Šioje
[prenumeratų pamokoje](../../19-subscriptions/README.md) naudojama Python
`InMemorySubscriptionBus` ir pažymima, kad už apkrovos balansavimo įrenginio esančioms replikoms reikia
naudoti `SubscriptionBus` magistralę, veikiančią su bendra paskelbimo ir prenumeravimo paslauga. Ruby PR
teigiama, kad perkeliama ta pati plėtimo vieta kaip Python `SubscriptionBus` ir TypeScript
`ServerEventBus`. Visose trijose sistemose kyla tas pats projektavimo klausimas: kuris
procesas palaiko srautą ir kaip jį pasiekia kitur atliktas pakeitimas?

## Pakopos negarantuoja funkcijų

SDK [sąraše](https://modelcontextprotocol.io/docs/sdk), Go ir Ruby yra
abu priskirti 1-ajai pakopai. SDK [pakopų puslapyje](https://modelcontextprotocol.io/community/sdk-tiers)
teigiama, kad protokolo plėtiniai, tokie kaip Tasks, „nėra privalomi nė vienai pakopai“. Reikalingų funkcijų ieškokite
kiekvienos versijos pastabose.

Grįžkite į [pamokos apžvalgą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->