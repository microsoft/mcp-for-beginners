# MCP saugumo kontrolės priemonės

Ši pamoka skirta [MCP specifikacijai 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lygis:** Išsami informacinė medžiaga. **Numatoma trukmė:** 40 minučių, neskaičiuojant pasiruošimo.

**Būtinos žinios:** Pirmiausia išnagrinėkite [saugumo pamoką](./README.md) ir
[saugumo geriausios praktikos informacinę medžiagą](./mcp-security-best-practices.md) .
Prieigos raktas **auditorija** nurodo paslaugą, kuriai jis skirtas; **apimtis** įvardija
leidžiamą operaciją. Toliau pateiktuose [išplėstiniuose terminuose](./README.md#terms-for-the-advanced-references)
apibrėžiami toliau vartojami OAuth ir užklausų modelio terminai. YAML blokai yra
iliustracinės strategijos, o ne vykdoma konfigūracija.

## Mokymosi tikslai

Perskaitę šią informacinę medžiagą galėsite:

- Susieti prašomą operaciją su autorizavimo, būsenos ir turinio tvarkymo kontrolės priemonėmis.
- Nustatyti, ką daro kontrolės priemonė ir ką dar reikia nepriklausomai patikrinti.

## Kontrolės priemonių naudojimas

Pirmą kartą peržiūrėdami, perskaitykite 1–4 skyrius: užklausų autorizavimą, prieigos raktus, būseną
ir nepatikimą turinį. Pasirinkite realią operaciją ir užfiksuokite iškvietėją,
išteklių, reikiamą leidimą ir tai, kas nutinka nepavykus patikrai.
5–9 skyriuose aptariamos papildomos tarpinio serverio, izoliavimo, tiekimo grandinės ir operacijų
kontrolės priemonės, skirtos sudėtingesnėms sistemoms.

**Patikrinkite:** Iškvietėjas turi galiojantį prieigos raktą ir kitam naudotojui priklausančią nuorodą.
Ar serveris gali grąžinti to naudotojo duomenis? Ne. Jis privalo patikrinti, ar autentifikuotas
iškvietėjas turi teisę naudoti tą nuorodą; neįmanoma atspėti nuorodos, bet tai neįrodo
nuosavybės. Nekopijuokite iliustracinio YAML į gamybinę konfigūraciją.

> **Dabartinis standartas:** Šis dokumentas parengtas pagal
> [MCP specifikaciją 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ir oficialią
> [MCP saugumo geriausios praktikos medžiagą](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Kartu su šiomis kontrolės priemonėmis naudokite [dabartinius autorizavimo reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir modulio [užklausų modelio bei OAuth kontrolinį sąrašą](./README.md#secure-the-current-request-model)
Vykdomame [autorizavimo pavyzdyje](./samples/cimd-dcr-auth/README.md)
naudojamas SDK 2.4.0 ir tik šiuolaikinis HTTP serveris.

## Užklausų ribos

Kiekvieną POST užklausą autorizuokite atskirai. Reikalaukite rezervuotų kiekvienos užklausos `_meta`
lauko ir atitinkamų `MCP-Protocol-Version`, `Mcp-Method`reikšmių, taip pat, kai taikoma,
`Mcp-Name` antraščių. Patikrinkite `Host` ir tai, kad yra `Origin`reikšmė, taip pat ir už
tarpinio serverio; persiųstomis antraštėmis pasitikėkite tik iš aiškiai patikimo tarpinio serverio.
MCP nėra inicializavimo paspaudimo, seanso ID, GET įvykių galinio punkto ar
visam seansui suteikiamo leidimo `2026-07-28`.

Naudokite `server/discover` galimybėms. Talpykloje saugomus rezultatus, priklausančius nuo iškvietėjo, laikykite
privačius (`cacheScope: "private"`); `ttlMs` yra naujumo gairė, o ne leidimas
apeiti autorizavimą. Rezultatuose naudojamas `resultType`; MRTR pakartotinėse užklausose yra
`inputResponses` ir nepermatomas `requestState` reikšmes, todėl joms taikomos tokios pačios autorizavimo
patikros kaip pradinei iškvietai. Apsaugokite jautrią būseną nuo klastojimo,
pakartotinio naudojimo tarp naudotojų, galiojimo pabaigos ir pakartojimo atakų.

Model Context Protocol (MCP) gerokai subrendo, o jo patobulintos saugumo kontrolės priemonės padeda kovoti tiek su tradicinėmis programinės įrangos, tiek su dirbtiniam intelektui būdingomis grėsmėmis. Šiame dokumente pateikiamos išsamios saugaus MCP diegimo kontrolės priemonės, suderintos su OWASP MCP Top 10 sistema.

## 🏔️ Praktiniai saugumo mokymai

Norėdami įgyti praktinės patirties diegiant saugumo priemones, rekomenduojame **[MCP Security Summit praktinį seminarą („Sherpa“)](https://azure-samples.github.io/sherpa/)** – išsamią, vedamą kelionę, kurioje mokoma apsaugoti MCP serverius Azure aplinkoje taikant metodiką „pažeidžiamas → išnaudojamas → sutaisomas → patvirtinamas“.

Visos šiame dokumente pateiktos saugumo kontrolės priemonės atitinka **[OWASP MCP Azure saugumo vadovą](https://microsoft.github.io/mcp-azure-security-guide/)**, , kuriame pateikiamos etaloninės architektūros ir konkrečios Azure diegimo gairės, padedančios valdyti OWASP MCP Top 10 rizikas.

## **PRIVALOMI saugumo reikalavimai**

### **Esminiai MCP specifikacijos draudimai:**

> **DRAUDŽIAMA**: MCP serveriams **NEGALIMA** priimti jokių prieigos raktų, kurie nebuvo aiškiai išduoti MCP serveriui
>
> **DRAUDŽIAMA**: MCP serveriams **NEGALIMA** laikyti būsenos nuorodos turėjimo autentifikavimu
>
> **PRIVALOMA**: MCP serveriai, kuriuose įdiegtas autorizavimas, **PRIVALO** patikrinti VISAS gaunamas užklausas
>
> **PRIVALOMA**: MCP tarpiniai serveriai, naudojantys statinį trečiosios šalies kliento ID,
> **PRIVALO** gauti kiekvieno MCP kliento sutikimą prieš persiųsdami autorizavimo užklausą

---

## 1. **Autentifikavimo ir autorizavimo kontrolės priemonės**

### **Išorinio tapatybės teikėjo integravimas**

**MCP specifikacija `2026-07-28`** leidžia MCP serveriams perduoti
autentifikavimą išoriniams tapatybės teikėjams. HTTP
transportų autorizavimas vertinamas kiekvienai užklausai atskirai; vietiniai stdio serveriai prisijungimo duomenis gauna
iš savo aplinkos.

**OWASP MCP rizika, kuriai taikoma kontrolė**: [MCP07 – nepakankamas autentifikavimas ir autorizavimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Saugumo privalumai:**
1. **Mažesnė pasirinktinių autentifikavimo sprendimų rizika**: Nereikia patiems diegti tapatybės teikėjo; serveris vis tiek privalo tikrinti prieigos raktus ir užtikrinti leidimų laikymąsi
2. **Įmonės lygio saugumas**: Naudojamasi patikimais tapatybės teikėjais, pavyzdžiui, Microsoft Entra ID, su pažangiomis saugumo funkcijomis
3. **Centralizuotas tapatybių valdymas**: Supaprastinamas naudotojų gyvavimo ciklo valdymas, prieigos kontrolė ir atitikties auditas
4. **Daugiafaktorinis autentifikavimas**: Paveldimos įmonės tapatybės teikėjų MFA galimybės
5. **Sąlyginės prieigos strategijos**: Pasinaudojama rizika pagrįsta prieigos kontrole ir adaptyviu autentifikavimu

**Diegimo reikalavimai:**
- **Kliento registracija**: Pirmenybę teikite kliento ID metaduomenų dokumentams arba
  išankstinei registracijai; pasenusią dinaminę kliento registraciją naudokite tik
  suderinamumui užtikrinti
- **Prieigos rakto auditorijos tikrinimas**: Patikrinkite, ar visi prieigos raktai aiškiai išduoti MCP serveriui
- **Išdavėjo tikrinimas**: Patikrinkite, ar prieigos rakto išdavėjas sutampa su numatytu tapatybės teikėju
- **Parašo tikrinimas**: Kriptografiškai patikrinkite prieigos rakto vientisumą
- **Galiojimo pabaigos užtikrinimas**: Griežtai užtikrinkite prieigos raktų galiojimo trukmės ribojimą
- **Apimties tikrinimas**: Įsitikinkite, kad prieigos raktuose yra prašomoms operacijoms tinkami leidimai
- **Aptikimas**: Paskelbkite RFC 9728 apsaugoto ištekliaus metaduomenis ir nurodykite jo
  URL adresą lauke `WWW-Authenticate`; autorizavimo serverio metaduomenis aptikite pagal
  išteklių, o ne pagal nepatikrintą prieigos raktą
- **Autorizavimo kodo srautas**: Reikalaukite PKCE **S256**, tikslių peradresavimo URI adresų ir
  RFC 8707 `resource` tiek autorizavimo, tiek prieigos rakto užklausose
- **Atsakymo išdavėjas**: Jei pateiktas, tiksliai palyginkite RFC 9207 `iss` su išdavėju
  užfiksuotu prieš peradresavimą, net jei apie jį nepranešta; jei serveris paskelbė palaikymą, bet išdavėjo nėra,
  atmeskite užklausą prieš iškeisdami kodą
- **Prisijungimo duomenų susiejimas**: Registracijas ir prieigos raktus saugokite pagal išdavėją;
  keičiant autorizavimo serverius, gaukite naują registraciją
- **Metaduomenų gavimas**: Užtikrinkite CIMD/OAuth išeinančių užklausų leidžiamųjų sąrašus, išspręstų adresų
  tikrinimą, pakartotinį tikrinimą po peradresavimo ir dydžio/bei laiko apribojimus, kad išvengtumėte SSRF

### **Autorizavimo logikos saugumas**

**Esminės kontrolės priemonės:**
- **Išsamūs autorizavimo auditai**: Reguliarios visų autorizavimo sprendimų taškų saugumo peržiūros
- **Saugiosios numatytosios reikšmės**: Nesuteikite prieigos, kai autorizavimo logika negali priimti galutinio sprendimo
- **Leidimų ribos**: Aiškus skirtingų privilegijų lygių ir prieigos prie išteklių atskyrimas
- **Audito žurnalai**: Visų autorizavimo sprendimų registravimas saugumo stebėsenai
- **Reguliarios prieigos peržiūros**: Periodinis naudotojų leidimų ir priskirtų privilegijų tikrinimas

## 2. **Prieigos raktų saugumas ir apsauga nuo jų persiuntimo**

**OWASP MCP rizika, kuriai taikoma kontrolė**: [MCP01 – netinkamas prieigos raktų valdymas ir slaptų duomenų atskleidimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prieigos raktų persiuntimo prevencija**

**Prieigos raktų persiuntimas yra aiškiai draudžiamas** MCP autorizavimo specifikacijoje dėl kritinių saugumo rizikų:

**Valdomos saugumo rizikos:**
- **Kontrolės priemonių apėjimas**: Apeinamos esminės kontrolės priemonės, pavyzdžiui, užklausų dažnio ribojimas, užklausų tikrinimas ir srauto stebėsena
- **Atskaitomybės rizika**: Gali būti neaišku, kuris klientas ir tarpininkas atliko veiksmą, todėl sunkėja auditas ir incidentų tyrimas
- **Duomenų išfiltravimas per tarpinį serverį**: Piktybiniai veikėjai gali naudoti serverius kaip tarpinius serverius neteisėtai prieigai prie duomenų
- **Pasitikėjimo ribų pažeidimai**: Pažeidžiamos paskesnių paslaugų prielaidos apie prieigos raktų kilmę
- **Šoninis judėjimas**: Pažeisti prieigos raktai keliose paslaugose leidžia išplėsti ataką

**Diegimo kontrolės priemonės:**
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

### **Saugaus prieigos raktų valdymo modeliai**

**Geriausios praktikos:**
- **Trumpalaikiai prieigos raktai**: Sumažinkite atskleidimo laikotarpį dažnai keisdami prieigos raktus
- **Išdavimas tik tada, kai reikia**: Išduokite prieigos raktus tik tada, kai jų reikia konkrečioms operacijoms
- **Saugus saugojimas**: Naudokite aparatinės įrangos saugos modulius (HSM) arba saugias raktų saugyklas
- **Prieigos rakto susiejimas**: Patikrinkite prieigos rakto auditoriją ir išdavėją numatytam MCP
  ištekliui, klientui ir operacijai
- **Stebėsena ir įspėjimai**: Nedelsdami aptikite netinkamą prieigos raktų naudojimą ar neteisėtos prieigos modelius

## 3. **Programos būsenos saugumo kontrolės priemonės**

### **Apsauga nuo būsenos nuorodų užgrobimo**

**Nagrinėjami atakų vektoriai:**
- **Nuorodų spėjimas**: Nuspėjami identifikatoriai atskleidžia kito iškvietėjo būseną
- **Pakartotinis naudojimas tarp naudotojų**: Pavogta nuoroda naudojama su kita tapatybe
- **Numanomas autorizavimas**: Nuorodos turėjimas klaidingai laikomas
  prieigos įrodymu

**Būsenos nuorodų kontrolės priemonės:**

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

**Transporto saugumas:**
- **HTTPS užtikrinimas**: Nuotoliniams HTTP transportams reikalaukite HTTPS
- **Prisijungimo duomenų tvarkymas**: Siųskite ir tikrinkite autorizavimo duomenis kiekvienoje HTTP užklausoje
- **stdio izoliavimas**: Apsaugokite vietinius stdio serverius izoliuodami procesus ir
  kontroliuodami aplinkos prisijungimo duomenis

### **Būsenos ir būsenos neturėjimo aspektai**

MCP `2026-07-28` protokolo lygmeniu yra būsenos neturintis. Vis dėlto programos gali
išlaikyti būseną: vieno įrankio iškvietimo metu grąžinti aiškią nuorodą, o vėlesnių iškvietimų metu
ją priimti kaip įprastą argumentą.

- Saugokite būseną nepriklausomai nuo konkretaus transporto ryšio.
- Susiekite būsenos nuorodas serverio pusėje su autentifikuotu subjektu.
- Laikykite nuorodą pavadinimu, o ne turėtojo kredencialu.
- Apibrėžkite nebegaliojančių nuorodų galiojimo pabaigos ir atkūrimo elgseną.

## 4. **Dirbtiniam intelektui skirtos saugumo kontrolės priemonės**

**OWASP MCP rizikos, kurioms taikoma kontrolė**:
- [MCP06 – tikslo srauto iškraipymas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – įrankių užnuodijimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – komandų įterpimas ir vykdymas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Apsauga nuo raginimų įterpimo**

**Microsoft Prompt Shields integravimas:**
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

**Diegimo kontrolės priemonės:**

- **Įvesties tikrinimas**: Užtikrinkite argumentų schemų ir verslo taisyklių laikymąsi;
  įrankių išvestį, gautą turinį ir metaduomenis laikykite nepatikimais duomenimis, niekada
  ne instrukcijomis ar autoritetingais nurodymais
- **Turinio ribų apibrėžimas**: Aiškiai atskirkite sistemos instrukcijas nuo naudotojo turinio
- **Instrukcijų hierarchija**: Nustatykite tinkamas prieštaraujančių instrukcijų pirmumo taisykles
- **Išvesties stebėsena**: Aptikite galimai žalingą ar manipuliuotą išvestį

### **Įrankių užnuodijimo prevencija**

**Įrankių saugumo sistema:**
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

**Dinaminis įrankių valdymas:**
- **Patvirtinimo darbo eigos**: Aiškus naudotojo sutikimas keisti įrankius
- **Grąžinimo galimybės**: Galimybė grįžti prie ankstesnių įrankių versijų
- **Pakeitimų auditas**: Išsami įrankių apibrėžčių pakeitimų istorija
- **Rizikos vertinimas**: Automatinis įrankių saugumo būklės vertinimas

## 5. **Supainioto įgaliotinio atakų prevencija**

### **OAuth tarpinio serverio saugumas**

**Atakų prevencijos kontrolės priemonės:**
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

**Diegimo reikalavimai:**
- **Kliento registracija**: Pirmenybę teikite išankstinei registracijai arba kliento ID metaduomenų
  dokumentams; dinaminę kliento registraciją laikykite atsarginiu suderinamumo sprendimu
- **Naudotojo sutikimo tikrinimas**: MCP tarpiniai serveriai, naudojantys statinį trečiosios šalies kliento
  ID, prieš persiųsdami autorizavimo užklausą, privalo gauti kiekvieno kliento sutikimą
- **Peradresavimo URI tikrinimas**: Griežtai tikrinkite peradresavimo paskirties vietas pagal leidžiamųjų sąrašą
- **Autorizavimo kodo apsauga**: Trumpalaikiai kodai, kuriuos galima panaudoti tik vieną kartą
- **Kliento tapatybės tikrinimas**: Patikimai tikrinkite kliento kredencialus ir metaduomenis

## 6. **Įrankių vykdymo saugumas**

### **Smėliadėžės ir izoliavimas**

**Izoliavimas naudojant konteinerius:**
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

**Procesų izoliavimas:**
- **Atskiri procesų kontekstai**: Kiekvienas įrankio vykdymas atskiroje izoliuoto proceso aplinkoje
- **Tarpusavio procesų ryšys**: Saugūs IPC mechanizmai ir jų tikrinimas
- **Procesų stebėsena**: Vykdymo metu atliekama elgsenos analizė ir anomalijų aptikimas
- **Išteklių apribojimai**: Griežti procesoriaus, atminties ir I/O operacijų apribojimai

### **Mažiausių privilegijų įgyvendinimas**

**Leidimų valdymas:**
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

## 7. **Tiekimo grandinės saugumo kontrolės priemonės**

**OWASP MCP rizika, kuriai taikoma kontrolė**: [MCP04 – programinės įrangos tiekimo grandinės atakos ir priklausomybių klastojimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Priklausomybių tikrinimas**

**Išsamus komponentų saugumas:**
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

### **Nuolatinė stebėsena**

**Tiekimo grandinės grėsmių aptikimas:**
- **Priklausomybių būklės stebėsena**: Nuolat vertinkite visų priklausomybių saugumo problemas
- **Grėsmių žvalgybos integravimas**: Naujausia informacija apie kylančias tiekimo grandinės grėsmes realiuoju laiku
- **Elgsenos analizė**: Aptikite neįprastą išorinių komponentų elgseną
- **Automatinis reagavimas**: Nedelsdami izoliuokite pažeistus komponentus

## 8. **Stebėsenos ir aptikimo kontrolės priemonės**

**OWASP MCP rizika, kuriai taikoma kontrolė**: [MCP08 – audito ir telemetrijos trūkumas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Saugumo informacija ir įvykių valdymas (SIEM)**

**Išsami žurnalų registravimo strategija:**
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

### **Grėsmių aptikimas realiuoju laiku**

**Elgsenos analizė:**
- **Naudotojų elgsenos analizė (UBA)**: Neįprastų naudotojų prieigos šablonų aptikimas
- **Esinių elgsenos analizė (EBA)**: MCP serverio ir įrankių elgsenos stebėjimas
- **Mašininio mokymosi anomalijų aptikimas**: Dirbtiniu intelektu pagrįstas saugumo grėsmių atpažinimas
- **Grėsmių žvalgybos duomenų koreliacija**: Stebimos veiklos palyginimas su žinomais atakų šablonais

## 9. **Reagavimas į incidentus ir atkūrimas**

### **Automatizuoto reagavimo galimybės**

**Neatidėliotini reagavimo veiksmai:**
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

### **Forensinės galimybės**

**Tyrimo palaikymas:**
- **Audito sekos išsaugojimas**: Nekintantis registravimas su kriptografiniu vientisumu
- **Įrodymų rinkimas**: Automatizuotas svarbių saugumo artefaktų rinkimas
- **Laiko juostos atkūrimas**: Išsami įvykių, lėmusių saugumo incidentus, seka
- **Poveikio vertinimas**: Pažeidimo masto ir duomenų atskleidimo vertinimas

## **Pagrindiniai saugumo architektūros principai**

### **Apsauga keliais lygmenimis**
- **Keli saugumo lygmenys**: Saugumo architektūroje nėra vieno gedimo taško
- **Perteklinės kontrolės priemonės**: Persidengiančios saugumo priemonės svarbioms funkcijoms
- **Saugių gedimų mechanizmai**: Saugios numatytosios nuostatos sistemoms susidūrus su klaidomis ar atakomis

### **Nulinio pasitikėjimo įgyvendinimas**
- **Niekada nepasitikėk, visada tikrink**: Nuolatinis visų esinių ir užklausų tikrinimas
- **Mažiausiųjų privilegijų principas**: Visiems komponentams suteikiamos minimalios prieigos teisės
- **Mikrosegmentavimas**: Smulkiai apibrėžtos tinklo ir prieigos kontrolės priemonės

### **Nuolatinė saugumo raida**
- **Prisitaikymas prie grėsmių aplinkos**: Reguliarūs atnaujinimai, skirti naujoms grėsmėms šalinti
- **Saugumo kontrolės priemonių veiksmingumas**: Nuolatinis kontrolės priemonių vertinimas ir tobulinimas
- **Specifikacijų laikymasis**: Atitiktis kintantiems MCP saugumo standartams

---

## **Įgyvendinimo ištekliai**

### **Oficiali MCP dokumentacija**
- [MCP specifikacija (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP saugumo geriausios praktikos](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP autorizavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP saugumo ištekliai**
- [OWASP MCP Azure saugumo vadovas](https://microsoft.github.io/mcp-azure-security-guide/) - Išsamus OWASP MCP Top 10 ir jo įgyvendinimas Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficialios OWASP MCP saugumo rizikos
- [MCP saugumo viršūnių susitikimo praktinis seminaras (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktiniai MCP saugumo mokymai Azure aplinkoje

### **Microsoft saugumo sprendimai**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Saugumo standartai**
- [OAuth 2.0 saugumo geriausios praktikos (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP didžiųjų kalbos modelių Top 10](https://genai.owasp.org/)
- [NIST kibernetinio saugumo sistema](https://www.nist.gov/cyberframework)

---

> **Svarbu:** Šios saugumo kontrolės priemonės atspindi MCP specifikaciją
> `2026-07-28`. Visada patikrinkite pagal
> [dabartinę oficialią dokumentaciją](https://modelcontextprotocol.io/specification/2026-07-28/)
> nes standartai nuolat kinta.

## Svarbiausia mintis

Kiekvienai pasitikėjimo ribai pasirinkite kontrolės priemones, tada patikrinkite jų įgyvendinimą;
politikos pavyzdžių sąrašai neatstoja vykdymo užtikrinimo.

## Kas toliau

- Ankstesnė tema: [MCP saugumo geriausios praktikos](./mcp-security-best-practices.md)
- Grįžti į: [Saugumo pamoka](./README.md)
- Tęsti pagrindinę seką: [Paprastas autentifikavimas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->