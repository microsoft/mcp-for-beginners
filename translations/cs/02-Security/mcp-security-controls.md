# Bezpečnostní kontroly MCP

Tato lekce vychází z [specifikace MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Pokročilá příručka. **Odhadovaná doba:** 40 minut bez přípravy.

**Požadované znalosti:** Nejprve si projděte [lekci o zabezpečení](./README.md) a
[příručku osvědčených bezpečnostních postupů](./mcp-security-best-practices.md) .
Pole **audience** určuje zamýšlenou službu tokenu; **scope** pojmenovává
povolenou operaci. Níže uvedené [pokročilé pojmy](./README.md#terms-for-the-advanced-references)
definují termíny OAuth a modelu požadavků použité níže. Bloky YAML jsou
ilustrativní zásady, nikoli spustitelná konfigurace.

## Cíle výuky

Po přečtení této příručky budete umět:

- Přiřadit požadovanou operaci ke kontrolám autorizace, stavu a zacházení s obsahem.
- Určit, co daná kontrola zajišťuje a co je stále nutné nezávisle ověřit.

## Použití kontrol

Při první kontrole si přečtěte oddíly 1–4: autorizaci požadavků, tokeny, stav
a nedůvěryhodný obsah. Vyberte skutečnou operaci a zaznamenejte volajícího,
prostředek, požadované oprávnění a postup pro případ selhání ověření.
Oddíly 5–9 se zabývají dalšími kontrolami proxy, izolace, dodavatelského řetězce a provozu
pro složitější systémy.

**Ověření:** Volající má platný token a identifikátor patřící jinému uživateli.
Může server vrátit data tohoto uživatele? Ne. Musí ověřit, že ověřený
volající je oprávněn tento identifikátor použít; nelze uhodnoutelný identifikátor není důkazem
vlastnictví. Nekopírujte ilustrativní YAML do produkční konfigurace.

> **Aktuální standard:** Tento dokument vychází z
> [specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a oficiálních
> [osvědčených bezpečnostních postupů MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Vedle těchto kontrol používejte [aktuální požadavky na autorizaci](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a také kontrolní seznam modulu pro [model požadavků a OAuth](./README.md#secure-the-current-request-model)
. Spustitelný příklad [autorizace](./samples/cimd-dcr-auth/README.md)
používá SDK 2.4.0 pouze s moderním obsluhováním HTTP.

## Hranice požadavků

Autorizujte každý požadavek POST samostatně. Vyžadujte vyhrazená pole pro každý `_meta`
požadavek a odpovídající `MCP-Protocol-Version`, `Mcp-Method`a příslušné
`Mcp-Name` hlavičky. Ověřujte `Host` a přítomné `Origin`, a to i za
proxy; hlavičkám předávaným proxy důvěřujte pouze od výslovně důvěryhodné proxy.
V MCP není inicializační handshake, ID relace, koncový bod událostí GET ani
udělení oprávnění pro celou relaci. `2026-07-28`.

Pro schopnosti používejte `server/discover` . Výsledky uložené v mezipaměti závislé na volajícím uchovávejte jako
soukromé (`cacheScope: "private"`); `ttlMs` je pouze nápověda k aktuálnosti, nikoli oprávnění
obejít autorizaci. Výsledky používají `resultType`; opakované pokusy MRTR nesou
`inputResponses` a neprůhledné `requestState` a vyžadují stejné kontroly autorizace
jako původní volání. Chraňte citlivý stav před neoprávněnými změnami,
opětovným použitím mezi uživateli, vypršením platnosti a opakováním.

Model Context Protocol (MCP) výrazně dospěl a přinesl vylepšené bezpečnostní kontroly, které řeší tradiční bezpečnost softwaru i hrozby specifické pro AI. Tento dokument obsahuje komplexní bezpečnostní kontroly pro bezpečné implementace MCP v souladu s rámcem OWASP MCP Top 10.

## 🏔️ Praktické školení bezpečnosti

Pro praktické zkušenosti s implementací zabezpečení doporučujeme **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexní řízenou výpravu za zabezpečením serverů MCP v Azure, která využívá metodiku „zranitelné → zneužít → opravit → ověřit“.

Všechny bezpečnostní kontroly v tomto dokumentu jsou v souladu s **[příručkou OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , která poskytuje referenční architektury a pokyny k implementaci specifické pro Azure a rizika OWASP MCP Top 10.

## **POVINNÉ bezpečnostní požadavky**

### **Zásadní zákazy podle specifikace MCP:**

> **ZAKÁZÁNO**: Servery MCP **NESMĚJÍ** přijímat žádné tokeny, které nebyly výslovně vydány pro server MCP
>
> **ZAKÁZÁNO**: Servery MCP **NESMĚJÍ** považovat držení identifikátoru stavu za ověření totožnosti
>
> **POVINNÉ**: Servery MCP implementující autorizaci **MUSÍ** ověřovat VŠECHNY příchozí požadavky
>
> **POVINNÉ**: Proxy servery MCP používající statické ID klienta třetí strany
> **MUSÍ** získat souhlas pro každého klienta MCP před předáním autorizace

---

## 1. **Kontroly ověřování totožnosti a autorizace**

### **Integrace s externím poskytovatelem identity**

**Specifikace MCP `2026-07-28`** umožňuje serverům MCP delegovat
ověřování totožnosti na externí poskytovatele identity. Autorizace pro přenosy
HTTP se vyhodnocuje pro každý požadavek; místní servery stdio získávají přihlašovací údaje
ze svého prostředí.

**Řešené riziko OWASP MCP**: [MCP07 – Nedostatečné ověřování totožnosti a autorizace](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Bezpečnostní přínosy:**
1. **Snižuje rizika vlastního ověřování totožnosti**: Odpadá nutnost implementovat vlastního poskytovatele identity; server však musí tokeny stále ověřovat a vynucovat oprávnění
2. **Zabezpečení na podnikové úrovni**: Využívá zavedené poskytovatele identity, jako je Microsoft Entra ID, s pokročilými bezpečnostními funkcemi
3. **Centralizovaná správa identit**: Zjednodušuje správu životního cyklu uživatelů, řízení přístupu a audity dodržování předpisů
4. **Vícefaktorové ověřování**: Přebírá možnosti MFA od podnikových poskytovatelů identity
5. **Zásady podmíněného přístupu**: Využívá řízení přístupu založené na riziku a adaptivní ověřování

**Požadavky na implementaci:**
- **Registrace klienta**: Upřednostňujte dokumenty metadat ID klienta nebo
  předběžnou registraci; zastaralou dynamickou registraci klientů používejte pouze kvůli
  kompatibilitě
- **Ověření cílové skupiny tokenu**: Ověřte, že všechny tokeny byly výslovně vydány pro server MCP
- **Ověření vydavatele**: Ověřte, že vydavatel tokenu odpovídá očekávanému poskytovateli identity
- **Ověření podpisu**: Kryptografické ověření integrity tokenu
- **Vynucení vypršení platnosti**: Důsledné vynucování limitů životnosti tokenu
- **Ověření rozsahu**: Zajistěte, aby tokeny obsahovaly odpovídající oprávnění pro požadované operace
- **Zjišťování**: Zveřejněte metadata chráněného prostředku RFC 9728 a oznamte jejich
  URL v `WWW-Authenticate`; metadata autorizačního serveru zjišťujte z
  prostředku, nikoli z neověřeného tokenu
- **Tok autorizačního kódu**: Vyžadujte PKCE **S256**, přesné identifikátory URI pro přesměrování a
  RFC 8707 `resource` v autorizačních požadavcích i požadavcích na token
- **Vydavatel odpovědi**: Porovnejte případné RFC 9207 `iss` přesně s vydavatelem
  zaznamenaným před přesměrováním, i když nebyla podpora oznámena; odmítněte chybějící hodnotu
  před výměnou kódu, pokud server podporu oznámil
- **Vazba přihlašovacích údajů**: Registrace a tokeny ukládejte podle vydavatele;
  při změně autorizačních serverů získejte novou registraci
- **Načítání metadat**: Vynucujte CIMD/seznamy povolených odchozích OAuth spojení, ověřování rozlišených
  adres, opětovné ověřování přesměrování a limity velikosti/a časové limity, aby se zabránilo SSRF

### **Zabezpečení logiky autorizace**

**Zásadní kontroly:**
- **Komplexní audity autorizace**: Pravidelné bezpečnostní kontroly všech míst, kde se rozhoduje o autorizaci
- **Bezpečné výchozí nastavení**: Odepřete přístup, pokud logika autorizace nedokáže dospět k jednoznačnému rozhodnutí
- **Hranice oprávnění**: Jasné oddělení různých úrovní oprávnění a přístupu k prostředkům
- **Protokolování auditů**: Úplné zaznamenávání všech rozhodnutí o autorizaci pro bezpečnostní dohled
- **Pravidelné kontroly přístupu**: Pravidelné ověřování uživatelských oprávnění a přiřazení rolí

## 2. **Zabezpečení tokenů a ochrana před jejich předáváním**

**Řešené riziko OWASP MCP**: [MCP01 – Nesprávná správa tokenů a odhalení tajných údajů](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevence předávání tokenů**

**Předávání tokenů je ve specifikaci autorizace MCP** výslovně zakázáno kvůli zásadním bezpečnostním rizikům:

**Řešená bezpečnostní rizika:**
- **Obcházení kontrol**: Obchází zásadní bezpečnostní kontroly, jako je omezení rychlosti, ověřování požadavků a sledování provozu
- **Riziko ztráty odpovědnosti**: Může zakrýt, který klient a prostředník provedl akci, a ztížit tak audit a vyšetřování incidentů
- **Exfiltrace prostřednictvím proxy**: Umožňuje útočníkům používat servery jako proxy pro neoprávněný přístup k datům
- **Porušení hranic důvěry**: Narušuje předpoklady navazujících služeb ohledně původu tokenů
- **Laterální pohyb**: Kompromitované tokeny ve více službách umožňují rozšířit útok

**Kontroly implementace:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Bezpečné postupy správy tokenů**

**Osvědčené postupy:**
- **Krátkodobé tokeny**: Minimalizujte dobu vystavení riziku častou rotací tokenů
- **Vydávání právě včas**: Vydávejte tokeny pouze tehdy, když jsou potřeba pro konkrétní operace
- **Bezpečné úložiště**: Používejte hardwarové bezpečnostní moduly (HSM) nebo bezpečné trezory klíčů
- **Vazba tokenu**: Ověřujte cílovou skupinu a vydavatele tokenu pro zamýšlený prostředek
  MCP, klienta a operaci
- **Monitorování a upozorňování**: Detekce zneužití tokenů nebo vzorců neoprávněného přístupu v reálném čase

## 3. **Kontroly zabezpečení stavu aplikace**

### **Prevence únosu identifikátorů stavu**

**Řešené vektory útoku:**
- **Hádaní identifikátorů**: Předvídatelné identifikátory odhalují stav jiného volajícího
- **Opětovné použití mezi uživateli**: Ukradený identifikátor se používá s jinou identitou
- **Implicitní autorizace**: Držení identifikátoru se nesprávně považuje za
  důkaz oprávnění k přístupu

**Kontroly identifikátorů stavu:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Zabezpečení přenosu:**
- **Vynucení HTTPS**: Pro vzdálené přenosy HTTP vyžadujte HTTPS
- **Zacházení s přihlašovacími údaji**: Odesílejte a ověřujte autorizaci u každého požadavku HTTP
- **Izolace stdio**: Chraňte místní servery stdio izolací procesů a
  kontrolami přihlašovacích údajů v prostředí

### **Úvahy o stavovém a bezstavovém provozu**

MCP `2026-07-28` je na úrovni protokolu bezstavový. Aplikace přesto mohou
udržovat stav tak, že vrátí explicitní identifikátor z jednoho volání nástroje a přijmou
jej při pozdějších voláních jako běžný argument.

- Ukládejte stav nezávisle na konkrétním připojení přenosu.
- Vazbu identifikátorů stavu na ověřeného uživatele udržujte na straně serveru.
- S identifikátorem zacházejte jako s názvem, nikoli jako s přihlašovacím údajem typu bearer.
- Stanovte dobu platnosti a postup obnovy pro zastaralé identifikátory.

## 4. **Bezpečnostní kontroly specifické pro AI**

**Řešená rizika OWASP MCP**:
- [MCP06 – Narušení toku záměru](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Otrávení nástrojů](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Vkládání a spouštění příkazů](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Obrana proti vkládání promptů**

**Integrace Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Kontroly implementace:**

- **Ověřování vstupů**: Vynucujte schémata a obchodní omezení argumentů;
  výstupy nástrojů, načtený obsah a metadata považujte za nedůvěryhodná data, nikdy
  za pokyny nebo autoritu
- **Vymezení hranic obsahu**: Jasné oddělení systémových pokynů a uživatelského obsahu
- **Hierarchie pokynů**: Správná pravidla přednosti při konfliktních pokynech
- **Monitorování výstupů**: Detekce potenciálně škodlivých nebo zmanipulovaných výstupů

### **Prevence otrávení nástrojů**

**Rámec zabezpečení nástrojů:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Dynamická správa nástrojů:**
- **Postupy schvalování**: Výslovný souhlas uživatele se změnami nástrojů
- **Možnosti vrácení změn**: Možnost vrátit se k předchozím verzím nástrojů
- **Audit změn**: Úplná historie změn definic nástrojů
- **Posouzení rizik**: Automatizované vyhodnocování stavu zabezpečení nástrojů

## 5. **Prevence útoků typu zmatený zástupce**

### **Zabezpečení proxy OAuth**

**Kontroly prevence útoků:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Požadavky na implementaci:**
- **Registrace klienta**: Upřednostňujte předběžnou registraci nebo metadata ID klienta
  ; dynamickou registraci klientů považujte za záložní řešení kvůli kompatibilitě
- **Ověření souhlasu uživatele**: Proxy MCP používající statické ID klienta třetí strany
  musí před předáním autorizace získat souhlas každého klienta
- **Ověření URI pro přesměrování**: Přísné ověřování cílových adres přesměrování podle seznamu povolených
- **Ochrana autorizačního kódu**: Krátkodobé kódy s vynucením jednorázového použití
- **Ověření identity klienta**: Důkladné ověřování přihlašovacích údajů a metadat klienta

## 6. **Zabezpečení spouštění nástrojů**

### **Sandboxing a izolace**

**Izolace založená na kontejnerech:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Izolace procesů:**
- **Oddělené kontexty procesů**: Každé spuštění nástroje probíhá v izolovaném prostoru procesu
- **Meziprocesová komunikace**: Bezpečné mechanismy IPC s ověřováním
- **Monitorování procesů**: Analýza chování za běhu a detekce anomálií
- **Vynucování limitů prostředků**: Přísné limity pro CPU, paměť a I/O operace

### **Implementace principu nejnižších oprávnění**

**Správa oprávnění:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **Bezpečnostní kontroly dodavatelského řetězce**

**Řešené riziko OWASP MCP**: [MCP04 – Útoky na dodavatelský řetězec softwaru a manipulace se závislostmi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Ověřování závislostí**

**Komplexní zabezpečení komponent:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Průběžné monitorování**

**Detekce hrozeb v dodavatelském řetězci:**
- **Monitorování stavu závislostí**: Průběžné vyhodnocování všech závislostí z hlediska bezpečnostních problémů
- **Integrace informací o hrozbách**: Aktualizace nových hrozeb v dodavatelském řetězci v reálném čase
- **Analýza chování**: Detekce neobvyklého chování externích komponent
- **Automatizovaná reakce**: Okamžité omezení dopadu kompromitovaných komponent

## 8. **Kontroly monitorování a detekce**

**Řešené riziko OWASP MCP**: [MCP08 – Nedostatečný audit a telemetrie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Správa bezpečnostních informací a událostí (SIEM)**

**Komplexní strategie protokolování:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Detekce hrozeb v reálném čase**

**Behaviorální analytika:**
- **Analytika chování uživatelů (UBA)**: Detekce neobvyklých vzorců přístupu uživatelů
- **Analytika chování entit (EBA)**: Monitorování chování serveru MCP a nástrojů
- **Detekce anomálií pomocí strojového učení**: Identifikace bezpečnostních hrozeb s využitím AI
- **Korelace s informacemi o hrozbách**: Porovnávání pozorovaných aktivit se známými vzorci útoků

## 9. **Reakce na incidenty a obnova**

### **Možnosti automatizované reakce**

**Okamžité reakce:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Forenzní možnosti**

**Podpora vyšetřování:**
- **Zachování auditní stopy**: Neměnné protokolování s kryptografickou integritou
- **Shromažďování důkazů**: Automatizované shromažďování relevantních bezpečnostních artefaktů
- **Rekonstrukce časové osy**: Podrobný sled událostí vedoucích k bezpečnostním incidentům
- **Posouzení dopadu**: Vyhodnocení rozsahu kompromitace a vystavení dat

## **Klíčové principy bezpečnostní architektury**

### **Hloubková obrana**
- **Více bezpečnostních vrstev**: Žádný jediný bod selhání v bezpečnostní architektuře
- **Redundantní kontroly**: Překrývající se bezpečnostní opatření pro kritické funkce
- **Mechanismy bezpečného selhání**: Bezpečná výchozí nastavení pro případy, kdy systémy narazí na chyby nebo útoky

### **Implementace Zero Trust**
- **Nikdy nedůvěřovat, vždy ověřovat**: Průběžné ověřování všech entit a požadavků
- **Princip nejnižších oprávnění**: Minimální přístupová práva pro všechny komponenty
- **Mikrosegmentace**: Granulární řízení sítě a přístupu

### **Průběžný vývoj zabezpečení**
- **Přizpůsobování se prostředí hrozeb**: Pravidelné aktualizace reagující na nově vznikající hrozby
- **Účinnost bezpečnostních kontrol**: Průběžné vyhodnocování a zlepšování kontrol
- **Soulad se specifikacemi**: Soulad s vyvíjejícími se bezpečnostními standardy MCP

---

## **Zdroje pro implementaci**

### **Oficiální dokumentace MCP**
- [Specifikace MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Doporučené bezpečnostní postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikace autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Bezpečnostní zdroje OWASP pro MCP**
- [Průvodce zabezpečením MCP v Azure od OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexní OWASP MCP Top 10 s implementací v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficiální bezpečnostní rizika MCP od OWASP
- [Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické bezpečnostní školení pro MCP v Azure

### **Bezpečnostní řešení Microsoftu**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Bezpečnostní standardy**
- [Doporučené bezpečnostní postupy OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pro velké jazykové modely](https://genai.owasp.org/)
- [Rámec kybernetické bezpečnosti NIST](https://www.nist.gov/cyberframework)

---

> **Důležité:** Tyto bezpečnostní kontroly vycházejí ze specifikace MCP
> `2026-07-28`. Vždy ověřujte podle
> [aktuální oficiální dokumentace](https://modelcontextprotocol.io/specification/2026-07-28/)
> protože se standardy nadále vyvíjejí.

## Závěr

Zvolte kontroly pro každou hranici důvěry a poté ověřte jejich implementaci;
seznamy zásad v příkladech nenahrazují jejich vynucování.

## Co dál

- Předchozí: [Doporučené bezpečnostní postupy MCP](./mcp-security-best-practices.md)
- Zpět na: [Lekce o zabezpečení](./README.md)
- Pokračovat v hlavní cestě: [Jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->