# Primer: Osnovni gostitelj

Ta lekcija je namenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalni referenčni gostitelj, ki se povezuje s trenutnimi strežniki MCP in upodablja
uporabniške vmesnike orodij prek peskovnika iframe z ločenim izvorom. Ni produkcijska
varnostna meja za poljubne nezaupanja vredne aplikacije.

Ta osnovni gostitelj se lahko uporablja tudi za testiranje MCP aplikacij med lokalnim razvojem.

## Kaj se boste naučili

Povežite gostitelja z lokalnim aplikacijskim strežnikom in preverite, kako upodablja uporabniški vmesnik orodja.

## Predpogoji

Uporabite Node.js 26.14.0 LTS in brskalnik. Začnite s popolnim klonom repozitorija in
preglejte [lekcijo MCP Apps](../../../README.md).

## Ključne datoteke

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Gostitelj React
  za izbiro orodij, parametre in upravljanje iframe-ov.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Zunanji
  posrednik iframe z validacijo in dvosmernim posredovanjem sporočil.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Povezava s strežnikom,
  klicanje orodij in nastavitev AppBridge.

## Začetek

Zaženite `npm test` za preverjanje regresije teme z Vitest 4 ter
`npm run build` za preverjanje tipov in izdelavo svežnja za obe gostiteljski strani.
Najprej zgradite in zaženite [strežnik aplikacije](../../../code/typescript/README.md).
Nato iz tega imenika zaženite gostitelja:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Privzeto se gostitelj poveže na `http://127.0.0.1:3001/mcp` z vnaprej določenim
`2026-07-28` odkrivanjem, brez SSE ali podedovane nadomestne možnosti. Obe vrati gostitelja
8080 in 8081 morata biti prosti. Strežnika se vežeta samo na `127.0.0.1` ter zavračata
gostitelje in izvore, ki niso na seznamu. Različne končne točke MCP konfigurirajte z JSON
poljem v `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

V brskalniku izberite strežnik in `get-time` orodje, nato izberite **Pokliči
orodje**. Preglejte vrnjeni časovni žig in upodobljeni vmesnik; časovni žig
se razlikuje.

## Arhitektura

Ta primer uporablja vzorec peskovnika z dvojnim iframeom za izolacijo uporabniškega vmesnika:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Zakaj dva iframe-a?**

- Zunanji iframe deluje na ločenem izvoru (port 8081), kar preprečuje neposreden
  dostop do gostitelja.
- Notranji iframe prejme HTML prek `srcdoc` in je omejen s peskovniškimi
  atributi.
- Sporočila potujejo skozi zunanji iframe, ki jih preverja in posreduje naprej.

Ločevanje izvora in omejitve peskovnika zmanjšujejo dostop do gostiteljskega DOM-a.
Preden zaupate vsebini zunanje aplikacije, preverite validacijo sporočil, CSP, dovoljene domene virov, avtorizacijo
in konfiguracijo uvedbe.

## Odpravljanje težav

Če se gostitelj ne more povezati, preverite, ali strežnik aplikacije deluje na
`http://127.0.0.1:3001/mcp` in ali sta vrata 8080 in 8081 prosta.
Če se vmesnik ne prikaže, preglejte rezultat orodja in znova zgradite uporabniški vmesnik aplikacijskega
strežnika.

## Preverite svoje razumevanje

Ali omejitve iframe nadomestijo pregled varnostnih kontrol aplikacije? Ne.
Preverite tudi preverjanje sporočil, dovoljenja in nastavitve uvedbe.

## Povzetek

Gostitelj se poveže s strežnikom MCP in upodobi njegov povezani vir aplikacije.

## Kaj sledi

Vrnite se na [lekcijo MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->