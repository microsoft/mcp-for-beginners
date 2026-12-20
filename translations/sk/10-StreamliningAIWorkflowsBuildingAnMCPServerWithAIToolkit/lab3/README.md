# Laboratórium 3: Vytvorenie a ladenie meteorologického servera

Publikujte typovaný meteorologický nástroj, zdroj a prompt pomocou MCP SDK **2.3.0**,
a potom preskúmajte ich správanie cez stdio a Streamable HTTP.
Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45 – 90 minút bez započítania prípravy, sťahovania
a zriaďovania cloudových služieb.

## Ciele vzdelávania

- Deklarovať obmedzenia vstupov a štruktúrované výstupy nástrojov.
- Rozlišovať chyby pri vykonávaní nástrojov od chýb protokolu JSON-RPC.
- Sprístupniť popri nástroji aj zdroj a prompt.
- Ladiť server používajúci aktuálny protokol bez zastaraného nadviazania spojenia.
- Pripojiť kompatibilného desktopového hostiteľa bez predpokladu, že sú k dispozícii vygenerované súbory Toolkit.

## Požiadavky

Dokončite [Laboratórium 2](../lab2/README.md). Použite CPython **3.13.17**, voliteľne
debugpy **1.8.22**, a voliteľne Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Všetky príkazy na inštaláciu a/spustenie sú uvedené v súbore [README ukážky s počasím](code/weather_mcp/README.md).

## Preskúmajte server

MCP **nástroj** vykonáva operáciu, **zdroj** poskytuje údaje identifikované pomocou
URI a **prompt** je opakovane použiteľná šablóna správy. Schéma opisuje
polia a obmedzenia, ktoré si klient môže prezrieť pred zavolaním nástroja.

Otvorte [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` je vysokoúrovňová trieda servera v SDK 2.x; nahrádza názov
`FastMCP` z verzie 1.x. Funkcia `get_weather` prijíma neprázdnu hodnotu
miesta s obmedzenou dĺžkou a vracia model Pydantic `Weather` . SDK generuje schémy vstupu aj
výstupu a vytvára `structuredContent`.

Nástroj vracia deterministické ukážkové údaje, nie náhodnú predpoveď.
Jeho pole `source` uvádza, že výsledok nepredstavuje aktuálne počasie. Prázdne miesta alebo miesta obsahujúce iba medzery
vyvolajú chybu; chyba sa nevracia ako úspešný reťazec.

Zdroj `weather://guide` opisuje toto obmedzenie. Prompt žiada model, aby ho uviedol. Vyskúšajte v Inspectore všetky tri typy schopností: vypíšte ich a zavolajte; nezamieňajte si šablónu promptu s pokynom na automatické spustenie `weather_report`
nástroja.
Pri automatickom spúšťaní nástroja
buďte opatrní.

## Spustenie a pripojenie

Postupujte podľa [pokynov na nastavenie ukážky](code/weather_mcp/README.md#install-and-run).
Vstupný bod podporuje `stdio`, `http`aj `streamable-http` alias.
HTTP počúva na adrese `http://127.0.0.1:3001/mcp`s výslovnou kontrolou hlavičiek Host/a Origin,
odpoveďami JSON a bezstavovými požiadavkami.

V nástroji Toolkit Agent Builder používajúcom aktuálny protokol pridajte tento koncový bod ako vlastný
server MCP cez Streamable HTTP a vyberte dostupné nasadenie modelu. Opýtajte sa:
`What does the Seattle weather fixture say, and is it a live forecast?`
Overte, či odpoveď uvádza, že ide o syntetické údaje.

Ak nemáte schválené nasadenie, preskočte Agent Builder a použite
Inspector alebo nižšie uvedené automatizované testy. Ukážka neposkytuje
automatický profil spustenia Agent Buildera.

## Ladenie a overenie

Použite [pokyny na nastavenie Inspectora zo zdrojového kódu a príkazy CLI](../inspector/README.md).
Vyhľadajte server, vypíšte nástroje,/zdroje/a prompty, zavolajte `get_weather`, prečítajte
`weather://guide`a načítajte `weather_report` pomocou argumentu s miestom.
Prezrite si štruktúrovaný obsah nástroja a dostupné informácie o ukladaní do vyrovnávacej pamäte. Rozhranie CLI Inspectora
môže vynechať obálku správy na úrovni prenosu, `resultType: "complete"`.
Pre Seattle očakávajte `temperature_c` 21, `condition` `Sunny`a `source`
ktoré označujú výsledok ako ukážkové údaje na výučbu. Rovnaké hodnoty nepredstavujú
predpoveď pre žiadne mesto.

Pokyny na ladenie v [ukážke](code/weather_mcp/README.md#debug-and-test)
spúšťajú debugpy iba na rozhraní loopback. Nastavte bod prerušenia v `get_weather`a pripojte
VS Code, potom zavolajte nástroj z klienta. To, že sa spustil proces ladiaceho nástroja, ešte
nedokazuje, že sa pripojilo vizuálne hostiteľské prostredie.

V prostredí na overovanie v koreňovom adresári modulu spustite:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ide o skutočné trasy SDK, nie iba o volania funkcie Pythonu. Testy pokrývajú
metadáta aktuálnej verzie a hlavičky smerovania, zdroje,/prompty, neplatné vstupy,
chybu chýbajúceho zdroja `-32602`a nezávislé požiadavky HTTP bez
inicializácie alebo identifikátora relácie.

## Kontrola a riešenie problémov

Prečo sprístupňovať nástroj aj zdroj? Nástroj vracia štruktúrované
pozorovanie pre dané miesto; zdroj vysvetľuje, ako ho interpretovať. Prompt
je šablóna a sám osebe nástroj nevolá. Prázdne miesto je
chyba, nie predpoveď.

Ak sa port HTTP používa alebo sa Inspector nedokáže pripojiť, zastavte druhý proces počúvajúci na porte
a skontrolujte URL a prenos v
[pokynoch na riešenie problémov s ukážkou](code/weather_mcp/README.md#troubleshooting).

Preskúmali ste všetky tri typy schopností a ich obmedzenia. Vráťte sa na
[predchádzajúcu lekciu: Laboratórium 2](../lab2/README.md)alebo pokračujte na
[Laboratórium 4: Automatizácia vývojového pracovného postupu](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->