# Pokročilá témata v MCP

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Příklady v Pythonu používají **3.13.17** a oficiální `mcp` SDK **2.3.0**.
Ukázka OAuth používá Javu **25.0.5.1+2**, Spring AI **2.1.0**, a MCP Java
SDK **2.2.0**. Viz [spustitelné ukázky](./samples/README.md) pro všechny pevně určené verze poskytovatelů
a [nastavení OAuth](./mcp-oauth2-demo/README.md) pro verze Maven a Spring Bootu.

[![Pokročilé MCP: Bezpeční, škálovatelní a multimodální AI agenti](../../../translated_images/cs/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Vyberte obrázek a podívejte se na video s lekcí.

Prozkoumejte multimodální integraci, škálovatelnost, zabezpečení a podnikovou
integraci v Model Context Protocol (MCP) aplikacích.

## K čemu tento modul slouží

Čísla modulů neudávají pořadí, v jakém máte číst jednotlivé lekce. Vraťte se k tomuto
obsahu ve dvou bodech této průvodcem vedené cesty:

1. **Fáze 3: autorizace.** Dokončete [Modul 02 zabezpečení](../02-Security/README.md)
   a [jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md).
   Poté projděte [OAuth](./mcp-oauth2-demo/README.md) a
   [Microsoft Entra ID](./mcp-security-entra/README.md), v tomto pořadí. Vraťte se
   k [testování](../03-GettingStarted/08-testing/README.md) a nasazení.
2. **Fáze 5: pokročilá témata.** Po [Modulu 09](../09-CaseStudy/README.md),
   vraťte se sem a vyberte další lekce podle svých cílů. Začněte s
   [integrace](./mcp-integration/README.md), nebo zvolte téma z tabulky.

Lekce o OAuth a Entra jsou středně pokročilé; ostatní lekce jsou pokročilé.
Vyhraďte si přibližně **60–120 minut na lekci**, bez započítání nastavení, stahování,
a zřizování cloudových prostředků. Rejstřík slouží k navigaci, nikoli jako časovaný plán lekcí.

## Přehled

Pomocí místních příkladů se seznamte s chováním protokolu a poté vyhodnoťte identitu,
dostupnost služby a kapacitu samostatně před nasazením.

Spustitelné lekce využívají moderní zjišťování a metadata pro každý požadavek bez
inicializačního navázání spojení ani protokolové relace. Zastaralé příklady Roots a Sampling
byly nahrazeny explicitním kontextem a přímými voláními poskytovatelů.
Úlohy jsou volitelným rozšířením, nikoli experimentální základní funkcí.
Vícekolový požadavek (MRTR) umožňuje serveru požádat o další vstup a
klientovi zopakovat operaci s odpovědí.

## Cíle učení

Na konci této lekce budete schopni:

- Implementovat multimodální schopnosti v rámci MCP
- Navrhnout škálovatelné MCP architektury pro scénáře s vysokou zátěží
- Uplatnit osvědčené bezpečnostní postupy v souladu se zásadami bezpečnosti MCP
- Integrovat MCP s podnikových AI systémy a rámci
- Optimalizovat výkon a spolehlivost v produkčním prostředí

## Lekce a ukázkové projekty

| Odkaz | Název | Popis |
| ------ | ------- | ------------- |
| [5.1 Integrace s Azure](./mcp-integration/README.md) | Integrace s Azure | Zjistěte, jak integrovat svůj server MCP v Azure |
| [5.2 Ukázka multimodálního zpracování](./mcp-multi-modality/README.md) | Multimodální ukázky MCP | Ukázky práce se zvukem, obrázky a multimodálními odpověďmi |
| [5.3 Ukázka MCP OAuth2](./mcp-oauth2-demo/README.md) | Ukázka OAuth2 | Autorizace vázaná na místní prostředky a skutečné nástroje MCP; nasazení v Azure vyžaduje samostatnou konfiguraci a ověření. |
| [5.4 Explicitní kontext](./mcp-root-contexts/README.md) | Explicitní kontext | Předávání kontextu prostřednictvím argumentů, URI prostředků a autorizovaných identifikátorů vytvořených serverem |
| [5.5 Směrování](./mcp-routing/README.md) | Směrování | Zjistěte více o různých typech směrování |
| [5.6 Přímé volání modelu](./mcp-sampling/README.md) | Přímé volání modelu | Nahraďte zastaralé vzorkování omezenými voláními poskytovatele s explicitní konfigurací |
| [5.7 Škálování](./mcp-scaling/README.md) | Škálování | Zjistěte více o škálování |
| [5.8 Zabezpečení](./mcp-security/README.md) | Zabezpečení | Zabezpečte svůj server MCP |
| [5.9 Ukázka vyhledávání na webu](./web-search-mcp/README.md) | MCP pro vyhledávání na webu | Server a klient MCP v Pythonu integrovaný se SerpAPI pro vyhledávání na webu, zpráv a produktů v reálném čase a pro otázky a odpovědi. Ukazuje orchestrace více nástrojů, integraci externích rozhraní API a robustní zpracování chyb. |
| [5.10 Streamování v reálném čase](./mcp-realtimestreaming/README.md) | Streamování | Streamování dat v reálném čase se stalo zásadní součástí dnešního světa založeného na datech, kde firmy a aplikace potřebují okamžitý přístup k informacím, aby mohly včas rozhodovat. |
| [5.11 Vyhledávání na webu v reálném čase](./mcp-realtimesearch/README.md) | Vyhledávání na webu | Vyhledávání na webu v reálném čase: zjistěte, jak MCP mění vyhledávání na webu v reálném čase tím, že nabízí standardizovaný způsob správy kontextu napříč modely AI, vyhledávači a aplikacemi. |
| [5.12 Ověřování pomocí Entra ID pro servery Model Context Protocol](./mcp-security-entra/README.md) | Ověřování pomocí Entra ID | Microsoft Entra ID poskytuje robustní cloudové řešení pro správu identit a přístupu, které pomáhá zajistit, aby se serverem MCP mohli komunikovat pouze autorizovaní uživatelé a aplikace. |
| [5.13 Integrace agenta Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integrace s Microsoft Foundry | Zjistěte, jak integrovat servery Model Context Protocol s agenty Microsoft Foundry a umožnit tak výkonnou orchestraci nástrojů a podnikové funkce AI prostřednictvím standardizovaných připojení k externím zdrojům dat. |
| [5.14 Inženýrství kontextu](./mcp-contextengineering/README.md) | Inženýrství kontextu | Budoucí možnosti využití technik inženýrství kontextu pro servery MCP, včetně optimalizace kontextu, dynamické správy kontextu a strategií efektivního návrhu promptů v rámci MCP. |
| [5.15 Vlastní přenos MCP](./mcp-transport/README.md) | Vlastní přenos | Zjistěte, jak implementovat vlastní mechanismy přenosu pro specializované scénáře komunikace MCP. |
| [5.16 Podrobný přehled funkcí protokolu](./mcp-protocol-features/README.md) | Funkce protokolu | Osvojte si pokročilé funkce protokolu, včetně oznámení o průběhu, rušení požadavků, šablon prostředků a vzorů zpracování chyb. |
| [5.17 Adverzární uvažování více agentů](./mcp-adversarial-agents/README.md) | Adverzární agenti | Využijte dva agenty se vzájemně protichůdnými stanovisky, kteří sdílejí jednu sadu nástrojů MCP, k odhalování halucinací a okrajových případů a k vytváření lépe kalibrovaných výstupů prostřednictvím strukturované debaty. |
| [5.18 Hostovaný agent s Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Volitelné – vyžaduje cloud.** Vytvořte hostovaného agenta v Pythonu nebo .NET, který získává nástroje z Microsoft Foundry Toolboxu, před použitím nástrojů vyžadujících schválení se zeptejte uživatele, připněte verze Toolboxu a využijte vyhledávání nástrojů. Vyžaduje placené prostředky (Azure). |
| [5.19 Beta rozšíření](./mcp-beta-extensions/README.md) | Rozšíření | **Volitelné.** Porovnejte Skills, Server Cards a Events podle fáze životního cyklu a data a poté spusťte místní testovací příklad Events v režimu dotazování. Nic z toho není povinnou součástí jádra. |
| [5.20 Rozšíření Tasks: vraťte úlohu, ne příslib](./mcp-tasks/README.md) | Rozšíření | Vyjednejte rozšíření Beta Tasks, vraťte trvalý identifikátor úlohy pro dlouhé volání nástroje a pak úlohu dotazujte, zadejte vstup pomocí `tasks/update`, zrušte ji a po restartu pokračujte. Tasks zůstává nepoužité, pokud se k němu výslovně nepřihlásíte. |
| [5.21 Zásady brány: autorizujte požadavek, který brána skutečně předává dál](./mcp-gateway-policy/README.md) | Brány | Ověřte směrování a `Mcp-Param-*` hlavičky vůči tělu, autorizujte na základě tokenu, vyžadujte vyšší úroveň oprávnění, předejte kontext trasování W3C a bezpečně opakujte ztracené zápisy. Python a TypeScript, s volitelnými zásadami APIM. |
| [5.22 Podnikové ověřování: kdo vydal tento token a pro koho?](./mcp-enterprise-auth/README.md) | Podniková autorizace (volitelné) | Porovnejte delegování uživatele, přihlašovací údaje klienta a výměnu Enterprise-Managed Authorization ID-JAG podle vydavatele a cílové skupiny, pouze s použitím místních vydavatelů. Python, TypeScript. |
## Spustit a ověřit

U místních příkladů Pythonu otevřete PowerShell v `05-AdvancedTopics` a
vytvořte a aktivujte virtuální prostředí:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klient vypíše vybraný protokol, nástroje, prostředek a omezený
výsledek pozorování. Testovací příkaz hlásí souhrn úspěchů/neúspěchů. Pokud
Pokud zásady PowerShellu brání aktivaci, použijte `.\.venv\Scripts\python.exe`
místo `python` v každém příkazu. Pokud nelze nainstalovat závislost,
před opětovným spuštěním zkontrolujte verzi Pythonu a chybu balíčku.

Ve Windows s Pythonem 3.13.14 došlo u klienta stdio a offline notebooku k vypršení časového limitu
během zjišťování bez `PYTHONUNBUFFERED=1`; jeho nastavení podle uvedeného postupu umožnilo
spuštění obou. Základní příčina není známa a náhradní řešení se může chovat
jinak také v Pythonu 3.13.17. Pokud časový limit při zjišťování stále vyprší, použijte
cvičení fronty v rámci procesu a nahlaste selhání, místo abyste ho považovali za
úspěšné spuštění.

Tento [ukázkový rejstřík](./samples/README.md) mapuje každou lekci na spustitelný zdroj.
Testy používají skutečné oficiální klienty MCP s napodobovanými cloudovými/hranicemi poskytovatele.
Tento [offline zápisník](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nevyžaduje přihlašovací údaje ke cloudu. Pro integraci agentů použijte Python bridge
a offline cvičení protokolu.

**NEOVĚŘENO:** Živé Azure/Foundry, externí poskytovatelé identity, SerpAPI,
a nasazení zprostředkovatele zde nebyly otestovány, protože požadované prostředky
a přihlašovací údaje nebyly k dispozici. Charakteristiky zátěže nebyly změřeny;
změřte je ve svém nasazení.
Syntetická lokální data jsou výslovně označena a
nikdy neslouží jako produkční záložní řešení. Lokální ukázky HTTP aritmetiky nejsou zabezpečená nasazení;
pro zabezpečený přenos použijte ukázku OAuth a prostudujte aktuální
[autorizační](./mcp-security/README.md) požadavky.

## Další odkazy

Pro nejaktuálnější informace o pokročilých tématech MCP navštivte:

- [Dokumentace MCP](https://modelcontextprotocol.io/)
- [Specifikace MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Úložiště GitHub](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) rizika][owasp] -
  Bezpečnostní rizika a opatření
- [Bezpečnostní workshop Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktické bezpečnostní školení

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Klíčové poznatky

- Multimodální implementace MCP rozšiřují možnosti AI nad rámec zpracování textu
- Škálujte podniková nasazení pomocí řízeného horizontálního i vertikálního škálování
- Komplexní bezpečnostní opatření chrání data a zajišťují řádnou kontrolu přístupu
- Integrujte Azure OpenAI a Microsoft Foundry prostřednictvím jasně vymezených hranic
- Optimalizujte architekturu a spravujte prostředky uvážlivě

## Cvičení

Navrhněte podnikové řešení MCP pro konkrétní použití:

1. Identifikujte více-modální požadavky pro váš případ použití
2. Nastavte bezpečnostní opatření potřebná k ochraně citlivých dat
3. Navrhněte škálovatelnou architekturu, která zvládne různé zatížení
4. Naplánujte integraci s podnikovými AI systémy
5. Dokumentujte možné výkonnostní úzká místa a strategie jejich řešení

## Další zdroje

- [Dokumentace Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentace Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Co bude dál

Ve fázi 3 začněte s [OAuth](./mcp-oauth2-demo/README.md). Ve fázi 5,
začněte s [integrací](./mcp-integration/README.md) nebo použijte tabulku lekcí
a vyberte si pokročilé téma. Po dokončení vybraných témat pokračujte k
[příspěvkům komunity](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->