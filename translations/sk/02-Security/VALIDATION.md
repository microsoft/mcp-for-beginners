# Dôkazy migrácie modulu 02

Zistené **3. decembra 2026 (UTC)**. Táto správa sa týka anglických
lekcií modulu 02 a `samples/cimd-dcr-auth`, nie celého učebného plánu.
Migrácia nadväzuje na samostatnú aktualizáciu závislostí v
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Nezlúči, neupraví ani nenahradí túto požiadavku na zlúčenie.

## Cieľ a pôvod

- Protokol: [MCP `2026-07-28`][spec], najnovšia oficiálna stabilná revízia
  zistená v deň validácie.
- Prostredie: Node.js **26.14.0**, npm **11.21.3**.
- Oficiálny TypeScript SDK: server/klient/jadro **2.4.0**, adaptér Node
  **2.1.2**, adaptér Express **2.0.2**.
- Inspector: **2.17.0**, zostavený zo zdrojového kódu oficiálneho vydania pri commite
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Výstup zostaveného CLI `--version` vracia `2.17.0`.

Ukážka sa riadi overenými deklaráciami SDK a týmito upstream zdrojmi:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderná obslužná factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrácia primitív a výzvy na scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrácia OAuth a väzba na vydavateľa][oauth]).

Ide o odkazy na zdrojový kód, nie tvrdenie, že ukážka kurzu je skopírovaná
z upstream ukážky. Testy kurzu sú pôvodný integračný kód.

## Výsledky natívnych príkazov

Spustite z `02-Security/samples/cimd-dcr-auth` s vyššie uvedeným prostredím:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontrola | Zistený výsledok |
| --- | --- |
| Inštalácia z čistého lockfile | Úspešná |
| Striktné zostavenie TypeScriptu | Úspešné |
| Natívne testy | 21 úspešných, vrátane pôvodných 12 testov |
| Integrácia so skutočným Inspector CLI | 1 úspešný: výpis nástrojov, volanie oboch nástrojov |
| Predchádzajúci natívny npm audit | Kód ukončenia 0; neboli zistené žiadne nálezy |
| Záverečná aktualizácia auditu | NEOVERENÉ: HTTP 429; priame zlyhanie TLS registra |

`test:inspector` vyžaduje `INSPECTOR_CLI` na určenie nainštalovaného alebo
zdrojovo zostaveného vstupného bodu CLI verzie 2.17.0. Spúšťa tento súbor s tým istým spustiteľným súborom Node
ako testovací spúšťač. Neinštaluje Inspector globálne ani
nepoužíva uložené OAuth poverenia používateľa.

Artefakt Inspector v npm sa nepodarilo overiť: nakonfigurovaný register
neposkytol artefakt 2.17.0 počas prípravy auditu. Úspešné
vykonanie tu dokladá oficiálne **zostavenie zo zdrojového kódu**, nie je dôkazom
že `npx` toto vydanie dokáže nájsť v každom registri.

Záverečné obnovenie bezpečnostných odporúčaní voči nakonfigurovanému registru vrátilo HTTP
`429 Too Many Requests`. Samostatná požiadavka na `registry.npmjs.org` zlyhala
pri TLS handshaku; overovanie TLS nebolo vypnuté. Predchádzajúci úspešný
audit nezistil žiadne nálezy, ale ani jedno z neúspešných obnovení nie je čistým auditom.

## Čo testy overujú

Server zdrojov používa rovnakú aplikačnú factory a overovač JWT v
testoch aj pri bežnom spustení. V produkcii neexistuje obídenie autentifikácie.
Izolovaný vydavateľ existuje iba pod `test/` a pre každú fixture generuje nové podpisovacie
kľúče.

- Skutočné HTTP `server/discover`, `tools/list`požiadavky a oba `tools/call`
  operačné úkony; moderné metadáta požiadaviek a zrkadlené hlavičky.
- `resultType: "complete"`, súkromné zisťovanie/hinty vyrovnávacej pamäte zoznamu, nepodporovaná
  verzia `-32022`, odmietnutie zastaranej inicializácie a `405` pre
  GET v štýle relácie/a operácie DELETE.
- Overovanie JWT, chýbajúca a chybne utvorená autorizácia, expirácia, vydavateľ,
  publikum, identita klienta, scopes, správanie Host a Origin.
- `403 insufficient_scope` s výzvou na zistenie scope ešte predtým, ako sa
  `greet` spustí; `registration-info` je naďalej dostupné overeným volajúcim.
- Výmena autorizačného kódu S256 oficiálneho SDK s indikátormi zdroja.
  Testovací vydavateľ viaže kód na jeho výzvu, klienta, URI presmerovania
  a zdroj, potom vydá skutočný JWT akceptovaný serverom zdrojov.
- Kontroly vydavateľa RFC 9207 pred výmenou, presné porovnanie vydavateľa a
  registrácia viazaná na vydavateľa pri výbere iného autorizačného servera.
- Požiadavka DCR/kompatibilita odpovede, identifikátor CIMD/tvar dokumentu a
  zachovanie zlyhaní služby ako chýb, nie ako
  úspechu autentifikácie alebo náhradného riešenia s neplatným používateľským tokenom.

Táto ukážka neuvádza žiadne zdroje, výzvy, odbery, rukoväte stavu aplikácie ani interakcie MRTR.
Ich bezpečnostné požiadavky
sú vysvetlené v lekciách, nie prezentované ako implementované testovacie pokrytie.

## Dokumentácia a obmedzenia pokrytia

Všetkých šesť anglických bezpečnostných lekcií a README ukážky uvádzajú cieľovú
revíziu a aktuálne zdroje týkajúce sa/bezpečnosti. Súčasťou sú opravy dodaných
odkazov. Preklady a preložené obrázky sa nemenia; pracovný postup prekladu ich musí znovu vygenerovať z týchto anglických zdrojov.
Preklady a preložené obrázky sa nemenia; pracovný postup prekladu ich musí znovu vygenerovať z týchto anglických zdrojov.

Zdroje prekladu vzhľadom na `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Bežný lint Markdownu v určenom rozsahu stále **zlyháva** pre existujúce formátovanie:
659 zistení oproti 666 v nezmenenom bezpečnostnom základe, v rámci
pôvodných siedmich dokumentov. Samostatné porovnanie bez limitu dĺžky riadka
nachádza 272 oproti 278 zisteniam. Migrácia netvrdí, že lint prešiel čisto,
ani nepotláča pravidlá lintovania pre celý repozitár.

Audit odkazov Markdownu v určenom rozsahu vyriešil všetkých 37 lokálnych odkazov na súbory a skontroloval
nové kotvy modelu požiadaviek. Zo 77 jedinečných externých URL odpovedalo
úspešne 75. Stránka ISO 27001 vrátila HTTP 403 a prepojený článok Microsoft
Tech Community o API Management vrátil HTTP 400; oba sú
**neoverené**, , nie potvrdené ako nefunkčné ani potichu započítané ako úspešné.
Surové odkazy HTML, URL v blokoch kódu a nesúvisiace kotvy neboli
súčasťou tejto kontroly.

Testy OAuth simulujú súhlas a presmerovania pomocou loopback vydavateľa.
Nejde o skutočný test v prehliadači poskytovateľa identity. Verejné HTTPS CIMD/hosťovanie a načítavanie, skutočný súhlas používateľa, nastavenia ovládacieho panela poskytovateľa,
pravidlá obnovovacích tokenov, nasadenie v cloude
a ochrana pred SSRF pri produkčnej/odchádzajúcej komunikácii
zostáva **neoverená**. Pred nasadením použite udržiavaného poskytovateľa autorizácie
a uplatnite [aktuálne pokyny k autorizácii][auth] a [bezpečnostné pokyny][security]
pred nasadením.

Audit závislostí je výsledok správcu balíkov v konkrétnom čase, nie
bezpečnostné osvedčenie, vyriešenie upozornení GitHubu ani audit správania každého
nástroja. Nespracované záznamy upozornení a súkromné údaje auditu nie sú zahrnuté
v tejto verejnej správe.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->