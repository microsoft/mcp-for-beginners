# Kalkulačka bezpečnosti obsahu

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 a
LangChain4j 1.24.1. Klient MCP výslovně vybírá `2026-07-28`, bez
záložního použití starší verze.

Jde o pokročilou volitelnou větev lekce
[praktické implementace](../../../README.md), jejíž dokončení zabere od 60 do 120
minut bez započtení nastavení, stahování a zřizování cloudových prostředků. Měli byste
se dobře orientovat v jazyce Java, provozovat server HTTP MCP a znát proměnné prostředí.
Offline testy nevyžadují prostředky Azure; webové cvičení vyžaduje nasazení modelu Microsoft
Foundry, prostředek Azure Content Safety a spuštěný server
kalkulačky. Cloudové služby mohou být zpoplatněné.

Sledováním průchodu výzvy přes kontrolu, model a nástroj kalkulačky zjistíte, které
kontroly nenahrazují ověřování ani autorizaci.
LangChain4j je knihovna jazyka Java, která propojuje model s klientem MCP. Koncový
bod je adresa, kterou aplikace používá pro přístup ke službě. Nasazení modelu
je model zpřístupněný na koncovém bodu služby.

## Architektura systému

Tento projekt ukazuje webovou aplikaci, která před předáním uživatelských výzev kalkulační službě prostřednictvím protokolu Model Context Protocol kontroluje bezpečnost obsahu (MCP).

![Sekvenční diagram znázorňující kontrolu výzev, volání kalkulačky a kontrolu odpovědí.](../../../../../../translated_images/cs/plant.b079fed84e945b7c.webp)

Krok „Zobrazit upozornění“ v diagramu není pro nebezpečnou odpověď úplný:
zobrazená analýza bezpečnosti obsahuje také označený text odpovědi.

### Jak to funguje

1. **Vstup uživatele**: Uživatel zadá výzvu k výpočtu ve webovém rozhraní
2. **Kontrola bezpečnosti obsahu (vstupu)**: Výzva se analyzuje pomocí rozhraní Azure Content Safety API
3. **Rozhodnutí o bezpečnosti (vstupu)**:
   - Pokud je obsah bezpečný (závažnost < 2 ve všech kategoriích), pokračuje ke kalkulačce
   - Pokud je obsah označen jako potenciálně škodlivý, proces se zastaví a zobrazí se upozornění
4. **Integrace kalkulačky**: Bezpečný obsah zpracuje LangChain4j, který komunikuje se serverem kalkulačky MCP
5. **Kontrola bezpečnosti obsahu (výstupu)**: Odpověď robota se analyzuje pomocí rozhraní Azure Content Safety API
6. **Rozhodnutí o bezpečnosti (výstupu)**:
   - Pokud je odpověď robota bezpečná, zobrazí se uživateli
   - Pokud je odpověď robota označena jako potenciálně škodlivá, pole odpovědi
     zobrazí upozornění, ale zobrazená bezpečnostní analýza stále obsahuje
     označený text odpovědi
7. **Odpověď**: Výsledky (pokud jsou bezpečné) se zobrazí uživateli spolu s oběma bezpečnostními analýzami

## Použití protokolu Model Context Protocol s kalkulačními službami

Tento projekt ukazuje, jak používat protokol Model Context Protocol (MCP) k volání kalkulačních služeb MCP z LangChain4j. Implementace používá místní server MCP běžící na portu 8080, který poskytuje kalkulační operace.

### Nastavení Azure Content Safety

Než začnete používat funkce zabezpečení obsahu, musíte vytvořit prostředek služby Azure Content Safety:

1. Přihlaste se na [Azure Portal](https://portal.azure.com)
2. Klikněte na „Vytvořit prostředek“ a vyhledejte „Content Safety“
3. Vyberte „Content Safety“ a klikněte na „Vytvořit“
4. Zadejte jedinečný název prostředku
5. Vyberte předplatné a skupinu prostředků (nebo vytvořte novou)
6. Vyberte podporovanou oblast (podívejte se na [Dostupnost oblastí](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) pro podrobnosti)
7. Vyberte vhodnou cenovou úroveň
8. Kliknutím na „Vytvořit“ nasaďte prostředek
9. Po dokončení nasazení klikněte na „Přejít k prostředku“
10. V levém podokně v části „Správa prostředků“ vyberte „Klíče a koncový bod“
11. Zkopírujte jeden z klíčů a adresu URL koncového bodu pro použití v dalším kroku

### Konfigurace proměnných prostředí

V terminálu, ve kterém spustíte aplikaci, nastavte koncový bod modelu Microsoft Foundry, klíč API a název
existujícího nasazení. Následující příklad je určen pro PowerShell; zástupné symboly nahraďte místně a nikdy neukládejte klíče do repozitáře:
Příklad je určen pro PowerShell; zástupné symboly nahraďte místně a nikdy neukládejte klíče do repozitáře:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

V prostředí POSIX použijte `export` místo toho:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Pro funkce zabezpečení obsahu nastavte:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikace potřebuje platné přihlašovací údaje. Pokud nejsou nastavena potřebná nastavení Content Safety,
použijí se zástupné hodnoty, které neumožňují ověření; při chybějícím
koncovém bodu modelu se aplikace také nespustí. Nevkládejte tajné údaje do výzev ani
nesdílejte výstup terminálu, který je obsahuje.

### Spuštění serveru kalkulačky MCP

V samostatném terminálu postupujte podle
[pokynů pro server kalkulačky v jazyce Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
a sestavte a spusťte server na localhost:8080. Během používání aplikace jej nechte
spuštěný. Klient se připojuje k `http://127.0.0.1:8080/mcp` prostřednictvím Streamable
HTTP.

## Popis projektu

Tento projekt ukazuje integraci protokolu Model Context Protocol (MCP) s LangChain4j pro volání kalkulačních služeb. Mezi hlavní funkce patří:

- Použití MCP pro připojení ke kalkulační službě pro základní matematické operace
- Dvouvrstvá kontrola bezpečnosti obsahu uživatelských výzev i odpovědí robota
- Integrace s nasazeným modelem Microsoft Foundry prostřednictvím LangChain4j
- Použití přenosu Streamable HTTP pro MCP (LangChain4j `StreamableHttpMcpTransport`)
- Vytvořeno pomocí Java 25 LTS, Spring Boot 4.1.2 a LangChain4j 1.24.1

## Sestavení a testování

```powershell
mvn clean verify
```

Spusťte tento příkaz z `04-PracticalImplementation/samples/java/containerapp` a očekávejte výstup Maven
a `BUILD SUCCESS`. Pokud Maven nebo Java nejsou nalezeny, zkontrolujte
nainstalované verze a terminál `PATH`; pokud se stahování závislostí nezdaří, zkontrolujte
připojení k registru a po zjištění příčiny chybu zkuste vyřešit opakováním.

Offline testy spustí místní testovací server a ověří, že klient MCP dokáže
zjišťovat, vypisovat a volat nástroje s požadovanou verzí a hlavičkami HTTP.
V jiných testech jsou model a služby Content Safety nahrazeny testovacími náhradami,
takže lze ověřit kontrolu vstupu a výstupu bez Azure. Seznam nástrojů kalkulačky
je pevně daný; klient se nepřihlašuje k odběru změn seznamu nástrojů.

Microsoft Entra ID je služba společnosti Microsoft pro správu identit a přístupu.
Živé volání Content Safety, modelu Microsoft Foundry a Entra ID i nasazení v Azure
vyžadují samostatné přihlašovací údaje a musí se ověřit nezávisle.
Webová aplikace naslouchá na adrese `127.0.0.1` ve výchozím nastavení; než ji zpřístupníte mimo svůj počítač, zkontrolujte ověřování a
ochranu HTTP.

## Integrace Content Safety

Projekt kontroluje uživatelské vstupy i odpovědi systému:

1. **Kontrola vstupu**: Všechny uživatelské výzvy se před zpracováním analyzují z hlediska kategorií škodlivého obsahu, jako jsou nenávistné projevy, násilí, sebepoškozování a sexuální obsah.

2. **Kontrola výstupu**: Systém kontroluje generované odpovědi pomocí
   stejných filtrů bezpečnosti obsahu. Analýza zobrazuje kontrolovaný text,
   včetně označených odpovědí.

Kontrola snižuje riziko, ale nezaručuje, že bude rozpoznán veškerý škodlivý obsah.
Pro svůj případ použití si prostudujte kategorie a prahové hodnoty služby.

## Webový klient

Aplikace obsahuje uživatelsky přívětivé webové rozhraní, které umožňuje uživatelům pracovat se systémem Kalkulačka bezpečnosti obsahu:

### Funkce webového rozhraní

- Jednoduchý, intuitivní formulář pro zadávání výzev k výpočtu
- Dvouvrstvé ověřování bezpečnosti obsahu (vstupu a výstupu)
- Zpětná vazba o bezpečnosti výzvy a odpovědi v reálném čase
- Barevně odlišené indikátory bezpečnosti pro snadnou interpretaci
- Přehledný responzivní design fungující na různých zařízeních
- Příklady bezpečných výzev, které uživatele navedou

### Použití webového klienta

1. Spusťte aplikaci:
   ```sh
   mvn spring-boot:run
   ```

2. Otevřete prohlížeč a přejděte na adresu `http://localhost:8087`

3. Zadejte výzvu k výpočtu do příslušného textového pole (např. „Vypočítej součet čísel 24,5 a 17,3“)

4. Kliknutím na „Odeslat“ zpracujte svůj požadavek

5. Zobrazte výsledky, které budou obsahovat:
   - Analýzu bezpečnosti obsahu vaší výzvy
   - Vypočítaný výsledek (pokud byla výzva bezpečná)
   - Analýzu bezpečnosti obsahu odpovědi robota
   - Případná bezpečnostní upozornění, pokud byl označen vstup nebo výstup

Výše uvedený příklad by měl při úspěšném zpracování zobrazit výsledek `41.8`
a obě bezpečnostní analýzy. Formulace modelu se může lišit. Pokud se aplikaci nepodaří spustit,
zkontrolujte proměnné prostředí a ověřte, že kalkulačka naslouchá na
portu 8080. Pokud se kontroly nebo volání modelu nezdaří, zkontrolujte příslušný koncový bod,
nasazení, přihlašovací údaje a přístup ke službě; při
sdílení chyb nezveřejňujte přihlašovací údaje. Stisknutím Ctrl+C v každém terminálu zastavíte oba místní procesy.
Po dokončení odstraňte všechny cloudové prostředky vytvořené pouze pro toto cvičení.

## Ověření a pokračování

**Ověření:** Znamená úspěšná kontrola vstupu, že je generovaná odpověď bezpečná
nebo že je uživatel oprávněn volat nástroj? Ne. Aplikace kontroluje
odpověď samostatně a kontrola neuděluje oprávnění ani nezaručuje
bezpečnost.

Aplikace kontroluje výzvu, při přijatelném vstupu volá model a kalkulačku
a kontroluje odpověď. Ukázka je místní demonstrace, nikoli
bezpečnostní hranice produkčního systému.
Vraťte se k [praktickému cvičení lekce](../../../README.md#exercise) nebo pokračujte k
[osvědčeným postupům](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->