# Sigurnosne kontrole MCP-a

Ova je lekcija usklađena s [specifikacijom MCP-a 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Razina:** Napredni priručnik. **Procijenjeno vrijeme:** 40 minuta, bez vremena za postavljanje.

**Preduvjeti:** Najprije dovršite [lekciju o sigurnosti](./README.md) i
[referentni vodič za najbolje sigurnosne prakse](./mcp-security-best-practices.md) .
Publika **tokena** označava uslugu kojoj je namijenjen; **opseg** navodi
dopuštenu operaciju. Pojmovi [za naprednu razinu](./README.md#terms-for-the-advanced-references)
definiraju pojmove OAutha i modela zahtjeva koji se upotrebljavaju u nastavku. YAML blokovi su
primjeri pravila, a ne izvršna konfiguracija.

## Ciljevi učenja

Nakon čitanja ovog priručnika moći ćete:

- Povezati zatraženu operaciju s kontrolama autorizacije, stanja i rukovanja sadržajem.
- Utvrdite što pojedina kontrola radi i što još treba neovisno provjeriti.

## Upotreba kontrola

Za prvi pregled pročitajte odjeljke 1–4: autorizacija zahtjeva, tokeni, stanje
i nepouzdani sadržaj. Odaberite stvarnu operaciju i zabilježite pozivatelja,
resurs, potrebnu dozvolu i što se događa u slučaju neuspjele provjere.
Odjeljci 5–9 obuhvaćaju dodatne kontrole za proxyje, izolaciju, lanac opskrbe i rad
u složenijim sustavima.

**Provjera:** Pozivatelj ima valjan token i identifikator koji pripada drugom korisniku.
Može li poslužitelj vratiti podatke tog korisnika? Ne. Mora provjeriti je li autentificirani
pozivatelj ovlašten upotrebljavati taj identifikator; činjenica da ga je teško pogoditi ne dokazuje
vlasništvo. Nemojte kopirati ilustrativni YAML u konfiguraciju za produkciju.

> **Važeći standard:** Ovaj dokument temelji se na
> [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> i službenom dokumentu
> [Najbolje sigurnosne prakse MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Upotrebljavajte [važeće zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [kontrolni popis za model zahtjeva i OAuth](./README.md#secure-the-current-request-model)
uz ove kontrole. Izvršni [primjer autorizacije](./samples/cimd-dcr-auth/README.md)
upotrebljava SDK 2.4.0 s HTTP posluživanjem koje podržava samo moderne načine rada.

## Granice zahtjeva

Autorizirajte svaki POST zasebno. Zahtijevajte rezervirana polja za svaki `_meta`
zahtjev i podudaranje polja `MCP-Protocol-Version`, `Mcp-Method`, kao i primjenjivih
`Mcp-Name` zaglavlja. Provjerite `Host` i prisutno `Origin`, uključujući i iza
proxyja; zaglavljima za prosljeđivanje vjerujte samo ako dolaze od izričito pouzdanog proxyja.
U MCP-u nema rukovanja inicijalizacijom, ID-a sesije, krajnje točke GET za događaje ni
dodjele dozvola za cijelu sesiju `2026-07-28`.

Upotrebljavajte `server/discover` za mogućnosti. Rezultate predmemoriranja koji ovise o pozivatelju držite
privatnima (`cacheScope: "private"`); `ttlMs` je naznaka svježine, a ne dozvola
za zaobilaženje autorizacije. Rezultati upotrebljavaju `resultType`; ponovni pokušaji MRTR-a prenose
`inputResponses` i neprozirne `requestState` te zahtijevaju iste provjere autorizacije
kao izvorni poziv. Zaštitite osjetljivo stanje od neovlaštenih izmjena,
ponovne uporabe između korisnika, isteka i ponavljanja zahtjeva.

Protokol Model Context (MCP) znatno je sazrio, uz poboljšane sigurnosne kontrole koje se bave i tradicionalnim prijetnjama sigurnosti softvera i prijetnjama specifičnima za umjetnu inteligenciju. Ovaj dokument pruža sveobuhvatne sigurnosne kontrole za sigurne implementacije MCP-a, usklađene s okvirom OWASP MCP Top 10.

## 🏔️ Praktična sigurnosna obuka

Za praktično iskustvo provedbe sigurnosti preporučujemo **[radionicu MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — sveobuhvatnu vođenu ekspediciju za zaštitu MCP poslužitelja u Azureu, koja primjenjuje metodologiju „ranjivo → iskorištavanje → popravak → provjera“.

Sve sigurnosne kontrole u ovom dokumentu usklađene su s dokumentom **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, koji pruža referentne arhitekture i smjernice za implementaciju specifične za Azure u vezi s rizicima OWASP MCP Top 10.

## **OBVEZNI sigurnosni zahtjevi**

### **Kritične zabrane iz specifikacije MCP-a:**

> **ZABRANJENO**: MCP poslužitelji **NE SMIJU** prihvaćati tokene koji nisu izričito izdani za MCP poslužitelj
>
> **ZABRANJENO**: MCP poslužitelji **NE SMIJU** smatrati posjedovanje identifikatora stanja autentifikacijom
>
> **OBVEZNO**: MCP poslužitelji koji implementiraju autorizaciju **MORAJU** provjeriti SVE dolazne zahtjeve
>
> **OBVEZNO**: MCP proxy poslužitelji koji upotrebljavaju statički ID klijenta treće strane
> **MORAJU** ishoditi privolu za svakog MCP klijenta prije prosljeđivanja zahtjeva za autorizaciju

---

## 1. **Kontrole autentifikacije i autorizacije**

### **Integracija s vanjskim davateljem identiteta**

**Specifikacija MCP-a `2026-07-28`** omogućuje MCP poslužiteljima da delegiraju
autentifikaciju vanjskim davateljima identiteta. Autorizacija za HTTP
transporte procjenjuje se za svaki zahtjev; lokalni stdio poslužitelji dobivaju vjerodajnice
iz svojeg okruženja.

**Rizik OWASP MCP-a koji se rješava**: [MCP07 – Nedostatna autentifikacija i autorizacija](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Sigurnosne prednosti:**
1. **Smanjuje rizike prilagođene autentifikacije**: Izbjegava samostalnu implementaciju davatelja identiteta; poslužitelj i dalje mora provjeravati tokene i provoditi dozvole
2. **Sigurnost na razini poduzeća**: Iskorištava mogućnosti etabliranih davatelja identiteta, kao što je Microsoft Entra ID, s naprednim sigurnosnim značajkama
3. **Centralizirano upravljanje identitetima**: Pojednostavnjuje upravljanje životnim ciklusom korisnika, kontrolu pristupa i reviziju usklađenosti
4. **Višefaktorska autentifikacija**: Nasljeđuje mogućnosti MFA-a od davatelja identiteta za poduzeća
5. **Pravila uvjetnog pristupa**: Iskorištava kontrole pristupa utemeljene na riziku i prilagodljivu autentifikaciju

**Zahtjevi implementacije:**
- **Registracija klijenta**: Dajte prednost dokumentima metapodataka ID-a klijenta ili
  predregistraciji; zastarjelu dinamičku registraciju klijenta upotrebljavajte samo radi
  kompatibilnosti
- **Provjera publike tokena**: Provjerite jesu li svi tokeni izričito izdani za MCP poslužitelj
- **Provjera izdavatelja**: Provjerite podudara li se izdavatelj tokena s očekivanim davateljem identiteta
- **Provjera potpisa**: Kriptografska provjera cjelovitosti tokena
- **Provedba isteka**: Stroga provedba ograničenja vijeka trajanja tokena
- **Provjera opsega**: Provjerite sadrže li tokeni odgovarajuće dozvole za zatražene operacije
- **Otkrivanje**: Objavite metapodatke zaštićenog resursa RFC 9728 i oglasite njegov
  URL u `WWW-Authenticate`; metapodatke poslužitelja autorizacije otkrijte iz
  resursa, a ne iz neprovjerenog tokena
- **Tok autorizacijskog koda**: Zahtijevajte PKCE **S256**, točne URI-je za preusmjeravanje i
  RFC 8707 `resource` u zahtjevima za autorizaciju i token
- **Izdavatelj odgovora**: Usporedite prisutni RFC 9207 `iss` točno s izdavateljem
  zabilježenim prije preusmjeravanja, čak i bez oglašavanja; odbijte njegovo izostajanje
  ako je poslužitelj oglasio podršku, prije razmjene koda
- **Vezivanje vjerodajnica**: Pohranite registracije i tokene razvrstane prema izdavatelju;
  ishodite novu registraciju pri promjeni poslužitelja autorizacije
- **Dohvaćanje metapodataka**: Provedite CIMD/popise dopuštenih OAuth izlaznih veza, provjeru
  razriješenih adresa, ponovnu provjeru preusmjeravanja i ograničenja/veličine i vremena radi sprječavanja SSRF-a

### **Sigurnost logike autorizacije**

**Kritične kontrole:**
- **Sveobuhvatne revizije autorizacije**: Redoviti sigurnosni pregledi svih točaka odlučivanja o autorizaciji
- **Sigurne zadane postavke**: Uskratite pristup kada logika autorizacije ne može donijeti nedvosmislenu odluku
- **Granice dozvola**: Jasno razdvajanje različitih razina privilegija i pristupa resursima
- **Zapisivanje revizijskih događaja**: Potpuno bilježenje svih odluka o autorizaciji radi sigurnosnog nadzora
- **Redoviti pregledi pristupa**: Periodična provjera korisničkih dozvola i dodijeljenih privilegija

## 2. **Sigurnost tokena i kontrole protiv prosljeđivanja**

**Rizik OWASP MCP-a koji se rješava**: [MCP01 – Loše upravljanje tokenima i izlaganje tajni](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Sprječavanje prosljeđivanja tokena**

**Prosljeđivanje tokena izričito je zabranjeno** u specifikaciji autorizacije MCP-a zbog kritičnih sigurnosnih rizika:

**Riješeni sigurnosni rizici:**
- **Zaobilaženje kontrola**: Zaobilazi ključne sigurnosne kontrole kao što su ograničavanje brzine, provjera zahtjeva i nadzor prometa
- **Rizik za odgovornost**: Može prikriti koji su klijent i posrednik izvršili radnju, što otežava reviziju i istragu incidenata
- **Eksfiltracija putem proxyja**: Omogućuje zlonamjernim akterima da upotrebljavaju poslužitelje kao proxyje za neovlašten pristup podacima
- **Kršenje granica povjerenja**: Narušava pretpostavke nizvodnih usluga o podrijetlu tokena
- **Bočno kretanje**: Kompromitirani tokeni u više usluga omogućuju širenje napada

**Kontrole implementacije:**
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

### **Sigurni obrasci upravljanja tokenima**

**Najbolje prakse:**
- **Kratkotrajni tokeni**: Smanjite razdoblje izloženosti čestom rotacijom tokena
- **Izdavanje upravo na vrijeme**: Izdajte tokene samo kada su potrebni za određene operacije
- **Sigurna pohrana**: Upotrebljavajte hardverske sigurnosne module (HSM-ove) ili sigurne trezore ključeva
- **Vezivanje tokena**: Provjerite publiku i izdavatelja tokena za namijenjeni MCP
  resurs, klijent i operaciju
- **Nadzor i upozoravanje**: Otkrivanje zloupotrebe tokena ili obrazaca neovlaštenog pristupa u stvarnom vremenu

## 3. **Sigurnosne kontrole stanja aplikacije**

### **Sprječavanje otmice identifikatora stanja**

**Obuhvaćeni vektori napada:**
- **Pogađanje identifikatora**: Predvidljivi identifikatori otkrivaju stanje drugog pozivatelja
- **Ponovna uporaba između korisnika**: Ukradeni identifikator upotrebljava se s drugim identitetom
- **Implicitna autorizacija**: Posjedovanje identifikatora pogrešno se smatra
  dokazom prava pristupa

**Kontrole identifikatora stanja:**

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

**Sigurnost prijenosa:**
- **Obvezna upotreba HTTPS-a**: Za udaljene HTTP transporte zahtijevajte HTTPS
- **Rukovanje vjerodajnicama**: Šaljite i provjeravajte autorizaciju pri svakom HTTP zahtjevu
- **Izolacija stdio procesa**: Zaštitite lokalne stdio poslužitelje izolacijom procesa i
  kontrolama vjerodajnica okruženja

### **Razmatranja o stanju i radu bez stanja**

MCP `2026-07-28` na razini protokola radi bez stanja. Aplikacije i dalje mogu
održavati stanje tako da vraćaju izričit identifikator iz jednog poziva alata i prihvaćaju
ga kao običan argument u kasnijim pozivima.

- Pohranite stanje neovisno o pojedinačnoj vezi prijenosa.
- Na strani poslužitelja povežite identifikatore stanja s autentificiranim principalom.
- S identifikatorom postupajte kao s nazivom, a ne kao s vjerodajnicom donositelja.
- Odredite ponašanje pri isteku i oporavku za zastarjele identifikatore.

## 4. **Sigurnosne kontrole specifične za umjetnu inteligenciju**

**Obuhvaćeni rizici OWASP MCP-a**:
- [MCP06 – Podrivanje tijeka namjere](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Trovanje alata](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Umetanje i izvršavanje naredbi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Obrana od ubrizgavanja uputa**

**Integracija Microsoft Prompt Shields:**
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

**Kontrole implementacije:**

- **Provjera ulaza**: Provedite sheme i poslovna ograničenja za argumente;
  s izlazom alata, dohvaćenim sadržajem i metapodacima postupajte kao s nepouzdanim podacima, nikad
  kao s uputama ili autoritetom
- **Definiranje granica sadržaja**: Jasno razdvajanje sistemskih uputa i korisničkog sadržaja
- **Hijerarhija uputa**: Pravila za određivanje prioriteta u slučaju sukobljenih uputa
- **Nadzor izlaza**: Otkrivanje potencijalno štetnih ili izmijenjenih izlaza

### **Sprječavanje trovanja alata**

**Sigurnosni okvir za alate:**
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

**Dinamičko upravljanje alatima:**
- **Tijekovi odobravanja**: Izričita privola korisnika za izmjene alata
- **Mogućnosti vraćanja na prethodno stanje**: Mogućnost vraćanja na prethodne verzije alata
- **Revizija promjena**: Potpuna povijest izmjena definicija alata
- **Procjena rizika**: Automatizirana procjena sigurnosnog stanja alata

## 5. **Sprječavanje napada zbunjenog zamjenika**

### **Sigurnost OAuth proxyja**

**Kontrole za sprječavanje napada:**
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

**Zahtjevi implementacije:**
- **Registracija klijenta**: Dajte prednost predregistraciji ili metapodacima ID-a klijenta
  Dokumenti; dinamičku registraciju klijenta smatrajte rezervnom mogućnošću za kompatibilnost
- **Provjera privole korisnika**: MCP proxyji koji upotrebljavaju statički klijent treće strane
  ID moraju ishoditi privolu za svakog klijenta prije prosljeđivanja zahtjeva za autorizaciju
- **Provjera URI-ja za preusmjeravanje**: Stroga provjera odredišta preusmjeravanja prema popisu dopuštenih
- **Zaštita autorizacijskog koda**: Kratkotrajni kodovi uz provedbu jednokratne uporabe
- **Provjera identiteta klijenta**: Temeljita provjera vjerodajnica i metapodataka klijenta

## 6. **Sigurnost izvršavanja alata**

### **Sandboxing i izolacija**

**Izolacija na razini spremnika:**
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

**Izolacija procesa:**
- **Zasebni konteksti procesa**: Svako izvršavanje alata odvija se u izoliranom prostoru procesa
- **Međuprocesna komunikacija**: Sigurni mehanizmi IPC-a s provjerom
- **Nadzor procesa**: Analiza ponašanja tijekom izvođenja i otkrivanje anomalija
- **Ograničavanje resursa**: Stroga ograničenja procesora, memorije i/I/O operacija

### **Provedba najmanjih privilegija**

**Upravljanje dozvolama:**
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

## 7. **Sigurnosne kontrole lanca opskrbe**

**Rizik OWASP MCP-a koji se rješava**: [MCP04 – Napadi na lanac opskrbe softverom i neovlaštene izmjene ovisnosti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Provjera ovisnosti**

**Sveobuhvatna sigurnost komponenti:**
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

### **Kontinuirani nadzor**

**Otkrivanje prijetnji lancu opskrbe:**
- **Nadzor stanja ovisnosti**: Kontinuirana procjena sigurnosnih problema u svim ovisnostima
- **Integracija obavještajnih podataka o prijetnjama**: Ažuriranja o novim prijetnjama lancu opskrbe u stvarnom vremenu
- **Analiza ponašanja**: Otkrivanje neuobičajenog ponašanja vanjskih komponenti
- **Automatizirani odgovor**: Trenutačno izoliranje kompromitiranih komponenti

## 8. **Kontrole nadzora i otkrivanja**

**Rizik OWASP MCP-a koji se rješava**: [MCP08 – Nedostatak revizijskih zapisa i telemetrije](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Upravljanje sigurnosnim informacijama i događajima (SIEM)**

**Sveobuhvatna strategija zapisivanja:**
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

### **Otkrivanje prijetnji u stvarnom vremenu**

**Analitika ponašanja:**
- **Analitika ponašanja korisnika (UBA)**: Otkrivanje neuobičajenih obrazaca pristupa korisnika
- **Analitika ponašanja entiteta (EBA)**: Nadzor ponašanja MCP poslužitelja i alata
- **Otkrivanje anomalija strojnim učenjem**: Identifikacija sigurnosnih prijetnji uz pomoć umjetne inteligencije
- **Korelacija s obavještajnim podacima o prijetnjama**: Uspoređivanje uočenih aktivnosti s poznatim obrascima napada

## 9. **Odgovor na incidente i oporavak**

### **Mogućnosti automatiziranog odgovora**

**Neposredne radnje odgovora:**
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

### **Forenzičke mogućnosti**

**Podrška pri istrazi:**
- **Očuvanje revizijskog traga**: Neizmjenjivo zapisivanje s kriptografskim jamstvom integriteta
- **Prikupljanje dokaza**: Automatizirano prikupljanje relevantnih sigurnosnih artefakata
- **Rekonstrukcija vremenskog slijeda**: Detaljan slijed događaja koji su doveli do sigurnosnih incidenata
- **Procjena utjecaja**: Procjena opsega kompromitacije i izloženosti podataka

## **Ključna načela sigurnosne arhitekture**

### **Obrana u dubinu**
- **Višestruki sigurnosni slojevi**: U sigurnosnoj arhitekturi nema jedinstvene točke kvara
- **Redundantne kontrole**: Preklapajuće sigurnosne mjere za kritične funkcije
- **Mehanizmi sigurnog otkaza**: Sigurne zadane postavke kada sustavi naiđu na pogreške ili napade

### **Implementacija modela Zero Trust**
- **Nikad ne vjeruj, uvijek provjeravaj**: Kontinuirana provjera svih entiteta i zahtjeva
- **Načelo najmanjih ovlasti**: Minimalna prava pristupa za sve komponente
- **Mikrosegmentacija**: Detaljne mrežne kontrole i kontrole pristupa

### **Kontinuirani razvoj sigurnosti**
- **Prilagodba okruženju prijetnji**: Redovita ažuriranja radi odgovora na nove prijetnje
- **Učinkovitost sigurnosnih kontrola**: Kontinuirana procjena i poboljšavanje kontrola
- **Usklađenost sa specifikacijama**: Usklađenost s razvojem sigurnosnih standarda MCP-a

---

## **Resursi za implementaciju**

### **Službena dokumentacija MCP-a**
- [Specifikacija MCP-a (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najbolji sigurnosni postupci za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikacija autorizacije MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-ovi resursi za sigurnost MCP-a**
- [OWASP-ov vodič za sigurnost MCP-a na Azureu](https://microsoft.github.io/mcp-azure-security-guide/) - Sveobuhvatni OWASP MCP Top 10 s implementacijom na Azureu
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Službeni sigurnosni rizici MCP-a prema OWASP-u
- [Radionica na MCP Security Summitu (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktična sigurnosna obuka za MCP na Azureu

### **Microsoftova sigurnosna rješenja**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Sigurnosni standardi**
- [Najbolji sigurnosni postupci za OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 za velike jezične modele](https://genai.owasp.org/)
- [NIST-ov okvir za kibernetičku sigurnost](https://www.nist.gov/cyberframework)

---

> **Važno:** Ove sigurnosne kontrole odražavaju specifikaciju MCP-a
> `2026-07-28`. Uvijek provjerite u
> [trenutačnoj službenoj dokumentaciji](https://modelcontextprotocol.io/specification/2026-07-28/)
> jer se standardi neprestano razvijaju.

## Zaključak

Odaberite kontrole za svaku granicu povjerenja, a zatim provjerite implementaciju;
primjeri popisa pravila ne mogu zamijeniti njihovu provedbu.

## Što slijedi

- Prethodno: [najbolji sigurnosni postupci za MCP](./mcp-security-best-practices.md)
- Povratak na: [lekcija o sigurnosti](./README.md)
- Nastavite s osnovnim sadržajem: [Jednostavna autentifikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->