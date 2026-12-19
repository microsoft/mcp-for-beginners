# Studijní průvodce MCP pro začátečníky

Projděte pěti fázemi od seznámení s MCP až po tvorbu, zabezpečení a využití
vlastní integrace. Začněte [hlavním souborem README](./README.md), k plánování studia použijte
níže uvedený přehled lekcí a nechte si po ruce
[glosář](./00-Introduction/glossary.md) s neznámými pojmy.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikace a odkazy na učební osnovy byly ověřeny dne
3. prosince 2026. Cílová revize lekce nezaručuje, že ji podporují všichni
externí poskytovatelé nebo služby; řiďte se poznámkami o kompatibilitě dané lekce.

## Zvolte si cestu

- **S MCP začínáte:** Začněte částí [Seznámení](#stage-1-understand), potom absolvujte části
  [Tvorba](#stage-2-build), [Zabezpečení](#stage-3-secure)a
  [Využití](#stage-4-apply) a teprve potom zvolte téma [Další možnosti](#stage-5-go-further) .
- **Volitelná zrychlená cesta:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Odhadem 180–345 minut (přibližně 3–6 hodin), bez času na nastavení.** Tato cesta
  vynechává lekce z části Tvorba; vraťte se k nim v [2. fázi](#stage-2-build) dříve, než se
  spolehnete na klienty LLM, integrace hostitelů nebo vzdálené přenosy.
- **Už jste vytvořili lokální server:** Zkontrolujte milníky částí Seznámení a Tvorba,
  potom začněte částí Zabezpečení. Vyberte si jeden jazyk, ne každou implementaci.
- **Zkoumáte bez přístupu ke cloudu:** Projděte část Seznámení a lokální cvičení se
  serverem/a klientem v části Tvorba. Cvičení s poskytovatelem modelu, poskytovatelem identity a
  nasazením mají samostatné předpoklady; nezřizujte služby
  jen proto, abyste si přečetli učební osnovy.

## Než začnete

Část Seznámení nevyžaduje zkušenosti s MCP ani cloudový účet. Pro část Tvorba byste měli umět
upravit soubor a spustit příkaz v terminálu v jednom z podporovaných jazyků.
K přípravě daného jazyka použijte [Začínáme](./03-GettingStarted/README.md) . Připravte si jeho
běhové prostředí, správce balíčků a editor. Každý ukázkový soubor README obsahuje vlastní
závislosti a příkazy.

Hostitel [hostitel](./00-Introduction/glossary.md#host) spravuje přístup k modelům a oprávnění;
jeho [klienti](./00-Introduction/glossary.md#client) komunikují se
[servery](./00-Introduction/glossary.md#server). Model může navrhnout
[volání nástroje](./00-Introduction/glossary.md#tool) , ale není klientem MCP.
Než připojíte skutečná data nebo nástroje umožňující zápis, začněte lokální kalkulačkou.

**Úrovně popisují vstupní znalosti:** Začátečnická úroveň znamená žádné předchozí zkušenosti s MCP;
středně pokročilá znamená, že umíte vytvořit a prohlédnout lokální nástroj; pokročilá znamená, že ho
umíte také otestovat a vysvětlit hranice jeho oprávnění.

**Všechny časové údaje jsou odhady pro plánování, nikoli naměřená doba dokončení.** Počítejte s
20–40 minutami na čtení konceptu nebo případové studie, 45–90 minutami na běžnou
praktickou lekci a 60–120 minutami na pokročilou integraci. Výjimky jsou
uvedeny níže. Časy nezahrnují instalaci běhového prostředí, stahování, zřizování cloudových prostředků
ani řešení potíží. Navigační přehledy a řešení v alternativních jazycích
nejsou dalšími časově započítávanými lekcemi.

## Studijní cesta v pěti fázích

| Fáze | Cíl | Připravenost na další fázi poznáte podle toho, že dokážete… |
| --- | --- | --- |
| [1. Seznámení](#stage-1-understand) | Vysvětlit protokol a jeho hranice | Rozlišit hostitele, klienta, server, nástroj, zdroj a prompt. |
| [2. Tvorba](#stage-2-build) | Spustit a prohlédnout lokální server a klienta | Vyvolat nástroj, prohlédnout jeho argumenty a výsledek a vysvětlit přenos. |
| [3. Zabezpečení](#stage-3-secure) | Chránit přístup před sdílením integrace | Rozlišit ověřování od autorizace a odmítnout neoprávněnou operaci. |
| [4. Využití](#stage-4-apply) | Otestovat a použít integraci v reálném scénáři | Předvést úspěšný test, vysvětlit selhání a zdůvodnit nasazení bezpečnostních opatření. |
| [5. Další možnosti](#stage-5-go-further) | Zvolit specializaci nebo přispět | Dokončit vybranou větev a zdokumentovat její předpoklady a omezení. |

Každá lekce má níže uvedenou jednu **hlavní fázi** . Čísla složek zůstávají stejná:
pořadí studia neodpovídá jednoduše pořadí adresářů. Podpůrné ukázky a soubory
README s řešeními patří do stejné fáze jako nadřazená lekce. K referenčním materiálům a
glosáři se můžete vracet v kterékoli fázi.

## Fáze 1: Seznámení

**Vstupní znalosti:** Žádné zkušenosti s MCP. **Úroveň:** Začátečník.
Čtěte v tomto pořadí; glosář používejte jako referenci, ne jako seznam k memorování.

| Pořadí | Lekce | Odhadovaný čas |
| --- | --- | --- |
| 1 | [00 Úvod](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Základní pojmy](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specifikace 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Kontrolní bod:** Popište, jak hostitel používá klienta k volání serveru, a uveďte po jednom
příkladu pro [zdroj](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt)a nástroj. Vysvětlete, proč popis nástroje
neopravňuje k jeho spuštění. Pokračujte částí Tvorba.

## Fáze 2: Tvorba

**Vstupní znalosti:** Splněný kontrolní bod části Seznámení a nakonfigurované programovací prostředí.
**Úroveň:** Začátečník. Začněte
[nastavením prostředí](./03-GettingStarted/README.md), potom postupujte podle hlavního pořadí.
Klient LLM vyžaduje konfiguraci poskytovatele popsanou v dané lekci;
nevkládejte přihlašovací údaje do zdrojových souborů.

| Pořadí | Lekce | Odhadovaný čas |
| --- | --- | --- |
| 1 | [03.01 Váš první server](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Klient s LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integrace s VS Code](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 Přenos stdio](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Volitelné | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Volitelné | [03.12 Konfigurace hostitelů MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Volitelné – vyžaduje cloud | [03.16 Co je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, placené prostředky) | 30–45 min |

U lekce 03.02 jsou [úplné příklady klienta](./03-GettingStarted/02-client/complete_examples.md)
volitelným doplňkovým materiálem, nikoli dalším časově započítávaným krokem.

Volitelné lekce představují alternativní procvičení práce s nástroji hostitele/, nikoli předpoklady
pro všechny další lekce. Řiďte se uvedenými požadavky na editor a účet.
Pokud nemáte účet u poskytovatele modelu, nejprve dokončete práci s lokálním serverem/a klientem
a přenosy; ke cvičení s LLM se vraťte později.

Pro Inspector použijte opravenou verzi 2.18.0 a vyberte moderní protokol.
Pokud registr tuto verzi nenabízí,
[průvodce Inspectorem](./03-GettingStarted/13-mcp-inspector/README.md) odkazuje na
alternativní CLI sestavené ze zdrojového kódu. Nenahrazujte ji dotčenou verzí 2.17.0.

**Kontrolní bod:** Proveďte volání kalkulačky přes klienta, prohlédněte výsledek
a vysvětlete rozdíl mezi [stdio](./00-Introduction/glossary.md#stdio) a
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Pokud chcete, vyzkoušejte už nyní místní kontroly z lekce [03.08 Testování](./03-GettingStarted/08-testing/README.md)
; její hlavní fáze je Využití. Neověřené příklady používejte lokálně,
a než použijete citlivá data nebo budete sdílet server, pokračujte částí Zabezpečení.

## Fáze 3: Zabezpečení

**Vstupní znalosti:** Splněný kontrolní bod části Tvorba. **Úroveň:** Pro praktickou práci středně pokročilá;
přehled zabezpečení je přístupný i začátečníkům. Podpůrné materiály mají
vlastní úrovně uvedené níže.
Než do aplikace přidáte přihlašovací údaje, přečtěte si přehled.

| Pořadí | Lekce | Odhadovaný čas |
| --- | --- | --- |
| 1 | [02 Přehled zabezpečení](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Jednoduché ověřování](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Autorizace OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Cvičení s Entra vyžaduje konfiguraci aplikace/v tenantovi popsanou v jeho
souboru README. Pokud tento přístup nemáte, prostudujte návrh bez zřizování prostředků.
Základní ověřování ani samostatná ukázka
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) nenahrazují
tok autorizace HTTP v MCP.

Tyto podpůrné materiály čtěte podle potřeby; všechny patří do části Zabezpečení. Seznamy
pro podnikové prostředí jsou volitelnými referencemi, nikoli předpokladem pro první lokální server.

| Materiál ke čtení nebo cvičení | Úroveň | Odhadovaný čas |
| --- | --- | --- |
| [Osvědčené bezpečnostní postupy](./02-Security/mcp-security-best-practices.md) | Středně pokročilý až pokročilý | 30 min |
| [Bezpečnostní opatření](./02-Security/mcp-security-controls.md) | Pokročilý | 40 min |
| [Stručná referenční příručka osvědčených postupů](./02-Security/mcp-best-practices.md) | Středně pokročilý | 30 min |
| [Koncepce Azure Content Safety](./02-Security/azure-content-safety.md) | Začátečník až středně pokročilý | 20 min |
| [Implementace Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referenční návrh) | Středně pokročilý | 20 min |
| [Srovnání CIMD a staršího DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Pokročilý | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) popisuje
metadata klienta; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
je zastaralou alternativou registrace.

**Kontrolní bod:** Vysvětlete rozdíl mezi [ověřováním](./00-Introduction/glossary.md#authentication)
a [autorizací](./00-Introduction/glossary.md#authorization), určete
pro kterou službu je přístupový token určen a ve svém místním cvičení předveďte odmítnutí
neoprávněného požadavku. Lekce OAuth a Entra patří
sem, přestože jsou uloženy v modulu 05. Vraťte se k nim před lekcí o
nasazení a před každou integrací z části Další možnosti, která závisí na identitě.

## Fáze 4: Využití

**Vstupní znalosti:** Splněný kontrolní bod části Zabezpečení. **Úroveň:** Středně pokročilý.
Vraťte se do modulu 03 kvůli testování a nasazení a pak uplatněte tyto dovednosti v
modulu 04; v modulu 08 si projděte spolehlivost a v modulu 09 vyberte případovou studii.
Nasazení vyžaduje předpoklady specifické pro danou platformu, uvedené v příslušné lekci, a může
být zpoplatněno; návrh nasazení není důkazem, že je prostředí připravené.

| Pořadí | Lekce | Odhadovaný čas |
| --- | --- | --- |
| 1 | [03.08 Testování](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Nasazení](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktická implementace](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Stránkování](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Volitelné procvičení | [04 Ukládání do mezipaměti](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Osvědčené postupy](./08-BestPractices/README.md) | 20–40 min |
| Volitelné procvičení | [08 Doplňkové procesy pro spolehlivost](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Volitelné procvičení | [08 Návrh nástrojů](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Přehled případových studií](./09-CaseStudy/README.md) | 20–40 min |

Případovou studii si vyberte po základním procvičení. Jde o alternativy, nikoli o
požadavek na nasazení všech uvedených služeb:

| Případová studie | Odhadovaný čas |
| --- | --- |
| [Cestovní agenti](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps a YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Vyhledávání v dokumentaci, studijní plány a integrace editoru](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [Registr MCP GitHub](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publikování na sociálních sítích](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Kontrolní bod:** Proveďte kontroly pro vybraný vzor, vysvětlete jedno očekávané
selhání a určete jeho požadavky na externí služby a oprávnění.
Než budete výsledek sdílet, vraťte se do části Zabezpečení a po změnách konfigurace zopakujte testování.
Pokračujte k větvi Další možnosti; nemusíte dokončit všechny větve.

## Fáze 5: Další možnosti

**Vstupní úroveň:** Uplatněte kontrolní bod a navíc níže uvedené předpoklady pro danou větev.
Vybírejte témata, která podporují váš cíl, místo abyste četli všechny pokročilé lekce
v pořadí v adresáři. Přehled [pokročilých témat](./05-AdvancedTopics/README.md)
a [přehled vzorů](./05-AdvancedTopics/samples/README.md) propojují výuku s
jejich implementacemi. OAuth a Entra zůstávají součástí části Zabezpečení.

### Rozšiřte svou implementaci

**Úroveň:** Pokročilá. Jako výchozí bod použijte otestovaný místní server.
Témata založená na poskytovatelích vyžadují přihlašovací údaje a prostředky uvedené v každé
lekci; přímé generování poskytovatelem není zastaralá funkce MCP Sampling.
Pro cvičení přímého generování zvolte podporované nasazení kompatibilní
s rozhraním Responses API a nastavením úrovně uvažování. Ověřte předpoklady lekce
a náklady; místní testy nevyžadují cloudový účet.

| Lekce | Další předpoklad nebo zaměření | Odhadovaná doba |
| --- | --- | --- |
| [03.10 Pokročilé používání serveru](./03-GettingStarted/10-advanced/README.md) | Nástroje, prostředky a výzvy | 60–120 min |
| [03.14 Požádání uživatele nebo modelu (přesunuto)](./03-GettingStarted/14-sampling/README.md) | Zachováno pro staré záložky; odkazuje na 3.18 (požádat uživatele) a 5.6 nebo 3.3 (požádat model) | 5 min |
| [03.15 Aplikace MCP](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibilní hostitel s podporou aplikací | 60–120 min |
| [03.16 Co je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Předplatné Azure a projekt Foundry s toolboxem (placené prostředky) | 30–45 min |
| [03.17 Bezstavové požadavky a explicitní úchyty](./03-GettingStarted/17-stateless-core/README.md) | První lekce serveru/a klienta; Python, TypeScript nebo C# (Porty pro Java a Rust pokrývají pouze základní výměnu); bez závislosti na cloudu | 45–60 min |
| [03.18 Vstup uživatele ve více kolech](./03-GettingStarted/18-multi-round-trip/README.md) | Bezstavové požadavky; Python, TypeScript nebo C#; necitlivý místní vstup; režim URL v Pythonu a klient s paritou režimu URL pro Javu | 45–60 min |
| [03.19 Odběry a události změn](./03-GettingStarted/19-subscriptions/README.md) | Bezstavové požadavky a cvičení s ukládáním do mezipaměti; pouze Python; bez závislosti na cloudu | 30–45 min |
| [03.20 Migrace listopadového peeru a ověření použitého protokolu](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Bezstavové požadavky; cvičení v Pythonu a migrační karty pro Python, TypeScript, C#, Java a Rust; bez závislosti na cloudu | 60–75 min |
| [05 Integrace s Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfigurace Azure pro práci se živými službami | 60–120 min |
| [05 Multimodalita](./05-AdvancedTopics/mcp-multi-modality/README.md) | Podpora/poskytovatele modelu pro vybraná média | 60–120 min |
| [05 Dodatek k návrhu nasazení OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (nepovinné) | [Lekce o místním OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) a [případové studie](./09-CaseStudy/README.md) | 60–120 min |
| [05 Explicitní kontext](./05-AdvancedTopics/mcp-root-contexts/README.md) | Identifikátory URI prostředků a autorizace | 60–120 min |
| [05 Směrování](./05-AdvancedTopics/mcp-routing/README.md) | Zpracování požadavků a schémata nástrojů | 60–120 min |
| [05 Přímé volání modelu](./05-AdvancedTopics/mcp-sampling/README.md) | Explicitní konfigurace poskytovatele modelu, limity nákladů a souhlas | 60–120 min |
| [05 Škálování](./05-AdvancedTopics/mcp-scaling/README.md) | Uplatnění poznatků o spolehlivosti a nasazení | 60–120 min |
| [05 Zpevnění zabezpečení](./05-AdvancedTopics/mcp-security/README.md) | Nejprve se vraťte k části Zabezpečení | 60–120 min |
| [05 Vzor nástroje pro vyhledávání na webu](./05-AdvancedTopics/web-search-mcp/README.md) | Přihlašovací údaje SerpAPI pro živé vyhledávání | 60–120 min |
| [05 Streamování v reálném čase](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamovatelný HTTP a rušení | 60–120 min |
| [05 Vyhledávání v reálném čase](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Pracovní postup vyhledávání a zpracování výsledků | 60–120 min |
| [05 Integrace s agentem Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfigurace Foundry pro živou integraci | 60–120 min |
| [05 Návrh kontextu](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicitní kontext a výsledky nástrojů | 60–120 min |
| [05 Vlastní přenosy](./05-AdvancedTopics/mcp-transport/README.md) | Standardní přenosy a JSON-RPC | 60–120 min |
| [05 Funkce protokolu](./05-AdvancedTopics/mcp-protocol-features/README.md) | Zjišťování, metadata a chyby | 60–120 min |
| [05 Adverzariální uvažování více agentů](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestrace agentů a omezený přístup k nástrojům | 60–120 min |
| [05.18 Hostovaný agent s Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (nepovinné – vyžaduje cloud) | Lekce 03.16; předplatné Azure, projekt Foundry s toolboxem a nasazený model (placené prostředky); pouze Python nebo .NET | 60–90 min |
| [05.19 Rozšíření beta: Skills, Server Cards a Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (volitelné) | Funkce protokolu; pouze Python; místní testovací přípravek Events v režimu dotazování | 45–60 min |
| [05.20 Rozšíření Tasks: vraťte úlohu, ne příslib](./05-AdvancedTopics/mcp-tasks/README.md) | Funkce protokolu; Python nebo C#; místní úložiště úloh | 60–75 min |
| [05.21 Zásady brány: autorizujte požadavek, který brána skutečně předává dál](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Bezstavové požadavky a základy OAuth; Python nebo TypeScript; místní vystavitel; volitelné zásady APIM se nepoužívají | 75–90 min |
| [05.22 Podnikové ověřování: kdo vydal tento token a pro koho?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Základy OAuth a [lekce o zabezpečení](./02-Security/README.md); Python nebo TypeScript; pouze místní vystavitelé, bez tenantu Entra nebo Okta | 60–90 min |

### Učte se od komunity

**Úroveň:** Středně pokročilá. Připravte si konkrétní otázku nebo drobnou změnu k diskusi.
Přečtěte si část 06 a poté 07; průvodce serverem používejte jako referenci, nikoli jako doporučení
každé uvedené integrace.

| Lekce | Odhadovaná doba |
| --- | --- |
| [06 Příspěvky komunitě](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Objevení neznamená důvěru](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Poznatky z raného zavádění](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Průvodce servery MCP od Microsoftu](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Vytvořte kompletní pracovní postup

**Úroveň:** Středně pokročilá. Postupujte podle
[předpokladů modulu 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
pro Python, Git, editor a vybrané cvičení s prohlížečem/a modelem.
Dokončete tato cvičení v uvedeném pořadí:

| Cvičení | Odhadovaná doba |
| --- | --- |
| [10.1 Prozkoumání modelů a agentů](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Připojení agenta prohlížeče](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Vytvoření serveru počasí](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatizace vývojového pracovního postupu](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Přidejte načítání dat z databáze

**Úroveň:** Pokročilá. Použijte
[přehled cvičení s databází a RAG](./11-MCPServerHandsOnLabs/README.md)
k výběru offline cvičení nebo nakonfigurované práce s PostgreSQL/a Azure.
Naučte se [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
a [vkládání](./00-Introduction/glossary.md#embedding) jako aplikační koncepty,
nikoli jako další primitivní prvky MCP. Postupujte podle cvičení v uvedeném pořadí; společně tvoří jednu aplikaci.

| Cvičení | Odhadovaná doba |
| --- | --- |
| [11.00 Úvod](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Architektura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Zabezpečení](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Nastavení](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Databáze](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Server MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Nástroje](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Sémantické vyhledávání](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testování](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Nasazení](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Volitelně: dvě skutečné repliky](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Monitorování](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Osvědčené postupy](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Prozkoumejte jiného hostitele

**Úroveň:** Středně pokročilá. Použijte
[přehled nástrojů](./12-tooling/README.md) a před připojením serveru ověřte podporovanou verzi
protokolu a model oprávnění daného hostitele.

| Lekce | Odhadovaná doba |
| --- | --- |
| [12.01 MCP v aplikaci GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Kontrolní bod:** Vysvětlete, co vaše vybraná větev přidává, a zopakujte její místní
cvičení, je-li k dispozici; rozlišujte místní testovací přípravky od chování
živého poskytovatele. Kdykoli změníte přenosy, přihlašovací údaje, přístup k datům
nebo vedlejší účinky, vraťte se k testování a zabezpečení.

## Pokračujte v učení

Použijte [slovníček](./00-Introduction/glossary.md) pro definice,
[oficiální dokumentaci MCP](https://modelcontextprotocol.io/) pro pokyny k protokolu
a [organizaci MCP na GitHubu](https://github.com/modelcontextprotocol)
pro vývoj sad SDK a specifikace.

Chcete-li přispět drobným vylepšením, postupujte podle pokynů v části
[Příspěvky komunitě](./06-CommunityContributions/README.md).
Učební plán obsahuje ukázky specifické pro jednotlivé jazyky, ilustrace zdrojového kódu a
automaticky generované překlady; při změně zdroje vycházejte z anglické lekce a jejího ukázkového
souboru README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->