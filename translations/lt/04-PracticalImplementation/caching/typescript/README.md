# Katalogo talpyklos naudojimas TypeScript kalba

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ši [talpyklos pamokos](../README.md) teikia tą patį katalogą naudodama
TypeScript SDK. Jos testai skaičiuoja užklausas, pasiekiančias serverį kiekviename
scenarijuje iš
[užklausų skaičiaus lentelės](../README.md#count-the-requests-that-reach-the-server),
todėl pirmiausia užbaikite Python pamoką.

## Būtinosios sąlygos ir sąranka

Naudokite Node.js 26.14.0. Šiame kataloge:

```powershell
npm ci
npm run build
```

Modulinių klientų, serverio ir pagrindinių paketų versija nustatyta į 2.4.0, o Zod – į
4.6.7, `@types/node` versiją 26.0.0, TypeScript – į 6.0.3.

Šis `cross-spawn` priverstinis nustatymas nurodo pradinio 7.1.1 leidimo pataisos versiją
`f408280b07671b1c24d22c7282259016da80403a`, laikantis saugyklos konvencijos
dėl pataisytos Windows proceso paleidimo priklausomybės. npm patikrina
užrakto failo archyvo vientisumą; TLS apėjimo nereikia.

## Paleiskite

```powershell
npm run client
```

Klientas paleidžia serverį per stdio ir išveda, ką grąžino kiekvienas skaitymas.
Kaip ir Python pamokoje, pasikartojantis atsakymo numeris reiškia, kad klientas pateikė
šį skaitymo rezultatą iš savo talpyklos:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Tikroji išvestis išskaidyta į daugiau įtrauktų eilučių. Kiekvienam ataskaitos skaitymui reikia dviejų
užklausų: vieno `input_required` turo, tada pakartotinio bandymo, kuriame pateikiamas atsakymas.
Nė viena iš jų nesaugoma talpykloje, todėl numeriai praleidžiami.

`npm start` teikia tą patį katalogą per stdio bet kuriam MCP klientui.

## Susipažinkite su failais

| Failas | Paskirtis |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalogo serveris, `RequestLog` kiekvieną jį pasiekiančią užklausą, ir proceso viduje esantis Streamable HTTP galinis punktas, veikiantis su bandomaisiais prieigos raktų turėtojo žetonais. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` autorizavimo kontekstui, `createCatalogClient()`ir `readWithInput()` MRTR turams. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ir [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Aukščiau pateikta stdio demonstracija. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Po vieną testą kiekvienam užklausų skaičiaus scenarijui. |

Serveris naudoja žemo lygio `Server` nes katalogas pats valdo savo
puslapius. Sąrašo užuominą visam serveriui nustato naudodamas `cacheHints` ir grąžina
`ttlMs` ir `cacheScope` kiekvieno skaitymo metu, kaip ir Python serveris.

`createCatalogClient()` nustato `2026-07-28`, perduoda `cachePartition` ir pasirenkamą
bendrinamą `responseCacheStore`, taip pat išjungia automatinį MRTR užklausų įvykdymą.
Kitame skyriuje paaiškinta, kodėl.

## Kaip TypeScript klientas naudoja talpyklą

TypeScript klientas pagal numatytuosius nustatymus naudoja talpyklą – kiekvienas
klientas turi atskirą atminties saugyklą. Jis skiriasi nuo Python kliento, ir šie skirtumai matomi testuose:

| Veikimas | Python `mcp` 2.3.0 | TypeScript klientas 2.4.0 |
| --- | --- | --- |
| Sąrašas be žymeklio | Talpykloje saugomas tik pirmasis puslapis. | Peržiūrimi visi puslapiai, o vienas suvestinis rezultatas saugomas talpykloje pagal pirmojo puslapio užuominas. Pirmą kartą sąrašo užklausa čia siunčia du prašymus. |
| Sąrašas su žymekliu, įskaitant `""` | Visada pasiekia serverį. Klaida `-32602` pašalina pirmąjį puslapį iš talpyklos. | Visada pasiekia serverį. Klaida `-32602` nieko iš talpyklos nepašalina, todėl laboratorinis darbas perduoda `cacheMode: 'refresh'` pradėti iš naujo. |
| Privatus skaidinys | `CacheConfig(partition=...)` | Parinktis `cachePartition` parinktis. |
| Laikrodis | `CacheConfig(clock=...)` | `Date.now`, nuskaitytas kuriant klientą. Testai imituoja `Date` pirmiausia. |
| Sąrašo pakeitimas arba išteklių atnaujinimas sraute `subscriptions/listen` srautas | SDK automatiškai pašalina įrašą iš talpyklos. | SDK automatiškai pašalina įrašą iš talpyklos. |
| Rezultatas, gautas per `input_required`arba pakartotinį bandymą su pradine reikšme | Niekada nesaugomas talpykloje. | `readResource()` išsaugo automatiškai įvykdyto apsikeitimo galutinį rezultatą, susietą tik su URI, ir pateikia šį įrašą vėlesniam pakartotiniam bandymui su pradine reikšme. |

Specifikacijoje nurodoma, kad rezultatai iš pakartotinio bandymo, kuriame pateikiamas `inputResponses` arba
`requestState` **NEGALI BŪTI** saugomi talpykloje. Joje taip pat nurodoma, kad klientai **NEGALI** pateikti
talpykloje esančio atsakymo į užklausą, kurios metodas arba parametrai skiriasi nuo
užklausos, pagal kurią jis gautas. Paskutinė eilutė pažeidžia abi taisykles. Tai
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` įrodo patikros testas: pakartotinis bandymas su pradine reikšme `json` gauna talpykloje esantį `csv` ataskaitos rezultatą.

Todėl laboratorinio darbo klientas nustato `inputRequired: { autoFulfill: false }`. Tada
`readResource()` atmeta rezultatą, kuriame yra `input_required` reikšmė su
`UNSUPPORTED_RESULT_TYPE`, ir `readWithInput()` vykdo kiekvieną turą per
`client.request()`, kuris neskaito atsakymų talpyklos ir į ją nerašo. Jei
po SDK atnaujinimo patikros testas ima strigti, prieš
pašalindami šią apsaugą peržiūrėkite leidimo pastabas.

Specifikacijoje kiekvienas puslapis aprašomas kaip atsakas, kurį galima savarankiškai saugoti talpykloje.
Suvestinis rezultatas yra SDK pasirinktas sprendimas; šiuo atveju jis saugus, nes
serveris kiekvienam puslapiui taiko tą pačią `cacheScope` reikšmę, kaip reikalauja specifikacija
.

## Patikra

```powershell
npm test
```

Tikėkitės `pass 8` ir `fail 0`. Testai paleidžia serverį proceso viduje per
Streamable HTTP su tinkinta `fetch`, todėl niekas neklauso prievado. Bandomieji
žetonai `Bearer local-alice` ir `Bearer local-bob` atstoja
patvirtintus prisijungimo duomenis; tai nėra tikra autentifikacija.

Kaip praktinę užduotį, padarykite, kad `cachePartition()` grąžintų pastovią reikšmę, ir dar kartą paleiskite
testus. Skambinančiojo perjungimo testas nepavyksta, nes Bobui pateikiamas Alice
talpykloje esantis profilis:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Prieš tęsdami vėl naudokite maišos funkciją.

## Šaltinio kilmė

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ir
  `ClientResponseCache` paskelbtame `dist` rinkinyje.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ir `acceptedContent()`.
- [Talpyklos specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ir [puslapiavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->