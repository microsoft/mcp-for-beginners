# Vyhledávání v dokumentaci a studijní plány s MCP

Použijte oficiální MCP Python SDK k prohledávání dokumentace a sestavení
studijního plánu týden po týdnu. Oba scénáře příkazového řádku ve výchozím nastavení běží proti skutečnému lokálnímu
serveru MCP, bez přihlašovacích údajů či síťového přístupu po instalaci.
Stejní klienti podporují vzdálené koncové body Streamable HTTP.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto řešení podporuje [případ dokumentace](../../README.md), což je
středně pokročilé cvičení odhadované na 45–90 minut bez započítání přípravy. Dokončete
tento [úvod pro klienta](../../../../03-GettingStarted/02-client/README.md)
jako první. Klient požádá o vyhledávání; místní server poskytne malou,
pečlivě vybranou sadu odkazů. Níže uvedený návod se připojí k místnímu serveru
přes Streamable HTTP pomocí `--server`. Bez `--server` (nebo s
`--server demo`), klient spustí místní server a komunikuje přes
standardní vstup a výstup (stdio) místo toho.

## Předpoklady a instalace

Použijte Python 3.10 nebo novější. Tento příklad byl otestován s Pythonem 3.13.17 a
`mcp==2.3.0`. Z tohoto adresáře:

```shell
python -m venv .venv
```

Aktivujte prostředí:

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

Není vyžadován žádný model Azure OpenAI, přihlašovací údaje k Azure ani placené nasazení.

## Spustit offline server

Z tohoto adresáře spusťte demo na loopbacku v aktivovaném terminálu:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Nechte jej běžet během cvičení a klientské příkazy níže spusťte v
druhém aktivovaném terminálu ve stejném adresáři. Po dokončení zastavte server pomocí Ctrl+C
Loopback přijímá připojení pouze z vašeho počítače; tato ukázka
nemá žádné ověřování a nejde o nasazení do produkčního prostředí.

## Scénář 1: Vyhledávání v dokumentaci

Spusťte interaktivní vyhledávání:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Zadejte `Azure Functions`, `Key Vault`, nebo `MCP`; zadejte `exit` nebo `quit` pro zastavení.
Pro reprodukovatelný jednotlivý dotaz:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Server `demo_server.py` zpřístupňuje nástroj `microsoft_docs_search` pomocí
`MCPServer`. Prohledává malou pečlivě vybranou sadu referencí a označuje
každou odpověď `OFFLINE DEMO`; nepředstírá, že načítá aktuální obsah Learn.
U tématu, které neodpovídá žádné referenci, se zobrazí výslovná zpráva „Žádné místní reference neodpovídají“.
U příkazu s jedním dotazem očekávejte `MCP 2026-07-28: server discovery verified.`
a `OFFLINE DEMO` výsledek obsahující adresu URL přehledu Azure Functions.

## Scénář 2: Vygenerujte studijní plán

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Chcete-li zadat téma a dobu trvání interaktivně, vynechte argumenty. Doba trvání je
omezena na 1–12 týdnů, aby se omezily požadavky na vzdálené služby. Klient vyhledává
základy v 1. týdnu, výukové lekce v prostředních týdnech a kontrolu/projektu v
posledním týdnu. Jednotýdenní plán začíná základy.

Výstup obsahuje jednu sekci pro každý týden a obsah dokumentace nástroje,
včetně případných zdrojových URL. Jde o deterministický plán založený na vyhledávání, **nikoli**
odpověď vygenerovanou LLM ani ověřenou osnovu certifikace. Výsledky se mohou překrývat
mezi týdny; offline demo záměrně obsahuje jen několik referencí. Projděte
zdroje a přizpůsobte cvičení svým vzdělávacím cílům.
U výše uvedeného příkazu zkontrolujte `# Study plan: Azure Functions` a oddíly
`## Week 1` až `## Week 4`. Nulová hodnota počtu týdnů je odmítnuta ještě před připojením.

## Řešení problémů

- **`No module named mcp`:** Aktivujte virtuální prostředí a znovu spusťte
  výše uvedené instalační příkazy pomocí stejného `python` spustitelného souboru.
- **Aktivace je v PowerShellu blokována:** Spusťte interpret virtuálního prostředí
  přímo pomocí `-m pip` pro instalaci i pro příkazy serveru
  a klienta uvedené výše, přičemž nahraďte `python` výrazem `.\.venv\Scripts\python.exe`.
- **Žádné místní reference neodpovídají:** Zkuste `Azure Functions`, `Key Vault`, případně `MCP`.
  Offline ukázka nevyhledává libovolná témata.
- **Vzdálené vyhledávání selhalo:** Zkontrolujte URL a podporovanou revizi poskytovatele.
  Použijte pouze `--legacy-server` záměrně pro starší koncový bod; nedokazuje
  podporu aktuálního protokolu.
- **Chybí vyhledávací nástroj:** Ověřte, že vybraný server zpřístupňuje
  `microsoft_docs_search`; tento nástroj neposkytuje každý server MCP.
- **Vyhledávání místních serverů přes stdio končí vypršením časového limitu:** Ve Windows s Pythonem 3.13.14 a
  `mcp==2.3.0`, výchozí ukázce vypršel časový limit během `server/discover` v jednom
  prostředí. Nastavení `$env:PYTHONUNBUFFERED = "1"` v PowerShellu umožnilo
  některým voláním stdio v tomto prostředí uspět, ale neodstranilo všechny případy
  vypršení časového limitu. Použijte [HTTP server na loopback rozhraní](#start-the-offline-server) místo toho
  pokud volání stále selhává. Výsledky se mohou v jiných konfiguracích lišit.

## Moderní vzdálené servery

Vyberte si vlastní moderní koncový bod pomocí `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Tento [offline server](#start-the-offline-server) uvedený výše je jedním příkladem. Ponechte jej
navázaný na loopback; nemá autentizaci.

Klient používá **MCP 2026-07-28** výslovně. Odesílá `server/discover`,
ověřuje `supportedVersions`serveru, přebírá tento výsledek, vypisuje nástroje a
poté volá `microsoft_docs_search`. Režim data SDK sám může lokálně zahájit zjišťování
lokálně, takže explicitní `send_discover` má zásadní význam při ověřování serveru.
Neexistuje žádné moderní `initialize` navázání spojení. SDK poskytuje metadata pro každý požadavek
a směrovací hlavičky HTTP, včetně `Mcp-Method` a `Mcp-Name` pro volání nástrojů.

Odmítnuté zjišťování skončí nenulovým návratovým kódem procesu. Klient nikdy
automaticky nepřechází na nižší verzi. Textový obsah se nepovažuje za JSON; výsledky obsahující pouze strukturovaná data
se serializují a chyby nástrojů, prázdné výsledky a nepodporovaný netextový
obsah způsobí explicitní selhání, místo aby vedly k úspěšnému studijnímu plánu.

## Microsoft Learn: Explicitní interoperabilita se staršími systémy

Dne **3. prosince 2026**, skutečný požadavek SDK na
`https://learn.microsoft.com/api/mcp` vrátil
`Method 'server/discover' is not available.` Živé vyhledávání a dvoutýdenní plán
fungovaly pouze při výslovné interoperabilitě se staršími verzemi a vyjednaly **2025-06-18**.
To není důkaz, že externí služba podporuje MCP 2026-07-28.

Tato [pozorování síťového provozu z 5. prosince](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
zachovávají moderní chybu při zjišťování a samostatný záznam staršího handshake v/katalogu
seznamu. Znovu zaznamenala datum 2025-06-18, aniž by použila jakýkoli nástroj. Tyto datované
záznamy doplňují, nikoli nahrazují, pozorování z 3. prosince.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Jde o síťová volání pouze pro čtení. `--legacy-server` vypíše skutečně dohodnutou
revizi na stderr a vyžaduje výslovně vybraný koncový bod. Použijte jej pouze tehdy, když
chcete otestovat starší externí server, nikoli potvrdit podporu moderních verzí.
Když poskytovatel provede upgrade, odstraňte příznak a znovu spusťte přísnou kontrolu zjišťování.
Pro tyto dotazy do Learn není potřeba žádný klíč API ani účet Azure.

## Reprodukovatelné offline ověření

V kořenovém adresáři repozitáře po instalaci závislostí této ukázky:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testy spouštějí skutečné `MCPServer` instance, používají nainstalovaný `Client`, a
vkládají pouze výstup poskytovatele dokumentace. Testy HTTP kontrolují požadavky skutečně
odeslané přes loopback: zjišťování, výpis nástrojů/volání, metadata verze,
`Mcp-Method`, `Mcp-Name`a absenci inicializačního handshake nebo relační
hlavičky. Testují také podprocesy CLI, výchozí nastavení stdio, týdenní
obsah, limity vstupu a předávání chyb. Nekontaktují cloudové služby.

Offline testy neprokazují, že VS Code, autentizovaní poskytovatelé ani
cloudová nasazení třetích stran podporují cílovou revizi.

## Scénář 3: Dokumentace v editoru

Pro nativní nastavení Copilotu se podívejte na `mcpServers` příklad v
[průvodci přímo v editoru](../scenario3/README.md). Doprovodný
[konfigurační soubor](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) používá editorem spravovaný `servers`
formát určený pouze pro kompatibilitu se stávajícím Local harness; nepoužívejte jej jako nativní
kořen pracovního prostoru `.mcp.json`. VS Code zajišťuje kompatibilitu svého protokolu, takže
samotná konfigurace nepotvrzuje podporu cílové revize.

## Zdroje

- [Oficiální Python SDK ve verzi v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementace klienta](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementace zjišťování relací](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Verzování MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Co dál

Vraťte se k [případové studii](../../README.md#check-your-understanding) a porovnejte
místní a vzdálené vyhledávání, nebo vyzkoušejte volitelnou [větev VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->