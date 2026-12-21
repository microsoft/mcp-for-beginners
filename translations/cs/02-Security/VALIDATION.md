# Doklady o migraci modulu 02

Zjištěno dne **3. prosince 2026 (UTC)**. Tato zpráva se týká anglických
lekcí modulu 02 a `samples/cimd-dcr-auth`, nikoli celého kurikula.
Migrace navazuje na samostatnou aktualizaci závislostí v
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Tento pull request neslučuje, neupravuje ani nenahrazuje.

## Cíl a původ

- Protokol: [MCP `2026-07-28`][spec], nejnovější oficiální stabilní revize
  zjištěná k datu validace.
- Běhové prostředí: Node.js **26.14.0**, npm **11.21.3**.
- Oficiální TypeScript SDK: server/klient/jádro **2.4.0**, adaptér Node
  **2.1.2**, adaptér Express **2.0.2**.
- Inspector: **2.17.0**, sestavený z oficiálního zdrojového kódu vydání na commitu
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Příkaz sestaveného CLI `--version` vrací `2.17.0`.

Ukázka se řídí ověřenými deklaracemi SDK a těmito zdroji z původního projektu:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderní továrna pro obsluhu požadavků][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registrace primitiv a výzvy k požadovaným rozsahům oprávnění][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestrace OAuth a vazba na vydavatele][oauth]).

Jde o odkazy na zdroje, nikoli o tvrzení, že ukázka z kurzu je zkopírována
z ukázky původního projektu. Testy v kurzu jsou původním integračním kódem.

## Výsledky nativních příkazů

Spuštěno z `02-Security/samples/cimd-dcr-auth` s výše uvedeným běhovým prostředím:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontrola | Zjištěný výsledek |
| --- | --- |
| Čistá instalace podle souboru zámku závislostí | Úspěch |
| Sestavení TypeScriptu v přísném režimu | Úspěch |
| Nativní testy | 21 úspěšných, včetně původních 12 testů |
| Integrace se skutečným CLI Inspectoru | 1 úspěšný: výpis nástrojů a volání obou nástrojů |
| Dřívější nativní audit npm | Návratový kód 0; bez nálezů |
| Závěrečná aktualizace auditu | NEOVĚŘENO: HTTP 429; selhání TLS při přímém připojení k registru |

`test:inspector` vyžaduje, aby `INSPECTOR_CLI` určoval vstupní bod nainstalovaného nebo
ze zdrojového kódu sestaveného CLI verze 2.17.0. Tento soubor spouští stejným
spustitelným souborem Node jako testovací prostředí. Neinstaluje Inspector globálně ani
nepoužívá uložené přihlašovací údaje OAuth žádné osoby.

Artefakt Inspectoru pro npm nebyl ověřen: nakonfigurovaný registr
během přípravy auditu neposkytoval artefakt verze 2.17.0. Úspěšné
spuštění zde dokládá fungování oficiálního **sestavení ze zdrojového kódu**, nikoli však to,
že `npx` vyhledá toto vydání v každém registru.

Závěrečná aktualizace bezpečnostních upozornění z nakonfigurovaného registru vrátila HTTP
`429 Too Many Requests`. Samostatnému požadavku na `registry.npmjs.org` se nezdařilo
navázání TLS spojení; ověřování TLS nebylo vypnuto. Dřívější úspěšný
audit nevrátil žádné nálezy, ale ani jedna z neúspěšných aktualizací nepředstavuje čistý audit.

## Co testy ověřují

Server prostředků používá stejnou továrnu aplikace a stejný ověřovač JWT při
testech i běžném spuštění. V produkčním prostředí neexistuje žádné obejití autentizace.
Izolovaný vydavatel existuje pouze v `test/` a generuje nové podpisové
klíče pro každou testovací sadu.

- Skutečné HTTP operace `server/discover`, `tools/list`a obě `tools/call`
  operace; moderní metadata požadavků a zrcadlené hlavičky.
- `resultType: "complete"`, soukromé zjišťování/pokyny pro ukládání seznamů do mezipaměti, nepodporovaná
  verze `-32022`, odmítnutí zastaralé inicializace a `405` pro
  operace GET/DELETE pracující s relací.
- Ověřování JWT, chybějící a chybně utvořená autorizace, vypršení platnosti, vydavatel,
  cílová skupina, identita klienta, rozsahy oprávnění a chování hlaviček Host a Origin.
- `403 insufficient_scope` se zjistitelnou výzvou k požadovanému rozsahu oprávnění před spuštěním
  `greet` ; `registration-info` zůstává dostupný ověřeným volajícím.
- Výměna autorizačního kódu S256 s indikátory prostředků pomocí oficiálního SDK.
  Testovací vydavatel sváže kód s jeho výzvou, klientem, URI přesměrování
  a prostředkem a poté vydá skutečný JWT, který server prostředků přijme.
- Kontroly vydavatele podle RFC 9207 před výměnou, přesné porovnání vydavatelů a
  registrace podle vydavatele při výběru jiného autorizačního serveru.
- Požadavek DCR/kompatibilita odpovědi, identifikátor CIMD/struktura dokumentu a
  zachování selhání služby jako chyb namísto vyhodnocení autentizace
  jako úspěšné nebo použití náhradního postupu pro neplatný uživatelský token.

Tato ukázka neoznamuje žádné prostředky, prompty, odběry, odkazy na stav aplikace ani
interakce MRTR. Jejich bezpečnostní požadavky
jsou vysvětleny v lekcích, nikoli prezentovány jako implementované pokrytí testy.

## Omezení dokumentace a pokrytí

Všech šest anglických lekcí o bezpečnosti a README ukázky uvádí cílovou
revizi a aktuální zdroje k autorizaci/bezpečnosti. Dodané opravy referenčních
odkazů jsou zahrnuty. Překlady a přeložené obrázky zůstávají beze změny;
překladový proces je musí znovu vygenerovat z těchto anglických zdrojů.

Zdroje pro překlad relativně k `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standardní kontrola Markdownu ve vymezeném rozsahu nadále **selhává** kvůli stávajícímu formátování:
659 nálezů oproti 666 v nezměněném výchozím stavu bezpečnostních materiálů, napříč
původními sedmi dokumenty. Samostatné porovnání bez délky řádků
zjistilo 272 oproti 278 nálezům. Migrace netvrdí, že kontrola
prošla bez chyb, ani nepotlačuje pravidla kontroly pro celý repozitář.

Audit odkazů v Markdownu ve vymezeném rozsahu ověřil všech 37 místních odkazů na soubory a zkontroloval
nové kotvy modelu požadavků. Ze 77 různých externích URL jich 75 odpovědělo
úspěšně. Stránka ISO 27001 vrátila HTTP 403 a odkazovaný článek Microsoft
Tech Community o API Management vrátil HTTP 400; oba odkazy jsou
**neověřené**, nejsou potvrzeny jako nefunkční ani bez upozornění započítány mezi úspěšné.
Součástí této kontroly nebyly odkazy v surovém HTML, URL uvnitř bloků kódu ani nesouvisející kotvy.
Tyto položky nebyly kontrolovány.

Testy OAuth simulují souhlas a přesměrování pomocí vydavatele na loopback rozhraní.
Nejde o test skutečného poskytovatele identity/prohlížeče. Veřejné hostování CIMD přes HTTPS
a jeho načítání, skutečný souhlas uživatele, nastavení v panelu poskytovatele,
zásady obnovovacích tokenů, nasazení v cloudu a vynucování ochrany proti SSRF/omezení odchozího provozu v produkci
zůstávají **neověřené**. Před nasazením použijte udržovaného poskytovatele autorizace
a řiďte se [aktuálními pokyny k autorizaci][auth] a [bezpečnostními pokyny][security]
pro nasazení.

Audit závislostí je výsledkem správce balíčků v určitém okamžiku, nikoli
bezpečnostním osvědčením, vyřešením upozornění GitHubu ani auditem chování
každého nástroje. Surové záznamy upozornění a soukromá auditní data nejsou
v této veřejné zprávě zahrnuty.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->