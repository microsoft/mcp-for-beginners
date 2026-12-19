# Osvědčené bezpečnostní postupy pro MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Referenční příručka pro středně pokročilé až pokročilé. **Odhadovaný čas:** 30 minut,
bez času na přípravu.

**Předpoklady:** Nejprve dokončete [lekci o zabezpečení](./README.md) .
**JWT** je formát tokenu, který obsahuje claims; jeho audience označuje zamýšlenou
službu a jeho scope označuje povolené operace.
[Pokročilé pojmy](./README.md#terms-for-the-advanced-references) vysvětlují MRTR,
PKCE a registraci klienta.

## Cíle výuky

Po přečtení této příručky budete schopni:

- Rozlišovat ověřování tokenů, vlastnictví stavu a kontroly obsahu nástrojů.
- Vybrat části bezpečnostního kontrolního seznamu, které se hodí pro revizi serveru.

## Zvolte postup revize

Začněte zabezpečením tokenů, stavovými identifikátory, hrozbami specifickými pro AI a oprávněními
(části 1–4). Části 5–12 se věnují volitelným provozním a podnikovým
postupům. U každého opatření určete komponentu, která jej vynucuje, a
důkazy, které byste prověřili; samotný kontrolní seznam server nezabezpečí.

**Kontrolní otázka:** Pokud volající předloží platný token určený jinému serveru, měl by
jej tento server přijmout? Ne. Token musí být vydán pro tento server a musí splňovat jeho
požadavky na autorizaci, včetně požadovaného scope.

> **Důležité:** Tento dokument vychází ze
> [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a oficiálních
> [osvědčených bezpečnostních postupů pro MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Řiďte se [specifikací autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [aktuálním kontrolním seznamem modelu požadavků](./README.md#secure-the-current-request-model).
K procvičení použijte [ukázku autorizace, kterou lze spustit](./samples/cimd-dcr-auth/README.md) a
procvičte si ověřování JWT u každého požadavku a scope pro jednotlivé operace.

## Aktuální hranice protokolu

MCP `2026-07-28` je bezstavový: nemá `initialize`, hlavičky protokolových relací ani samostatný stream GET. Možnosti zjišťujte pomocí
a s každým požadavkem odesílejte `server/discover` vyhrazená
pole. V HTTP přenášejte verzi, `_meta` metodu a pojmenovanou operaci v
a `MCP-Protocol-Version`, `Mcp-Method`. Ověřujte
`Mcp-Name`a případnou hodnotu `Host` . Výsledky obsahují `Origin`.

; nápovědu mezipaměti závislou na volajícím uchovávejte jako soukromou a `resultType`čtení z mezipaměti znovu autorizujte. Další vstup používá MRTR, nikoli nezávislé
požadavky iniciované serverem. Integritu chráněné
važte na `requestState` volajícího, původní operaci a dobu platnosti; opakované pokusy znovu autorizujte a vynucujte
jednorázové použití, je-li to vyžadováno.
🏔️ Praktické školení v oblasti zabezpečení

## Pro praktické zkušenosti s implementací doporučujeme

workshop MCP Security Summit **[Sherpa (– komplexní průvodcovskou výpravu za zabezpečením serverů MCP v Azure. Workshop pokrývá všechna rizika OWASP MCP Top 10 pomocí metodiky „zranitelnost → zneužití → oprava → ověření“.)](https://azure-samples.github.io/sherpa/)** Všechny postupy v tomto dokumentu jsou v souladu s

průvodcem OWASP MCP Azure Security Guide **[pro pokyny k implementaci specifické pro Azure.](https://microsoft.github.io/mcp-azure-security-guide/)** Základní bezpečnostní postupy pro implementace MCP

## Protokol Model Context Protocol přináší jedinečné bezpečnostní výzvy, které jdou

nad rámec tradičního zabezpečení softwaru. Tyto postupy se věnují základním
požadavkům i hrozbám specifickým pro MCP, například vkládání promptů, otravě
nástrojů, únosu identifikátorů stavu, problému zmateného zástupce a zranitelnostem
spojeným s předáváním tokenů.
POVINNÉ bezpečnostní požadavky

### **Kritické požadavky specifikace MCP** 

**NESMÍ:**

> **Servery MCP**: NESMÍ **přijímat žádné tokeny, které nebyly výslovně vydány pro server MCP** MUSÍ
> 
> **Servery MCP implementující autorizaci**: MUSÍ **ověřovat VŠECHNY příchozí požadavky** NESMÍ
>  
> **Servery MCP**: NESMÍ **považovat držení identifikátoru stavu za ověření identity** MUSÍ
>
> **Proxy servery MCP používající statické ID klienta třetí strany**: MUSÍ **získat souhlas každého klienta MCP před předáním autorizace**
> Zabezpečení tokenů a ověřování

---

## 1. **Kontroly ověřování a autorizace**

**Důsledná revize autorizace:**
   - **Provádějte komplexní audity logiky autorizace serveru MCP, abyste zajistili, že ke zdrojům mají přístup pouze zamýšlení uživatelé a klienti**: Integrace s externím poskytovatelem identity
   - **Používejte zavedené poskytovatele identity, jako je Microsoft Entra ID, namísto implementace vlastního ověřování**: Ověřování audience tokenu
   - **Vždy ověřte, že tokeny byly výslovně vydány pro váš server MCP – nikdy nepřijímejte tokeny od nadřazených systémů**: Správná správa životního cyklu tokenů
   - **Zaveďte bezpečné střídání tokenů a zásady jejich vypršení platnosti a zabraňte opakovanému použití tokenů**: Zjišťování prostředků
   - **Publikujte metadata RFC 9728 a výzvu**: ; zahrňte RFC 8707 `resource_metadata`
     do požadavků na autorizaci a token `resource` Vazba na vydavatele
   - **Ukládejte registrace a tokeny podle vydavatele a**: při výběru nového autorizačního serveru proveďte novou registraci
     Bezpečné ukládání tokenů

**Pro všechna tajemství používejte Azure Key Vault nebo podobná zabezpečená úložiště přihlašovacích údajů:**
   - Šifrujte tokeny v klidu i při přenosu
   - Pravidelně obměňujte přihlašovací údaje a sledujte neoprávněný přístup
   - Zabezpečení identifikátorů stavu a přenosu

## 2. **Zabezpečené postupy pro stav aplikace**

**Neprůhledné identifikátory stavu:**

- **Používejte zabezpečené, nedeterministické identifikátory pro**: stav aplikace přetrvávající napříč požadavky
   Vazba na konkrétního uživatele
- **Vazte identifikátory na straně serveru k ověřené**: identitě a odmítejte jejich opakované použití jiným uživatelem
   Správa životního cyklu
- **Omezte období zranitelnosti vypršením platnosti a odvoláváním identifikátorů**: stavu
   Autorizace každého požadavku
- **Nikdy nepovažujte identifikátor stavu za ověření identity;**: autorizujte každý požadavek, který jej obsahuje
   Zabezpečení transportní vrstvy

**Ve vzdálených HTTP přenosech v produkčním prostředí vyžadujte HTTPS:**

- U místních serverů stdio používejte izolaci procesů a přihlašovací údaje prostředí
- Nakonfigurujte moderní TLS se správným střídáním a ověřováním certifikátů
- Ochrana před hrozbami specifickými pro AI

## 3. **Obrana proti vkládání promptů** 🤖

**Microsoft Prompt Shields:**
   - **Nasaďte AI Prompt Shields pro pokročilé rozpoznávání a filtrování škodlivých pokynů**: Ověřování vstupu
   - **Ověřujte argumenty a vynucujte autorizaci; samotné ověřování vstupu nezabrání každému útoku vkládáním promptů ani útoku zmateného zástupce**: Hranice obsahu
   - **S výstupy nástrojů, textem prostředků a metadaty zacházejte jako s**: nedůvěryhodnými daty. Oddělovače ani klasifikátory nejsou prostředky řízení autorizace
     Prevence otravy nástrojů

**Ověřování metadat nástrojů:**
   - **Provádějte kontroly integrity definic nástrojů a sledujte neočekávané změny**: Dynamické monitorování nástrojů
   - **Sledujte chování za běhu a nastavte upozornění na neočekávané vzorce spouštění**: Schvalovací procesy
   - **Vyžadujte výslovné schválení uživatelem při úpravách nástrojů a změnách jejich funkcí**: Řízení přístupu a oprávnění

## 4. **Princip nejnižších oprávnění**

**Udělujte serverům MCP pouze minimální oprávnění nezbytná pro zamýšlené funkce:**
   - Zaveďte řízení přístupu na základě rolí
   - (RBAC) (s podrobným nastavením oprávnění) Pravidelně kontrolujte oprávnění a průběžně sledujte eskalaci oprávnění
   - Řízení oprávnění za běhu

**Nastavte limity prostředků, abyste zabránili útokům vyčerpáním prostředků:**
   - Pro prostředí, v nichž se spouštějí nástroje, používejte izolaci kontejnerů
   - Omezte přístup k souborovému systému až po kanonizaci a vyřešení symbolických odkazů;  
   - explicitní argumenty cest a URI prostředků oprávnění neudělují
     Pro administrativní funkce zaveďte přístup just-in-time
   - Bezpečnost a monitorování obsahu

## 5. **Zajištění bezpečnosti obsahu**

**Integrace Azure Content Safety:**
   - **Pomocí Azure Content Safety rozpoznávejte škodlivý obsah, pokusy o jailbreak a porušení zásad**: Analýza chování
   - **Zaveďte monitorování chování za běhu pro zjišťování anomálií při spouštění serveru MCP a nástrojů**: Komplexní protokolování
   - **Zaznamenávejte všechny pokusy o ověření, volání nástrojů a bezpečnostní události do zabezpečeného úložiště odolného proti neoprávněným změnám**: Průběžné monitorování

**Upozorňujte v reálném čase na podezřelé vzorce a pokusy o neoprávněný přístup:**
   - Integrujte systémy SIEM pro centralizovanou správu bezpečnostních událostí  
   - Pravidelně provádějte bezpečnostní audity a penetrační testy implementací MCP
   - Zabezpečení dodavatelského řetězce

## 6. **Ověřování komponent**

**Kontrola závislostí:**
   - **Pro všechny softwarové závislosti a komponenty AI používejte automatizované skenování zranitelností**: Ověřování původu
   - **Ověřujte původ, licencování a integritu modelů, zdrojů dat a externích služeb**: Podepsané balíčky
   - **Používejte kryptograficky podepsané balíčky a před nasazením ověřujte jejich podpisy**: Zabezpečený vývojový kanál

**GitHub Advanced Security:**
   - **Zaveďte skenování tajemství, analýzu závislostí a statickou analýzu CodeQL**: Zabezpečení CI
   - **CD/Integrujte ověřování zabezpečení do automatizovaných kanálů nasazení**: Integrita artefaktů
   - **Zaveďte kryptografické ověřování nasazených artefaktů a konfigurací**: Zabezpečení OAuth a prevence problému zmateného zástupce

## 7. **Implementace OAuth 2.1**

**PKCE:**

- **Použijte tok autorizačního kódu s**: S256 **Registrace klienta**
- **Upřednostňujte dokumenty metadat ID klienta nebo**: předběžnou registraci; zastaralou dynamickou registraci klienta používejte pouze jako
  náhradní řešení kvůli kompatibilitě
  Výslovný souhlas
- **Proxy MCP používající statické ID klienta třetí strany musí**: získat souhlas každého klienta MCP před předáním autorizace
  Ověřování URI přesměrování
- **Vyžadujte přesné ověření URI přesměrování a ID klienta**: Vydavatel odpovědi
- **Porovnejte případný RFC 9207**: přesně s `iss` ověřeným vydavatelem zaznamenaným před přesměrováním, i když nebyl inzerován.
  Odmítněte chybějící
  před výměnou kódu, pokud byla podpora inzerována `iss` CIMD a SSRF při zjišťování
- **Ověřujte identitu metadat a URI přesměrování.**: Omezte odchozí provoz, vyhodnocené IP adresy, přesměrování, změny DNS, velikost odpovědí a
  časové limity; nepředpokládejte, že načtení adresy HTTPS je bezpečné
  Poznámky ke starším funkcím

### Roots, Sampling, Logging a DCR jsou zastaralé,

[ale v této revizi nebyly odstraněny. Upřednostňujte explicitní argumenty cest s omezením přístupu,](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
přímá rozhraní API poskytovatelů, stderr,
OpenTelemetry a CIMD nebo předběžnou registraci./Pokud ponecháte protokolové logování, nastavte
v `io.modelcontextprotocol/logLevel` každém požadavku
; nepoužívejte trvalé nastavení úrovně logování. `_meta`Zabezpečení proxy

**Zabraňte obcházení autorizace zneužitím statického ID klienta:**

- Zaveďte řádné procesy udělování souhlasu pro přístup k rozhraním API třetích stran
- Sledujte krádeže autorizačních kódů a neoprávněný přístup k rozhraním API
- Reakce na incidenty a obnova

## 8. **Možnosti rychlé reakce**

**Automatizovaná reakce:**
   - **Zaveďte automatizované systémy pro obměnu přihlašovacích údajů a omezení hrozeb**: Postupy vrácení změn
   - **Možnost rychle obnovit známé dobré konfigurace a komponenty**: Možnosti forenzního šetření
   - **Podrobné auditní záznamy a protokoly pro vyšetřování incidentů**: Komunikace a koordinace

**Jasné postupy eskalace bezpečnostních incidentů:**
   - Integrace s organizačními týmy pro reakci na incidenty
   - Pravidelné simulace bezpečnostních incidentů a stolní cvičení
   - Soulad s předpisy a správa

## 9. **Soulad s předpisy**

**Zajistěte, aby implementace MCP splňovaly požadavky konkrétních odvětví:**
   - GDPR, HIPAA, SOC 2 (Zaveďte klasifikaci dat a ochranu soukromí při zpracování dat AI)
   - Udržujte komplexní dokumentaci pro audity souladu s předpisy
   - Správa změn

**Zaveďte formální procesy bezpečnostní kontroly všech úprav systémů MCP:**
   - Používejte správu verzí a schvalovací procesy pro změny konfigurace
   - Pravidelně vyhodnocujte soulad s předpisy a analyzujte nedostatky
   - Pokročilá bezpečnostní opatření

## 10. **Architektura Zero Trust**

**Nikdy nedůvěřujte, vždy ověřujte:**
   - **Průběžně ověřujte uživatele, zařízení a připojení**: Mikrosegmentace
   - **Podrobná síťová pravidla izolující jednotlivé komponenty MCP**: Podmíněný přístup
   - **Řízení přístupu založené na riziku, které se přizpůsobuje aktuálnímu kontextu a chování**: Ochrana aplikací za běhu

**Samočinná ochrana aplikací za běhu:**
   - **RASP (Zaveďte techniky RASP pro zjišťování hrozeb v reálném čase)**: Monitorování výkonu aplikací
   - **Sledujte anomálie výkonu, které mohou signalizovat útoky**: Dynamické zásady zabezpečení
   - **Zaveďte zásady zabezpečení přizpůsobující se aktuální situaci v oblasti hrozeb**: Integrace s ekosystémem zabezpečení Microsoft

## 11. **Komplexní zabezpečení Microsoft**

**Microsoft Defender for Cloud:**
   - **Správa stavu zabezpečení cloudu pro úlohy MCP**: Azure Sentinel
   - **Nativní cloudové funkce SIEM a SOAR pro pokročilé zjišťování hrozeb**: Microsoft Purview
   - **Správa dat a soulad s předpisy pro pracovní postupy AI a zdroje dat**: Správa identit a přístupu

**Microsoft Entra ID:**
   - **Podniková správa identit se zásadami podmíněného přístupu**: Privileged Identity Management
   - **PIM (Přístup just-in-time a schvalovací procesy pro administrativní funkce)**: Ochrana identit
   - **Podmíněný přístup založený na riziku a automatizovaná reakce na hrozby**: Průběžný vývoj zabezpečení

## 12. **Sledování aktuálního vývoje**

**Sledování specifikace:**
   - **Pravidelně kontrolujte aktualizace specifikace MCP a změny bezpečnostních pokynů**: Zpravodajství o hrozbách
   - **Integrujte informační kanály o hrozbách specifických pro AI a indikátorech kompromitace**: Zapojení bezpečnostní komunity
   - **Aktivně se zapojujte do bezpečnostní komunity MCP a programů oznamování zranitelností**: Adaptivní zabezpečení

**Zabezpečení strojového učení:**
   - **K rozpoznávání nových vzorců útoků používejte detekci anomálií založenou na ML**: Prediktivní analýza zabezpečení
   - **Zaveďte prediktivní modely pro proaktivní identifikaci hrozeb**: Automatizace zabezpečení
   - **Automatizujte aktualizace zásad zabezpečení na základě informací o hrozbách a změn specifikací**: Klíčové bezpečnostní zdroje

---

## **Oficiální dokumentace MCP**

### **Specifikace MCP**
- [Specifikace MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Osvědčené bezpečnostní postupy pro MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikace autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Bezpečnostní zdroje OWASP pro MCP**
- [Bezpečnostní příručka OWASP pro MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexní OWASP MCP Top 10 s implementací v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficiální bezpečnostní rizika MCP od OWASP
- [Workshop na summitu MCP Security (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické bezpečnostní školení pro MCP v Azure

### **Bezpečnostní řešení Microsoftu**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Zabezpečení Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Bezpečnostní standardy**
- [Osvědčené bezpečnostní postupy OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pro velké jazykové modely](https://genai.owasp.org/)
- [Rámec řízení rizik AI NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Příručky k implementaci**
- [Brána ověřování MCP v Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID se servery MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Bezpečnostní upozornění:** Bezpečnostní postupy pro MCP se rychle vyvíjejí. Vždy si ověřte
> aktuální [specifikaci MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> a [oficiální bezpečnostní dokumentaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> před implementací.

## Hlavní závěr

Ověřování tokenů, rozhodování o přístupu, kontroly vlastnictví stavu a kontrola
obsahu chrání různé hranice. Žádná z nich nenahrazuje ostatní.

## Co dál

- Předchozí: [Stručný přehled zabezpečení](./mcp-best-practices.md)
- Volitelně dále: [Bezpečnostní kontroly MCP](./mcp-security-controls.md)
- Návrat na: [Přehled modulu zabezpečení](./README.md)
- Pokračujte hlavní cestou: [Jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->