# Vyhľadávanie v dokumentácii a študijné plány pomocou MCP

Použite oficiálnu súpravu MCP Python SDK na vyhľadávanie v dokumentácii a vytvorenie
študijného plánu rozdeleného na jednotlivé týždne. Oba scenáre príkazového riadka sa predvolene pripájajú k skutočnému lokálnemu
serveru MCP, a to bez prihlasovacích údajov či sieťového pripojenia po inštalácii.
Tie isté klienty podporujú aj vzdialené koncové body Streamable HTTP.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto riešenie podporuje [dokumentačný scenár](../../README.md), čo je
stredne náročné cvičenie s odhadovaným trvaním 45–90 minút bez započítania nastavenia. Dokončite
úvodné [predstavenie klienta](../../../../03-GettingStarted/02-client/README.md)
ako prvé. Klient požiada o vyhľadávanie; lokálny server poskytne malú,
starostlivo vybranú zbierku referencií. Nasledujúci postup sa pripája k lokálnemu serveru
cez Streamable HTTP pomocou `--server`. `--server` (alebo s
`--server demo`), klient spustí lokálny server a komunikuje cez
štandardný vstup a výstup (stdio) namiesto toho.

## Predpoklady a inštalácia

Použite Python 3.10 alebo novší. Táto ukážka bola testovaná s Pythonom 3.13.17 a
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

## Spustite offline server

Z tohto adresára spustite demo na adrese loopback v aktivovanom termináli:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Nechajte ho bežať počas cvičení a nižšie uvedené klientske príkazy spustite v
druhom aktivovanom termináli v tom istom adresári. Po dokončení zastavte server stlačením Ctrl+C
. Rozhranie loopback prijíma pripojenia iba z vášho počítača; táto ukážka
nemá autentifikáciu a nejde o nasadenie vhodné do produkcie.

## Scenár 1: Vyhľadávanie v dokumentácii

Spustite interaktívne vyhľadávanie:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Zadajte `Azure Functions`, `Key Vault`, alebo `MCP`; zadajte `exit` alebo `quit` na zastavenie.
Pre reprodukovateľný jednotlivý dotaz:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Server `demo_server.py` sprístupňuje nástroj `microsoft_docs_search` pomocou
`MCPServer`. Vyhľadáva malú kurátorovanú množinu referencií a označuje
každú odpoveď `OFFLINE DEMO`; netvrdí, že načítava aktuálny obsah Learn.
Pri téme bez zhody sa zobrazí explicitná správa „Nenašli sa žiadne lokálne referencie“.
Pri príkaze s jedným dotazom očakávajte `MCP 2026-07-28: server discovery verified.`
a `OFFLINE DEMO` výsledok obsahujúci URL prehľadu Azure Functions.

## Scenár 2: Vytvorenie študijného plánu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Vynechajte argumenty, ak chcete tému a trvanie zadať interaktívne. Trvanie je
obmedzené na 1 až 12 týždňov, aby sa obmedzili požiadavky na vzdialené systémy. Klient vyhľadáva
základy v 1. týždni, návody v stredných týždňoch a projekt/kontrolu v
poslednom týždni. Plán na jeden týždeň sa začína základmi.

Výstup obsahuje jednu sekciu pre každý týždeň a obsah dokumentácie nástroja,
vrátane všetkých zdrojových URL. Ide o deterministický plán založený na vyhľadávaní, **nie**
odpoveď vygenerovanú LLM ani overený certifikačný sylabus. Výsledky sa môžu prekrývať
medzi týždňami; offline ukážka zámerne obsahuje iba niekoľko referencií. Preverte
zdroje a prispôsobte cvičenia svojim vzdelávacím cieľom.
V prípade vyššie uvedeného príkazu skontrolujte, či obsahuje `# Study plan: Azure Functions` a sekcie
`## Week 1` až po `## Week 4`. Hodnota 0 týždňov sa odmietne pred nadviazaním spojenia.

## Riešenie problémov

- **`No module named mcp`:** Aktivujte virtuálne prostredie a znova spustite
  inštalačné príkazy uvedené vyššie pomocou toho istého `python` spustiteľného súboru.
- **Aktivácia je v PowerShelli blokovaná:** Spustite interpretátor virtuálneho prostredia
  priamo pomocou `-m pip` na inštaláciu aj pre príkazy servera
  a klienta uvedené vyššie; nahraďte `python` čím `.\.venv\Scripts\python.exe`.
- **Nenašli sa žiadne zodpovedajúce lokálne referencie:** Skúste `Azure Functions`, `Key Vault`, alebo `MCP`.
  Offline ukážka nevyhľadáva ľubovoľné témy.
- **Vzdialené vyhľadávanie zlyháva:** Skontrolujte URL a podporovanú revíziu poskytovateľa.
  Používajte iba `--legacy-server` zámerne pre starší koncový bod; nepreukazuje to
  podporu aktuálneho protokolu.
- **Chýba nástroj vyhľadávania:** Overte, či vybraný server poskytuje
  `microsoft_docs_search`; tento nástroj neposkytujú všetky servery MCP.
- **Pri lokálnom zisťovaní cez stdio vyprší časový limit:** V systéme Windows s Pythonom 3.13.14 a
  `mcp==2.3.0`predvolenej ukážke vypršal časový limit počas `server/discover` v jednom
  prostredí. Nastavenie `$env:PYTHONUNBUFFERED = "1"` v prostredí PowerShell umožnilo
  niektorým volaniam stdio uspieť v danom prostredí, ale neodstránilo všetky
  časové limity. Namiesto toho použite [HTTP server na rozhraní loopback](#start-the-offline-server) namiesto neho
  ak volanie stále zlyhá. Výsledky sa môžu líšiť pri iných konfiguráciách.

## Moderné vzdialené servery

Vyberte si vlastný moderný koncový bod s `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Tento [offline server](#start-the-offline-server) uvedený vyššie je jedným príkladom. Ponechajte ho
naviazaný na loopback; nemá autentifikáciu.

Klient používa **MCP 2026-07-28** explicitne. Odosiela `server/discover`,
overuje u servera `supportedVersions`, prijíma tento výsledok, vypisuje nástroje a
potom volá `microsoft_docs_search`. Samotný režim dátumu SDK môže spustiť zisťovanie
lokálne, takže výslovné volanie `send_discover` je dôležité pri kontrole servera.
Neexistuje moderný `initialize` nadviazanie spojenia. SDK poskytuje metadáta pre každú požiadavku
a smerovacie hlavičky HTTP vrátane `Mcp-Method` a `Mcp-Name` pre volania nástrojov.

Odmietnuté zisťovanie zlyhá s nenulovým kódom ukončenia procesu. Klient nikdy
automaticky neprejde na nižšiu úroveň. Nepredpokladá sa, že textový obsah je JSON; iba štruktúrované
výsledky sa serializujú a chyby nástrojov, prázdne výsledky a nepodporovaný netextový
obsah zlyhajú explicitne, namiesto toho, aby sa z nich stal úspešný študijný plán.

## Microsoft Learn: Explicitná interoperabilita so staršími systémami

Dňa **3. decembra 2026**, skutočná požiadavka SDK na
`https://learn.microsoft.com/api/mcp` vrátila
`Method 'server/discover' is not available.` Živé vyhľadávanie a dvojtýždňový plán
uspeli iba pri výslovnej interoperabilite so staršou verziou, pričom vyjednali **2025-06-18**.
To nie je dôkaz, že externá služba podporuje MCP 2026-07-28.

Pozorovania z [5. decembra v sieťovej komunikácii](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
stále zachytávajú modernú chybu zisťovania a samostatný starší handshake/katalógový
záznam. Opäť zaznamenali dátum 2025-06-18 bez použitia akéhokoľvek nástroja. Tieto datované
záznamy dopĺňajú, a nie nahrádzajú, pozorovanie z 3. decembra.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ide o sieťové volania, ktoré iba čítajú údaje. `--legacy-server` vypíše skutočne dohodnutú
revíziu na stderr a vyžaduje výslovne vybraný koncový bod. Použite ho iba vtedy, keď
chcete otestovať starší externý server, nie potvrdiť podporu moderných verzií.
Keď poskytovateľ vykoná aktualizáciu, odstráňte tento prepínač a znova spustite prísnu kontrolu zisťovania.
Na tieto dotazy v Learn nepotrebujete kľúč API ani účet Azure.

## Reprodukovateľné offline overenie

V koreňovom adresári úložiska po nainštalovaní požiadaviek tejto ukážky:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testy spúšťajú skutočné `MCPServer` inštancie, používajú nainštalovaný `Client`, a
HTTP testy kontrolujú požiadavky, ktoré sa skutočne
odoslali cez loopback: zisťovanie, zoznam nástrojov/volanie, metadáta verzie,
`Mcp-Method`, `Mcp-Name`, a absenciu inicializačného nadviazania spojenia alebo hlavičky relácie
Testujú aj podprocesy CLI, predvolené stdio, týždenný
obsah, limity vstupu a propagáciu chýb. Nekontaktujú cloudové služby.

Offline testy nepreukazujú, že VS Code, autentifikovaní poskytovatelia alebo
cloudové nasadenia tretích strán podporujú cieľovú revíziu.

## Scenár 3: Dokumentácia priamo v editore

Pri natívnom nastavení Copilota si pozrite `mcpServers` príklad v
[návode priamo v editore](../scenario3/README.md). Sprievodný
[konfiguračný súbor](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) používa editorom spravovaný `servers`
formát iba na zachovanie kompatibility s existujúcim Local harnessom; nepoužívajte ho ako natívny
koreň pracovného priestoru `.mcp.json`.
VS Code rieši kompatibilitu vlastného protokolu, takže samotná konfigurácia nepotvrdzuje podporu cieľovej revízie.

## Zdroje

- [Oficiálne Python SDK vo verzii v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementácia klienta](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementácia zisťovania relácií](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Verziovanie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Server MCP služby Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Čo ďalej

Vráťte sa k [prípadovej štúdii](../../README.md#check-your-understanding) a porovnajte
miestne a vzdialené vyhľadávania, alebo vyskúšajte voliteľnú [vetvu VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->