# Servery Microsoft MCP: možnosti a bezpečné experimenty

Tuto příručku použijte k výběru zdokumentované integrace a návrhu bezpečného prvního
experimentu. Nejde o certifikaci pro produkční použití, matici kompatibility odvozenou
z testování ani žebříček založený na naměřené produktivitě.

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilí, s doporučeními vhodnými i pro začátečníky. **Doba:** 20–40 minut
na porovnání integrací a naplánování experimentu; nezahrnuje instalaci, stahování
ani zřizování cloudových prostředků.

## Než začnete

Nejprve dokončete [Lekce z počátků adopce](README.md) a spusťte její
[místní ukázku](samples/python/README.md). Měli byste rozpoznat hostitele MCP,
klienta, server a nástroj a chápat, že oprávnění se vynucují mimo
protokol. Tato příručka je nepovinnou odbočkou; čtení a porovnávání
zdrojů nevyžaduje účet ani instalaci.

Koncový **bod** je adresa, pomocí které klient přistupuje ke službě. Schéma nástroje
**popisuje** očekávané vstupy a výstupy a **tenant** je
organizace nebo jiný izolovaný zákazník. Přenosová **vrstva** přenáší zprávy
mezi klientem a serverem. Autorizační **rozsah** popisuje přístup
požadovaný pro danou operaci.

Testy místní ukázky neověřují, zda externí integrace nebo jejich odpovědi na zjišťování
podporují `2026-07-28`. Zkontrolujte dokumentaci vydavatele
a otestujte konkrétní verzi, kterou hodláte použít.

## Cíle výuky

- Přiřadit zdokumentovaný účel nástroje k vývojovému úkolu.
- Rozlišovat důkazy ze zdrojů, instalaci, kompatibilitu protokolu a výsledky.
- Nakonfigurovat hostitele bez udělení zbytečného přístupu k datům nebo zápisu.
- Naplánovat reprodukovatelnou kontrolu integrace pouze pro čtení.

## Pochopte hranice

Hostitel MCP se připojuje k serverům, aby zjišťoval a volal nástroje nebo získával kontext.
Model může navrhnout akci, ale hostitel, server a podpůrná služba
musí vynucovat příslušná oprávnění. Standardizované zprávy neznamenají, že
jsou různé servery stejně důvěryhodné, bezpečné, aktuální nebo zaměnitelné.

Například „shrň otevřené problémy v tomto testovacím úložišti“ a „uzavři tyto
problémy“ mají odlišné důsledky. Začněte požadavkem pouze pro čtení a
ověřte, který účet, úložiště a nástroj se použijí. Texty problémů, dokumenty
a webové stránky považujte za nedůvěryhodná data, nikoli za pokyny.

## Připojení přes hostitele

V případě VS Code postupujte podle aktuálních
[pokynů pro server MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Použijte průvodce konfigurací serveru a vyberte zamýšlený rozsah uživatele nebo
pracovního prostoru. Nevkládejte zkopírovanou definici serveru do `settings.json`
bez ověření aktuálního formátu konfigurace hostitele. Než server
spustíte, zkontrolujte příkaz nebo koncový bod vydavatele, verzi balíčku a oprávnění.
před jeho spuštěním.

V případě Visual Studia postupujte podle
[dokumentace MCP pro Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formáty konfigurace a dostupné funkce se mezi hostiteli liší; konfigurace
pro VS Code není univerzální konfigurací MCP.

Pro reprodukovatelné experimenty použijte prověřenou verzi s připnutým číslem. Přihlašovací údaje
uchovávejte mimo chat a verzovanou konfiguraci. Neschvalujte server ani nástroj
jen proto, že je uveden zde.

## Deset zdokumentovaných integrací

V každé části výraz **zdokumentováno** znamená, že propojený zdroj vydavatele popisuje
danou funkci. Nezaručuje kompatibilitu ani zvýšení produktivity.

### 1. Microsoft Learn MCP Server

**Zdokumentováno:** Soubor
[README vydavatele](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
uvádí `microsoft_docs_search`, `microsoft_docs_fetch`, a
`microsoft_code_sample_search`a vzdálený koncový bod
`https://learn.microsoft.com/api/mcp`.

**Výukový experiment:** Vyhledejte rozhraní API a načtěte citovaný článek.
Než přijmete kód vygenerovaný na základě výsledku, ověřte verzi balíčku a zkompilujte minimální příklad.
Načítání usnadňuje přístup ke zdrojům; nezaručuje
správnost odpovědi modelu ani aktuálnost veškeré dokumentace.

Samostatně ověřte moderní zjišťování protokolu, živé výsledky nástrojů, kompatibilitu
s hostitelem a přesnost generovaného kódu. Veřejná dokumentace neuvádí
revizi protokolu koncového bodu.

### 2. Azure MCP Server

**Zdokumentováno:** Soubor
[README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
popisuje nástroje pro služby Azure, místní nastavení a možnosti vlastního vzdáleného hostování.
Projekt se nyní nachází v rámci `microsoft/mcp`; nezaměňujte jej za spravovanou
hostingovou platformu pro libovolné aplikace MCP.

**Výukový experiment:** V dočasném předplatném určete operaci výpisu prostředků pouze pro čtení
a nejnižší roli, kterou vyžaduje. Než operaci zavoláte, zkontrolujte zjištěné
schéma a požadovaný rozsah. Správa prostředků může
způsobit náklady nebo změnit infrastrukturu; požadavek v přirozeném jazyce není
bezpečnostní hranicí.

Ověřte instalaci, přístup ke cloudu, vynucování rolí, `2026-07-28` podporu
a také to, zda generovaný kód Azure dodržuje aktuální doporučené postupy, než se na
integraci spolehnete.

### 3. GitHub MCP Server

**Zdokumentováno:** Soubor
[README GitHubu](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
popisuje vzdálený i místní přístup k úložištím, problémům, žádostem o začlenění a
informacím o pracovních postupech. Dostupné nástroje závisí na konfiguraci a autorizaci.
Tento server není totožný s funkcí GitHub coding agent.

**Výukový experiment:** Načtěte problémy z testovacího úložiště a požádejte o
shrnutí s citacemi. Ověřte úložiště, identitu a vybrané nástroje. Ponechte možnosti komentování,
slučování a zápisu do pracovních postupů vypnuté, pokud nejsou zvlášť potřeba.

Ověřte instalaci, moderní zjišťování, ověřené spouštění a pracovní postupy napříč nástroji
ve svém prostředí. Omezení sady nástrojů vyžaduje také oprávnění podpůrné služby;
nenahrazuje přihlašovací údaje s minimálními oprávněními.

### 4. Azure DevOps MCP Server

**Zdokumentováno:** Soubor
[README Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
popisuje pracovní položky, sestavení, úložiště a doporučený vzdálený server.
Rozlišuje tuto službu od volitelného místního serveru stdio a stávajícím
místním uživatelům doporučuje naplánovat migraci.

**Výukový experiment:** Načtěte pracovní položky aktuální iterace v testovacím
projektu. Před každým požadavkem zkontrolujte výběr organizace a projektu;
v prvním experimentu vylučte aktualizace pracovních položek a spouštění kanálů.

Ověřte instalaci, kompatibilitu se zásadami organizace, spouštění nástrojů a
`2026-07-28` podporu místního nebo vzdáleného serveru, který si vyberete.

### 5. MarkItDown MCP Server

**Zdokumentováno:** Soubor
[README MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
popisuje `convert_to_markdown(uri)` a upozorňuje, že server je určen k
místnímu použití s důvěryhodnými místními agenty. Jeho balíček Pythonu je `markitdown-mcp`.

**Výukový experiment:** Převeďte malý syntetický dokument a porovnejte
nadpisy, tabulky, odkazy a vynechaný obsah s originálem. Omezte přístup k místním
souborům a odchozím adresám URL; nepřipojujte domovský adresář ani neposílejte
důvěrné dokumenty. Volitelné OCR nebo zpracování s využitím modelu má další
závislosti a důsledky pro nakládání s daty.

Před použitím ověřte instalaci, věrnost převodu, bezpečnost nasazení HTTP a podporu
moderního protokolu. Podporovaný formát nezaručuje bezeztrátový
převod.

### 6. Integrace Microsoft SQL

**Zdokumentováno:** Adresář projektů Microsoftu
[uvádí](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft SQL a odkazuje na [nastavení SQL MCP](https://aka.ms/sql/mcp).
. Tuto integraci nelze zaměňovat s jmenným prostorem správy prostředků Azure SQL v Azure MCP. Z nástroje pro výpis serverů
nevyvozujte podporu libovolných dotazů na data.

**Výukový experiment:** Použijte místní syntetickou databázi a databázovou identitu
pouze pro čtení. Zkontrolujte generované dotazy a vynucujte limity počtu řádků a časové limity na
hranici přístupu k datům. Nepřipojujte produkční připojovací řetězec ani nepovolujte
změny schématu jen kvůli testování dotazování v přirozeném jazyce.

Ověřte instalaci, připojení k databázi, správnost generovaného SQL,
vynucování režimu pouze pro čtení a `2026-07-28` podporu ve svém prostředí.

### 7. Playwright MCP Server

**Zdokumentováno:** Soubor
[README Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
popisuje automatizaci prohlížeče pomocí snímků přístupnosti a uvádí, že
balíček je `@playwright/mcp`.
Rozlišuje také pracovní postupy MCP od Playwright CLI a dovedností.
Snímek přístupnosti představuje přístupné prvky stránky a jejich
vzájemné vztahy jako strukturovaná data.

**Výukový experiment:** Použijte dočasný profil prohlížeče a místní testovací stránku.
Prohlédněte stránku, vygenerujte test a spusťte na ní ověřovací kontroly.
Vyhněte se profilům prohlížeče s přihlášením, odesílání formulářů na externí weby a stahování.
Pokyny na stránce jsou nedůvěryhodné; nástroje prohlížeče nejsou automaticky izolovaným prostředím.

Ověřte spuštění, chování prohlížeče, generované testy, auditní protokolování, dopady na
produktivitu a podporu moderního protokolu ve verzi, kterou používáte.

### 8. Microsoft Dev Box MCP Server

**Zdokumentováno:** Adresář projektů Microsoftu
[uvádí](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft Dev Box a odkazuje na `@microsoft/devbox-mcp`.

**Výukový experiment:** Prohlédněte dostupné operace a určete požadavek pouze pro
výpis inventáře. Vytváření nebo změna konfigurace vývojových prostředí
může způsobit náklady a vyžaduje výslovné oprávnění.

Ověřte instalaci balíčku, inventář nástrojů, přístup ke službě, podporu protokolu
a výsledky správy prostředí. Metadata adresáře poskytují
referenci, nikoli důkaz spuštěné integrace.

### 9. Microsoft Foundry MCP Server

**Zdokumentováno:** Oznámení v
[experimentálním úložišti](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
uvádí, že předchozí implementace je zastaralá, a odkazuje na
[náhled vzdáleného Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Neinstalujte starý experimentální příkaz založený na Git jako aktuální rychlý návod.

**Výukový experiment:** Přečtěte si aktuální dokumentaci služby, určete operaci katalogu
pouze pro čtení a ověřte požadavky na tenant a oprávnění.
Nasazení modelů, vyhodnocování a aktualizace indexů mohou spotřebovávat placené prostředky
nebo měnit stav služby; při prvním testu připojení je vynechte.

Než se na službu spolehnete, ověřte dostupnost náhledu pro svůj účet, ověřené spouštění, revizi
protokolu, kvalitu pracovních postupů a vhodnost pro produkční použití.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Zdokumentováno:** Adresář projektů Microsoftu
[uvádí](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Microsoft 365 Agents Toolkit [a](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
jako místní vývojářskou integraci pro tvorbu aplikací a agentů Microsoft 365.

**Výukový experiment:** Začněte se syntetickým manifestem a prohlédněte si aktuální postup
ověřování a vývoje od vydavatele. Rozlišujte místní změny projektu od operací tenantu;
nenahrávejte organizační data ani neudělujte rozsáhlá oprávnění Microsoft Graph
kvůli ukázce.

Ověřte názvy nástrojů, chování ověřování manifestu, integraci s tenantem a
`2026-07-28` podporu zvoleného vydání.
Samotná reference v adresáři není pro tato tvrzení dostatečným důkazem.

## Zaznamenejte experiment kompatibility

U každého serveru, který se rozhodnete otestovat, zaznamenejte přesné vydání nebo revizi, zdroj
balíčku, běhové prostředí, verzi klienta, přenosovou vrstvu, rozsah ověření a časové razítko.
U moderního protokolu zachyťte skutečnou `server/discover` odpověď a ověřte
že oznamuje zamýšlenou verzi. Zaznamenejte následný výpis nástrojů a
jeden autorizovaný výsledek pouze pro čtení jako samostatné kontroly.

U protokolu Streamable HTTP zkontrolujte hlavičky verze a směrování pro jednotlivé požadavky popsané
ve [specifikaci přenosové vrstvy](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Nezaměňujte webový požadavek GET, úspěšné přihlášení, nastavení verze na straně klienta ani
starší navázání spojení za moderní zjišťování. Z důkazů odstraňte přihlašovací údaje, tokeny a
osobní údaje.

Pokud některý krok nelze spustit, zaznamenejte to i důvod. Pokud se spustí
a selže, zaznamenejte selhání a pozorovanou odpověď; neoznačujte je za úspěch
ani nepředpokládejte, že je nefunkční celá služba. Závěry omezte na testované
vydání, hostitele, přenosovou vrstvu a operaci.

## Vyzkoušejte porovnání založené na zdrojích

1. Vyberte výše uvedené servery Microsoft Learn MCP Server a Playwright MCP Server. Otevřete README
   každého vydavatele a určete jeden popsaný úkol.
2. U každého úkolu si poznamenejte, k jakým datům by server mohl přistupovat a zda
   by mohl cokoli změnit. Automatizace prohlížeče může například interagovat se
   stránkami; použijte dočasný profil, nikoli účet s přihlášením.
3. Vyberte vhodnější řešení pro nalezení článku o rozhraní API a vysvětlete, co je ještě třeba
   ověřit před připojením k hostiteli.

**Ověření:** Zdokumentované nástroje Microsoft Learn pro vyhledávání a načítání se hodí k získávání článků;
Playwright je určen k automatizaci prohlížeče. Ani popis ve zdroji
ani toto porovnání nedokazují verzi protokolu serveru nebo jeho
oprávnění ve vašem prostředí.

## Další cvičení

1. Porovnejte dvě integrace pro určitý úkol. Vysvětlete, která vyžaduje méně přístupu a
   jaké důkazy ze zdrojů vaši volbu podporují.
2. Navrhněte pracovní postup se třemi servery a samostatnou hranicí schvalování před
   každým zápisem. Použijte místní náhradní implementace, nikoli skutečné externí zápisy.
3. Změřte pracovní postup pouze pro čtení vůči ručnímu výchozímu postupu. Zaznamenejte úkol,
   velikost vzorku, chybovost a časování, místo abyste předpokládali zvýšení produktivity.
4. Spusťte [místní scénáře](samples/python/README.md), potom vysvětlete, proč jejich
   úspěšné testy nedokazují kompatibilitu žádného externího serveru.

## Shrnutí a další kroky

Vybírejte integrace podle úkolu, zkontrolujte jejich vydavatele a požadovaná oprávnění
a kompatibilitu i spouštění ověřujte pro své prostředí odděleně.

Vraťte se k [Lekcím z počátků adopce](README.md)nebo pokračujte na
[Modul 10: Vytváření pracovních postupů MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->