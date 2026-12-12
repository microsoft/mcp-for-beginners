# Bezpečnostné opatrenia MCP

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Úroveň:** Pokročilá príručka. **Odhadovaný čas:** 40 minút bez času na prípravu.

**Predpoklady:** Najprv absolvujte [lekciu o bezpečnosti](./README.md) a prečítajte si
[referenčnú príručku osvedčených bezpečnostných postupov](./mcp-security-best-practices.md) .
Pole **audience** určuje zamýšľanú službu tokenu; pole **scope** označuje
povolenú operáciu. V [pokročilých pojmoch](./README.md#terms-for-the-advanced-references)
sú definované pojmy OAuth a modelu požiadaviek používané nižšie. Bloky YAML sú
ilustračné politiky, nie spustiteľná konfigurácia.

## Ciele vzdelávania

Po prečítaní tejto príručky budete vedieť:

- Priradiť požadovanú operáciu k autorizácii, stavu a opatreniam na spracovanie obsahu.
- Určiť, čo dané opatrenie zabezpečuje a čo ešte treba nezávisle overiť.

## Používanie opatrení

Pri prvom preskúmaní si prečítajte časti 1–4: autorizácia požiadaviek, tokeny, stav
a nedôveryhodný obsah. Vyberte skutočnú operáciu a zaznamenajte volajúceho,
zdroj, požadované oprávnenie a správanie v prípade zlyhania overenia.
Časti 5–9 sa venujú ďalším opatreniam pre proxy, izoláciu, dodávateľský reťazec a prevádzku
v zložitejších systémoch.

**Kontrolná otázka:** Volajúci má platný token a identifikátor patriaci inému používateľovi.
Môže server vrátiť údaje tohto používateľa? Nie. Musí overiť, či je autentifikovaný
volajúci oprávnený používať daný identifikátor; uhádnuteľný identifikátor nedokazuje
vlastníctvo. Nekopírujte ilustračný YAML do produkčnej konfigurácie.

> **Aktuálna norma:** Tento dokument vychádza zo
> [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> a oficiálnych
> [osvedčených bezpečnostných postupov MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Tieto opatrenia používajte spolu s [aktuálnymi požiadavkami na autorizáciu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a kontrolným zoznamom modulu pre [model požiadaviek a OAuth](./README.md#secure-the-current-request-model)
. Spustiteľná [ukážka autorizácie](./samples/cimd-dcr-auth/README.md)
používa SDK 2.4.0 a poskytovanie HTTP výhradne v modernom režime.

## Hranice požiadaviek

Autorizujte každú požiadavku POST samostatne. Vyžadujte vyhradené polia `_meta`
a zhodné `MCP-Protocol-Version`, `Mcp-Method`a príslušné
`Mcp-Name` hlavičky. Overujte `Host` aj prítomný `Origin`, a to aj za
proxy; hlavičkám s informáciami o preposlaní dôverujte iba vtedy, ak pochádzajú od výslovne dôveryhodnej proxy.
MCP nemá inicializačné nadviazanie spojenia, ID relácie, koncový bod udalostí GET ani
udelenie oprávnení pre celú reláciu `2026-07-28`.

Používajte `server/discover` pre možnosti. Výsledky z vyrovnávacej pamäte závislé od volajúceho uchovávajte ako
súkromné (`cacheScope: "private"`); `ttlMs` je údaj o aktuálnosti, nie oprávnenie
obísť autorizáciu. Výsledky používajú `resultType`; opakovania MRTR prenášajú
`inputResponses` a nepriehľadné `requestState` a vyžadujú rovnaké kontroly autorizácie
ako pôvodné volanie. Chráňte citlivý stav pred neoprávnenými zmenami,
opätovným použitím medzi používateľmi, vypršaním platnosti a opakovaným prehrávaním.

Protokol Model Context (MCP) výrazne pokročil a prináša vylepšené bezpečnostné opatrenia, ktoré riešia tradičné hrozby softvérovej bezpečnosti aj hrozby špecifické pre umelú inteligenciu. Tento dokument poskytuje komplexné bezpečnostné opatrenia pre bezpečné implementácie MCP v súlade s rámcom OWASP MCP Top 10.

## 🏔️ Praktické bezpečnostné školenie

Ak chcete získať praktické skúsenosti s implementáciou bezpečnosti, odporúčame **[workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** – komplexnú komentovanú výpravu za zabezpečením serverov MCP v Azure podľa metodiky „zraniteľné → zneužitie → oprava → overenie“.

Všetky bezpečnostné opatrenia v tomto dokumente sú v súlade s dokumentom **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , ktorý poskytuje referenčné architektúry a pokyny na implementáciu v Azure pre riziká OWASP MCP Top 10.

## **POVINNÉ bezpečnostné požiadavky**

### **Kritické zákazy podľa špecifikácie MCP:**

> **ZAKÁZANÉ**: servery MCP **NESMÚ** prijímať tokeny, ktoré neboli výslovne vydané pre server MCP
>
> **ZAKÁZANÉ**: servery MCP **NESMÚ** považovať držbu identifikátora stavu za autentifikáciu
>
> **POVINNÉ**: servery MCP implementujúce autorizáciu **MUSIA** overovať VŠETKY prichádzajúce požiadavky
>
> **POVINNÉ**: proxy servery MCP používajúce statické ID klienta tretej strany
> **MUSIA** získať súhlas každého klienta MCP pred preposlaním autorizácie

---

## 1. **Opatrenia na autentifikáciu a autorizáciu**

### **Integrácia s externým poskytovateľom identity**

**Špecifikácia MCP `2026-07-28`** umožňuje serverom MCP delegovať
autentifikáciu externým poskytovateľom identity. Autorizácia pre prenosy
HTTP sa vyhodnocuje pri každej požiadavke; lokálne servery stdio získavajú poverenia
zo svojho prostredia.

**Riešené riziko OWASP MCP**: [MCP07 – Nedostatočná autentifikácia a autorizácia](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Bezpečnostné výhody:**
1. **Znižuje riziká vlastnej implementácie autentifikácie**: Umožňuje vyhnúť sa vlastnej implementácii poskytovateľa identity; server aj tak musí overovať tokeny a vynucovať oprávnenia
2. **Zabezpečenie na úrovni podniku**: Využíva zavedených poskytovateľov identity, ako je Microsoft Entra ID, s pokročilými bezpečnostnými funkciami
3. **Centralizovaná správa identít**: Zjednodušuje správu životného cyklu používateľov, riadenie prístupu a audity súladu
4. **Viacfaktorové overovanie**: Preberá možnosti MFA od podnikových poskytovateľov identity
5. **Politiky podmieneného prístupu**: Využíva riadenie prístupu na základe rizika a adaptívne overovanie

**Požiadavky na implementáciu:**
- **Registrácia klienta**: Uprednostňujte dokumenty metadát ID klienta alebo
  predbežnú registráciu; zastaranú dynamickú registráciu klienta používajte iba z dôvodov
  kompatibility
- **Overenie cieľovej skupiny tokenu**: Overujte, že všetky tokeny boli výslovne vydané pre server MCP
- **Overenie vydavateľa**: Overte, či vydavateľ tokenu zodpovedá očakávanému poskytovateľovi identity
- **Overenie podpisu**: Kryptografické overenie integrity tokenu
- **Vynucovanie platnosti**: Prísne vynucovanie limitov životnosti tokenu
- **Overenie rozsahu**: Overte, či tokeny obsahujú príslušné oprávnenia pre požadované operácie
- **Zisťovanie**: Zverejnite metadáta chráneného zdroja RFC 9728 a propagujte jeho
  URL v `WWW-Authenticate`; metadáta autorizačného servera zisťujte zo
  zdroja, nie z neovereného tokenu
- **Tok autorizačného kódu**: Vyžadujte PKCE **S256**, presné URI presmerovania a
  RFC 8707 `resource` v autorizačných požiadavkách aj požiadavkách na token
- **Vydavateľ odpovede**: Porovnajte prítomnú hodnotu RFC 9207 `iss` presne s vydavateľom
  zaznamenaným pred presmerovaním, aj keď to nebolo oznámené; ak server podporu oznámil, pred výmenou kódu odmietnite
  chýbajúcu hodnotu
- **Naviazanie poverení**: Registrácie a tokeny ukladajte s kľúčom podľa vydavateľa;
  pri zmene autorizačných serverov získajte novú registráciu
- **Načítavanie metadát**: Vynucujte CIMD/zoznamy povolených odchádzajúcich OAuth požiadaviek, overovanie
  vyriešených adries, opätovné overenie presmerovaní a limity/veľkosti a času, aby ste zabránili SSRF

### **Zabezpečenie logiky autorizácie**

**Kritické opatrenia:**
- **Komplexné audity autorizácie**: Pravidelné bezpečnostné kontroly všetkých miest rozhodovania o autorizácii
- **Bezpečné predvolené nastavenia**: Ak logika autorizácie nedokáže dospieť k jednoznačnému rozhodnutiu, prístup zamietnite
- **Hranice oprávnení**: Jasné oddelenie rôznych úrovní oprávnení a prístupu k zdrojom
- **Zaznamenávanie auditov**: Úplné zaznamenávanie všetkých rozhodnutí o autorizácii na účely bezpečnostného monitorovania
- **Pravidelné kontroly prístupu**: Pravidelné overovanie oprávnení používateľov a pridelených privilégií

## 2. **Zabezpečenie tokenov a opatrenia proti ich preposielaniu**

**Riešené riziko OWASP MCP**: [MCP01 – Nesprávna správa tokenov a odhalenie tajných údajov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevencia preposielania tokenov**

**Preposielanie tokenov je výslovne zakázané** v špecifikácii autorizácie MCP z dôvodu závažných bezpečnostných rizík:

**Riešené bezpečnostné riziká:**
- **Obchádzanie kontrol**: Obchádza základné bezpečnostné opatrenia, ako sú obmedzovanie frekvencie, overovanie požiadaviek a monitorovanie prevádzky
- **Riziko straty zodpovednosti**: Môže zakryť, ktorý klient a sprostredkovateľ vykonali akciu, čím sťažuje audit a vyšetrovanie incidentov
- **Exfiltrácia cez proxy**: Umožňuje útočníkom využívať servery ako proxy na neoprávnený prístup k údajom
- **Porušenie hraníc dôvery**: Narušuje predpoklady dôvery následných služieb týkajúce sa pôvodu tokenov
- **Laterálny pohyb**: Kompromitované tokeny vo viacerých službách umožňujú rozšírenie útoku

**Opatrenia na implementáciu:**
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

### **Bezpečné vzory správy tokenov**

**Osvedčené postupy:**
- **Tokeny s krátkou platnosťou**: Minimalizujte časové okno vystavenia častou obmenou tokenov
- **Vydávanie podľa potreby**: Tokeny vydávajte iba vtedy, keď sú potrebné pre konkrétne operácie
- **Bezpečné úložisko**: Používajte hardvérové bezpečnostné moduly (HSM) alebo zabezpečené trezory kľúčov
- **Naviazanie tokenu**: Overte cieľovú skupinu a vydavateľa tokenu pre zamýšľaný prostriedok MCP
  klienta a operáciu
- **Monitorovanie a upozorňovanie**: Detekcia zneužitia tokenov alebo vzorcov neoprávneného prístupu v reálnom čase

## 3. **Opatrenia na zabezpečenie stavu aplikácie**

### **Prevencia zneužitia identifikátorov stavu**

**Riešené vektory útoku:**
- **Hádaní identifikátora**: Predvídateľné identifikátory odhaľujú stav iného volajúceho
- **Opätovné použitie medzi používateľmi**: Ukradnutý identifikátor sa použije s inou identitou
- **Implicitná autorizácia**: Držba identifikátora sa nesprávne považuje za
  dôkaz oprávnenia na prístup

**Opatrenia pre identifikátory stavu:**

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
- **Spracovanie poverení**: Autorizáciu odosielajte a overujte pri každej požiadavke HTTP
- **Izolácia stdio**: Chráňte lokálne servery stdio izoláciou procesov a
  opatreniami na správu poverení v prostredí

### **Aspekty stavového a bezstavového režimu**

MCP `2026-07-28` je na úrovni protokolu bezstavový. Aplikácie však môžu
udržiavať stav tak, že vrátia explicitný identifikátor z jedného volania nástroja a prijmú ho
ako bežný argument pri neskorších volaniach.

- Ukladajte stav nezávisle od konkrétneho pripojenia prenosu.
- Na strane servera viažte identifikátory stavu na autentifikovaného používateľa.
- Identifikátor považujte za názov, nie za prístupové poverenie na doručiteľa.
- Definujte správanie pri uplynutí platnosti a obnovu neplatných identifikátorov.

## 4. **Bezpečnostné opatrenia špecifické pre umelú inteligenciu**

**Riešené riziká OWASP MCP**:
- [MCP06 – Podvrhnutie toku zámeru](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Otrávenie nástrojov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Vkladanie a vykonávanie príkazov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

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

**Opatrenia na implementáciu:**

- **Overovanie vstupu**: Vynucujte schémy a obchodné obmedzenia argumentov;
  výstupy nástrojov, získaný obsah a metadáta považujte za nedôveryhodné údaje, nikdy nie
  za pokyny ani autoritatívne informácie
- **Vymedzenie hraníc obsahu**: Jasné oddelenie systémových pokynov od používateľského obsahu
- **Hierarchia pokynov**: Pravidlá správnej priority pri konfliktných pokynoch
- **Monitorovanie výstupov**: Detekcia potenciálne škodlivých alebo zmanipulovaných výstupov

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
- **Pracovné postupy schvaľovania**: Výslovný súhlas používateľa so zmenami nástrojov
- **Možnosť vrátenia zmien**: Možnosť obnoviť predchádzajúce verzie nástrojov
- **Audit zmien**: Úplná história úprav definícií nástrojov
- **Posúdenie rizík**: Automatizované vyhodnocovanie bezpečnostného stavu nástrojov

## 5. **Prevencia útokov typu zmätený zástupca**

### **Zabezpečenie proxy OAuth**

**Opatrenia na prevenciu útokov:**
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
- **Registrácia klienta**: Uprednostňujte predbežnú registráciu alebo metadáta ID klienta
  Documents; dynamickú registráciu klienta považujte za záložnú možnosť z dôvodov kompatibility
- **Overenie súhlasu používateľa**: Proxy MCP používajúce statické ID klienta tretej strany
  musia pred preposlaním autorizácie získať súhlas každého klienta
- **Overenie URI presmerovania**: Prísne overovanie cieľových adries presmerovania podľa zoznamu povolených
- **Ochrana autorizačného kódu**: Kódy s krátkou platnosťou, ktoré možno použiť iba raz
- **Overenie identity klienta**: Dôkladné overovanie poverení a metadát klienta

## 6. **Zabezpečenie vykonávania nástrojov**

### **Sandbox a izolácia**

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
- **Oddelené kontexty procesov**: Každý nástroj sa vykonáva v izolovanom priestore procesu
- **Medziprocesová komunikácia**: Zabezpečené mechanizmy IPC s overovaním
- **Monitorovanie procesov**: Analýza správania za behu a detekcia anomálií
- **Vynucovanie limitov zdrojov**: Pevné limity CPU, pamäte a počtu/operácií I/O

### **Uplatňovanie princípu najnižších oprávnení**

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

## 7. **Opatrenia na zabezpečenie dodávateľského reťazca**

**Riešené riziko OWASP MCP**: [MCP04 – Útoky na dodávateľský reťazec softvéru a manipulácia so závislosťami](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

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
- **Monitorovanie stavu závislostí**: Priebežné vyhodnocovanie bezpečnostných problémov vo všetkých závislostiach
- **Integrácia spravodajských informácií o hrozbách**: Aktualizácie vznikajúcich hrozieb pre dodávateľský reťazec v reálnom čase
- **Analýza správania**: Detekcia neobvyklého správania externých komponentov
- **Automatizovaná reakcia**: Okamžité zadržanie napadnutých komponentov

## 8. **Opatrenia na monitorovanie a detekciu**

**Riešené riziko OWASP MCP**: [MCP08 – Nedostatočné zaznamenávanie auditov a telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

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

**Behaviorálna analytika:**
- **Analýza správania používateľov (UBA)**: Detekcia neobvyklých vzorcov prístupu používateľov
- **Analýza správania entít (EBA)**: Monitorovanie správania servera MCP a nástrojov
- **Detekcia anomálií pomocou strojového učenia**: Identifikácia bezpečnostných hrozieb pomocou AI
- **Korelácia s informáciami o hrozbách**: Porovnávanie pozorovaných aktivít so známymi vzorcami útokov

## 9. **Reakcia na incidenty a obnova**

### **Možnosti automatizovanej reakcie**

**Okamžité reakcie:**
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
- **Posúdenie vplyvu**: Vyhodnotenie rozsahu kompromitácie a odhalenia údajov

## **Kľúčové princípy bezpečnostnej architektúry**

### **Viacvrstvová ochrana**
- **Viacero bezpečnostných vrstiev**: Žiadny jediný bod zlyhania v bezpečnostnej architektúre
- **Redundantné kontroly**: Prekrývajúce sa bezpečnostné opatrenia pre kritické funkcie
- **Mechanizmy bezpečného zlyhania**: Zabezpečené predvolené nastavenia pri chybách alebo útokoch na systémy

### **Implementácia princípu nulovej dôvery**
- **Nikdy nedôverujte, vždy overujte**: Priebežné overovanie všetkých entít a požiadaviek
- **Princíp najnižších oprávnení**: Minimálne prístupové práva pre všetky komponenty
- **Mikrosegmentácia**: Granulárne riadenie siete a prístupu

### **Neustály vývoj bezpečnosti**
- **Prispôsobovanie sa prostrediu hrozieb**: Pravidelné aktualizácie na riešenie nových hrozieb
- **Účinnosť bezpečnostných kontrol**: Priebežné vyhodnocovanie a zlepšovanie kontrol
- **Súlad so špecifikáciami**: Súlad s vyvíjajúcimi sa bezpečnostnými štandardmi MCP

---

## **Zdroje na implementáciu**

### **Oficiálna dokumentácia MCP**
- [Špecifikácia MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Odporúčané bezpečnostné postupy MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Špecifikácia autorizácie MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Bezpečnostné zdroje OWASP pre MCP**
- [Bezpečnostná príručka OWASP pre MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Komplexný zoznam OWASP MCP Top 10 s pokynmi na implementáciu v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficiálne bezpečnostné riziká MCP od OWASP
- [Workshop summitu MCP Security (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktické bezpečnostné školenie pre MCP v Azure

### **Bezpečnostné riešenia Microsoftu**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Bezpečnostné štandardy**
- [Odporúčané bezpečnostné postupy pre OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 pre veľké jazykové modely](https://genai.owasp.org/)
- [Rámec kybernetickej bezpečnosti NIST](https://www.nist.gov/cyberframework)

---

> **Dôležité:** Tieto bezpečnostné opatrenia vychádzajú zo špecifikácie MCP
> `2026-07-28`. Vždy si ich overte podľa
> [aktuálnej oficiálnej dokumentácie](https://modelcontextprotocol.io/specification/2026-07-28/)
> keďže štandardy sa neustále vyvíjajú.

## Zhrnutie

Vyberte kontroly pre každú hranicu dôvery a potom overte ich implementáciu;
zoznamy vzorových politík nenahrádzajú ich vynucovanie.

## Čo ďalej

- Predchádzajúce: [odporúčané bezpečnostné postupy MCP](./mcp-security-best-practices.md)
- Späť na: [lekcia o bezpečnosti](./README.md)
- Pokračujte v hlavnej časti: [Jednoduché overovanie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->