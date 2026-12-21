# MCP v praxi: případové studie z reálného světa

[![MCP v praxi: případové studie z reálného světa](../../../translated_images/cs/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Kliknutím na obrázek výše zobrazíte video této lekce)_

Model Context Protocol (MCP) mění způsob, jakým aplikace umělé inteligence komunikují s daty, nástroji a službami. Tato část představuje případové studie z reálného světa, které ukazují praktické využití MCP v různých podnikových scénářích.

## Přehled

Tato část představuje konkrétní příklady implementací MCP a ukazuje, jak organizace využívají tento protokol k řešení složitých obchodních výzev. Prostudováním těchto případových studií získáte přehled o všestrannosti, škálovatelnosti a praktických přínosech MCP v reálných scénářích.

Tato lekce používá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Externí servery mohou podporovat jinou revizi; před připojením ověřte jejich kompatibilitu
Příklad v místní dokumentaci podporuje cílovou revizi.

## Vaše cesta případovými studiemi

Po dokončení [modulu 8](../08-BestPractices/README.md), začněte
[případovou studií dokumentace](./docs-mcp/README.md): její cvičení offline vyžaduje Python
ale ne cloudový účet. Poté si vyberte případ, který vás zajímá. Ostatní případy
jsou především návrhovými analýzami; jejich volitelné živé pracovní postupy vyžadují
externí služby a mohou být zpoplatněné.

| Případ | Co si procvičíte | Úroveň a čas |
|---|---|---|
| [Vyhledávání v dokumentaci](./docs-mcp/README.md) | Spusťte místního klienta a porovnejte výsledky offline s živou dokumentací. | Středně pokročilí, 45–90 minut |
| [Cestovní agenti](./travelagentsample.md) | Sledujte požadavek napříč aplikací a nástroji MCP. | Středně pokročilí, 20–40 minut |
| [Azure DevOps a YouTube](./UpdateADOItemsFromYT.md) | Navrhněte schválenou aktualizaci s ověřenou revizí. | Středně pokročilí, 20–40 minut |
| [API Management](./apimsample.md) | Zpřístupněte operaci REST jako nástroj a zvažte řízení přístupu. | Středně pokročilí, 20–40 minut |
| [Publikování na sociálních sítích](./publora-social-publishing.md) | Navrhněte ochranná opatření pro nástroj, který mění externí data. | Středně pokročilí, 20–40 minut |
| [Adresář MCP na GitHubu](#7-github-mcp-registry--accelerating-agentic-integration) | Před důvěřováním integraci ji vyhodnoťte. | Středně pokročilí, 20–40 minut |

Odhady nezahrnují instalaci, stahování, nastavení účtu ani zprovoznění
cloudových prostředků. Rejstřík slouží k navigaci, nejde o další časově omezenou lekci.
Než začnete, dokončete základní cvičení se serverem a klientem v
[modulu 3](../03-GettingStarted/README.md) a zopakujte si
[zabezpečení](../02-Security/README.md). Hostitel MCP *hostitel* je aplikace, která
ke komunikaci se serverem používá klienta MCP; *nástroj* je operace, kterou
server zpřístupňuje. Připomenutí najdete v části [základní pojmy](../01-CoreConcepts/README.md) .

## Klíčové vzdělávací cíle

Prozkoumáním těchto případových studií:

- Pochopíte, jak lze MCP využít k řešení konkrétních obchodních problémů
- Seznámíte se s různými vzory integrace a architektonickými přístupy
- Poznáte osvědčené postupy pro implementaci MCP v podnikových prostředích
- Získáte přehled o výzvách a řešeních, se kterými se setkáváme při implementacích v reálném světě
- Určíte příležitosti k uplatnění podobných vzorů ve vlastních projektech

## Vybrané případové studie

### 1. [Cestovní agenti Azure AI – referenční implementace](./travelagentsample.md)

Sledujte cestovní požadavek prostřednictvím aplikačního orchestrátoru a samostatně
hostovaných nástrojů MCP. Orchestrátor koordinuje agenty; MCP zajišťuje
hranici nástrojů mezi klientem a serverem.

### 2. [Aktualizace položek Azure DevOps na základě dat z YouTube](./UpdateADOItemsFromYT.md)

Naplánujte schválenou aktualizaci pracovní položky Azure DevOps na základě počtu zhlédnutí
na YouTube. Před jakýmkoli zápisem zkontrolujte zdroj, počet, časové razítko a revizi položky.

### 3. [Vyhledávání dokumentace v reálném čase pomocí MCP](./docs-mcp/README.md)

Spusťte klienta Python proti místnímu, kurátorovanému serveru dokumentace. Volitelně
porovnejte výsledek s živým vyhledáváním v Microsoft Learn s výslovně nastavenou
kompatibilitou se staršími verzemi.

### 4. [Interaktivní generátor studijního plánu s MCP](./docs-mcp/README.md)

Ve stejné případové studii dokumentace zadejte téma a dobu trvání a vytvořte týdenní
části z výsledků vyhledávání. Výstup není odpovědí vygenerovanou modelem LLM ani
ověřenou osnovou certifikace.

### 5. [Dokumentace přímo v editoru pomocí serveru MCP ve VS Code](./docs-mcp/README.md)

Stejná případová studie dokumentace obsahuje volitelný průvodce pro VS Code. Nakonfigurujte
vzdálený server, požádejte o vyhledávání pouze pro čtení a ověřte jeho zdroje.

### 6. [Vytvoření serveru MCP v APIM](./apimsample.md)

Vyberte operaci API, kterou zpřístupníte jako nástroj, a zvažte řízení přístupu.
Volitelný průvodce používá Azure API Management (APIM), jehož používání může být zpoplatněno.

### 7. [Registr MCP na GitHubu — urychlení integrace agentů](https://github.com/mcp)

Adresář MCP na GitHubu vám pomůže najít serverové integrace.

#### Přehled
Servery propojují aplikace s externími nástroji a daty. Adresář vám může pomoci
najít vhodné kandidáty; nezaručuje však jejich bezpečnost ani kompatibilitu.

#### Popis problému
Servery se liší vydavatelem, oprávněními, kvalitou i podporovanou verzí protokolu.
Neznámou integraci je třeba před připojením prověřit.

#### Architektura řešení
Prohlédněte si záznam, zdroj vydavatele a pokyny k nastavení. Před připojením ověřte
požadovaná oprávnění a kompatibilitu s klientem.

#### Možné přínosy
V záznamech lze snadněji najít podrobnosti o konfiguraci. Jsou výchozím bodem
pro vyhodnocení, nikoli doporučením.

#### Strategická hodnota
Zaznamenejte verzi a oprávnění, které jste prověřili, aby mohl někdo další
vyhodnocení zopakovat.

#### Vyzkoušejte: Vyhodnoťte záznam

Otevřete [adresář MCP na GitHubu](https://github.com/mcp), vyberte jeden záznam
a zaznamenejte jeho vydavatele, zdrojové úložiště, požadovaná oprávnění a
zdokumentovanou verzi protokolu. Pro toto cvičení nic neinstalujte. Pokud některý
z těchto údajů chybí, označte ho jako neznámý a před připojením si prohlédněte
dokumentaci vydavatele. Záznam v adresáři pomáhá s vyhledáváním, ale není
důkazem, že je server bezpečný nebo podporuje konkrétní revizi protokolu.

### 8. [Publikování na sociálních sítích prostřednictvím agenta](./publora-social-publishing.md)

Tato případová studie se zabývá **vzdáleným serverem MCP umožňujícím zápis** — serverem, jehož nástroje
mohou provádět externí akce — a jako příklad používá publikování na sociálních sítích. Zabývá se
konceptem příspěvku, schválením člověkem a plánováním, aniž by bylo nutné zveřejnit skutečný příspěvek.

Zvažte autorizaci, schválení člověkem, bezpečné opakování pokusů a izolované testování.
Anotace nástrojů jsou pouze vodítka, nevynucují oprávnění.

## Závěr

Tyto případy ukazují různá využití MCP: čtení dokumentace, propojování
existujících rozhraní API a koordinaci práce, která může měnit externí data. Používejte tyto
vzory jako výchozí bod, nikoli jako potvrzení připravenosti pro produkční prostředí.
Ověřte vybranou revizi protokolu, sadu SDK, chování poskytovatele a autorizaci
v prostředí, ve kterém hodláte jednotlivé integrace spouštět.

## Další zdroje

- [Úložiště Azure AI Travel Agents na GitHubu](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Nástroj Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Nástroj Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Server Microsoft Docs MCP](https://github.com/MicrosoftDocs/mcp)
- [Registr MCP na GitHubu — urychlení integrace agentů](https://github.com/mcp)
- [Příklady komunity MCP](https://github.com/microsoft/mcp)

## Ověřte si porozumění

Vyberte jeden případ a vysvětlete, která aplikace koordinuje práci, která
operace je nástrojem MCP a jaké oprávnění nástroj potřebuje. Například v
případové studii dokumentace volá klient Python nástroj pro vyhledávání pouze pro čtení;
server nekoordinuje studijní plán.

## Co dál

- Předchozí: [Modul 8: Osvědčené postupy](../08-BestPractices/README.md)
- Začít: [Vyhledávání v dokumentaci](./docs-mcp/README.md)
- Po případových studiích: [Modul 5: Pokročilá témata](../05-AdvancedTopics/README.md)
- Volitelné pozdější cvičení: [Modul 10: Pracovní postupy s umělou inteligencí](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->