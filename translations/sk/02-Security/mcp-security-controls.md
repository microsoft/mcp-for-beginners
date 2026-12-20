# Bezpečnostné opatrenia MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Pokročilá referencia. **Odhadovaný čas:** 40 minút bez času na nastavenie.

**Predpoklady:** Najprv absolvujte [lekciu o bezpečnosti](./README.md) a prečítajte si
[referenciu osvedčených bezpečnostných postupov](./mcp-security-best-practices.md) .
Cieľová **skupina** určuje zamýšľanú službu; **rozsah** označuje
povolenú operáciu. Pojmy z [pokročilej časti](./README.md#terms-for-the-advanced-references)
definujú pojmy OAuth a modelu požiadaviek použité nižšie. Bloky YAML sú
ilustračné zásady, nie spustiteľná konfigurácia.

## Ciele vzdelávania

Po prečítaní tejto referencie budete vedieť:

- Priradiť požadovanú operáciu ku kontrolám autorizácie, stavu a spracovania obsahu.
- Určiť, čo kontrola zabezpečuje a čo treba nezávisle overiť.

## Používanie kontrol

Pri prvom preskúmaní si prečítajte časti 1–4: autorizácia požiadaviek, tokeny, stav
a nedôveryhodný obsah. Vyberte skutočnú operáciu a zaznamenajte volajúceho,
zdroj, požadované oprávnenie a postup pri zlyhaní overenia.
Časti 5–9 sa zaoberajú ďalšími kontrolami proxy serverov, izolácie, dodávateľského reťazca a prevádzky
pre zložitejšie systémy.

**Kontrola:** Volajúci má platný token a identifikátor patriaci inému používateľovi.
Môže server vrátiť údaje tohto používateľa? Nie. Musí overiť, či má autentifikovaný
volajúci oprávnenie použiť daný identifikátor; neuhádnuteľný identifikátor nedokazuje
vlastníctvo. Nekopírujte ilustračný YAML do produkčnej konfigurácie.

> **Aktuálny štandard:** Tento dokument vychádza zo
> [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a oficiálnych
> [osvedčených bezpečnostných postupov MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Spolu s týmito kontrolami používajte [aktuálne požiadavky na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [kontrolný zoznam modelu požiadaviek a OAuth](./README.md#secure-the-current-request-model)
modulu. Spustiteľná [ukážka autorizácie](./samples/cimd-dcr-auth/README.md)
používa SDK 2.4.0 a obsluhu HTTP iba v modernom režime.

## Hranice požiadaviek

Autorizujte každú požiadavku POST samostatne. Vyžadujte vyhradené polia pre jednotlivé `_meta`
požiadavky a ich zhodu `MCP-Protocol-Version`, `Mcp-Method`a príslušné
`Mcp-Name` hlavičky. Overte `Host` aj prítomnosť `Origin`, a to aj za
proxy serverom; hlavičkám preposlaným cez proxy dôverujte len vtedy, ak pochádzajú od výslovne dôveryhodnej proxy.
V MCP nie je inicializačné nadviazanie spojenia, ID relácie, koncový bod udalostí GET ani
udelenie oprávnení na úrovni celej relácie `2026-07-28`.

Pre možnosti používajte `server/discover` . Výsledky z vyrovnávacej pamäte závislé od volajúceho uchovávajte
v súkromí (`cacheScope: "private"`); `ttlMs` je iba informácia o aktuálnosti, nie oprávnenie
obísť autorizáciu. Výsledky používajú `resultType`; opakovania MRTR prenášajú
`inputResponses` aj nepriehľadné `requestState` a vyžadujú rovnaké kontroly autorizácie
ako pôvodné volanie. Chráňte citlivý stav pred manipuláciou,
opätovným použitím medzi používateľmi, vypršaním platnosti a opakovaným prehratím.

Model Context Protocol ((MCP)) výrazne dozrel a priniesol vylepšené bezpečnostné kontroly, ktoré riešia tradičné bezpečnostné hrozby softvéru aj hrozby špecifické pre umelú inteligenciu. Tento dokument obsahuje komplexné bezpečnostné kontroly pre bezpečné implementácie MCP v súlade s rámcom OWASP MCP Top 10.

## 🏔️ Praktické bezpečnostné školenie

Ak chcete získať praktické skúsenosti s implementáciou zabezpečenia, odporúčame **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexnú vedenú výpravu za zabezpečením serverov MCP v Azure pomocou metodiky „zraniteľnosť → zneužitie → oprava → overenie“.

Všetky bezpečnostné kontroly v tomto dokumente sú v súlade s dokumentom **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , ktorý poskytuje referenčné architektúry a pokyny na implementáciu špecifické pre Azure v súvislosti s rizikami OWASP MCP Top 10.

## **POVINNÉ bezpečnostné požiadavky**

### **Kritické zákazy podľa špecifikácie MCP:**

> **ZAKÁZANÉ**: Servery MCP **NESMÚ** prijímať tokeny, ktoré neboli výslovne vydané pre daný server MCP
>
> **ZAKÁZANÉ**: Servery MCP **NESMÚ** považovať samotné vlastníctvo identifikátora stavu za autentifikáciu
>
> **POVINNÉ**: Servery MCP implementujúce autorizáciu **MUSIA** overovať VŠETKY prichádzajúce požiadavky
>
> **POVINNÉ**: Proxy servery MCP používajúce statické ID klienta tretej strany
> **MUSIA** získať súhlas každého klienta MCP pred preposlaním autorizácie

---

## 1. **Kontroly autentifikácie a autorizácie**

### **Integrácia s externým poskytovateľom identity**

**Špecifikácia MCP `2026-07-28`** umožňuje serverom MCP delegovať
autentifikáciu externým poskytovateľom identity. Autorizácia pre prenosy HTTP
sa vyhodnocuje pri každej požiadavke; lokálne servery stdio získavajú poverenia
zo svojho prostredia.

**Riziko OWASP MCP, ktoré sa rieši**: [MCP07 – Nedostatočná autentifikácia a autorizácia](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Bezpečnostné výhody:**
1. **Znižuje riziká vlastnej implementácie autentifikácie**: Predchádza nutnosti implementovať vlastného poskytovateľa identity; server musí naďalej overovať tokeny a vynucovať oprávnenia
2. **Zabezpečenie na podnikovej úrovni**: Využíva zavedených poskytovateľov identity, napríklad Microsoft Entra ID, s pokročilými bezpečnostnými funkciami
3. **Centralizovaná správa identít**: Zjednodušuje správu životného cyklu používateľov, riadenie prístupu a audit súladu
4. **Viacfaktorová autentifikácia**: Využíva možnosti MFA podnikových poskytovateľov identity
5. **Zásady podmieneného prístupu**: Využíva riadenie prístupu založené na riziku a adaptívnu autentifikáciu

**Požiadavky na implementáciu:**
- **Registrácia klientov**: Uprednostňujte dokumenty metadát ID klienta alebo
  predbežnú registráciu; zastaranú dynamickú registráciu klientov používajte iba na zabezpečenie
  kompatibility
- **Overovanie cieľovej skupiny tokenu**: Overte, že všetky tokeny boli výslovne vydané pre server MCP
- **Overenie vydavateľa**: Overte, či sa vydavateľ tokenu zhoduje s očakávaným poskytovateľom identity
- **Overenie podpisu**: Kryptografické overenie integrity tokenu
- **Vynucovanie platnosti**: Dôsledne vynucujte limity životnosti tokenov
- **Overenie rozsahu**: Zabezpečte, aby tokeny obsahovali príslušné oprávnenia pre požadované operácie
- **Zisťovanie**: Zverejnite metadáta chráneného zdroja podľa RFC 9728 a oznámte jeho
  adresu URL v `WWW-Authenticate`; metadáta autorizačného servera zisťujte zo
  zdroja, nie z neovereného tokenu
- **Tok autorizačného kódu**: Vyžadujte PKCE **S256**, presné URI presmerovania a
  RFC 8707 `resource` v požiadavkách na autorizáciu aj token
- **Vydavateľ odpovede**: Porovnajte prípadnú hodnotu RFC 9207 `iss` presne s vydavateľom
  zaznamenaným pred presmerovaním, aj keď nebola podpora oznámená; odmietnite jej absenciu
  pred výmenou kódu, ak server podporu oznámil
- **Naviazanie poverení**: Ukladajte registrácie a tokeny podľa vydavateľa;
  pri zmene autorizačných serverov získajte novú registráciu
- **Načítanie metadát**: Vynucujte CIMD/zoznamy povolených OAuth odchádzajúcich spojení, overovanie
  vyriešených adries, opätovné overenie presmerovaní a limity/veľkosti a času, aby sa zabránilo SSRF

### **Zabezpečenie logiky autorizácie**

**Kritické kontroly:**
- **Komplexné audity autorizácie**: Pravidelné bezpečnostné kontroly všetkých rozhodovacích bodov autorizácie
- **Bezpečné predvolené nastavenia**: Odmietnite prístup, ak logika autorizácie nedokáže dospieť k jednoznačnému rozhodnutiu
- **Hranice oprávnení**: Jasné oddelenie rôznych úrovní oprávnení a prístupu k zdrojom
- **Zaznamenávanie auditov**: Úplné zaznamenávanie všetkých rozhodnutí o autorizácii na účely bezpečnostného monitorovania
- **Pravidelné kontroly prístupu**: Pravidelné overovanie oprávnení používateľov a pridelených privilégií

## 2. **Zabezpečenie tokenov a ochrana pred preposielaním**

**Riziko OWASP MCP, ktoré sa rieši**: [MCP01 – Nesprávna správa tokenov a odhalenie tajných údajov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevencia preposielania tokenov**

**Preposielanie tokenov je výslovne zakázané** v špecifikácii autorizácie MCP z dôvodu kritických bezpečnostných rizík:

**Riešené bezpečnostné riziká:**
- **Obchádzanie kontrol**: Obchádza základné bezpečnostné kontroly, ako sú obmedzovanie rýchlosti, overovanie požiadaviek a monitorovanie prevádzky
- **Riziko straty zodpovednosti**: Môže zakryť, ktorý klient a sprostredkovateľ vykonali akciu, a sťažiť tak audit a vyšetrovanie incidentov
- **Exfiltrácia cez proxy**: Umožňuje útočníkom používať servery ako proxy na neoprávnený prístup k údajom
- **Porušenie hraníc dôvery**: Narušuje predpoklady dôvery nadväzujúcich služieb týkajúce sa pôvodu tokenov
- **Laterálny pohyb**: Kompromitované tokeny vo viacerých službách umožňujú rozšíriť útok

**Kontroly implementácie:**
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

### **Bezpečné postupy správy tokenov**

**Osvedčené postupy:**
- **Tokeny s krátkou platnosťou**: Minimalizujte obdobie vystavenia častou obmenou tokenov
- **Vydávanie podľa potreby**: Vydávajte tokeny iba vtedy, keď sú potrebné pre konkrétne operácie
- **Bezpečné ukladanie**: Používajte hardvérové bezpečnostné moduly ((HSM)) alebo zabezpečené trezory kľúčov
- **Naviazanie tokenu**: Overte cieľovú skupinu a vydavateľa tokenu pre zamýšľaný zdroj MCP
  , klienta a operáciu
- **Monitorovanie a upozorňovanie**: Detekcia zneužitia tokenov alebo vzorcov neoprávneného prístupu v reálnom čase

## 3. **Kontroly zabezpečenia stavu aplikácie**

### **Prevencia odcudzenia identifikátora stavu**

**Vektory útoku, ktoré sa riešia:**
- **Hádateľné identifikátory**: Predvídateľné identifikátory odhaľujú stav iného volajúceho
- **Opätovné použitie medzi používateľmi**: Odcudzený identifikátor sa použije s inou identitou
- **Implicitná autorizácia**: Samotné vlastníctvo identifikátora sa nesprávne považuje za
  dôkaz oprávnenia na prístup

**Kontroly identifikátorov stavu:**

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

**Zabezpečenie prenosu:**
- **Vynucovanie HTTPS**: Pre vzdialené prenosy HTTP vyžadujte HTTPS
- **Spracovanie poverení**: Odosielajte a overujte autorizáciu pri každej požiadavke HTTP
- **Izolácia stdio**: Chráňte lokálne servery stdio izoláciou procesov a
  kontrolami poverení prostredia

### **Úvahy o stavovom a bezstavovom režime**

MCP `2026-07-28` je na protokolovej vrstve bezstavový. Aplikácie však môžu naďalej
udržiavať stav tak, že vrátia výslovný identifikátor z jedného volania nástroja a prijmú
ho ako bežný argument pri neskorších volaniach.

- Ukladajte stav nezávisle od jednotlivých pripojení prenosovej vrstvy.
- Na strane servera naviažte identifikátory stavu na autentifikovaného používateľa.
- Identifikátor považujte za názov, nie za prihlasovacie poverenie typu bearer.
- Definujte správanie pri vypršaní platnosti a obnove zastaraných identifikátorov.

## 4. **Bezpečnostné kontroly špecifické pre umelú inteligenciu**

**Riziká OWASP MCP, ktoré sa riešia**:
- [MCP06 – Narušenie toku zámerov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Otrávenie nástrojov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Vkladanie a spúšťanie príkazov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Ochrana pred vkladaním pokynov**

**Integrácia Microsoft Prompt Shields:**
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

**Kontroly implementácie:**

- **Overovanie vstupu**: Vynucujte schémy a obchodné obmedzenia argumentov;
  výstup nástroja, načítaný obsah a metadáta považujte za nedôveryhodné údaje, nikdy nie
  za pokyny alebo autoritu
- **Vymedzenie hraníc obsahu**: Jasné oddelenie systémových pokynov od obsahu používateľa
- **Hierarchia pokynov**: Pravidlá správnej priority pri konfliktných pokynoch
- **Monitorovanie výstupu**: Detekcia potenciálne škodlivých alebo zmanipulovaných výstupov

### **Prevencia otrávenia nástrojov**

**Rámec zabezpečenia nástrojov:**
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

**Dynamická správa nástrojov:**
- **Postupy schvaľovania**: Výslovný súhlas používateľa so zmenami nástrojov
- **Možnosti vrátenia zmien**: Možnosť vrátiť sa k predchádzajúcim verziám nástrojov
- **Audit zmien**: Úplná história zmien definícií nástrojov
- **Hodnotenie rizík**: Automatizované hodnotenie bezpečnostného stavu nástrojov

## 5. **Prevencia útokov typu Confused Deputy**

### **Zabezpečenie proxy OAuth**

**Kontroly prevencie útokov:**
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

**Požiadavky na implementáciu:**
- **Registrácia klientov**: Uprednostňujte predbežnú registráciu alebo metadáta ID klienta
  ; dynamickú registráciu klientov považujte za záložný postup na zabezpečenie kompatibility
- **Overenie súhlasu používateľa**: Proxy servery MCP používajúce statické ID klienta
  tretej strany musia pred preposlaním autorizácie získať súhlas každého klienta
- **Overovanie URI presmerovania**: Prísne overovanie cieľov presmerovania na základe zoznamu povolených adries
- **Ochrana autorizačného kódu**: Kódy s krátkou platnosťou, ktoré možno použiť iba raz
- **Overenie identity klienta**: Dôsledné overovanie poverení a metadát klienta

## 6. **Zabezpečenie vykonávania nástrojov**

### **Sandboxing a izolácia**

**Izolácia založená na kontajneroch:**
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

**Izolácia procesov:**
- **Oddelené kontexty procesov**: Každé spustenie nástroja v izolovanom priestore procesu
- **Medziprocesová komunikácia**: Zabezpečené mechanizmy IPC s overovaním
- **Monitorovanie procesov**: Analýza správania za behu a detekcia anomálií
- **Vynucovanie limitov zdrojov**: Pevné limity pre procesor, pamäť a operácie/I/O

### **Implementácia princípu najmenších oprávnení**

**Správa oprávnení:**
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

## 7. **Bezpečnostné kontroly dodávateľského reťazca**

**Riziko OWASP MCP, ktoré sa rieši**: [MCP04 – Útoky na dodávateľský reťazec softvéru a manipulácia so závislosťami](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Overovanie závislostí**

**Komplexné zabezpečenie komponentov:**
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

### **Priebežné monitorovanie**

**Detekcia hrozieb v dodávateľskom reťazci:**
- **Monitorovanie stavu závislostí**: Priebežné posudzovanie bezpečnostných problémov všetkých závislostí
- **Integrácia informácií o hrozbách**: Aktualizácie vznikajúcich hrozieb v dodávateľskom reťazci v reálnom čase
- **Analýza správania**: Detekcia neobvyklého správania externých komponentov
- **Automatizovaná reakcia**: Okamžitá izolácia napadnutých komponentov

## 8. **Kontroly monitorovania a detekcie**

**Riziko OWASP MCP, ktoré sa rieši**: [MCP08 – Nedostatočný audit a telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Správa bezpečnostných informácií a udalostí (SIEM)**

**Komplexná stratégia zaznamenávania udalostí:**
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

### **Detekcia hrozieb v reálnom čase**

**Analýza správania:**
- **Analýza správania používateľov (UBA)**: Detekcia nezvyčajných vzorcov prístupu používateľov
- **Analýza správania entít (EBA)**: Monitorovanie správania servera MCP a nástrojov
- **Detekcia anomálií pomocou strojového učenia**: Identifikácia bezpečnostných hrozieb pomocou AI
- **Korelácia informácií o hrozbách**: Porovnávanie pozorovaných aktivít so známymi vzorcami útokov

## 9. **Reakcia na incidenty a obnova**

### **Možnosti automatizovanej reakcie**

**Okamžité reakčné opatrenia:**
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

### **Forenzné možnosti**

**Podpora vyšetrovania:**
- **Zachovanie auditnej stopy**: Nemenné zaznamenávanie udalostí s kryptografickou integritou
- **Zhromažďovanie dôkazov**: Automatizované zhromažďovanie relevantných bezpečnostných artefaktov
- **Rekonštrukcia časovej osi**: Podrobný sled udalostí vedúcich k bezpečnostným incidentom
- **Posúdenie vplyvu**: Vyhodnotenie rozsahu napadnutia a sprístupnenia údajov

## **Kľúčové princípy bezpečnostnej architektúry**

### **Viacvrstvová ochrana**
- **Viacero bezpečnostných vrstiev**: V bezpečnostnej architektúre neexistuje jediný bod zlyhania
- **Redundantné opatrenia**: Prekrývajúce sa bezpečnostné opatrenia pre kritické funkcie
- **Mechanizmy bezpečného zlyhania**: Zabezpečené predvolené nastavenia pre prípad chýb alebo útokov na systémy

### **Implementácia modelu nulovej dôvery**
- **Nikdy nedôverujte, vždy overujte**: Priebežné overovanie všetkých entít a požiadaviek
- **Princíp najnižších oprávnení**: Minimálne prístupové práva pre všetky komponenty
- **Mikrosegmentácia**: Podrobné riadenie siete a prístupu

### **Priebežný vývoj bezpečnosti**
- **Prispôsobovanie sa prostrediu hrozieb**: Pravidelné aktualizácie na riešenie nových hrozieb
- **Účinnosť bezpečnostných opatrení**: Priebežné hodnotenie a zlepšovanie opatrení
- **Súlad so špecifikáciami**: Súlad s vyvíjajúcimi sa bezpečnostnými štandardmi MCP

---

## **Zdroje na implementáciu**

### **Oficiálna dokumentácia MCP**
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Osvedčené bezpečnostné postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Špecifikácia autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Bezpečnostné zdroje OWASP pre MCP**
- [Bezpečnostná príručka OWASP pre MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný prehľad OWASP MCP Top 10 s implementáciou v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficiálne bezpečnostné riziká MCP od OWASP
- [Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické bezpečnostné školenie pre MCP v Azure

### **Bezpečnostné riešenia Microsoftu**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Bezpečnostné štandardy**
- [Osvedčené bezpečnostné postupy pre OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pre veľké jazykové modely](https://genai.owasp.org/)
- [Rámec kybernetickej bezpečnosti NIST](https://www.nist.gov/cyberframework)

---

> **Dôležité:** Tieto bezpečnostné opatrenia vychádzajú zo špecifikácie MCP
> `2026-07-28`. Vždy si ich overujte podľa
> [aktuálnej oficiálnej dokumentácie](https://modelcontextprotocol.io/specification/2026-07-28/)
> keďže štandardy sa neustále vyvíjajú.

## Zhrnutie

Vyberte opatrenia pre každú hranicu dôvery a potom overte ich implementáciu;
zoznamy vzorových politík nenahrádzajú ich presadzovanie.

## Čo ďalej

- Predchádzajúce: [Osvedčené bezpečnostné postupy MCP](./mcp-security-best-practices.md)
- Späť na: [Lekcia o bezpečnosti](./README.md)
- Pokračujte v hlavnej ceste: [Jednoduchá autentifikácia](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->