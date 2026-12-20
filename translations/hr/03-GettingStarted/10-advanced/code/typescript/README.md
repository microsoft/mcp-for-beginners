# Rukovatelji alatima niske razine

Ova je lekcija usmjerena na [specifikaciju MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite lokalni poslužitelj s tipiziranim registrom alata i rukovateljima zahtjevima niske razine.

## Što ćete naučiti

Nabrojiti alate i provjeriti valjanost njihovih argumenata prije pozivanja rukovatelja.

## Preduvjeti

Koristite Node.js 26.14.0 LTS i modularni SDK 2.4.0. Ovaj primjer održava tipizirani
registar alata i instalira rukovatelje metoda nizova niske razine za `tools/list`
i `tools/call` do `McpServer.server`. Zod provjerava valjanost argumenata prije nego što se
pokrenu povratni pozivi; SDK dodaje suvremenu omotnicu zahtjeva i odgovora.
Najprije pogledajte [naprednu lekciju o poslužitelju](../../README.md) .

## Instalacija, izgradnja i pokretanje

Iz ovog direktorija:

```sh
npm ci
npm run build
npm start
```

Poslužitelj zapisuje dijagnostičke poruke pri pokretanju u stderr i čeka JSON-RPC na
stdin. Izostanak ispisa na stdout ne znači da je došlo do pogreške. Zaustavite ga pomoću **Ctrl+C**.

## Testiranje

```sh
npm test
```

Test izgrađuje primjer, provjerava aritmetičke povratne pozive i JSON sheme,
i poziva oba alata putem službenog klijenta SDK-a, zaključanog na verziju `2026-07-28`.

Uz Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Popis sadrži `add` i `subtract`, a za svaki su potrebni numerički `a` i `b`.
Poziv vraća tekstualni rezultat koji sadrži odgovor povratnog poziva `3`.
Rezultat alata sadrži i proslijeđene argumente; pri isprobavanju primjera koristite nesenzitivne
vrijednosti.

Upotrijebite `--tool-name add2` za isprobavanje nepoznatog alata ili `--tool-arg a=1 c=2`
za izostavljanje obaveznog `b`. Inspector može odbiti nepoznate nazive prije slanja;
izravni poziv stiže do poslužiteljeva `isError: true` rezultata. Nevaljani
argumenti vraćaju pogrešku alata s dijagnostičkom porukom Zoda, a ne uspješan
aritmetički rezultat.

Pogledajte [zajednički skup testova protokola](../../../tests/javascript/README.md) za
provjere sirove komunikacije i rezervnu opciju Inspectora iz službenog izvora kada registar
ne sadrži fiksno izdanje.

## Rješavanje problema

Ako naredba ne može pronaći izgrađenu datoteku ili paket, pokrenite `npm ci` i
`npm run build` u ovom direktoriju prije ponovnog pokušaja.

## Provjerite svoje razumijevanje

Što se događa kada pozivatelj izostavi obavezni argument? Validator prijavljuje
pogrešku alata umjesto da vrati aritmetički rezultat.

## Sažetak

Registar opisuje alate i provjerava valjanost njihovih argumenata prije slanja.

## Što slijedi

Vratite se na [naprednu lekciju o poslužitelju](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->