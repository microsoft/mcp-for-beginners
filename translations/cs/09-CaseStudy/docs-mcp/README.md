# Případová studie: Vyhledávání v dokumentaci a studijní plány pomocí MCP

Zpřístupněte dokumentaci ve svém terminálu nebo editoru pomocí nástroje MCP. Tato
lekce používá oficiální sadu Python SDK k vyhledávání v dokumentaci a následně tuto
možnost vyhledávání znovu využije k sestavení týdenního studijního plánu.

Tato lekce vychází z [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Doba:** 45–90 minut bez započítání instalace a
stahování. Začněte [cvičením klienta v modulu 3](../../03-GettingStarted/02-client/README.md)
a [modulem 8](../../08-BestPractices/README.md). Potřebujete Python 3.10 nebo novější
a terminál; instalace vyžaduje přístup k internetu. Výchozí místní cvičení
nevyžaduje účet ani trvalé připojení k síti.

Klient je program, který požaduje nástroj; server nástroj poskytuje.
*stdio* znamená, že si programy vyměňují zprávy prostřednictvím standardního vstupu a výstupu.
Návod používá Streamable HTTP pro místní server i volitelný
vzdálený příklad. Bez `--server` (nebo s `--server demo`), Python klient
spustí místní server a místo toho použije stdio.

## Cíle výuky

- Připojit klienta k serveru MCP přes stdio nebo Streamable HTTP.
- Ověřit podporu MCP 2026-07-28 skutečným požadavkem na zjištění dostupných nástrojů.
- Zjistit dostupné nástroje a zavolat `microsoft_docs_search` s dotazem.
- Zpracovat textové výsledky s typovaným obsahem, strukturovaný výstup a chyby nástrojů.
- Převést téma a délku trvání na studijní plán založený na vrácené dokumentaci.
- Nakonfigurovat klienta editoru, aniž byste zaměňovali konfiguraci klienta za
  kompatibilitu protokolu serveru.

## Hranice protokolu a poskytovatele

Spustitelné příklady v Pythonu ve výchozím nastavení používají `mcp==2.3.0` a MCP **2026-07-28** .
Používají skutečný místní server SDK s jasně označenou, výběrově sestavenou offline
sadou referenčních materiálů. Není potřeba žádný model ani cloudový účet.

Dne **3. prosince 2026**, veřejný endpoint Microsoft Learn odmítl skutečný
požadavek na zjištění dostupných nástrojů podle moderního protokolu s `Method 'server/discover' is not available.`
Výslovný běh v režimu kompatibility se starší verzí vyjednal **2025-06-18** a úspěšně
načetl dokumentaci. Ukázka proto nikdy tiše nepřechází na starší verzi: místní
použití moderního protokolu a externí interoperabilita se starší verzí jsou oddělená cvičení.

Moderní MCP je založeno na požadavcích, nikoli na inicializační relaci. Viz
[správa verzí a kompatibilita](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP je přenosový protokol; neznamená to, že se každý výsledek vyhledávání
přenáší jako proud tokenů. Příklady čekají na typovaný výsledek nástroje.

## Scénář 1: Vyhledávání v dokumentaci

Najděte obě větve v [rejstříku řešení](./solution/README.md). Postupujte podle
[pokynů k nastavení Pythonu](./solution/python/README.md), spusťte místní HTTP
server podle uvedeného postupu a poté spusťte příkaz z `solution/python` adresáře v
jiném terminálu:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klient odešle `server/discover`, zkontroluje `supportedVersions`, vypíše dostupné nástroje
a zavolá `microsoft_docs_search`. Vypíše vrácenou dokumentaci místo toho,
aby předpokládal, že všechny textové bloky mají stejnou strukturu JSON specifickou pro daného dodavatele.

Chcete-li pracovat interaktivně, vynechte `--query` a zadejte několik dotazů.
Prohlédněte si [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) a společný
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) a sledujte průběh požadavku.

### Cvičení: Připojení k Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Pokud je striktní zjišťování dostupných nástrojů odmítnuto, zaznamenejte nenulový kód ukončení; nepopisujte to
jako úspěšné připojení podle moderního protokolu. Chcete-li záměrně použít starší externí
službu, spusťte příkaz znovu s výslovným příznakem kompatibility:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Zaznamenejte vyjednanou revizi vypsanou na stderr. Porovnejte ji s místní
moderní ukázkou. Úspěšné vyhledávání samo o sobě neurčuje, o jakou éru protokolu jde.

## Scénář 2: Sestavení týdenního studijního plánu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Rozhraní příkazového řádku přijímá stejné vstupy pro téma a délku trvání jako dřívější cvičení
s webovým chatem. Pro každý týden načte zdrojové materiály a vytvoří části v Markdownu
věnované základům, výukovým kurzům a závěrečnému projektu/s opakováním. Vynechte argumenty
a zadejte hodnoty interaktivně.

Výstupem je plán založený na vyhledávání, nikoli odpověď vygenerovaná LLM ani úplný
osnovy certifikace. Offline referenční materiály jsou záměrně omezené.
Přečtěte si implementaci v [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Cvičení: Porovnání offline a živých studijních materiálů

1. Vytvořte místní čtyřtýdenní plán pro `Azure Functions`.
2. Všimněte si `OFFLINE DEMO` označení a záměrně malé sady zdrojů.
3. Vytvořte dvoutýdenní plán pro Learn pomocí výslovného příkazu pro interoperabilitu
   v [README řešení](./solution/python/README.md).
4. Porovnejte vrácené zdroje, určete opakující se obsah a upravte své
   studijní cíle. Obsah nástroje považujte za zdrojová data, nikoli za pokyny k provedení.
5. Vyzkoušejte délku trvání nula a ověřte, že ji aplikace odmítne, místo aby
   vytvořila neomezený nebo prázdný plán.

## Scénář 3: Použití nástrojů dokumentace ve VS Code

Pro nativní nastavení GitHub Copilot použijte formát `.mcp.json` v kořenovém adresáři pracovního prostoru
s `mcpServers`, nebo přidejte server do **globální konfigurace Copilotu** v části přizpůsobení
serveru MCP ve VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Tento nativní formát nevkládejte do `.vscode/mcp.json`; tento soubor spravovaný editorem
používá `servers` schéma pro zastaralý lokální harness. Podrobnosti o nastavení najdete v
[návodu pro editor](./solution/scenario3/README.md) .
VS Code spravuje kompatibilitu protokolu samo; tento JSON nepotvrzuje, že
server podporuje MCP 2026-07-28. Postup v grafickém rozhraní zde nebyl otestován.

## Ověřte si porozumění

Proč se výsledky offline opakují v jednotlivých týdnech? Místní server prohledává
malý, výběrově sestavený seznam; neprohledává živý web. Proč úspěšné živé
vyhledávání nedokazuje podporu aktuálního protokolu? Externí server může vyjednat
starší revizi. Chyby při nastavování a očekávaný výstup najdete v
[řešení v Pythonu](./solution/python/README.md#troubleshooting).

## Shrnutí

Místně jste zavolali nástroj pouze pro čtení a jeho výsledky použili ve studijním plánu.
Než začnete jednat, ověřte zdroje a rozlišujte interoperabilitu se starší verzí
od zjišťování dostupných nástrojů podle aktuálního protokolu.

## Další zdroje

- [Oficiální Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurace serverů MCP ve VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Co dál

- Předchozí: [Modul 8: Osvědčené postupy](../../08-BestPractices/README.md)
- Vyberte jiný případ: [Přehled případových studií](../README.md)
- Po případových studiích: [Modul 5: Pokročilá témata](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->