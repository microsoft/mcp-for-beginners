# Näide: lihtne host

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kohalik viitehost, mis ühendub praeguste MCP-serveritega ja kuvab
tööriistade kasutajaliideseid eraldi päritoluga iframe-liivakastis. See pole tootmiskeskkonna
turvapiir suvaliste ebausaldusväärsete rakenduste jaoks.

Seda lihtsat hosti saab kasutada ka MCP Appsi testimiseks kohaliku arenduse käigus.

## Mida õpid

Ühendama hosti kohaliku rakendusserveriga ja uurima, kuidas see tööriista kasutajaliidest kuvab.

## Eeltingimused

Kasuta Node.js 26.14.0 LTS-i ja brauserit. Alusta täielikust hoidla kloonist ning tutvu
õppetunniga [MCP Apps](../../../README.md).

## Põhifailid

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Reacti host
  tööriistade valimiseks, parameetrite määramiseks ja iframe'ide haldamiseks.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Väline
  iframe-puhverserver koos valideerimise ja kahesuunalise sõnumiedastusega.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Serveriga ühendamine,
  tööriista kutsumine ja AppBridge'i seadistamine.

## Alustamine

Käivita `npm test` teemaregressiooni kontrollimiseks Vitest 4-ga ning
`npm run build` mõlema hostilehe tüübikontrolliks ja komplekteerimiseks.
Kõigepealt koosta ja käivita [rakendusserver](../../../code/typescript/README.md).
Seejärel käivita host sellest kataloogist:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Vaikimisi ühendub host aadressiga `http://127.0.0.1:3001/mcp` kasutades fikseeritud
`2026-07-28` avastust, ilma SSE-ta ega pärandvaruvariandita. Mõlema hosti pordid
8080 ja 8081 peavad olema vabad. Serverid seostuvad ainult aadressiga `127.0.0.1` ning keelduvad
loendisse kandmata hostidest ja originidest. Erinevate MCP-lõpp-punktide seadistamiseks kasuta JSON
massiivi failis `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Vali brauseris server ja `get-time` tööriist ning seejärel vali **Kutsu
tööriista**. Uuri tagastatud ajatemplit ja renderdatud liidest; ajatempel
muutub.

## Arhitektuur

See näide kasutab kasutajaliidese isoleerimiseks kahe iframe'iga liivakastimustrit:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Miks on vaja kahte iframe'i?**

- Väline iframe töötab eraldi päritolul ((port 8081)), mis takistab otsest
  juurdepääsu hostile.
- Sisemine iframe saab HTML-i `srcdoc` kaudu ning selle kasutust piiravad liivakasti
  atribuudid.
- Sõnumid liiguvad läbi välimise iframe'i, mis valideerib ja edastab need.

Päritolude eraldamine ja liivakastipiirangud vähendavad ligipääsu hosti DOM-ile.
Enne välise rakenduse sisu usaldamist vaata üle sõnumite valideerimine, CSP, lubatud ressursidomeenid ja autoriseerimine
ning juurutuse konfiguratsioon.

## Tõrkeotsing

Kui host ei saa ühendust luua, kontrolli, kas rakendusserver töötab aadressil
`http://127.0.0.1:3001/mcp` ning kas pordid 8080 ja 8081 on vabad.
Kui kasutajaliidest ei kuvata, uuri tööriista tulemust ja koosta rakenduse
serveri kasutajaliides uuesti.

## Kontrolli, kas said aru

Kas iframe'i piirangud asendavad rakenduse turvameetmete ülevaatamist? Ei.
Vaata üle ka sõnumite valideerimine, õigused ja juurutussätted.

## Kokkuvõte

Host ühendub MCP-serveriga ja kuvab sellega seotud rakenduse ressursi.

## Järgmiseks

Naase [MCP Appsi õppetunni juurde](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->