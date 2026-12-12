# Vyhľadávanie v dokumentácii a študijné plány s MCP

Použite oficiálnu súpravu SDK MCP pre Python na vyhľadávanie v dokumentácii a zostavenie
študijného plánu rozdeleného po týždňoch. Oba scenáre príkazového riadka sa predvolene spúšťajú voči skutočnému lokálnemu
serveru MCP bez potreby prihlasovacích údajov alebo sieťového pripojenia po inštalácii.
Tí istí klienti podporujú aj vzdialené koncové body Streamable HTTP.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto riešenie podporuje [dokumentačný prípad](../../README.md), teda
stredne náročné cvičenie odhadované na 45–90 minút bez započítania nastavenia. Dokončite
si [úvod pre klienta](../../../../03-GettingStarted/02-client/README.md)
ako prvý. Klient požaduje vyhľadávanie; lokálny server poskytuje malú,
kurátorovanú množinu referencií. Nasledujúci postup sa pripája k lokálnemu serveru
cez Streamable HTTP pomocou `--server`. Bez `--server` (alebo s
`--server demo`), klient spustí lokálny server a komunikuje cez
štandardný vstup a výstup (stdio) namiesto toho.

## Predpoklady a inštalácia

Použite Python 3.10 alebo novší. Táto ukážka bola testovaná v Pythone 3.13.17 a
`mcp==2.3.0`. Z tohto adresára:

```shell
python -m venv .venv
```

Aktivujte prostredie:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Nie je potrebný žiadny model Azure OpenAI, poverenia Azure ani platené nasadenie.

## Spustenie offline servera

Z tohto adresára spustite demo na loopback rozhraní v aktivovanom termináli:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Nechajte ho bežať počas cvičení a nasledujúce klientské príkazy spúšťajte v
druhom aktivovanom termináli v tom istom adresári. Po dokončení server zastavte stlačením Ctrl+C
Loopback prijíma pripojenia iba z vášho počítača; táto ukážka
neobsahuje autentifikáciu a nejde o produkčné nasadenie.

## Scenár 1: Vyhľadávanie v dokumentácii

Spustite interaktívne vyhľadávanie:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Zadajte `Azure Functions`, `Key Vault`, alebo `MCP`; zadajte `exit` alebo `quit` na zastavenie.
Pre reprodukovateľný samostatný dotaz:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Server `demo_server.py` sprístupňuje nástroj `microsoft_docs_search` pomocou
`MCPServer`. Vyhľadáva v malej, starostlivo vybranej súprave referencií a označuje
každú odpoveď `OFFLINE DEMO`; nepredstiera, že získava aktuálny obsah Learn.
Pri nezhode témy sa zobrazí explicitná správa „Nenašli sa žiadne zodpovedajúce miestne referencie“.
Pri príkaze s jedným dopytom očakávajte `MCP 2026-07-28: server discovery verified.`
a `OFFLINE DEMO` výsledok obsahujúci URL adresu prehľadu Azure Functions.

## Scenár 2: Vygenerujte študijný plán

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Vynechajte argumenty, aby ste tému a trvanie zadali interaktívne. Trvanie je
obmedzené na 1 až 12 týždňov, aby sa obmedzili vzdialené požiadavky. Klient vyhľadáva
základy v 1. týždni, návody v stredných týždňoch a kontrolu projektu/v
poslednom týždni. Jednotýždňový plán sa začína základmi.

Výstup obsahuje jednu sekciu na každý týždeň a obsah dokumentácie nástroja,
vrátane všetkých zdrojových URL. Ide o deterministický plán založený na vyhľadávaní, **nie**
odpoveď vygenerovanú LLM ani overenú osnovu certifikačného programu. Výsledky sa môžu prekrývať
medzi týždňami; offline ukážka zámerne obsahuje len niekoľko odkazov. Skontrolujte
zdroje a prispôsobte cvičenia svojim vzdelávacím cieľom.
V prípade vyššie uvedeného príkazu skontrolujte `# Study plan: Azure Functions` a sekcie
`## Week 1` až `## Week 4`. Hodnota nula týždňov sa odmietne ešte pred pripojením.

## Riešenie problémov

- **`No module named mcp`:** Aktivujte virtuálne prostredie a znova spustite
  inštalačné príkazy uvedené vyššie pomocou toho istého `python` spustiteľného súboru.
- **Aktivácia je v PowerShelli zablokovaná:** Spustite
  interpret virtuálneho prostredia priamo pomocou `-m pip` na inštaláciu aj na spustenie servera
  a klienta uvedených vyššie, pričom nahraďte `python` za `.\.venv\Scripts\python.exe`.
- **Nenašli sa žiadne lokálne referencie zodpovedajúce:** Skúste `Azure Functions`, `Key Vault`, prípadne `MCP`.
  Offline ukážka nevyhľadáva ľubovoľné témy.
- **Vzdialené vyhľadávanie zlyhalo:** Skontrolujte URL a podporovanú revíziu poskytovateľa.
  Použite `--legacy-server` zámerne iba pre starší koncový bod; nepotvrdzuje to
  podporu aktuálneho protokolu.
- **Nástroj na vyhľadávanie chýba:** Overte, či vybraný server sprístupňuje
  `microsoft_docs_search`; nie každý server MCP poskytuje tento nástroj.
- **Lokálne vyhľadávanie cez stdio vypršalo:** V systéme Windows s Pythonom 3.13.14 a
  `mcp==2.3.0`, predvolená ukážka prekročila časový limit počas `server/discover` v jednom
  Nastavenie `$env:PYTHONUNBUFFERED = "1"` v PowerShelli umožnilo
  niektorým volaniam cez stdio uspieť v danom prostredí, no neodstránilo všetky prípady
  prekročenia časového limitu. Namiesto toho použite [slučkový server HTTP](#start-the-offline-server) ak
  volanie stále zlyháva. Výsledky sa môžu líšiť v iných konfiguráciách.

## Moderné vzdialené servery

Vyberte si vlastný moderný koncový bod pomocou `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Tento [offline server](#start-the-offline-server) uvedený vyššie je jedným príkladom. Udržujte ho
viazaný na rozhranie loopback; nemá autentifikáciu.

Klient používa **MCP 2026-07-28** explicitne. Prenáša `server/discover`,
overuje hodnotu `supportedVersions`servera, preberá tento výsledok, vypisuje nástroje a
potom volá `microsoft_docs_search`. Samotný dátumový režim SDK môže spustiť zisťovanie
lokálne, takže explicitná `send_discover` je dôležitá pri overovaní servera.
Neexistuje moderný `initialize` handshake. SDK poskytuje metadáta pre každú požiadavku
a hlavičky na smerovanie HTTP vrátane `Mcp-Method` a `Mcp-Name` pre volania nástrojov.

Odmietnuté zisťovanie zlyhá s nenulovým návratovým kódom procesu. Klient nikdy
automaticky neprechádza na nižšiu verziu. Textový obsah sa nepovažuje za JSON; iba štruktúrované
výsledky sa serializujú a chyby nástrojov, prázdne výsledky a nepodporovaný netextový
obsah výslovne zlyhávajú namiesto toho, aby sa zmenili na úspešný plán štúdie.

## Microsoft Learn: Explicitná interoperabilita so staršími systémami

Dňa **3. decembra 2026**, skutočná požiadavka SDK na
`https://learn.microsoft.com/api/mcp` vrátila
`Method 'server/discover' is not available.` Živé vyhľadávanie a dvojtýždňový plán
fungovali len pri výslovnej spätnej kompatibilite, pričom sa vyjednala verzia **2025-06-18**.
To nie je dôkaz, že externá služba podporuje MCP 2026-07-28.

Tieto [pozorovania sieťovej komunikácie z 5. decembra](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
zachovávajú modernú chybu zisťovania a samostatné staršie nadviazanie spojenia/katalóg
zoznam. Znovu zaznamenali 2025-06-18 bez použitia akéhokoľvek nástroja. Tieto datované
záznamy dopĺňajú, a nie nahrádzajú, pozorovanie z 3. decembra.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ide o sieťové volania iba na čítanie. `--legacy-server` vypíše skutočne dohodnutú
revíziu na stderr a vyžaduje explicitne vybraný koncový bod. Použite ho iba vtedy, keď
chcete otestovať starší externý server, nie potvrdiť podporu moderných verzií.
Po aktualizácii poskytovateľa odstráňte príznak a znova spustite prísnu kontrolu zisťovania.
Na tieto dopyty v Learn nepotrebujete kľúč API ani účet Azure.

## Reprodukovateľné offline overenie

Z koreňového adresára repozitára po nainštalovaní závislostí tejto ukážky:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testy spúšťajú skutočné `MCPServer` inštancie, používajú nainštalovaný `Client`, a
injectujú iba výstup poskytovateľa dokumentácie. Testy HTTP kontrolujú požiadavky, ktoré sa skutočne
odosielajú cez loopback: zisťovanie, vypisovanie nástrojov/volanie, metadáta verzie,
`Mcp-Method`, `Mcp-Name`, a neprítomnosť inicializačného podania ruky alebo hlavičky relácie
hlavičky. Testujú aj podprocesy CLI, predvolené nastavenie stdio, týždenný
obsah, limity vstupu a šírenie chýb. Nekontaktujú cloudové služby.

Offline testy nepreukazujú, že VS Code, autentifikovaní poskytovatelia alebo
cloudové nasadenia tretích strán podporujú cieľovú revíziu.

## Scenár 3: Dokumentácia v editore

Pri natívnom nastavení Copilota si pozrite `mcpServers` príklad v
[prehliadku v editore](../scenario3/README.md). Sprievodný
[konfiguračný súbor](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) používa editorom spravovaný `servers`
formát iba na zachovanie kompatibility s existujúcim Local harnessom; nepoužívajte ho ako natívny
workspace-root `.mcp.json`.
Samotná konfigurácia nepotvrdzuje podporu cieľovej revízie.

## Zdroje

- [Oficiálne Python SDK vo verzii v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementácia klienta](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementácia zisťovania relácií](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Verzionovanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Čo ďalej

Vráťte sa k [prípadovej štúdii](../../README.md#check-your-understanding) a porovnajte
miestne a vzdialené vyhľadávania alebo vyskúšajte voliteľnú [vetvu VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->