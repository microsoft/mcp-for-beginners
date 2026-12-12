# Dôkazy migrácie modulu 02

Pozorované **3. decembra 2026 (UTC)**. Táto správa sa týka anglických
lekcií modulu 02 a `samples/cimd-dcr-auth`, nie celého kurikula.
Migrácia nadväzuje na samostatnú aktualizáciu závislosti v
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Táto požiadavka na zlúčenie ju nezlučuje, nemení ani nenahrádza.

## Cieľ a pôvod

- Protokol: [MCP `2026-07-28`][spec], najnovšia oficiálna stabilná revízia
  zaznamenaná v deň overenia.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- Oficiálne TypeScript SDK: server/klient/core **2.4.0**, adaptér Node
  **2.1.2**, adaptér Express **2.0.2**.
- Inspector: **2.17.0**, zostavený z oficiálneho zdrojového kódu vydania pri commite
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Vytvorené CLI `--version` vracia `2.17.0`.

Ukážka vychádza z overených deklarácií SDK a týchto upstream zdrojov:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderná továreň na obsluhu požiadaviek][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrácia primitív a výzvy rozsahu][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrácia OAuth a naviazanie na vydavateľa][oauth]).

Ide o odkazy na zdrojový kód, nie o tvrdenie, že ukážka kurzu je skopírovaná
z upstream ukážky. Testy kurzu sú pôvodný integračný kód.

## Výsledky natívnych príkazov

Spustite z adresára `02-Security/samples/cimd-dcr-auth` s vyššie uvedeným runtime:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontrola | Pozorovaný výsledok |
| --- | --- |
| Čistá inštalácia zo súboru lock | Úspešná |
| Prísne zostavenie TypeScriptu | Úspešné |
| Natívne testy | 21 úspešných vrátane pôvodných 12 testov |
| Integrácia so skutočným CLI nástroja Inspector | 1 úspešný: vypísanie nástrojov, zavolanie oboch nástrojov |
| Skorší natívny audit npm | Kód ukončenia 0; neboli nájdené žiadne problémy |
| Záverečná aktualizácia auditu | NEOVERENÉ: HTTP 429; priame zlyhanie TLS registra |

`test:inspector` vyžaduje `INSPECTOR_CLI` na určenie nainštalovaného alebo
zo zdrojového kódu zostaveného vstupného bodu CLI verzie 2.17.0. Tento súbor spúšťa pomocou toho istého spustiteľného súboru Node
ako testovací program. Neinštaluje Inspector globálne ani nepoužíva
uložené prihlasovacie údaje OAuth nejakej osoby.

Artefakt Inspector z npm sa nepodarilo overiť: nakonfigurovaný register
počas prípravy auditu neposkytol artefakt verzie 2.17.0. Úspešné
spustenie v tomto prostredí dokazuje, že oficiálne zostavenie **zo zdrojového kódu**, nie je dôkazom
že `npx` každý register poskytuje toto vydanie.

Záverečná aktualizácia bezpečnostných upozornení v nakonfigurovanom registri vrátila HTTP
`429 Too Many Requests`. Samostatná požiadavka na `registry.npmjs.org` zlyhala
pri nadväzovaní spojenia TLS; overovanie TLS nebolo vypnuté. Skorší úspešný
audit nezistil žiadne problémy, ale ani jedna z neúspešných aktualizácií nepredstavuje čistý audit.

## Čo testy overujú

Server prostriedkov používa v testoch aj pri bežnom spustení rovnakú továrenskú funkciu aplikácie a overovač JWT.
V produkčnej autentifikácii neexistuje žiadna obchádzka.
Izolovaný vydavateľ existuje iba v rámci `test/` a pre každú testovaciu zostavu vytvára nové podpisové
kľúče.

- Skutočné požiadavky HTTP `server/discover`, `tools/list`a obe `tools/call`
  operácie; moderné metadáta požiadaviek a zrkadlené hlavičky.
- `resultType: "complete"`súkromné zisťovanie/pokyny pre ukladanie zoznamu do vyrovnávacej pamäte, nepodporovaná
  verzia `-32022`, odmietnutie zastaranej inicializácie a `405` pre
  operácie GET v štýle relácie/a DELETE.
- Overovanie JWT, chýbajúce a nesprávne formátované údaje autorizácie, platnosť, vydavateľ,
  publikum, identita klienta, rozsahy, správanie hlavičiek Host a Origin.
- `403 insufficient_scope` s objaviteľnou výzvou rozsahu predtým, ako sa spustí
  `greet` ; `registration-info` zostáva dostupné overeným volajúcim.
- Výmena autorizačného kódu s indikátormi prostriedku a S256 podľa oficiálneho SDK.
  Testovací vydavateľ naviaže kód na jeho výzvu, klienta, URI presmerovania
  a prostriedok a následne vydá skutočný JWT, ktorý server prostriedkov prijme.
- Kontroly vydavateľa podľa RFC 9207 pred výmenou, presné porovnanie vydavateľa a
  registrácia kľúčovaná podľa vydavateľa pri výbere iného autorizačného servera.
- Požiadavka DCR/kompatibilita odpovede, identifikátor CIMD/tvar dokumentu a
  zachovanie zlyhaní služby ako chýb namiesto toho, aby sa považovali za úspešnú
  autentifikáciu alebo náhradné riešenie s neplatným používateľským tokenom.

Táto ukážka nesprístupňuje žiadne prostriedky, výzvy, odbery, obslužné prvky stavu aplikácie ani interakcie
MRTR. Ich bezpečnostné požiadavky sú vysvetlené v lekciách, nie prezentované ako implementované testovacie pokrytie.
Bezpečnostné požiadavky sú vysvetlené v lekciách, nie prezentované ako implementované testovacie pokrytie.

## Dokumentácia a obmedzenia pokrytia

Všetkých šesť anglických bezpečnostných lekcií a súbor README ukážky uvádzajú cieľovú
revíziu a aktuálne/bezpečnostné zdroje. Zahrnuté sú dodané opravy
referenčných odkazov. Preklady a preložené obrázky zostali nezmenené;
pracovný postup prekladu ich musí znovu vygenerovať z týchto anglických zdrojov.

Zdroje prekladu vzhľadom na `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Štandardný lint Markdownu v určenom rozsahu naďalej **zlyháva** pre existujúce formátovanie:
659 nálezov oproti 666 v nezmenenom bezpečnostnom základe naprieč
pôvodnými siedmimi dokumentmi. Samostatné porovnanie bez započítania dĺžky riadkov
uvádza 272 oproti 278 nálezom. Migrácia netvrdí, že lint prešiel bez chýb,
ani nepotláča pravidlá lintovania platné pre celý repozitár.

Audit odkazov Markdownu v určenom rozsahu vyriešil všetkých 37 odkazov na lokálne súbory a skontroloval
nové kotvy modelu požiadavky. Z 77 jedinečných externých adries URL odpovedalo
úspešne 75. Stránka ISO 27001 vrátila HTTP 403 a prepojený článok Microsoft
Tech Community o správe rozhraní API vrátil HTTP 400; oba sú
**neoverené**, nie sú potvrdené ako nefunkčné a neboli potichu započítané ako úspešné.
Odkazy v surovom HTML, adresy URL v blokoch kódu a nesúvisiace kotvy
neboli súčasťou tejto kontroly.

Testy OAuth simulujú súhlas a presmerovania pomocou lokálneho vydavateľa.
Nejde o test v prehliadači so skutočným poskytovateľom identity./Verejné hostovanie a načítavanie CIMD cez HTTPS,
skutočný súhlas používateľa, nastavenia panela poskytovateľa, pravidlá obnovovacích tokenov, nasadenie v cloude
a produkčné obmedzenie odchádzajúcej prevádzky SSRF/na úrovni odchádzajúcej prevádzky
zostávajú **neoverené**. Použite udržiavaného poskytovateľa autorizácie
a riaďte sa [aktuálnymi pokynmi pre autorizáciu][auth] a [bezpečnosť][security]
pred nasadením.

Audit závislostí je výsledkom správcu balíkov v konkrétnom čase, nie
bezpečnostným schválením, vyriešením upozornení GitHubu ani auditom správania každého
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