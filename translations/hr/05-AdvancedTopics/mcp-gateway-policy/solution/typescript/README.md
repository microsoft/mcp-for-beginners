# Pravila pristupnika u TypeScriptu

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova inačica [testnog primjerka za Python](../python/README.md) koristi modularni
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` i
`@modelcontextprotocol/server`). Sadrži samo testove, bez vodiča
skripte. Najprije pročitajte [pregled lekcije](../../README.md) .

## Preduvjeti i postavljanje

Koristite Node.js 26.14.0. U ovom direktoriju:

```powershell
npm ci
```

`npm ci` instalira točne verzije navedene u `package-lock.json`. Paketi SDK-a
fiksirani su na verziju 2.4.0. Laboratorij također koristi `jose` za potpisivanje i provjeru laboratorijskih tokena
i `zod` za sheme unosa alata.

## Provjera

```powershell
npm test
npm run build
```

Očekuje se 27 uspješnih testova: sažetak prikazuje `tests 27`, `pass 27`, a
`fail 0`. `npm run build`
provjerava tipove izvornog koda i testova u strogom načinu rada te zapisuje `dist/`.

Testovi se izvode bez mreže. Samo pristupnik sluša na portu loopback, koji odabire
operacijski sustav. Pristupnik poziva MCP poslužitelj i zamjenski pružatelj usluge
unutar procesa, tako da ovaj port nema zaseban poslužitelj ni slušatelj pružatelja usluge.

| Skupina testova | Kriterij |
| --- | --- |
| „zaglavlja usmjeravanja moraju odgovarati tijelu” | `Mcp-Method`, `Mcp-Name`, a verzija protokola mora odgovarati tijelu; `tools/list` bez `Mcp-Name` prolazi. |
| „Mcp-Param-Region odražava označeni argument regije” | Klijent SDK-a odražava `Region`; nevaljane anotacije i nepodudarnosti između zaglavlja/i tijela se odbacuju. |
| „autorizacija se određuje prema tokenu, nikad prema zaglavljima” | Neuspjesi izdavatelja, publike i isteka (401) odvojeni su od neuspjeha opsega dopuštenja (403); identitet se određuje samo prema tokenu. |
| „autorizacija uz dodatnu provjeru” | Izazov, privola, unija opsega dopuštenja, jedan ponovni pokušaj, odbijanje, ograničen broj ponovnih pokušaja i RFC 9207 `iss`. |
| „kontekst praćenja W3C-a prolazi kroz MCP vezu” | Isti ID praćenja, novi ID-jevi raspona, zadržani `tracestate`i odbačeni osjetljivi podaci prtljage. |
| „odbačeni odgovor ponovno se pokušava bez drugog popratnog učinka” | Novi ID zahtjeva s istim ključem operacije stvara jednu rezervaciju. |

Lekcijska [Provjera ponašanja](../../README.md#verify-the-behavior) tablica
povezuje svaki naziv testa s njegovim kriterijem.

## Datoteke

| Datoteka | Sadržaj |
| --- | --- |
| `src/gateway.ts` | Pristupnik pravilnika, `startStack()`i kvar s odbačenim odgovorom. |
| `src/mcpParams.ts` | `x-mcp-header` skeniranje, `Mcp-Param-*` kodiranje i provjera zaglavlja/i tijela. |
| `src/server.ts` | `McpServer` s `get_forecast` i `book_slot`, idempotentni `BookingStore`i `ProviderStub`. |
| `src/client.ts` | `HostClient`: zrcaljenje zaglavlja, ograničena dodatna provjera, kontekst praćenja i sigurno ponavljanje pokušaja. |
| `src/tokens.ts` | Izdavatelj laboratorija: tokeni HS256, hijerarhija opsega dopuštenja, privola i razmjena koda s `iss`. |
| `src/tracing.ts` | W3C `traceparent` raščlamba, filtriranje podataka prtljage i zapis raspona u memoriji. |
| `test/gateway.test.ts` | 27 `node:test` testovi se pokreću putem `tsx`. |

## Razlike u odnosu na testni primjerak za Python

- TypeScript SDK 2.4.0 zapisuje upozorenje za nevaljanu `x-mcp-header`
  anotaciju, ali svejedno registrira alat. Python izbacuje `InvalidSignature`.
  Stoga `src/mcpParams.ts` samostalno skenira anotacije, a pristupnik koristi to
  skeniranje.
- SDK interno obavlja provjere zaglavlja usmjeravanja, pa `src/gateway.ts` provjerava
  `Mcp-Method`, `Mcp-Name`i samu verziju protokola.
- Samo testovi za Python obuhvaćaju `resources/read` provjeru URI-ja, `Origin`
  i odbijanja GET zahtjeva te demonstraciju dvostruke rezervacije s novim ključem. Pristupnik za
  TypeScript također odbacuje `Origin` zaglavlja i zahtjeve koji nisu POST, ali
  nijedan test za TypeScript ne provjerava te putanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->