# Primjer: Osnovni Host

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalni referentni host koji se povezuje s trenutačnim MCP poslužiteljima i prikazuje
korisnička sučelja alata putem izoliranog okruženja iframea zasebnog podrijetla. To nije produkcijska
sigurnosna granica za proizvoljne nepouzdane aplikacije.

Ovaj osnovni host također se može koristiti za testiranje MCP aplikacija tijekom lokalnog razvoja.

## Što ćete naučiti

Povežite host s lokalnim poslužiteljem aplikacije i provjerite kako prikazuje sučelje alata.

## Preduvjeti

Upotrijebite Node.js 26.14.0 LTS i preglednik. Započnite s potpunim klonom repozitorija i
pregledajte [lekciju MCP Apps](../../../README.md).

## Ključne datoteke

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React domaćin
  za odabir alata, parametre i upravljanje iframeom.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Vanjski
  iframe proxy s validacijom i dvosmjernim prosljeđivanjem poruka.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Veza sa serverom,
  pozivanje alata i postavljanje AppBridgea.

## Početak rada

Pokrenite `npm test` za provjeru regresije teme s Vitestom 4 i
`npm run build` za provjeru tipova i izradu paketa za obje host-stranice.
Najprije izradite i pokrenite [poslužitelj aplikacije](../../../code/typescript/README.md).
Zatim iz ovog direktorija pokrenite host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Prema zadanim postavkama, host se povezuje na `http://127.0.0.1:3001/mcp` koristeći fiksno zadano
`2026-07-28` otkrivanje, bez SSE-a ili naslijeđenog zamjenskog načina rada. Oba porta hosta
8080 i 8081 moraju biti slobodni. Poslužitelji se vežu samo na `127.0.0.1` i odbacuju
nepopisane vrijednosti zaglavlja Host i Origin. Konfigurirajte različite MCP krajnje točke pomoću JSON
niza u `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

U pregledniku odaberite poslužitelj i `get-time` alat, a zatim odaberite **Pozovi
alat**. Pregledajte vraćenu vremensku oznaku i prikazano sučelje; vremenska oznaka
razlikuje se.

## Arhitektura

Ovaj primjer koristi obrazac sandboxa s dvama iframeovima za izolaciju korisničkog sučelja:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Zašto dva iframea?**

- Vanjski iframe radi na zasebnom podrijetlu (port 8081), čime se sprječava izravan
  pristup hostu.
- Unutarnji iframe prima HTML putem `srcdoc` i podliježe ograničenjima sandbox
  atributa.
- Poruke prolaze kroz vanjski iframe, koji ih validira i prosljeđuje.

Odvajanje izvora i ograničenja sandboxa smanjuju pristup DOM-u glavnog okruženja.
Provjerite validaciju poruka, CSP, dopuštene domene resursa, autorizaciju
i konfiguraciju implementacije prije nego što povjerujete sadržaju vanjske aplikacije.

## Rješavanje problema

Ako se host ne može povezati, provjerite radi li poslužitelj aplikacije na
`http://127.0.0.1:3001/mcp` i jesu li portovi 8080 i 8081 slobodni.
Ako se sučelje ne pojavi, pregledajte rezultat alata i ponovno izgradite sučelje poslužitelja
aplikacije.

## Provjerite svoje razumijevanje

Zamjenjuju li ograničenja iframea pregled sigurnosnih kontrola aplikacije? Ne.
Pregledajte i provjeru valjanosti poruka, dozvole i postavke implementacije.

## Sažetak

Domaćin se povezuje s MCP poslužiteljem i prikazuje njegov povezani resurs aplikacije.

## Što je sljedeće

Vratite se na [lekciju MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->