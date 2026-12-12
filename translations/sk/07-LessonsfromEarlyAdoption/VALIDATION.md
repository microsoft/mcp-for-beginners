# Dôkazy o validácii modulu 07

**Kontrola:** 2026-12-03. **Rozsah:** anglický zdrojový text a nová lokálna Python
ukážky iba v `07-LessonsfromEarlyAdoption` Tento záznam nepotvrdzuje
iné moduly, preložené kópie, externé servery ani produkčné nasadenia.

## Výsledok

Náhradný server a klient v Pythone fungujú s oficiálnym
`mcp==2.3.0` balíkom. **Deväť integračných testov prešlo** po obnovení
priamych závislostí s pevne určenými verziami v čistom prostredí. Testy používajú skutočné
podprocesy stdio a nespracované moderné požiadavky, nie simulovaný SDK.

Tri obchodné scenáre sú ilustračné. Predtým uvádzané výsledky zákazníkov
a uistenia o súlade s predpismi neboli podložené dôkazmi v
článkoch, preto boli odstránené. Skutočné výsledky zákazníkov zostávajú **NEOVERENÉ**.

## Dôkazy k zisteniam a náhradným riešeniam

Odkazy na pôvodné zdroje nižšie sú pripnuté k preskúmanej základnej verzii,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, nie k priebežne sa meniacemu vetvu.

| Zistenie | Pôvodné dôkazy | Riešenie a dôkazy |
| --- | --- | --- |
| 07-01: Nepodložené tvrdenia o používateľoch a číselných výsledkoch | [Tvrdenie o výsledku](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) uvádza zníženie nákladov o 30 % a zlepšenie konzistentnosti o 45 %; [tvrdenie o výsledku vo financiách](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) uvádza o 40 % rýchlejšie nasadenia. K týmto údajom nie je pripojená žiadna štúdia, identifikácia zákazníka, súbor údajov ani metóda merania. | **NEOVERENÉ**, nejde o namerané výsledky. [README.md](README.md) teraz označuje vymyslené scenáre, zachováva ich doménové poznatky a uvádza, ako by sa dali výsledky merať. Neuvádzajú sa žiadne náhradné údaje o výkonnosti. |
| 07-02: Fragment v Pythone nie je spustiteľným príkladom oficiálneho SDK | [Pôvodné importy a obslužné funkcie](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) používajú `modelcontextprotocol.create_server`, `ServerConfig`, ako aj nedefinované obslužné funkcie aplikácie. V čistom prostredí s oficiálnym SDK `find_spec("modelcontextprotocol")` sa úspešne `None`; `mcp.server.mcpserver.MCPServer` naimportovalo. | Nahradené sú súbormi [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) a [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), založenými na [oficiálnom príklade registrácie](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), a skutočnými testami stdio. |
| 07-03: Fragment o zdravotníctve a uistenie o súlade s predpismi nemajú spustiteľný základ | [Pôvodný fragment v C# jazyku](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) používa `MCPHostClient`, `EncryptionLevel.Medical`, a `HIPAACompliantAuthProvider` bez implementácie projektu balíka/, no následne tvrdí úplný súlad s HIPAA. | Nahradené spusteným syntetickým nástrojom na vyhľadávanie zdravotných referencií. Klinická užitočnosť a súlad s predpismi zostávajú **NEOVERENÉ**; neprebehlo žiadne klinické ani právne posúdenie. Netvrdí sa, že odstránený fragment bol skompilovaný. |
| 07-04: Fragment o financiách nemá spustiteľnú implementáciu | [Pôvodný fragment v jazyku Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) odkazuje na `org.mcp`, `SOCCompliantAccessControl`a poskytovateľov špecifických pre aplikáciu bez zdrojového kódu či manifestu zostavenia. | Nahradené ohraničenou desiatkovou aritmetikou cez MCP. Testy pokrývajú známy výsledok, nulové/úplné pravdepodobnosti a obnovu, maximálnu expozíciu, zaokrúhľovanie polovice centu a neplatný vstup. Kompilácia starého fragmentu v Jave je **NEOVERENÁ**; v tomto module neexistoval úplný projekt v Jave. |
| 07-05: Zrekonštruované príklady Playwright a Azure nie sú spustiteľnými implementáciami vydavateľa | [Pôvodný kód prehliadača](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) používa `createServer` z `modelcontextprotocol`; [časti Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) uvádza spravovaný hosting a `mcp.microsoft.com/v1` vlastný prostriedok bez implementácie. | Nahradené odkazmi na zdrojový kód vydavateľov a konkrétnymi hranicami experimentov. Zdrojový kód [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) uvádza skutočný balík. Zdrojový kód [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) rozlišuje nástroje služby od vzdialeného hostingu. Ani jedna z externých implementácií nebola spustená. |
| 07-06: Pokyny na nastavenie obsahujú nesúladné balíky a zastarané informácie o hostiteľskom prostredí | [Pôvodná príručka dodávateľa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) presmerováva konfiguráciu VS Code na `settings.json`; riadky 278, 319 a 338 obsahujú zastarané názvy balíkov MarkItDown, Playwright a Dev Box. | [Upravená príručka](microsoft-mcp-servers.md) odkazuje na aktuálne pokyny pre hostiteľské prostredie a pripnuté dôkazy od vydavateľov. Správne zdokumentované identifikátory sú Python `markitdown-mcp`, npm `@playwright/mcp`a položky uvedené v adresári `@microsoft/devbox-mcp`. Inštalácia zostáva **NEOVERENÁ**; nepripnuté príkazy na inštaláciu jedným kliknutím boli odstránené, nie potichu nahradené. |
| 07-07: Starý príkaz Foundry nepredstavuje aktuálne pokyny pre službu | [Pôvodné nastavenie Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) inštaluje experimentálnu implementáciu založenú na Git. | Oznámenie [vydavateľa](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) výslovne označuje tieto informácie za zastarané a odkazuje čitateľov na vzdialenú ukážkovú verziu. Príručka teraz zachováva toto rozlíšenie. Dostupnosť ukážkovej verzie a podpora protokolu zostávajú **NEOVERENÉ**. |
| 07-08: Opisy externých serverov nadhodnocujú kompatibilitu a výsledky | [Pôvodný prehľad](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) uvádza skutočný vplyv bez meraní; [príbeh o prehliadači](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) tvrdí, že vygenerovaný test prešiel na prvý pokus, no neexistuje spustiteľný artefakt. | Každá externá integrácia má teraz výslovne uvedenú hranicu **NEOVERENÉHO** vykonania/protokolu. Opisy zdrojov nie sú výsledkami vyhľadávania, bezpečnostnými certifikáciami ani dôkazmi o nameranej produktivite. Neprístupné pripísanie autorstva blogu o SQL a nepodložené anekdoty boli odstránené. |

Ide o zistenia týkajúce sa dokumentácie a reprodukovateľnosti ukážok. Tento záznam
nezverejňuje neverejné informácie o zraniteľnostiach ani netvrdí, že ide o úplné
bezpečnostné posúdenie.

## Zdroje a kontroly verzií

Adresa URL [najnovšej špecifikácie](https://modelcontextprotocol.io/specification/latest)
počas tejto kontroly presmerovala na `2026-07-28.md` Odkazovaná
[história zmien konkrétnej verzie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definuje bezstavové požiadavky, zisťovanie, metadáta výsledkov, polia vyrovnávacej pamäte a
zmeny kódov chýb, ktoré využívajú testy.

Značka oficiálneho Python SDK `v2.3.0` bola cez API referencií Git na GitHube
rozlíšená na revíziu `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Nainštalovaný balík uvádzal verziu `2.3.0`. Odkazy na zdrojový kód registrácie, výziev,
zisťovania a začlenenia sú v súbore [README ukážky](samples/python/README.md).
Doménové testovacie údaje a vzorec sú pôvodným vzdelávacím kódom.

Opisy externých možností boli overené podľa týchto zdrojov vydavateľov:

| Úložisko vydavateľa | Preskúmaná revízia | Zdroj |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Adresár](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) a [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Oznámenie o ukončení podpory](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Opisy Dev Box, SQL a Microsoft 365 Agents Toolkit sú pripísané
adresáru Microsoftu, nie skúmaniu ich implementácií.
Netvrdí sa, že bola spustená niektorá z desiatich externých integrácií.

## Opätovné spustenie lokálnych kontrol

Z koreňového adresára úložiska v PowerShelli:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Pri zaznamenanom spustení bolo virtuálne prostredie uložené do úložiska artefaktov
relácie, nie do úložiska projektu. Príkazy používali absolútnu cestu k spustiteľnému súboru Python v danom
prostredí; verzia s relatívnou cestou uvedená vyššie predstavuje
ekvivalentný postup pre prispievateľov.

| Kontrola | Zistený výsledok |
| --- | --- |
| Behové prostredie | Windows x64, CPython `3.13.17` |
| Obnovenie závislostí v čistom prostredí | Ukončovací kód 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Ukončovací kód 0; `No broken requirements found.` |
| Kompilácia Pythonu | Ukončovací kód 0 |
| Pytest | Ukončovací kód 0; `9 passed` |
| Zdokumentovaný klient | Ukončovací kód 0; zistené polia sú uvedené nižšie |
| Lint Markdownu | Ukončovací kód 0; CLI `0.24.2`, engine `0.42.2` |

Zistené polia klienta (výňatok, nie úplný výstup):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Integračné [testy](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) potvrdzujú:

- Skutočné zisťovanie zo servera s vypnutou vyrovnávacou pamäťou, po ktorom nasledovali typované
  kontroly možností, nástroje, zdroje a výzvy.
- Obe témy podpory a označenia vyžadujúce kontrolu človekom, pevne dané zdravotnícke testovacie údaje
  a `"12.00"` očakávaný výsledok straty.
- Päť hraničných finančných prípadov vrátane nulovej/a úplnej hranice straty, maximálnej
  expozície a správania pri zaokrúhľovaní polovice nahor pri polcente.
- Explicitné chyby pre neznáme/chýbajúce argumenty testovacích údajov a štrnásť neplatných
  finančných hodnôt vrátane nečíselných konečných hodnôt, záporných hodnôt, hodnôt mimo rozsahu,
  nadmernej presnosti, nesprávneho typu, vedeckého zápisu a koncového nového riadka.
- JSON-RPC pre chýbajúci zdroj `-32602`.
- Úplný zdokumentovaný klient ako samostatný proces.
- Nespracované zisťovanie a výpisy stdio **bez inicializácie**, povinných polí výsledku
  a vyrovnávacej pamäte, metadát identity servera a nepodporovanej verzie `-32022`.

Nespracované požiadavky sú nezávislé od serializácie klienta vyššej úrovne.
Nejde o úplné testovanie zhody s protokolom.

## Nezávislá kontrola pomocou Inspector CLI

Dňa 2026-12-03 Inspector CLI vydaný oficiálnym vydavateľom uvádzal verziu `2.17.0` a
úspešne vypísal nástroje nového servera a zavolal ich v **modernom** režime.
Pokladňa zdrojového kódu iba na čítanie bola overená pri revízii
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js uvádzal verziu `v26.14.0`. Toto je dôkaz pre toto **CLI zostavené zo zdrojového kódu,**,
nie pre zverejnený balík npm, používateľské rozhranie prehliadača ani audit stromu zdrojového kódu Inspector.

Obe spustenia skončili s kódom nula. `tools/list` vrátil tri nástroje:
`lookup_support_article`, `get_training_case`, a `estimate_demo_expected_loss`.
Volanie `estimate_demo_expected_loss` vrátilo `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, a `formula_version="demo-el-v1"`.

Nižšie uvedené príkazy používajú rovnaké prostredie Python ako vyššie. Nastavte `$node` na
spustiteľný súbor Node, `$inspector` na
`clients\cli\build\index.js`zostavenie zo zdrojového kódu, a `$artifacts` na existujúci súkromný pracovný
adresár obsahujúci `inspector-client.json` s `{}`. Konfigurácia a stav zostávajú
v tomto pracovnom adresári, nie v konfigurácii Inspector iného používateľa.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` zachováva desiatkové vstupy ako reťazce namiesto spoliehania sa na
prevod kľúčových/a hodnotových typov. Každý príkaz spúšťa vlastný proces servera stdio.
Pri zaznamenanom spustení sa uložili úplné súbory JSON s výsledkami aj zodpovedajúce
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, a
`module07-inspector-loss.stderr.log` do úložiska artefaktov relácie. Analyzované
výsledky sa skontrolovali, či obsahujú presne tri nástroje a úspešný syntetický
výsledok očakávanej straty vo výške `"12.00"`.

Týmto sa pridávajú dôkazy z ďalšieho klienta, ale len pre lokálny server. Nepotvrdzuje sa tým
fungovanie externých integrácií, HTTP, pracovných postupov používateľského rozhrania ani úplná zhoda s protokolom.

## Obmedzenia a priebežná validácia

**NEOVERENÉ:** Prenos HTTP a hlavičky, vzdialená autorizácia OAuth,/nasadenie do cloudu,
postupy v prehliadači, integrácie s databázami/EHR, volania poskytovateľov,
klinická účinnosť, platnosť rizikového modelu, súlad s predpismi, revízie externých serverov,
spúšťanie mimo systému Windows a verzie behového prostredia okrem CPython
`3.13.17`. Nič z toho nebolo potrebné ani testované v lokálnych testoch testovacích údajov.

Závislosti majú pripnuté priame verzie, nejde však o úplný tranzitívny súbor zámku.
Budúca dostupnosť balíkov a budúce obnovenia v čistom prostredí si vyžadujú nové dôkazy.
Úspešné absolvovanie týchto kontrol nepotvrdzuje budúcu aktuálnosť ani bezpečnosť.

Zmluvu o validácii tvoria `requirements-test.txt`, príkaz pytest
uvedený vyššie a zdokumentovaný príkaz klienta. Bola odovzdaná
koordinátorovi koreňového CI; táto zmena týkajúca sa iba modulu neupravuje pracovné postupy koreňového úložiska
ani netvrdí, že tieto postupy boli spustené.

Anglické zmeny vyžadujúce bežný automatický preklad:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, a
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Neboli zmenené žiadne súbory v `translations/` ani v `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->