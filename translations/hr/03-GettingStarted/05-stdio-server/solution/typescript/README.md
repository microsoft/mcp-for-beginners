# TypeScript stdio poslužitelj

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni MCP poslužitelj koji komunicira putem standardnog ulaza i izlaza.
Host pokreće poslužitelj kao potproces te razmjenjuje strukturirane JSON-RPC
zahtjeve i odgovore putem tih tokova.

## Što ćete naučiti

Otkrijte alate i pozivajte ih putem prijenosa stdio.

## Preduvjeti

Koristite Node.js 26.14.0 LTS i modularni SDK 2.4.0.
Ovaj primjer prati [lekciju o stdio](../../README.md).

## Postavljanje i pokretanje

Iz ovog direktorija:

```sh
npm ci
npm run build
npm run inspector
```

U Inspectoru odaberite moderno razdoblje protokola. Za provjeru samo putem CLI-ja:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Popis alata uključuje `add`, `multiply`, `get_greeting`, i `get_server_info`.
Primjerice, `add` s `a` postavljenim na `2` i `b` postavljenim na `3` vraća
`2 + 3 = 5`.

Ako vaš registar paketa ne može pronaći Inspector 2.18.0, upotrijebite
[upute za izgradnju iz izvornog koda](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kao alternativu koja koristi samo CLI.

Pozovite `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, i `get_server_info()`.
`serveStdio(createServer)` obrađuje otkrivanje i moderne omotnice zahtjeva
(informacije koje prate svaki zahtjev). SDK dodaje polja na razini prijenosa `resultType`
i predmemorije za opisivanje potpunosti i ponovne uporabe odgovora; pozivatelji ne
inicijaliziraju MCP sesiju. Dijagnostičke poruke pri pokretanju šalju se na stderr, nikad na stdout.

`npm start` čeka JSON-RPC ulaz i ne otvara HTTP priključak. Host
obično sam pokreće taj proces. Upotrijebite host koji podržava `2026-07-28`
otkrivanje i zaključajte tu verziju umjesto da pretpostavljate zadanu verziju SDK-a.

## Otklanjanje poteškoća

Ako Inspector ne može pokrenuti poslužitelj, provjerite jesu li `npm ci` i `npm run build`
dovršeni u ovom direktoriju prije ponovnog pokušaja.

## Provjerite svoje razumijevanje

Otvara li `npm start` HTTP priključak? Ne. Poslužitelj čeka poruke putem stdio.

## Sažetak

MCP host pokreće poslužitelj kao potproces i razmjenjuje poruke putem stdio.

## Što slijedi

Nastavite s [HTTP-om s mogućnošću strujanja](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->