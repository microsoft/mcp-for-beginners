# Rychlý přehled zabezpečení MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenční materiál pro středně pokročilé. **Odhadovaný čas:** 30 minut, bez započítání doby na
nastavení.

**Předpoklady:** Absolvujte [lekci zabezpečení](./README.md) nejprve. Publikum
tokenu **identifikuje službu** určuje, pro kterou je určen; jeho **rozsah**
Viz [pokročilé pojmy](./README.md#terms-for-the-advanced-references)
týkající se terminologie OAuth a požadavků.

## Cíle výuky

Po přečtení této referenční příručky budete schopni:

- Určete kontroly autentizace, autorizace a zpracování vstupu pro nástroj.
- Vysvětlete, proč identifikátor stavu ani filtr obsahu neuděluje oprávnění.

## Jak používat tuto příručku

Při prvním posouzení se zaměřte na povinné kontroly, ověřování vstupů,
ověřování identity a stav aplikace. Zbývající části jsou volitelné
nápady pro složitější nasazení, nikoli seznam produktů, které musíte nainstalovat.
Například pokud nástroj čte soubor, ověřte, že volající má oprávnění tento soubor číst
a že výsledná cesta zůstává uvnitř povoleného adresáře.

**Kontrola:** Stačí k autorizaci čtení nepředvídatelný deskriptor souboru?
Ne. Při každém požadavku ověřte volajícího i jeho přístup ke konkrétnímu souboru.
Použijte [referenci bezpečnostních kontrol](./mcp-security-controls.md) pro podrobnější přezkoumání.

Tento komplexní průvodce shrnuje základní bezpečnostní nejlepší postupy pro
implementaci systémů Model Context Protocol (MCP) založené na
**MCP Specifikaci 2026-07-28** a současných průmyslových standardech. Tyto
postupy řeší jak tradiční bezpečnostní otázky, tak i specifické hrozby
umělé inteligence unikátní pro nasazení MCP.

Používejte [MCP `2026-07-28` specifikaci](https://modelcontextprotocol.io/specification/2026-07-28/),
[požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
a [oficiální bezpečnostní pokyny](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
jako zdroj požadavků protokolu.

## Model aktuálního požadavku

Odešlete vyhrazenou verzi protokolu, identitu klienta a jeho schopnosti v
`_meta` při každém požadavku. HTTP také vyžaduje `MCP-Protocol-Version`,
`Mcp-Method`, a `Mcp-Name` pro pojmenované operace. Použijte `server/discover`;
neexistuje žádné navázání spojení ani relace protokolu. Před
odesláním požadavku. Použijte `resultType` a soukromé direktivy mezipaměti pro data závislá na volajícím.

Používejte MRTR pro další vstup, při každém opakování znovu autorizujte a svažte chráněný
`requestState` s identitou principalu, operací a dobou platnosti. Výstup nástrojů a text zdrojů považujte za nedůvěryhodná data. Používejte explicitní argumenty a reference svázané s identitou principalu, nikoli připojení, pro stav aplikace. Viz
text zdrojů považujte za nedůvěryhodná data. Používejte explicitní argumenty a reference svázané s identitou principalu, nikoli připojení, pro stav aplikace. Viz
text zdrojů považujte za nedůvěryhodná data. Používejte explicitní argumenty a reference svázané s identitou principalu, nikoli připojení, pro stav aplikace. Viz
[úplný kontrolní seznam modelu požadavků](./README.md#secure-the-current-request-model)
a [ukázka autorizace](./samples/cimd-dcr-auth/README.md).

## Kritické bezpečnostní požadavky

### Povinná bezpečnostní opatření (POŽADAVKY MUSÍ BÝT SPLNĚNY)

1. **Ověřování tokenů**: serverů MCP **NESMÍ** přijímat žádné tokeny, které nebyly výslovně vydány pro samotný server MCP
2. **Ověřování autorizace**: servery MCP implementující autorizaci **MUSÍ** ověřovat VŠECHNY příchozí požadavky
3. **Souhlas uživatele**: proxy servery MCP používající statická ID klientů třetích stran **MUSÍ** získat výslovný souhlas pro každého klienta MCP před předáním autorizačního toku
4. **Zabezpečení stavového handle**: servery MCP **NESMÍ** považovat držení
	handle stavu aplikace za autentizaci a **MUSÍ** autorizovat každý
	požadavek, který jej používá

## Základní bezpečnostní postupy

### 1. Validace a sanitace vstupů
- **Ověřování vstupů**: Ověřujte argumenty nástrojů podle schémat a obchodních pravidel. S načteným obsahem zacházejte jako s nedůvěryhodným; samotné ověřování nedokáže zabránit každému prompt injection.
- **Vynucování schémat parametrů**: Implementujte striktní ověřování schémat JSON pro všechny parametry nástrojů a vstupy API
- **Filtrování obsahu**: V případě potřeby používejte detekční nástroje, jako jsou Microsoft Prompt Shields a Azure Content Safety; úspěšný výsledek nezaručuje, že je obsah bezpečný
- **Sanitizace výstupů**: Před zobrazením uživatelům nebo předáním navazujícím systémům ověřte a sanitizujte všechny výstupy modelu

### 2. Perfektní autentizace a autorizace  
- **Externí poskytovatelé identity**: Přenechte ověřování zavedeným poskytovatelům identity (poskytovatelé Microsoft Entra ID a OAuth 2.1) místo implementace vlastního ověřování
- **Registrace klientů**: Upřednostňujte dokumenty metadat klienta (Client ID Metadata Documents) nebo předběžnou registraci; zastaralou dynamickou registraci klientů používejte pouze kvůli kompatibilitě
- **Zjišťování OAuth**: Zveřejněte metadata zdroje podle RFC 9728 a
  `resource_metadata` výzvu. Zahrňte RFC 8707 `resource` do obou
  požadavků na autorizaci a token
- **PKCE a ověřování odpovědí**: Použijte S256. Ověřte přítomné pole RFC 9207 `iss`
  přesnou shodou před výměnou tokenu, i když nebylo oznámeno;
  odmítněte chybějící `iss` pokud byla podpora oznámena
- **Přihlašovací údaje vázané na vydavatele**: Registrace a tokeny přiřazujte k vydavateli;
  při změně autorizačního serveru proveďte novou registraci
- **Načítání metadat**: Použijte ověřování identity CIMD/ověřování přesměrování a ochranu před SSRF
  kontrolami vyřešených adres, přesměrování, změn DNS, velikostí a časových limitů
- **Podrobná oprávnění**: Zaveďte podrobná oprávnění specifická pro jednotlivé nástroje podle zásady nejmenších oprávnění
- **Správa životního cyklu tokenů**: Používejte přístupové tokeny s krátkou platností, bezpečnou rotací a správným ověřováním cílové audience
- **Vícefaktorové ověřování**: Vyžadujte MFA pro lidský administrativní přístup; pro služby používejte vhodné neinteraktivní přihlašovací údaje

### 3. Zabezpečené komunikační protokoly
- **Transport Layer Security**: Používejte HTTPS s řádnou validací certifikátu
	pro vzdálenou HTTP komunikaci MCP; používejte izolaci procesů a
	prostředíové přihlašovací údaje pro lokální stdio servery
- **End-to-End šifrování**: Implementujte další šifrovací vrstvy pro vysoce citlivá data během přenosu i v klidu
- **Správa certifikátů**: Udržujte řádnou správu životního cyklu certifikátů s automatizovanými procesy obnovy
- **Vynucení verze protokolu**: Použijte MCP `2026-07-28`, zahrňte požadovaná
	metadata verze u každého požadavku a odmítejte nepodporované verze

### 4. Pokročilé omezení rychlosti a ochrana zdrojů
- **Vícevrstvé omezení rychlosti**: Implementujte omezení rychlosti podle uživatele, přihlašovacích údajů,
  operace, nástroje a zdrojů, abyste předešli zneužití
- **Adaptivní omezení rychlosti**: Používejte strojově učené omezení rychlosti, které se přizpůsobuje vzorcům použití a indikátorům hrozeb
- **Správa kvót zdrojů**: Nastavte vhodné limity pro výpočetní zdroje, využití paměti a dobu běhu
- **Ochrana proti DDoS**: Nasazujte komplexní systémy ochrany proti DDoS a analýzy provozu

### 5. Komplexní protokolování a monitorování
- **Strukturované auditní protokolování**: Implementujte podrobné a vyhledatelné protokoly pro veškeré MCP operace, spuštění nástrojů a bezpečnostní události
- **Monitorování bezpečnosti v reálném čase**: Nasazujte SIEM systémy s AI zasilám detekcí anomálií pro MCP pracovní zátěže
- **Protokolování v souladu s ochranou soukromí**: Protokolujte bezpečnostní události při respektování požadavků na ochranu dat a regulace
- **Integrace reakce na incidenty**: Propojte protokolovací systémy s automatizovanými workflow pro reakci na incidenty

### 6. Vylepšené bezpečné ukládání
- **Hardwarové bezpečnostní moduly**: Používejte ukládání klíčů podpořené HSM (Azure Key Vault, AWS CloudHSM) pro kritické kryptografické operace
- **Správa šifrovacích klíčů**: Implementujte řádnou rotaci klíčů, segregaci a přístupová oprávnění k šifrovacím klíčům
- **Správa tajemství**: Uchovávejte všechny API klíče, tokeny a přihlašovací údaje v dedikovaných systémech správy tajemství
- **Klasifikace dat**: Klasifikujte data podle úrovně citlivosti a aplikujte odpovídající opatření ochrany

### 7. Pokročilá správa tokenů
- **Prevence přesměrování tokenů**: Výslovně zakazujte vzory přesměrování tokenů, které obcházejí bezpečnostní kontroly
- **Validace publika**: Vždy ověřujte, zda claims tokenu odpovídají zamýšlené identitě MCP serveru
- **Autorizace založená na claims**: Implementujte detailní autorizaci podle claims tokenu a atributů uživatele
- **Binding tokenu**: Ověřte, že tokeny cílí na zamýšlený MCP zdroj a
	propojujte stavové handle aplikace serverově na autentizovaného uživatele

### 8. Zabezpečený stav aplikace

- **Kryptografické stavové handle**: Generujte neprůhledné, nedeterministické handle
	pro stav, který zahrnuje více požadavků
- **Uživatelsky specifické propojení**: Propojujte každý handle serverově s autentizovaným
	subjektem; nevěřte uživatelskému ID dodanému klientem
- **Řízení životního cyklu**: Vypršete a zrušte handle a definujte, jak klienti
	obnovují zastaralý stav
- **Autorizace na požadavek**: Při každém použití handle znovu ověřte autorizaci; handle je jméno, ne pověření

### 9. Bezpečnostní kontroly specifické pro AI
- **Obrana proti prompt injection**: Nasazujte Microsoft Prompt Shields s technikami zvýraznění, oddělovačů a datového označení
- **Prevence otravy nástrojů**: Validujte metadata nástrojů, monitorujte dynamické změny a ověřujte integritu nástrojů
- **Validace výstupů modelu**: Prohlížejte výstupy modelů na případné úniky dat, škodlivý obsah nebo porušení bezpečnostních politik
- **Ochrana kontextového okna**: Implementujte kontroly, které zabraňují otravení a manipulaci s kontextovým oknem

### 10. Bezpečnost spuštění nástrojů
- **Sandboxování spouštění**: Spouštějte nástroje v kontejnerizovaných, izolovaných prostředích s omezenými prostředky
- **Izolace souborového systému**: Kanonizujte cesty a vyřešte symbolické odkazy před vynucením
  povoleného adresáře; parametr cesty ani URI prostředku nepředstavují oprávnění
- **Oddělení oprávnění**: Spouštějte nástroje s minimálními potřebnými oprávněními a pomocí oddělených servisních účtů
- **Izolace sítě**: Zaveďte segmentaci sítě pro prostředí, ve kterých se spouštějí nástroje
- **Monitorování spouštění**: Sledujte spouštění nástrojů kvůli neobvyklému chování, využití prostředků a porušení zabezpečení

### 11. Neustálé ověřování bezpečnosti
- **Automatizované bezpečnostní testy**: Integrujte bezpečnostní testování do CI/CD pipeline s nástroji jako GitHub Advanced Security
- **Správa zranitelností**: Pravidelně skenujte všechny závislosti včetně AI modelů a externích služeb
- **Penetrační testování**: Provádějte pravidelné bezpečnostní audity zaměřené na implementace MCP
- **Bezpečnostní revize kódu**: Zavádějte povinné bezpečnostní revize pro všechny změny kódu vztahující se k MCP

### 12. Bezpečnost dodavatelského řetězce pro AI
- **Ověření komponent**: Ověřujte původ, integritu a bezpečnost všech AI komponent (modely, embeddingy, API)
- **Správa závislostí**: Udržujte aktuální inventáře všech softwarových a AI závislostí s evidencí zranitelností
- **Důvěryhodné repozitáře**: Používejte ověřené a důvěryhodné zdroje pro všechny AI modely, knihovny a nástroje
- **Monitorování dodavatelského řetězce**: Průběžně monitorujte kompromisy poskytovatelů AI služeb a repozitářů modelů

## Pokročilé bezpečnostní vzory

### Starší poznámky

[Kořeny, vzorkování, protokolování a DCR jsou zastaralé, nikoli odstraněné](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Upřednostňujte explicitní argumenty, přímá API poskytovatelů LLM, stderr/OpenTelemetry,
a CIMD nebo předregistrace. Zachované logování protokolu používá pro každý požadavek
`_meta["io.modelcontextprotocol/logLevel"]`, nikoli `logging/setLevel`.

### Architektura Zero Trust pro MCP
- **Nikdy nevěř, vždy ověřuj**: Implementujte kontinuální ověřování pro všechny účastníky MCP
- **Mikrosegmentace**: Izolujte komponenty MCP pomocí granulární sítě a kontrol identity
- **Podmíněný přístup**: Implementujte přístupová pravidla založená na riziku, která se přizpůsobují kontextu a chování
- **Kontinuální hodnocení rizik**: Dynamicky vyhodnocujte bezpečnostní stav na základě aktuálních indikátorů hrozeb

### Implementace AI s ochranou soukromí
- **Minimalizace dat**: Zveřejňujte pouze minimální nezbytná data pro každou MCP operaci
- **Diferenciální soukromí**: Implementujte techniky ochrany soukromí pro zpracování citlivých dat
- **Homomorfní šifrování**: Používejte pokročilé šifrovací techniky pro bezpečné výpočty na zašifrovaných datech
- **Federované učení**: Implementujte distribuované přístupy učení, které zachovávají lokalitu a soukromí dat

### Reakce na incidenty pro AI systémy
- **Postupy reakce na AI specifické incidenty**: Vyvíjejte postupy reakce na incidenty uzpůsobené hrozbám AI a MCP
- **Automatizovaná reakce**: Implementujte automatizovanou izolaci a nápravu běžných bezpečnostních incidentů AI  
- **Forenzní schopnosti**: Udržujte forenzní připravenost pro kompromisy AI systémů a úniky dat
- **Postupy obnovy**: Zaveďte procedury obnovy po otrávení AI modelů, útocích prompt injection a kompromitaci služeb

## Implementační zdroje a standardy

### 🏔️ Praktický bezpečnostní trénink
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – Komplexní praktický workshop zaměřený na zabezpečení MCP serverů v Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** – Referenční architektura a implementační pokyny OWASP MCP Top 10

### Oficiální MCP dokumentace
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) – Aktuální specifikace MCP protokolu
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) – Oficiální bezpečnostní pokyny
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) – Vzory HTTP autorizace
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) – Požadavky na transporty

### Microsoft bezpečnostní řešení
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – Pokročilá ochrana proti prompt injection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) – Komplexní filtrování obsahu AI
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) – Podnikové řízení identity a přístupu
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) – Bezpečná správa tajemství a přihlašovacích údajů
- [GitHub Advanced Security](https://github.com/security/advanced-security) – Skenování bezpečnosti dodavatelského řetězce a kódu

### Bezpečnostní standardy a rámce
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) – Aktuální pokyny k bezpečnosti OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) – Rizika webových aplikací
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) – Specifická bezpečnostní rizika AI
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) – Komplexní řízení rizik AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) – Systémy řízení informační bezpečnosti

### Implementační průvodce a tutoriály
- [Azure API Management jako autorizační brána MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Vzory podnikového ověřování
- [Microsoft Entra ID se servery MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integrace poskytovatele identity
- [Implementace bezpečného ukládání tokenů](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Osvědčené postupy správy tokenů
- [Důvěrná AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Ochrana dat a modelů během používání pomocí důvěrných výpočtů

### Pokročilé bezpečnostní zdroje
- [Životní cyklus vývoje zabezpečení společnosti Microsoft](https://www.microsoft.com/sdl) - Zabezpečené postupy vývoje
- [Pokyny pro red teaming AI](https://learn.microsoft.com/security/ai-red-team/) - Bezpečnostní testování zaměřené na AI
- [Modelování hrozeb pro systémy AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodika modelování hrozeb AI
- [Inženýrství ochrany soukromí pro AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Techniky AI chránící soukromí

### Soulad a správa
- [Soulad AI s GDPR](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Soulad systémů AI s požadavky na ochranu soukromí
- [Rámec správy AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Odpovědné zavádění AI
- [SOC 2 pro služby AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Bezpečnostní kontroly pro poskytovatele služeb AI
- [Soulad AI s HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Požadavky na soulad AI ve zdravotnictví

### DevSecOps a automatizace
- [DevSecOps pipeline pro AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Zabezpečené vývojové pipeline pro AI
- [Automatizované bezpečnostní testování](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Průběžné ověřování zabezpečení
- [Zabezpečení infrastruktury jako kódu](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Zabezpečené nasazování infrastruktury
- [Zabezpečení kontejnerů pro AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Zabezpečení kontejnerizace úloh AI

### Monitorování a reakce na incidenty  
- [Azure Monitor for AI Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Komplexní řešení monitorování
- [Reakce na bezpečnostní incidenty v oblasti AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Postupy pro řešení incidentů specifické pro AI
- [SIEM pro systémy AI](https://learn.microsoft.com/azure/sentinel/overview) - Správa bezpečnostních informací a událostí
- [Zpravodajství o hrozbách v Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrace zdrojů zpravodajství o hrozbách do bezpečnostního monitorování

## 🔄 Neustálé zlepšování

### Sledujte aktuální vývoj standardů
- **Aktualizace specifikace MCP**: Sledujte oficiální změny specifikace MCP a bezpečnostní upozornění
- **Threat Intelligence**: Přihlaste se k odběru zdrojů AI bezpečnostních hrozeb a databází zranitelností  
- **Zapojení komunity**: Účastněte se diskuzí a pracovních skupin bezpečnostní komunity MCP
- **Pravidelné hodnocení**: Provádějte čtvrtletní hodnocení bezpečnostního stavu a podle toho aktualizujte postupy

### Přispívání k bezpečnosti MCP
- **Bezpečnostní výzkum**: Přispívejte do výzkumu bezpečnosti MCP a programů zjevení zranitelností
- **Sdílení nejlepších praktik**: Sdílejte bezpečnostní implementace a získané zkušenosti s komunitou
- **Vývoj standardů**: Podílejte se na vývoji specifikace MCP a tvorbě bezpečnostních standardů
- **Vývoj nástrojů**: Vyvíjejte a sdílejte bezpečnostní nástroje a knihovny pro ekosystém MCP

---

*Tento dokument odráží nejlepší bezpečnostní praktiky MCP ke dni 9. září 2026,
na základě specifikace MCP `2026-07-28`. Bezpečnostní postupy by měly být pravidelně
přezkoumávány s vývojem protokolu a hrozeb.*

## Shrnutí

Autorizujte každou operaci samostatně, externí obsah považujte za nedůvěryhodný,
a chraňte stav, aniž byste se spoléhali na držení identifikátoru.

## Co dál

- Předchozí: [Lekce o zabezpečení](./README.md)
- Volitelné pokračování: [Osvědčené postupy zabezpečení MCP](./mcp-security-best-practices.md)
- Zpět na: [Přehled modulu zabezpečení](./README.md)
- Pokračujte v hlavní cestě: [Jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->