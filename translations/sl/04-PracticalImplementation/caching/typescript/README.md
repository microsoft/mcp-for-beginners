# Predpomnjenje kataloga v TypeScriptu

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta prenos [lekcije o predpomnjenju](../README.md) streže isti katalog z
SDK-jem TypeScript. Njegovi testi štejejo zahteve, ki dosežejo strežnik v vsakem
scenariju iz
[tabele števila zahtev](../README.md#count-the-requests-that-reach-the-server),
zato najprej dokončajte lekcijo za Python.

## Predpogoji in nastavitev

Uporabite Node.js 26.14.0. V tem imeniku:

```powershell
npm ci
npm run build
```

Modularni paketi client, server in core so zaklenjeni na 2.4.0, Zod pa na
4.6.7, `@types/node` 26.0.0 in TypeScript na 6.0.3.

Nastavitev `cross-spawn` override zaklene izdajo upstream 7.1.1 na njeno objavljeno objavo
`f408280b07671b1c24d22c7282259016da80403a`, v skladu s konvencijo repozitorija
za popravljeno odvisnost Windows za zagon podprocesov. npm preveri celovitost arhiva v
zaklenjeni datoteki; obida TLS ni treba uporabiti.

## Zaženite

```powershell
npm run client
```

Odjemalec zažene strežnik prek stdio in izpiše, kaj je vrnilo vsako branje.
Tako kot v lekciji za Python ponovljena številka odgovora pomeni, da je odjemalec
to branje postregel iz svojega predpomnilnika:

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

Dejanski izpis je razdeljen v več zamaknjenih vrstic. Vsako branje poročila obsega dve
zahtevi: `input_required` krog, nato ponovni poskus z odgovorom.
Nobena ni predpomnjena, zato številke preskočijo.

`npm start` prek stdio streže isti katalog kateremu koli odjemalcu MCP.

## Spoznajte datoteke

| Datoteka | Funkcija |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Strežnik kataloga, `RequestLog` za vsako zahtevo, ki ga doseže, ter končna točka Streamable HTTP znotraj procesa, zaščitena z žetoni nosilca iz testnih fikstur. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` za kontekst avtorizacije, `createCatalogClient()`, in `readWithInput()` za kroge MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) in [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Zgornji prikaz prek stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | En test za vsak scenarij števila zahtev. |

Strežnik uporablja nizkonivojski `Server` strani, ker katalog sam nadzoruje svoje
strani. Namig za seznam nastavi za celoten strežnik z `cacheHints` ter vrne
`ttlMs` in `cacheScope` pri vsakem branju, tako kot strežnik Python.

`createCatalogClient()` zaklene `2026-07-28`, posreduje `cachePartition` in izbirni
skupni `responseCacheStore`, ter izklopi samodejno izpolnjevanje MRTR.
V naslednjem razdelku je pojasnjeno zakaj.

## Kako odjemalec TypeScript predpomni

Odjemalec TypeScript privzeto predpomni podatke; vsak odjemalec ima svojo zasebno
shrambno mesto v pomnilniku. Odjemalec se od odjemalca Python razlikuje na načine, ki jih testi razkrijejo:

| Vedenje | Python `mcp` 2.3.0 | Odjemalec TypeScript 2.4.0 |
| --- | --- | --- |
| Seznam brez kazalca | Predpomni samo prvo stran. | Pregleda vse strani in celoten seznam predpomni pod namigi prve strani. Prikaz hladnega seznama tukaj pošlje dve zahtevi. |
| Seznam s kazalcem, vključno z `""` | Vedno doseže strežnik. Napaka `-32602` izbriše predpomnjeno prvo stran. | Vedno doseže strežnik. Napaka `-32602` ne izbriše ničesar, zato mora laboratorijski preizkus `cacheMode: 'refresh'` znova začeti. |
| Zasebna particija | `CacheConfig(partition=...)` | Možnost `cachePartition` opcija. |
| Ura | `CacheConfig(clock=...)` | `Date.now`, ki se prebere ob ustvarjanju odjemalca. Testi ponaredijo `Date` najprej. |
| Sprememba seznama ali posodobitev vira v `subscriptions/listen` toku | SDK samodejno izbriše vnos. | SDK samodejno izbriše vnos. |
| Rezultat, pridobljen prek `input_required`, ali ponovni poskus z vnaprej poslanim odgovorom | Nikoli ni predpomnjen. | `readResource()` predpomni končni rezultat samodejno izpolnjene izmenjave, ključan samo po URI-ju, in ta vnos postreže pri poznejšem ponovnem poskusu z vnaprej poslanim odgovorom. |

Specifikacija pravi, da rezultat ponovnega poskusa, ki vsebuje `inputResponses` ali
`requestState` **NE SMEJO** biti predpomnjen. Prav tako pravi, da odjemalci **NE SMEJO** postreči
predpomnjenega odgovora za zahtevo, katere metoda ali parametri se razlikujejo od
zahteve, ki je ustvarila ta odgovor. Zadnja vrstica krši obe pravili. To potrjuje test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` canary: ponovni poskus z vnaprej poslanim odgovorom `json` prejme predpomnjeno `csv` poročilo.

Zato odjemalec v laboratoriju nastavi `inputRequired: { autoFulfill: false }`. Nato
`readResource()` zavrne rezultat `input_required` z
`UNSUPPORTED_RESULT_TYPE`, in `readWithInput()` vsak krog izvede prek
`client.request()`, ki nikoli ne bere iz predpomnilnika odgovorov niti vanj ne zapisuje. Če
test canary po nadgradnji SDK-ja začne odpovedovati, preverite opombe ob izdaji, preden
odstranite to varovalko.

Specifikacija vsako stran opisuje kot neodvisno predpomnjen odgovor.
Združeni seznam je izbira zasnove SDK-ja; tukaj ostaja varen, ker
strežnik za vsako stran uporabi enak `cacheScope` kot zahteva
specifikacija.

## Preverjanje

```powershell
npm test
```

Pričakujte `pass 8` in `fail 0`. Testi strežnik zaženejo znotraj procesa prek
Streamable HTTP z lastnim `fetch`, zato nobena storitev ne posluša na vratih. Žetoni
iz testnih fikstur `Bearer local-alice` in `Bearer local-bob` nadomeščajo
preverjene poverilnice; ne gre za resnično avtentikacijo.

Za vajo poskrbite, da bo `cachePartition()` vrnil stalno vrednost, in znova zaženite
teste. Test z zamenjavo klicatelja odpove, ker Bobu postreže Alicein
predpomnjeni profil:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Pred nadaljevanjem obnovite zgoščeno vrednost.

## Izvorna provenienca

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` in
  `ClientResponseCache` v objavljenem `dist` paketu.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` in `acceptedContent()`.
- [Specifikacija predpomnjenja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  in [specifikacija straničenja](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->