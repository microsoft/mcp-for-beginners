# Varnostni nadzorni ukrepi MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Raven:** Napredni referenčni priročnik. **Predvideni čas:** 40 minut, brez časa za nastavitev.

**Predpogoji:** Najprej dokončajte [lekcijo o varnosti](./README.md) in
[referenčni priročnik o najboljših varnostnih praksah](./mcp-security-best-practices.md) .
Ciljna publika **žetona** določa predvideno storitev; **obseg** poimenuje
dovoljeno operacijo. Napredni izrazi [spodaj uporabljeni izrazi](./README.md#terms-for-the-advanced-references)
opredeljujejo izraze OAuth in modela zahtev, uporabljene v nadaljevanju. Bloki YAML so
ponazoritveni pravilniki, ne izvedljiva konfiguracija.

## Cilji učenja

Po branju tega referenčnega priročnika boste znali:

- Povezati zahtevano operacijo z nadzorom avtorizacije, stanja in obravnave vsebine.
- Ugotoviti, kaj posamezen nadzorni ukrep počne in kaj je še treba neodvisno preveriti.

## Uporaba nadzornih ukrepov

Pri prvem pregledu preberite razdelke 1–4: avtorizacija zahtev, žetoni, stanje
in nezaupanja vredna vsebina. Izberite resnično operacijo in zabeležite klicatelja,
vir, zahtevano dovoljenje in kaj se zgodi, ko preverjanje ne uspe.
Razdelki 5–9 obravnavajo dodatne ukrepe za posrednike, izolacijo, dobavno verigo in delovanje
v kompleksnejših sistemih.

**Preverjanje:** Klicatelj ima veljaven žeton in identifikator, ki pripada drugemu uporabniku.
Ali lahko strežnik vrne podatke tega uporabnika? Ne. Preveriti mora, ali je overjeni
klicatelj pooblaščen za uporabo tega identifikatorja; nepredvidljiv identifikator ni dokaz
lastništva. Ponazoritvenega YAML-a ne kopirajte v produkcijsko konfiguracijo.

> **Trenutni standard:** Ta dokument odraža
> [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> in uradne
> [najboljše varnostne prakse MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Uporabite [trenutne zahteve za avtorizacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in kontrolni seznam modula za [model zahtev in OAuth](./README.md#secure-the-current-request-model)
skupaj s temi nadzornimi ukrepi. Izvedljivi [primer avtorizacije](./samples/cimd-dcr-auth/README.md)
uporablja SDK 2.4.0 samo z novejšim streženjem HTTP.

## Meje zahtev

Vsako zahtevo POST avtorizirajte posebej. Zahtevajte rezervirana polja posamezne `_meta`
zahteve in ujemajoče se `MCP-Protocol-Version`, `Mcp-Method`ter veljavne
`Mcp-Name` glave. Preverite `Host` in prisotno `Origin`, tudi za
posrednikom; glavam za posredovanje zaupajte samo prek izrecno zaupanja vrednega posrednika.
Ni vzpostavitvenega rokovanja, ID-ja seje, končne točke dogodkov GET ali
podelitve dovoljenj za celotno sejo v MCP `2026-07-28`.

Za zmogljivosti uporabite `server/discover` . Rezultate, odvisne od klicatelja, predpomnite kot
zasebne (`cacheScope: "private"`); `ttlMs` je namig o svežini, ne dovoljenje
za obid avtorizacije. Rezultati uporabljajo `resultType`; ponovni poskusi MRTR prenašajo
`inputResponses` in neprosojni `requestState` ter zahtevajo enaka preverjanja avtorizacije
kot prvotni klic. Občutljivo stanje zaščitite pred nedovoljenimi spremembami,
ponovno uporabo med uporabniki, potekom veljavnosti in ponovitvijo.

Protokol Model Context (MCP) je znatno dozorel in prinaša izboljšane varnostne ukrepe za tradicionalne varnostne grožnje programske opreme ter grožnje, specifične za UI. Ta dokument predstavlja celovite varnostne ukrepe za varne izvedbe MCP, usklajene z okvirom OWASP MCP Top 10.

## 🏔️ Praktično varnostno usposabljanje

Za praktične izkušnje z izvajanjem varnosti priporočamo **[delavnico MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — celovito vodeno odpravo za zaščito strežnikov MCP v Azure z metodologijo »ranljivo → izkoriščanje → odprava → preverjanje«.

Vsi varnostni ukrepi v tem dokumentu so usklajeni z **[vodnikom OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , ki vsebuje referenčne arhitekture in navodila za izvedbo v Azure za tveganja OWASP MCP Top 10.

## **OBVEZNE varnostne zahteve**

### **Ključne prepovedi iz specifikacije MCP:**

> **PREPOVEDANO**: Strežniki MCP **NE SMEJO** sprejeti žetonov, ki niso bili izrecno izdani za strežnik MCP
>
> **PREPOVEDANO**: Strežniki MCP **NE SMEJO** obravnavati posedovanja identifikatorja stanja kot avtentikacijo
>
> **OBVEZNO**: Strežniki MCP, ki izvajajo avtorizacijo, **MORAJO** preveriti VSE dohodne zahteve
>
> **OBVEZNO**: Strežniki posredniki MCP, ki uporabljajo statični ID odjemalca tretje osebe,
> **MORAJO** pridobiti soglasje za vsakega odjemalca MCP pred posredovanjem avtorizacije

---

## 1. **Nadzorni ukrepi za avtentikacijo in avtorizacijo**

### **Vključitev zunanjega ponudnika identitete**

**Specifikacija MCP `2026-07-28`** omogoča strežnikom MCP, da avtentikacijo
prepustijo zunanjim ponudnikom identitete. Avtorizacija za prenose HTTP
se preverja pri vsaki zahtevi; lokalni strežniki stdio pridobijo poverilnice
iz svojega okolja.

**Obravnavano tveganje OWASP MCP**: [MCP07 – nezadostna avtentikacija in avtorizacija](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Varnostne prednosti:**
1. **Zmanjšanje tveganj pri lastni izvedbi avtentikacije**: Izognete se lastni izvedbi ponudnika identitete; strežnik mora še vedno preverjati žetone in uveljavljati dovoljenja
2. **Varnost na ravni podjetja**: Uporaba uveljavljenih ponudnikov identitete, kot je Microsoft Entra ID, z naprednimi varnostnimi funkcijami
3. **Centralizirano upravljanje identitet**: Poenostavitev upravljanja življenjskega cikla uporabnikov, nadzora dostopa in revizij skladnosti
4. **Večfaktorska avtentikacija**: Prevzem zmogljivosti MFA od ponudnikov identitete za podjetja
5. **Pravilniki pogojnega dostopa**: Prednosti nadzora dostopa na podlagi tveganja in prilagodljive avtentikacije

**Zahteve za izvedbo:**
- **Registracija odjemalca**: Dajte prednost dokumentom z metapodatki ID-ja odjemalca ali
  predhodni registraciji; zastarelo dinamično registracijo odjemalcev uporabite samo zaradi
  združljivosti
- **Preverjanje ciljne publike žetona**: Preverite, ali so bili vsi žetoni izrecno izdani za strežnik MCP
- **Preverjanje izdajatelja**: Preverite, ali se izdajatelj žetona ujema s pričakovanim ponudnikom identitete
- **Preverjanje podpisa**: Kriptografsko preverjanje celovitosti žetona
- **Uveljavljanje poteka veljavnosti**: Strogo uveljavljanje omejitev življenjske dobe žetona
- **Preverjanje obsega**: Preverite, ali žetoni vsebujejo ustrezna dovoljenja za zahtevane operacije
- **Odkrivanje**: Objavite metapodatke zaščitenega vira RFC 9728 in navedite njegov
  URL v `WWW-Authenticate`; metapodatke avtorizacijskega strežnika odkrijte iz
  vira, ne iz nepreverjenega žetona
- **Tok avtorizacijske kode**: Zahtevajte PKCE **S256**, točne URI-je za preusmeritev in
  RFC 8707 `resource` v zahtevah za avtorizacijo in žeton
- **Izdajatelj odziva**: Prisotni RFC 9207 primerjajte `iss` natančno z izdajateljem
  zabeleženim pred preusmeritvijo, tudi če ni bil oglaševan; če je strežnik podporo oglaševal, odsotnost zavrnite
  pred zamenjavo kode
- **Vezava poverilnic**: Registracije in žetone shranjujte po ključu izdajatelja;
  ob zamenjavi avtorizacijskega strežnika pridobite novo registracijo
- **Pridobivanje metapodatkov**: Uveljavite CIMD/dovoljene sezname odhodnih zahtev OAuth in preverjanje razrešenih naslovov
  ter ponovno preverjanje preusmeritev in časovne/omejitve za preprečevanje SSRF

### **Varnost avtorizacijske logike**

**Ključni nadzorni ukrepi:**
- **Celovite revizije avtorizacije**: Redni varnostni pregledi vseh točk odločanja o avtorizaciji
- **Varne privzete nastavitve**: Zavrnite dostop, kadar avtorizacijska logika ne more sprejeti dokončne odločitve
- **Meje dovoljenj**: Jasna ločitev različnih ravni privilegijev in dostopa do virov
- **Revizijsko beleženje**: Celovito beleženje vseh odločitev o avtorizaciji za varnostni nadzor
- **Redni pregledi dostopa**: Redno preverjanje uporabniških dovoljenj in dodeljenih privilegijev

## 2. **Varnost žetonov in preprečevanje posredovanja žetonov**

**Obravnavano tveganje OWASP MCP**: [MCP01 – napačno upravljanje žetonov in razkritje skrivnosti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Preprečevanje posredovanja žetonov**

**Posredovanje žetonov je izrecno prepovedano** v specifikaciji avtorizacije MCP zaradi kritičnih varnostnih tveganj:

**Obravnavana varnostna tveganja:**
- **Obid nadzornih ukrepov**: Obide bistvene varnostne ukrepe, kot so omejevanje hitrosti, preverjanje zahtev in nadzor prometa
- **Tveganje za sledljivost odgovornosti**: Lahko prikrije, kateri odjemalec in posrednik sta izvedla dejanje, kar oteži revizijo in preiskavo incidentov
- **Izločanje podatkov prek posrednika**: Zlonamernim akterjem omogoča uporabo strežnikov kot posrednikov za nepooblaščen dostop do podatkov
- **Kršitve meja zaupanja**: Poruši predpostavke nadaljnjih storitev o izvoru žetonov
- **Bočno premikanje**: Kompromitirani žetoni v več storitvah omogočajo širjenje napada

**Nadzorni ukrepi za izvedbo:**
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

### **Vzorci varnega upravljanja žetonov**

**Najboljše prakse:**
- **Kratkoživi žetoni**: Zmanjšajte čas izpostavljenosti s pogostim menjavanjem žetonov
- **Izdaja tik pred uporabo**: Žetone izdajte samo, ko so potrebni za določene operacije
- **Varno shranjevanje**: Uporabljajte strojne varnostne module (HSM-i) ali varne trezorje ključev
- **Vezava žetonov**: Preverite ciljno publiko in izdajatelja žetona za predvideni vir
  MCP, odjemalca in operacijo
- **Nadzor in opozarjanje**: Zaznavanje zlorabe žetonov ali vzorcev nepooblaščenega dostopa v realnem času

## 3. **Nadzorni ukrepi za varnost stanja aplikacije**

### **Preprečevanje ugrabitve identifikatorjev stanja**

**Obravnavani načini napada:**
- **Ugibanje identifikatorja**: Predvidljivi identifikatorji razkrijejo stanje drugega klicatelja
- **Ponovna uporaba med uporabniki**: Ukradeni identifikator se uporabi z drugo identiteto
- **Implicitna avtorizacija**: Posedovanje identifikatorja se napačno obravnava kot
  dokaz dostopa

**Nadzorni ukrepi za identifikatorje stanja:**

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

**Varnost prenosa:**
- **Zahteva po HTTPS**: Za oddaljene prenose HTTP zahtevajte HTTPS
- **Ravnanje s poverilnicami**: Avtorizacijo pošljite in preverite pri vsaki zahtevi HTTP
- **Izolacija stdio**: Zaščitite lokalne strežnike stdio z izolacijo procesov in
  nadzorom poverilnic okolja

### **Premisleki glede stanja in brezstanjskosti**

MCP `2026-07-28` je na ravni protokola brezstanjsk. Aplikacije lahko kljub temu
ohranjajo stanje tako, da vrnejo izrecen identifikator iz enega klica orodja in ga
pri poznejših klicih sprejmejo kot običajen argument.

- Stanje shranjujte neodvisno od posamezne povezave prenosa.
- Identifikatorje stanja na strani strežnika povežite z overjenim principalom.
- Identifikator obravnavajte kot ime, ne kot poverilnico prinašalca.
- Določite potek veljavnosti in obnovitev zastarelih identifikatorjev.

## 4. **Varnostni ukrepi, specifični za UI**

**Obravnavana tveganja OWASP MCP**:
- [MCP06 – spodkopavanje toka namere](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – zastrupitev orodij](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – vbrizgavanje in izvajanje ukazov](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Zaščita pred vbrizgavanjem pozivov**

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

**Nadzorni ukrepi za izvedbo:**

- **Preverjanje vhodnih podatkov**: Uveljavite sheme in poslovne omejitve za argumente;
  izhod orodij, pridobljeno vsebino in metapodatke obravnavajte kot nezaupanja vredne podatke, nikoli
  kot navodila ali avtoriteto
- **Določitev meja vsebine**: Jasna ločitev sistemskih navodil od uporabniške vsebine
- **Hierarhija navodil**: Ustrezna pravila prednosti za nasprotujoča si navodila
- **Nadzor izhoda**: Zaznavanje morebitnih škodljivih ali prirejenih izhodov

### **Preprečevanje zastrupitve orodij**

**Varnostni okvir orodij:**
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

**Dinamično upravljanje orodij:**
- **Poteki odobritve**: Izrecno soglasje uporabnika za spremembe orodij
- **Možnost povrnitve**: Možnost vrnitve na prejšnje različice orodij
- **Revizija sprememb**: Celotna zgodovina sprememb definicij orodij
- **Ocena tveganja**: Samodejno vrednotenje varnostnega stanja orodij

## 5. **Preprečevanje napadov z zmedenim namestnikom**

### **Varnost posrednika OAuth**

**Nadzorni ukrepi za preprečevanje napadov:**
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

**Zahteve za izvedbo:**
- **Registracija odjemalca**: Dajte prednost predhodni registraciji ali metapodatkom ID-ja odjemalca
  ; dinamično registracijo odjemalcev obravnavajte kot rezervno možnost zaradi združljivosti
- **Preverjanje soglasja uporabnika**: Posredniki MCP, ki uporabljajo statični ID odjemalca tretje osebe,
  morajo pridobiti soglasje za vsakega odjemalca pred posredovanjem avtorizacije
- **Preverjanje URI-ja za preusmeritev**: Strogo preverjanje ciljnih naslovov s seznama dovoljenih
- **Zaščita avtorizacijske kode**: Kratkožive kode z uveljavljanjem enkratne uporabe
- **Preverjanje identitete odjemalca**: Zanesljivo preverjanje poverilnic in metapodatkov odjemalca

## 6. **Varnost izvajanja orodij**

### **Peskovnik in izolacija**

**Izolacija na podlagi vsebnikov:**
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

**Izolacija procesov:**
- **Ločeni procesni konteksti**: Vsaka izvedba orodja v izoliranem procesnem prostoru
- **Medprocesna komunikacija**: Varni mehanizmi IPC s preverjanjem
- **Nadzor procesov**: Analiza izvajanja in zaznavanje anomalij
- **Omejevanje virov**: Trde omejitve za CPE, pomnilnik in/V/I operacije

### **Uveljavljanje najmanjših privilegijev**

**Upravljanje dovoljenj:**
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

## 7. **Nadzorni ukrepi za varnost dobavne verige**

**Obravnavano tveganje OWASP MCP**: [MCP04 – napadi na dobavno verigo programske opreme in spreminjanje odvisnosti](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Preverjanje odvisnosti**

**Celovita varnost komponent:**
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

### **Nenehno spremljanje**

**Zaznavanje groženj v dobavni verigi:**
- **Spremljanje stanja odvisnosti**: Nenehno ocenjevanje vseh odvisnosti glede varnostnih težav
- **Vključitev obveščevalnih podatkov o grožnjah**: Sprotne posodobitve o nastajajočih grožnjah v dobavni verigi
- **Vedenjska analiza**: Zaznavanje neobičajnega vedenja zunanjih komponent
- **Samodejni odziv**: Takojšnja omejitev ogroženih komponent

## 8. **Nadzorni ukrepi za spremljanje in zaznavanje**

**Obravnavano tveganje OWASP MCP**: [MCP08 – pomanjkanje revizije in telemetrije](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Informacije o varnosti in upravljanje dogodkov (SIEM)**

**Celovita strategija beleženja:**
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

### **Zaznavanje groženj v realnem času**

**Vedenjska analitika:**
- **Analitika vedenja uporabnikov (UBA)**: Zaznavanje neobičajnih vzorcev dostopa uporabnikov
- **Analitika vedenja entitet (EBA)**: Spremljanje vedenja strežnika MCP in orodij
- **Zaznavanje anomalij s strojnim učenjem**: Prepoznavanje varnostnih groženj z umetno inteligenco
- **Povezovanje z obveščevalnimi podatki o grožnjah**: Primerjava opaženih dejavnosti z znanimi vzorci napadov

## 9. **Odzivanje na incidente in obnovitev**

### **Zmogljivosti avtomatiziranega odzivanja**

**Takojšnji odzivni ukrepi:**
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

### **Forenzične zmogljivosti**

**Podpora pri preiskavah:**
- **Ohranjanje revizijske sledi**: Nespremenljivo beleženje s kriptografsko celovitostjo
- **Zbiranje dokazov**: Samodejno zbiranje ustreznih varnostnih artefaktov
- **Rekonstrukcija časovnice**: Podrobno zaporedje dogodkov, ki so privedli do varnostnih incidentov
- **Ocena vpliva**: Ocena obsega vdora in izpostavljenosti podatkov

## **Ključna načela varnostne arhitekture**

### **Večplastna obramba**
- **Več varnostnih plasti**: Varnostna arhitektura nima ene same točke odpovedi
- **Redundantni kontrolniki**: Prekrivajoči se varnostni ukrepi za kritične funkcije
- **Mehanizmi za varno odpoved**: Varne privzete nastavitve ob napakah ali napadih na sisteme

### **Uvedba ničelnega zaupanja**
- **Nikoli ne zaupaj, vedno preveri**: Nenehno preverjanje vseh entitet in zahtev
- **Načelo najmanjših pravic**: Minimalne pravice dostopa za vse komponente
- **Mikrosegmentacija**: Podrobni omrežni kontrolniki in kontrolniki dostopa

### **Nenehno izboljševanje varnosti**
- **Prilagajanje spreminjajočemu se okolju groženj**: Redne posodobitve za obravnavo novih groženj
- **Učinkovitost varnostnih kontrolnikov**: Nenehno vrednotenje in izboljševanje kontrolnikov
- **Skladnost s specifikacijami**: Usklajenost z razvijajočimi se varnostnimi standardi MCP

---

## **Viri za implementacijo**

### **Uradna dokumentacija MCP**
- [Specifikacija MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najboljše varnostne prakse MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikacija avtorizacije MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Varnostni viri OWASP za MCP**
- [Varnostni vodnik OWASP za MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Celoviti OWASP MCP Top 10 z navodili za implementacijo v Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Uradna varnostna tveganja MCP po OWASP
- [Delavnica varnostnega vrha MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktično varnostno usposabljanje za MCP v Azure

### **Microsoftove varnostne rešitve**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Varnostni standardi**
- [Najboljše varnostne prakse za OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 za velike jezikovne modele](https://genai.owasp.org/)
- [Okvir za kibernetsko varnost NIST](https://www.nist.gov/cyberframework)

---

> **Pomembno:** Ti varnostni kontrolniki odražajo specifikacijo MCP
> `2026-07-28`. Vedno preverite glede na
> [trenutno uradno dokumentacijo](https://modelcontextprotocol.io/specification/2026-07-28/)
> saj se standardi še naprej razvijajo.

## Ključna ugotovitev

Izberite kontrolnike za vsako mejo zaupanja, nato pa preverite implementacijo;
seznami pravil v primeru niso nadomestilo za njihovo uveljavljanje.

## Kaj sledi

- Prejšnje: [najboljše varnostne prakse MCP](./mcp-security-best-practices.md)
- Vrnitev na: [Varnostna lekcija](./README.md)
- Nadaljujte osrednjo pot: [Preprosta avtentikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->