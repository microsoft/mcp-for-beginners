# Doklady o validaci modulu 07

**Ověřeno:** 2026-12-03. **Rozsah:** Anglický zdroj a nová lokální Python
ukázka v rámci `07-LessonsfromEarlyAdoption` pouze. Tento záznam nepotvrzuje
ostatní moduly, přeložené kopie, externí servery ani produkční nasazení.

## Výsledek

Náhradní server a klient v Pythonu fungují s oficiálním
`mcp==2.3.0` balíčkem. **Devět integračních testů prošlo** po obnovení
připnutých přímých závislostí do čistého prostředí. Testy používají skutečné
podprocesy stdio a nezpracované moderní požadavky, nikoli napodobeninu SDK.

Tři obchodní scénáře jsou názorné příklady. Dříve uváděné výsledky zákazníků
a ujištění o souladu s předpisy nebyly podloženy důkazy v
článcích, a proto byly odstraněny. Skutečné výsledky zákazníků zůstávají **NEOVĚŘENÉ**.

## Důkazy k nálezům a náhradním řešením

Odkazy na původní zdroje níže jsou připnuté ke kontrolované výchozí verzi,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`nikoli k průběžně aktualizované větvi.

| Nález | Původní důkazy | Řešení a důkazy |
| --- | --- | --- |
| 07-01: Neuvedení zdrojů k uživatelům a číselným výsledkům | [Podpora tvrdí](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) snížení nákladů o 30 % a zlepšení konzistence o 45 %; [finance tvrdí](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) o 40 % rychlejší nasazení. K těmto číslům není připojena žádná studie, identifikace zákazníka, datová sada ani metoda měření. | **NEOVĚŘENO**, nejde o naměřené výsledky. [README.md](README.md) nyní označuje smyšlené scénáře, zachovává jejich oborová ponaučení a uvádí, jak by bylo možné výsledky měřit. Neuvádějí se žádná náhradní čísla výkonnosti. |
| 07-02: Fragment Pythonu není spustitelným příkladem s oficiálním SDK | [Původní importy a obslužné funkce](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) používají `modelcontextprotocol.create_server`, `ServerConfig`a nedefinované aplikační obslužné funkce. V čistém prostředí s oficiálním SDK se `find_spec("modelcontextprotocol")` úspěšně `None`; `mcp.server.mcpserver.MCPServer` naimportovaly. | Nahrazeno soubory [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) a [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), které vycházejí z [oficiálního příkladu registrace](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), a skutečnými testy stdio. |
| 07-03: Fragment pro zdravotnictví a ujištění o souladu s předpisy nemají spustitelný základ | [Původní fragment v jazyce C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) používá `MCPHostClient`, `EncryptionLevel.Medical`a `HIPAACompliantAuthProvider` bez implementace projektu pro daný balíček, a přesto tvrdí, že plně vyhovuje HIPAA./Nahrazeno spuštěným syntetickým nástrojem pro referenční zdravotnické údaje. Klinická užitečnost a soulad s předpisy zůstávají | NEOVĚŘENÉ **nebylo provedeno žádné klinické ani právní posouzení. Netvrdíme, že odstraněný fragment byl zkompilován.**; 07-04: Finanční fragment postrádá spustitelnou implementaci |
| Původní fragment v jazyce Java | [odkazuje na](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) a poskytovatele specifické pro aplikaci, aniž by byl k dispozici zdrojový kód nebo manifest sestavení. `org.mcp`, `SOCCompliantAccessControl`Nahrazeno omezenou aritmetikou desetinných čísel nad MCP. Testy pokrývají známý výsledek, nulové | a úplné pravděpodobnosti i návrat, maximální expozici, zaokrouhlení poloviny centu a neplatný vstup. Kompilace starého fragmentu v Javě je/NEOVĚŘENÁ **v tomto modulu neexistoval žádný úplný projekt Java.**; 07-05: Zrekonstruované příklady Playwright a Azure nejsou spustitelnými implementacemi vydavatelů |
| Původní kód prohlížeče | [používá](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) z `createServer` části Azure `modelcontextprotocol`; [uvádí spravovaný hosting a](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) vlastní prostředek bez implementace. `mcp.microsoft.com/v1` Nahrazeno odkazy na zdroje vydavatelů a konkrétním vymezením experimentů. | Zdrojový kód Playwright [uvádí skutečný název svého balíčku. Zdrojový kód](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) Azure [rozlišuje nástroje služby od vzdáleného hostingu. Ani jedna externí implementace nebyla spuštěna.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: Pokyny k nastavení obsahují neodpovídající balíčky a zastaralé informace o hostiteli |
| Původní průvodce dodavatele | [směřuje konfiguraci VS Code na](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; řádky 278, 319 a 338 obsahují staré názvy balíčků MarkItDown, Playwright a Dev Box. `settings.json`Upravený průvodce | [odkazuje na aktuální pokyny pro hostitele a připnuté důkazy vydavatelů. Správné, zdokumentované identifikátory jsou Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`a položka uvedená v adresáři `@playwright/mcp`. Instalace zůstává `@microsoft/devbox-mcp`NEOVĚŘENÁ **nepřipnuté příkazy pro instalaci jedním kliknutím byly odstraněny, nikoli tiše nahrazeny.**; 07-07: Starý příkaz Foundry není aktuálním návodem pro službu |
| Původní nastavení Foundry | [instaluje experimentální implementaci založenou na Gitu.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) Oznámení | vydavatele [výslovně označuje tyto informace za zastaralé a odkazuje čtenáře na vzdálenou verzi Preview. Průvodce nyní toto rozlišení zachovává. Dostupnost verze Preview a podpora protokolu zůstávají](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) NEOVĚŘENÉ **07-08: Popisy externích serverů přehánějí kompatibilitu a výsledky**. |
| Původní přehled | [tvrdí skutečný dopad bez měření;](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) anekdota o prohlížeči [tvrdí, že vygenerovaný test prošel hned při prvním spuštění, aniž by existoval spustitelný artefakt.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) Každá externí integrace má nyní výslovně uvedenou hranici | NEOVĚŘENÉHO **protokolu** a spuštění. Popisy zdrojů nejsou výsledky vyhledávání, bezpečnostní certifikace ani doklady o naměřeném zvýšení produktivity. Nepodložené anekdoty a nedostupné připisování zásluh za blog o SQL byly odstraněny./Jde o zjištění týkající se dokumentace a reprodukovatelnosti ukázek. Tento záznam |

nezveřejňuje soukromé informace o zranitelnostech ani netvrdí, že jde o vyčerpávající
posouzení zabezpečení.
Zdroje a ověření verzí

## Adresa URL

nejnovější specifikace [při této kontrole přesměrovala na](https://modelcontextprotocol.io/specification/latest)
V této `2026-07-28.md` verzované historii změn
[jsou popsány bezstavové požadavky, vyhledávání, metadata výsledků, pole mezipaměti a](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
změny chybových kódů použité v testech.
Oficiální značka Python SDK

byla prostřednictvím rozhraní GitHub API pro reference Gitu rozřešena na revizi `v2.3.0` s commitem
Nainstalovaný balíček uvedl verzi `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
. Odkazy na zdrojový kód registrace, promptů, `2.3.0`vyhledávání a adopce jsou v
README ukázky [. Doménové testovací příklady a vzorec jsou původní výukový kód.](samples/python/README.md).
Popisy externích funkcí byly ověřeny podle těchto zdrojů vydavatelů:

Repozitář vydavatele

| Kontrolovaná revize | Zdroj | README.md |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [Adresář](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [a](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README Azure [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README MCP](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README.md](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Oznámení o ukončení podpory](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [README.md](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Popisy Dev Box, SQL a Microsoft 365 Agents Toolkit vycházejí z](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

adresáře Microsoftu, nikoli z prověření jejich implementací.
Netvrdíme, že jsme spustili některou z deseti externích integrací.
Opakování místních kontrol

## Z kořene repozitáře v PowerShellu:

Při zaznamenaném spuštění bylo virtuální prostředí umístěno do úložiště artefaktů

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

relace namísto potvrzení do repozitáře. Příkazy používaly absolutní cestu ke spustitelnému souboru Pythonu v tomto
prostředí; výše uvedená varianta s relativní cestou je
ekvivalentním pracovním postupem pro přispěvatele.
Kontrola

| Zjištěný výsledek | Běhové prostředí |
| --- | --- |
| Windows x64, CPython | Obnovení čistých závislostí `3.13.17` |
| Ukončovací kód 0; | Ukončovací kód 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Kompilace Pythonu `No broken requirements found.` |
| Ukončovací kód 0 | Pytest |
| Ukončovací kód 0; | Zdokumentovaný klient `9 passed` |
| Ukončovací kód 0; níže jsou uvedena pozorovaná pole | Kontrola Markdownu |
| Ukončovací kód 0; CLI | , engine `0.24.2`Pozorovaná pole klienta `0.42.2` |

výňatek, nikoli úplný výstup (Tyto):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

integrační testy [prokazují:](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) Skutečné vyhledávání na serveru s vypnutým ukládáním do mezipaměti, po němž následují typované

- kontroly funkcí, nástrojů, prostředků a promptů.
  Obě témata podpory a značky lidské kontroly, pevně daný zdravotnický testovací příklad
- a
  očekávaný výsledek ztráty. `"12.00"` Pět okrajových finančních případů včetně nulových
- a úplných mezí ztráty, maximální/expozice a zaokrouhlování poloviny nahoru u půl centu.
  Výslovné chyby pro neznámé
- chybějící argumenty testovacího příkladu a čtrnáct neplatných/finančních hodnot, včetně nekonečných, záporných, mimo rozsah,
  s přílišnou přesností, nesprávného typu, vědeckého zápisu a koncového nového řádku.
  Chybějící prostředek JSON-RPC
- Úplný zdokumentovaný klient jako samostatný proces. `-32602`.
- Nezpracované výpisy stdio a seznamy
- bez požadované inicializace **požadovaná pole výsledku**, a mezipaměti, metadata identity serveru a nepodporovaná verze
  Nezpracované požadavky nejsou závislé na serializaci vysokoúrovňového klienta. `-32022`.

Nejde o vyčerpávající testování shody s protokolem.
Nezávislá kontrola pomocí Inspector CLI

## Dne 2026-12-03 oficiální Inspector CLI uvedl verzi

a `2.17.0` úspěšně vypsal nástroje nového serveru a zavolal je v režimu
moderním **.** Kontrolovaný zdrojový checkout pouze pro čtení byl ověřen na
Node.js uvedl
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
. Jde o důkaz pro tento `v26.14.0`CLI sestavený ze zdrojového kódu, **nikoli pro publikovaný balíček npm, uživatelské rozhraní v prohlížeči ani audit stromu zdrojového kódu Inspector.**,
Obě volání skončila s nulovým kódem.

vrátil tři nástroje: `tools/list` a
`lookup_support_article`, `get_training_case`Volání `estimate_demo_expected_loss`.
vrátilo `estimate_demo_expected_loss` , a `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`Níže uvedené příkazy používají stejné prostředí Pythonu jako výše. Nastavte `formula_version="demo-el-v1"`.

na spustitelný soubor `$node` Node,
na `$inspector` sestavení ze zdrojového kódu a
`clients\cli\build\index.js`na existující soukromý pracovní `$artifacts` adresář obsahující
s `inspector-client.json` . Konfigurace a stav zůstávají `{}`v tomto pracovním adresáři, nikoli v konfiguraci Inspector jiného uživatele.
zachovává desetinné vstupy jako řetězce, místo aby se spoléhal na převod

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

`--tool-args-json` hodnot
klíče. Každý příkaz spouští vlastní proces serveru stdio./Při zaznamenaném spuštění byly úplné soubory JSON s výsledky i odpovídající
, a
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`uloženy do úložiště artefaktů relace. Analyzované
`module07-inspector-loss.stderr.log` výsledky byly ověřeny, zda obsahují přesně tři nástroje a úspěšný syntetický
výsledek očekávané ztráty ve výši
Tím se přidávají důkazy z dalšího klienta, ale pouze pro místní server. Neověřuje to `"12.00"`.

externí integrace, HTTP, pracovní postupy v uživatelském rozhraní ani úplnou shodu s protokolem.
Omezení a průběžná validace

## NEOVĚŘENO

**HTTP transport a hlavičky, vzdálená autorizace OAuth:** a nasazení do cloudu/nasazení, pracovní postupy v prohlížeči, integrace EHR
a databází, volání poskytovatelů,/klinická účinnost, platnost rizikového modelu, soulad s předpisy,
revize externích serverů, spuštění mimo Windows a verze běhového prostředí jiné než CPython
. Nic z toho nebylo vyžadováno ani testováno v lokálních testech.
`3.13.17`Závislosti jsou připnuté k přímým verzím, nejde však o úplný soubor zámku přechodných závislostí.

Budoucí dostupnost balíčků a budoucí obnovení čistého prostředí vyžadují nové důkazy.
Úspěšné absolvování těchto kontrol nedokládá budoucí aktuálnost ani bezpečnost.
Validační smlouva se skládá z

, výše uvedeného `requirements-test.txt`příkazu pytest
a zdokumentovaného příkazu klienta. Byla předána
koordinujícímu vlastníkovi kořenového CI; tato změna omezená na modul neupravuje pracovní postupy kořenového repozitáře
ani netvrdí, že tyto pracovní postupy byly spuštěny.

Anglické změny vyžadující běžný automatický překlad:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, a
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Nebyly změněny žádné soubory v `translations/` ani v `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->