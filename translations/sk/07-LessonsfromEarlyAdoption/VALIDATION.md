# Dôkazy validácie modulu 07

**Skontrolované:** 2026-12-03. **Rozsah:** anglický zdroj a nová lokálna ukážka v Pythone
iba v rámci `07-LessonsfromEarlyAdoption` . Tento záznam nepotvrdzuje
iné moduly, preložené kópie, externé servery ani produkčné nasadenia.

## Výsledok

Náhradný server a klient v Pythone fungujú s oficiálnym
`mcp==2.3.0` balíkom. **Deväť integračných testov prešlo** po obnovení
pripnutých priamych závislostí v čistom prostredí. Testy používajú skutočné
podprocesy stdio a nespracované požiadavky moderného protokolu, nie simulovanú súpravu SDK.

Tri obchodné scenáre sú iba ilustratívne. Predtým uvádzané výsledky zákazníkov
a tvrdenia o súlade s predpismi neboli podložené dôkazmi v
článkoch a boli odstránené. Skutočné výsledky zákazníkov zostávajú **NEOVERENÉ**.

## Dôkazy k zisteniam a náhradám

Odkazy na pôvodné zdroje nižšie sú pripnuté k preskúmanej základnej verzii,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, nie k priebežne menenej vetve.

| Zistenie | Pôvodné dôkazy | Riešenie a dôkazy |
| --- | --- | --- |
| 07-01: Adopcia a číselné výsledky bez zdrojov | [Tvrdenie o výsledkoch](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) uvádza 30 % zníženie nákladov a 45 % zlepšenie konzistentnosti; [tvrdenie o financiách](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) uvádza o 40 % rýchlejšie nasadenia. Tieto čísla nesprevádza žiadna štúdia, priradenie ku konkrétnemu zákazníkovi, súbor údajov ani metóda merania. | **NEOVERENÉ**, nejde o namerané výsledky. [README.md](README.md) teraz označuje scenáre ako vymyslené, zachováva ich poznatky z danej oblasti a uvádza, ako by sa dali výsledky merať. Neuvádzajú sa žiadne náhradné výkonnostné čísla. |
| 07-02: Úryvok Pythonu nie je spustiteľným príkladom s oficiálnou súpravou SDK | [Pôvodné importy a obslužné funkcie](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) používajú `modelcontextprotocol.create_server`, `ServerConfig`, ako aj nedefinované aplikačné obslužné funkcie. V čistom prostredí s oficiálnou súpravou SDK sa `find_spec("modelcontextprotocol")` úspešne `None`; `mcp.server.mcpserver.MCPServer` importoval. | Nahradené sú súbormi [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) a [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), ktoré vychádzajú z [oficiálneho príkladu registrácie](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), a skutočnými testami stdio. |
| 07-03: Úryvok o zdravotníctve a tvrdenie o súlade s predpismi nemajú spustiteľný základ | [Pôvodný úryvok v jazyku C# používa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) a `MCPHostClient`, `EncryptionLevel.Medical`bez implementácie projektu balíka `HIPAACompliantAuthProvider` a následne tvrdí úplný súlad s HIPAA./Nahradený je spustiteľným syntetickým nástrojom na referenčné zdravotnícke údaje. Klinická užitočnosť a súlad s predpismi zostávajú | NEOVERENÉ **neprebehlo žiadne klinické ani právne posúdenie. Netvrdí sa, že odstránený úryvok bol skompilovaný.**; 07-04: Finančný úryvok nemá spustiteľnú implementáciu |
| Pôvodný úryvok v jazyku Java | [odkazuje na](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) a poskytovateľov špecifických pre aplikáciu bez zdrojového kódu alebo súboru zostavenia. `org.mcp`, `SOCCompliantAccessControl`Nahradené je ohraničenou desatinnou aritmetikou cez MCP. Testy pokrývajú známy výsledok, nulové | a úplné pravdepodobnosti a obnovu, maximálnu expozíciu, zaokrúhľovanie na polovicu centu a neplatný vstup. Kompilácia starého úryvku v Jave je/NEOVERENÁ **v tomto module neexistoval úplný projekt v Jave.**; 07-05: Zrekonštruované príklady Playwright a Azure nie sú spustiteľnými implementáciami vydavateľov |
| Pôvodný kód prehliadača | [používa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) z časti o Azure `createServer` opisuje spravovaný hosting a `modelcontextprotocol`; [vlastný prostriedok bez implementácie.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) Nahradené sú odkazmi na zdroje vydavateľov a konkrétnym vymedzením experimentov. Zdrojový kód `mcp.microsoft.com/v1` Playwright | uvádza jeho skutočný balík. Zdrojový kód [Azure](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) rozlišuje nástroje služby od vzdialeného hostingu. Ani jedna externá implementácia nebola spustená. [07-06: Pokyny na nastavenie obsahujú nezhodné balíky a zastarané rady k hostiteľskému prostrediu](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) Pôvodný sprievodca dodávateľa |
| presmerováva konfiguráciu VS Code na | [; riadky 278, 319 a 338 obsahujú zastarané názvy balíkov MarkItDown, Playwright a Dev Box.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) Upravený sprievodca `settings.json`odkazuje na aktuálne pokyny pre hostiteľské prostredie a pripnuté dôkazy vydavateľov. Správne názvy zdokumentovaných balíkov sú Python | [, npm](microsoft-mcp-servers.md) a balík uvedený v adresári `markitdown-mcp`. Inštalácia zostáva `@playwright/mcp`NEOVERENÁ `@microsoft/devbox-mcp`nepripnuté príkazy na inštaláciu jedným kliknutím boli odstránené namiesto toho, aby sa potichu nahradili. **07-07: Starý príkaz Foundry nepredstavuje aktuálne pokyny pre službu**; Pôvodné nastavenie Foundry |
| inštaluje experimentálnu implementáciu založenú na Gite. | [Oznámenie](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) vydavateľa | výslovne označuje tieto informácie za zastarané a odkazuje čitateľov na vzdialenú ukážku. Sprievodca teraz zachováva toto rozlíšenie. Dostupnosť ukážky a podpora protokolu zostávajú [NEOVERENÉ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 07-08: Opisy externých serverov preceňujú kompatibilitu a výsledky **Pôvodný prehľad**. |
| uvádza skutočný vplyv bez meraní; | [anekdota o prehliadači](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) tvrdí, že vygenerovaný test prešiel hneď pri prvom spustení, no neexistuje spustiteľný artefakt. [Každá externá integrácia má teraz výslovne stanovenú hranicu](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) NEOVERENÉHO | vykonávania protokolu. Opisy zdrojov nie sú výsledkami vyhľadávania, bezpečnostnými certifikáciami ani dôkazmi o nameranej produktivite. Nepodložené anekdoty a neprístupné pripísanie autorstva blogu SQL boli odstránené. **Ide o zistenia týkajúce sa dokumentácie a reprodukovateľnosti ukážok. Tento záznam** nezverejňuje súkromné informácie o zraniteľnostiach ani netvrdí, že ide o vyčerpávajúce/bezpečnostné posúdenie. |

Zdroje a kontroly verzií
Počas tejto kontroly URL adresa
najnovšej špecifikácie

## presmerovala na

. [Verziovaný zoznam zmien](https://modelcontextprotocol.io/specification/latest)
definuje bezstavové požiadavky, vyhľadávanie, metadáta výsledkov, polia vyrovnávacej pamäte a `2026-07-28.md` zmeny kódov chýb, ktoré používajú testy.
[Značka oficiálnej súpravy SDK pre Python](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
bola pomocou rozhrania Git Reference API služby GitHub vyriešená na potvrdenie
s kódom

. Nainštalovaný balík uvádzal verziu `v2.3.0` . Odkazy na zdroje týkajúce sa registrácie, výziev,
vyhľadávania a adopcie sú v súbore `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
README ukážky `2.3.0`. Údajové vzorky z danej oblasti a vzorec sú pôvodným výučbovým kódom.
Opisy externých možností boli overené podľa týchto zdrojov vydavateľov: [Úložisko vydavateľa](samples/python/README.md).
Preskúmaná revízia

Zdroj

| README.md | Adresár | a |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README Azure](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README.md [README MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [Oznámenie o ukončení podpory](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README.md](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Opisy Dev Box, SQL a Microsoft 365 Agents Toolkit sú pripísané](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [adresáru Microsoftu, nie preskúmaniu ich implementácií.](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Netvrdí sa, že bola spustená niektorá z desiatich externých integrácií.](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Zopakujte lokálne kontroly
Z koreňového adresára úložiska v PowerShelli:
Pri zaznamenanom spustení bolo virtuálne prostredie uložené do úložiska artefaktov

## relácie, nie odovzdané do úložiska. Príkazy používali absolútnu cestu k spustiteľnému súboru Python z tohto

prostredia; vyššie uvedená verzia s relatívnou cestou predstavuje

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

rovnocenný pracovný postup pre prispievateľov.
Kontrola
Zistený výsledok
Prostredie na spustenie

| Windows x64, CPython | Obnovenie čistých závislostí |
| --- | --- |
| Kód ukončenia 0; | Kód ukončenia 0; `3.13.17` |
| Kompilácia Pythonu | Kód ukončenia 0 `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Pytest `No broken requirements found.` |
| Kód ukončenia 0; | Zdokumentovaný klient |
| Kód ukončenia 0; zistené polia nižšie | Kontrola Markdownu `9 passed` |
| Kód ukončenia 0; CLI | , nástroj |
| Zistené polia klienta | úryvok, nie úplný výstup `0.24.2`Súbor `0.42.2` |

Integračné testy (preukazujú:):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Skutočné vyhľadávanie na serveri s vypnutým ukladaním do vyrovnávacej pamäte a následné typované [kontroly možností, nástroje, zdroje a výzvy.](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) Obe témy podpory a značky vyžadujúce ľudskú kontrolu, pevne daná zdravotnícka vzorka

- a
  očakávaný výsledok straty.
- Päť prípadov finančných hraníc vrátane nulovej
  a maximálnej hranice straty, maximálnej `"12.00"` expozície a zaokrúhľovania polovice nahor pri polovici centu.
- Výslovné chyby pre neznáme/chýbajúce argumenty vzorky a štrnásť neplatných
  finančných hodnôt vrátane nekonečných, záporných, hodnôt mimo rozsahu,
- nadmernej presnosti, nesprávneho typu, vedeckého zápisu a vstupov s koncovým novým riadkom./JSON-RPC pre chýbajúci zdroj
  Úplný zdokumentovaný klient ako samostatný proces.
  Nespracované vyhľadávanie a výpisy cez stdio
- bez inicializácie `-32602`.
- povinné polia výsledku
- a vyrovnávacej pamäte, metadáta identity servera a nepodporovaná verzia **Nespracované požiadavky sú nezávislé od serializácie vysokoúrovňového klienta.**, Nejde o vyčerpávajúce testovanie zhody s protokolom.
  Nezávislá kontrola pomocou Inspector CLI `-32022`.

Dňa 2026-12-03 oficiálne Inspector CLI uvádzalo verziu
a

## úspešne vypísalo a zavolalo nástroje nového servera v

modernom `2.17.0` režime.
Zdrojové úložisko iba na čítanie bolo overené pri potvrdení **s kódom** . Node.js uvádzalo verziu
. Toto je dôkaz pre toto
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
CLI zostavené zo zdrojového kódu, `v26.14.0`nie pre publikovaný balík npm, používateľské rozhranie prehliadača ani audit stromu Inspector. **Obe vyvolania sa skončili s kódom nula.**,
vrátilo tri nástroje:

, a `tools/list` Volanie
`lookup_support_article`, `get_training_case`vrátilo `estimate_demo_expected_loss`.
, a `estimate_demo_expected_loss` Príkazy nižšie používajú rovnaké prostredie Pythonu ako vyššie. Nastavte `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`na `formula_version="demo-el-v1"`.

spustiteľný súbor Node, `$node` na zostavenie zo zdrojového kódu
a `$inspector` na existujúci súkromný dočasný
`clients\cli\build\index.js`adresár obsahujúci `$artifacts` s
. Konfigurácia a stav zostávajú `inspector-client.json` v tomto dočasnom adresári, nie v konfigurácii Inspector iného používateľa. `{}`zachováva desatinné vstupy ako reťazce namiesto spoliehania sa na
konverziu hodnôt kľúčov. Každý príkaz spustí vlastný serverový proces stdio.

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

`--tool-args-json` Zaznamenané spustenie uložilo úplné súbory JSON s výsledkami aj príslušné
, a/do úložiska artefaktov relácie. Analyzované
výsledky boli skontrolované, či obsahujú presne tri nástroje a úspešný syntetický
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`výsledok očakávanej straty vo výške
`module07-inspector-loss.stderr.log` Tým sa pridávajú dôkazy z ďalšieho klienta iba pre lokálny server. Nepotvrdzuje sa tým
externá integrácia, HTTP, pracovné postupy používateľského rozhrania ani úplná zhoda s protokolom.
Obmedzenia a priebežná validácia `"12.00"`.

NEOVERENÉ
HTTP transport a hlavičky, vzdialená autorizácia OAuth,

## nasadenie v cloude, pracovné postupy prehliadača, integrácie s databázami EHR,

**volania poskytovateľov,:** klinická účinnosť, platnosť rizikového modelu, súlad s predpismi, revízie externých serverov,/spúšťanie mimo systému Windows a verzie prostredia na spustenie iné než CPython
. Nič z toho nebolo potrebné ani testované v lokálnych testoch so vzorkami./Závislosti majú pripnuté priame verzie, nejde však o úplný tranzitívny súbor zámku.
Dostupnosť balíkov v budúcnosti a budúce obnovenia v čistom prostredí si vyžadujú nové dôkazy.
Úspešné absolvovanie týchto kontrol nedokazuje budúcu aktuálnosť ani bezpečnosť.
`3.13.17`Validačnú zmluvu tvoria

, vyššie uvedený príkaz pytest
a zdokumentovaný príkaz klienta. Bola odovzdaná
koordinujúcemu vlastníkovi koreňového CI; táto zmena sa týka iba modulu, neupravuje pracovné postupy koreňového úložiska

ani netvrdí, že tieto pracovné postupy boli spustené. `requirements-test.txt`Anglické zmeny vyžadujúce bežné automatické opätovné preloženie:
, a
Neboli zmenené žiadne súbory v adresároch
ani

.⁨
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`⁩
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
⁨ `translations/` ⁩ `translated_images/` boli zmenené.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->