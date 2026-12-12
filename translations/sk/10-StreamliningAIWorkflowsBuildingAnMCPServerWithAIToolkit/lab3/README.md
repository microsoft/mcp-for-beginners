# Lab 3: Zostavte a ladte meteorologický server

Publikujte typovaný meteorologický nástroj, zdroj a prompt pomocou MCP SDK **2.3.0**,
a potom skontrolujte ich správanie cez stdio a Streamable HTTP.
Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Stredne pokročilá. **Čas:** 45–90 minút, bez započítania prípravy, sťahovania
a zriaďovania cloudových zdrojov.

## Ciele vzdelávania

- Deklarovať obmedzenia vstupov a štruktúrované výstupy nástrojov.
- Rozlišovať chyby vykonania nástroja od chýb protokolu JSON-RPC.
- Sprístupniť zdroj a prompt popri nástroji.
- Ladiť server používajúci aktuálny protokol bez zastaraného nadviazania spojenia.
- Pripojiť kompatibilného desktopového hostiteľa bez predpokladu, že sú vygenerované súbory Toolkit.

## Predpoklady

Dokončite [Lab 2](../lab2/README.md). Použite CPython **3.13.17**, voliteľne
debugpy **1.8.22**, a voliteľne Inspector **2.18.0** s Node.js **26.14.0 LTS**.
Všetky príkazy na inštaláciu a/spustenie nájdete v súbore [weather sample README](code/weather_mcp/README.md).

## Preskúmajte server

MCP **nástroj** vykonáva operáciu, **zdroj** poskytuje údaje identifikované pomocou
URI a **prompt** je opakovane použiteľná šablóna správy. Schéma opisuje
polia a obmedzenia, ktoré môže klient skontrolovať pred zavolaním nástroja.

Otvorte [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` je vysokoúrovňová trieda servera v SDK 2.x; nahrádza triedu
`FastMCP` . Funkcia `get_weather` prijíma ohraničenú, neprázdnu hodnotu
a vracia model Pydantic `Weather` model. SDK generuje vstupné
aj výstupné schémy a vytvára `structuredContent`.

Nástroj vracia deterministické výučbové údaje, nie náhodnú predpoveď počasia.
Jeho `source` pole uvádza, že výsledkom nie je aktuálne počasie. Prázdne alebo obsahujúce iba medzery
hodnoty polohy vyvolávajú chyby; chyba sa nevracia ako úspešný reťazec.

Tento `weather://guide` zdroj opisuje toto obmedzenie. Prompt `weather_report`
žiada model, aby ho uviedol. Pomocou nástroja Inspector vypíšte a zavolajte všetky tri typy schopností; nezamieňajte si šablónu promptu s pokynom na automatické spustenie
nástroja
.

## Spustenie a pripojenie

Postupujte podľa pokynov na [nastavenie ukážky](code/weather_mcp/README.md#install-and-run).
Vstupný bod podporuje `stdio`, `http`, ako aj alias `streamable-http` alias.
HTTP počúva na adrese `http://127.0.0.1:3001/mcp`, s explicitnými kontrolami hlavičiek Host/a Origin,
odpoveďami JSON a bezstavovými požiadavkami.

V aktuálnom nástroji Toolkit Agent Builder pridajte tento koncový bod ako vlastný server MCP používajúci
Streamable HTTP a vyberte dostupné nasadenie modelu. Spýtajte sa:
`What does the Seattle weather fixture say, and is it a live forecast?`
Overte, že odpoveď uvádza, že ide o syntetické údaje.

Ak nemáte schválené nasadenie, preskočte Agent Builder a použite
Inspector alebo nižšie uvedené automatizované testy. Ukážka neposkytuje
automatický profil spustenia pre Agent Builder.

## Ladenie a overenie

Použite [nastavenie zdroja a príkazy CLI nástroja Inspector](../inspector/README.md).
Nájdite server, vypíšte nástroje,/zdroje/a prompty, zavolajte `get_weather`, prečítajte
`weather://guide`a načítajte `weather_report` s argumentom polohy.
Skontrolujte štruktúrovaný obsah nástroja a dostupné rady týkajúce sa vyrovnávacej pamäte. V nástroji Inspector
môže CLI vynechať obálku prenosu `resultType: "complete"`.
Pre Seattle očakávajte `temperature_c` 21, `condition` `Sunny`, ako aj `source`
, ktorý označuje výsledok ako výučbové dáta. Rovnaké hodnoty nie sú
predpoveďou pre žiadne mesto.

Pokyny na [ladenie ukážky](code/weather_mcp/README.md#debug-and-test)
spúšťajú debugpy iba na rozhraní loopback. Nastavte bod prerušenia v `get_weather`, pripojte sa k
VS Code a zavolajte ho z klienta. Spustenie procesu ladenia nie je
dôkazom, že sa pripojil grafický hostiteľ.

Z prostredia overovania v koreňovom adresári modulu spustite:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ide o skutočné trasy SDK, nie o priame volania samotnej funkcie Pythonu. Testy pokrývajú
aktuálne metadáta a hlavičky smerovania, zdroje a/prompty, neplatné vstupy,
chybu chýbajúceho zdroja `-32602`a samostatné požiadavky HTTP bez
inicializácie alebo ID relácie.

## Kontrola a riešenie problémov

Prečo sprístupniť nástroj aj zdroj? Nástroj vracia štruktúrované
pozorovanie pre danú polohu; zdroj vysvetľuje, ako ho interpretovať.
Prompt je šablóna a sám nástroj nevolá. Prázdna poloha je
chyba, nie predpoveď.

Ak je port HTTP obsadený alebo sa Inspector nedokáže pripojiť, zastavte iný proces počúvajúci na porte
a skontrolujte URL a prenos v pokynoch na
[riešenie problémov s ukážkou](code/weather_mcp/README.md#troubleshooting).

Preskúmali ste všetky tri typy schopností a ich obmedzenia. Vráťte sa k
[predchádzajúcej lekcii: Lab 2](../lab2/README.md)alebo pokračujte na
[Lab 4: Automatizácia vývojového pracovného postupu](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->