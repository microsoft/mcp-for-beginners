# Laboratoř 2: Připojení agenta prohlížeče k moderním nástrojům MCP

Vytvořte agenta pro automatizaci prohlížeče, který vyhledává nástroje a prochází stránku pomocí
Playwrightu a případně odesílá výsledky nástrojů modelu Microsoft Foundry.
Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Úroveň:** Středně pokročilá. **Doba:** 45–90 minut, bez započítání instalace, stahování
a zřizování cloudových prostředků.

## Cíle výuky

- Rozlišit hostitele agenta, klienta MCP, server a rozhraní API poskytovatele modelu.
- Zjišťovat možnosti serveru bez zastaralého inicializačního handshake.
- Procházet stránku a extrahovat viditelný obsah pomocí skutečného bezhlavého prohlížeče.
- Převádět typovaná schémata nástrojů MCP a výsledky na zprávy pro poskytovatele modelu.
- Omezit oprávnění, náklady a smyčky volání nástrojů.

## Předpoklady

Dokončete [Laboratoř 1](../lab1/README.md), potom nainstalujte CPython **3.13.17**.
Ukázka používá verzi MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
a volitelně debugpy **1.8.22**. Příkazy k instalaci, oba přenosové protokoly i testy
najdete ve [spustitelné ukázce](code/README.md).

## Jak funguje nástroj prohlížeče

Server [prohlížeče](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) používá Python SDK a obaluje
rozhraní Chromium v Playwrightu. Playwright ovládá prohlížeč z Pythonu. Jediný nástroj serveru
je `inspect_lesson_page`, který načítá přibalenou stránku
pomocí zachytávání požadavků v Playwrightu; všechny ostatní požadavky prohlížeče se
přerušují. Není potřeba účet, prohledávání webů, nahrávání souborů ani změny na skutečných webech.
Jde o záměrně omezený adaptér prohlížeče, nikoli o náhradu
všech nástrojů v externím projektu Playwright MCP.

## Spuštění a kontrola agenta

1. Postupujte podle [pokynů k nastavení ukázky](code/README.md#install-and-run) a spusťte `agent.py`
   bez `--model`.
2. Ve výstupu vyhledejte `MCP 2026-07-28` a `"resultType": "complete"` .
   Strukturovaný výsledek obsahuje název `MCP browser lesson` a tři
   nadpisy: `Browser automation with MCP`, `Discover`a `Inspect`.
3. Porovnejte vrácený text se souborem [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Změňte
   text v místní kopii, spusťte agenta znovu a sledujte změněný výstup.
   Poté obnovte původní text.

Otevřete [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Připojení připne verzi protokolu
`mode="2026-07-28"` a odešle `client.session.send_discover("2026-07-28")`
výslovně, poté ověří a přijme odpověď. Výsledek zjišťování uložený v mezipaměti nebo uměle vytvořený není dostatečným důkazem odpovědi serveru.
SDK opatřuje každý požadavek verzí protokolu a možnostmi klienta;
neexistuje inicializační handshake ani implicitní relace protokolu.
Integrace modelu vypíše nástroje a každý z nich předá

poskytovateli, `input_schema` zaznamená ID volání nástrojů asistenta, zavolá vybraný nástroj a poté vrátí
úplný strukturovaný výsledek v odpovídající zprávě nástroje. Neznámé nástroje a
chybně utvořené argumenty způsobí explicitní chybu. Smyčku omezují nejvýše osm kol modelu.
Připojení modelu nebo vizuálního hostitele

## Volitelná cesta modelu

využívá [Azure OpenAI v rámci Microsoft Foundry Models](code/README.md#optional-microsoft-foundry-inference)
API. Zadejte svůj `/openai/v1/` vlastní název nasazení pomocí
. Spuštěním s `AZURE_OPENAI_DEPLOYMENT`se zapojujete do inferenčních nákladů; výchozí spuštění je nevyužívá. `--model`
Pro vizuálního hostitele na počítači spusťte

a přidejte vlastní server `browser_server.py http` Streamable HTTP na adrese
. Použijte `http://127.0.0.1:3001/mcp`Inspector 2.18.0
[nebo verzi Toolkitu, která podporuje](../inspector/README.md) aktuální protokol. Nevybírejte všechny nástroje z externího katalogu jen
proto, abyste navázali spojení. Ověřte zjištěné nástroje a povolte pouze ten, který potřebujete
pro toto cvičení.
Pokud hostitel stále odesílá

, neprokazuje tím použití aktuální cesty protokolu v této laboratoři. `initialize`Použijte připnutého klienta Pythonu a neprovádějte skryté downgrady.
Agenti hostovaní vzdáleně ve Foundry nemají přístup k tomuto koncovému bodu loopback.
Testování a zamyšlení

## V adresáři modulu použijte

úplný testovací příkaz [.](../README.md#install-and-test-the-complete-module).
Test prohlížeče spouští skutečný Chromium nad přibaleným testovacím souborem; testy poskytovatele
používají skutečné OpenAI SDK s typovanými odpověďmi HTTP a skutečným směrováním nástrojů MCP.
Nepoužívají se žádné cloudové přihlašovací údaje.

Vysvětlete, která hranice brání tomu, aby se obsah stránky změnil na instrukce,
proč tento nástroj nemá libovolný parametr URL a jak se liší pole
`resultType`/`structuredContent` od zpráv chatu poskytovatele.

**Kontrolní bod:** Model dostává text stránky jako nedůvěryhodná data nástroje, zatímco
server omezuje navigaci na přibalenou stránku. Výsledek MCP popisuje
volání nástroje; zprávy poskytovatele přenášejí konverzaci a odpověď nástroje.
Samotné instrukce modelu nejsou bezpečnostní hranicí.

Pokud chybí Chromium, spusťte znovu příkaz k instalaci prohlížeče v prostředí
ukázky. Informace o chybách připojení nebo poskytovatele najdete v části
[řešení potíží v ukázce](code/README.md#troubleshooting).

Zjistili jste možnosti serveru a prohlédli si omezenou stránku. Vraťte se k
předchozí lekci: [Laboratoř 1](../lab1/README.md)nebo pokračujte na
[Laboratoř 3: Vytvoření a ladění meteorologického serveru](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->