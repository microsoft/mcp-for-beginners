# Dokezo za marejeo ya Go na Ruby

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hizi ni dokezo za marejeo, si mfululizo wa mafunzo. Kozi haina
suluhisho la Go au Ruby, kwa hiyo hakuna cha kujaribu dhidi ya nakala ya pamoja. Kila
dokezo linajibu swali moja ambalo timu ya uhamishaji huuliza, pamoja na kiungo cha
toleo linalojibu swali hilo.

> [!NOTE]
> **HAJATHIBITISHWA:** Go wala Ruby haikusakinishwa wala kuendeshwa kwa maabara hii. Kila
> kauli hapa chini imenukuliwa au kufafanuliwa kutoka kwenye chanzo chenye lebo na madokezo ya toleo
> yanayounganishwa hapa.

## Go 1.9.0: HTTP yenye hali hushusha toleo la itifaki kimyakimya

Go SDK 1.9.0 ni toleo la marekebisho na uimarishaji. Madokezo yake ya
[toleo](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
yanasema "haiongezi marekebisho mapya ya itifaki: `2026-07-28` linasalia kuwa toleo jipya zaidi
ambalo SDK hujadiliana kulitumia". Usaidizi wa 2026-07-28 ulifika katika
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
na toleo hilo linataja mpangilio wa kukagua:

> Usafirishaji wa HTTP unaoweza kutiririshwa hukubali maombi katika toleo la itifaki
> `2026-07-28` tu ikiwa `StreamableHTTPOptions.Stateless = true`. Ikiwa unataka
> kufichua itifaki mpya kupitia HTTP, weka `Stateless = true`; ikiwa unataka
> kuhifadhi vipindi vyenye hali, wateja wako watakubaliana kutumia toleo la chini hadi `2025-11-25`.

Sehemu hiyo ni `Stateless bool` kwenye `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 katika v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Maoni yake yanaihusisha na MCP isiyo na vipindi
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Katika
hali isiyo na hali, kidhibiti hukubali tu `POST`, na `GET` na `DELETE` hupata
`405 Method Not Allowed` (L157, L414-423).

**Kwa nini hili ni muhimu kwa maabara hii.** Seva ya Go yenye hali haishindwi na mteja wa
kisasa. Inajibu, na mteja hutumia 2025-11-25. Python SDK 2.3.0 hata
ina maoni ya hali hii: seva inayojibu `server/discover` lakini
haitangazi toleo la kisasa ("chaguo-msingi cha go-sdk cha streamable chenye hali hufanya
hivi") hupata `initialize` toleo la kurejea (`mcp/client/_probe.py` L104-111). Huo ndio
ushushaji wa kimyakimya ambao kinga ya maabara hii `require_modern()` hugundua. Ikiwa
utahamisha seva ya Go HTTP, weka `Stateless = true` na uangalie ufuatiliaji, si
muundo pekee.

## Ruby 1.13.0: basi la usajili kwa zaidi ya mchakato mmoja

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
inaongeza basi la usajili linaloweza kuchomekwa
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Tatizo inalotatua linahusu upanuzi: basi
la `subscriptions/listen` mtiririko huishi ndani ya
mchakato ulioikubali, kwa hiyo mabadiliko yaliyochapishwa na mfanyakazi au
nakala nyingine hayakufika kwake. PR inaliita hili "kipande kimoja kilichobaki cha
hali baina ya michakato katika mzunguko wa kisasa wa maisha".

- Pitisha basi kwa usafirishaji wa Streamable HTTP ukitumia `subscription_bus:`
  neno kuu
  ([`streamable_http_transport.rb` L262 katika v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Lazima ijibu `publish` na `subscribe`, la sivyo usafirishaji hutupa
  `ArgumentError` (L380-382).
- Chaguo-msingi `MCP::Server::SubscriptionBus` ni ya ndani ya mchakato
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Mwongozo wa [usajili](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  unaonyesha basi linalotegemea Redis. SDK haitoi adapta ya wakala wowote.

**Linganisha na Python.** Somo la
[usajili](../../19-subscriptions/README.md) hutumia ya Python
`InMemorySubscriptionBus` na kutaja kuwa nakala nyuma ya kisawazisha mzigo zinahitaji
basi `SubscriptionBus` linalotegemea huduma ya pamoja ya uchapishaji-usajili. PR ya Ruby
inasema inahamisha kiolesura hicho hicho kama cha Python `SubscriptionBus` na cha TypeScript
`ServerEventBus`. Swali la usanifu ni lilelile kwa zote tatu: ni
mchakato upi unaoshikilia mtiririko, na mabadiliko yaliyofanywa kwingine yanafikaje kwake?

## Viwango si ahadi za vipengele

Kwenye [orodha ya SDK](https://modelcontextprotocol.io/docs/sdk), Go na Ruby ni
zote Tier 1. Ukurasa wa [viwango vya SDK](https://modelcontextprotocol.io/community/sdk-tiers)
unasema viendelezi vya itifaki kama Tasks "havihitajiki kwa kiwango chochote". Kagua
madokezo ya kila toleo kwa kipengele unachohitaji.

Rudi kwenye [muhtasari wa somo](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->