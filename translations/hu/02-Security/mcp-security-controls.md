# MCP biztonsági vezérlői

Ez a tananyag a következőket tárgyalja: [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Szint:** Haladó referencia. **Becsült idő:** 40 perc, a beállítás nélkül.

**Előfeltételek:** Végezze el először a [biztonsági leckét](./README.md) és tekintse át a
[biztonsági bevált gyakorlatok referenciáját](./mcp-security-best-practices.md) .
Egy token **célközönsége** azonosítja a számára kijelölt szolgáltatást; a **hatóköre** megnevez egy
engedélyezett műveletet. Az [haladó kifejezések](./README.md#terms-for-the-advanced-references)
az alábbiakban használt OAuth- és kérésmodell-kifejezéseket határozzák meg. A YAML-blokkok
szemléltető szabályzatok, nem végrehajtható konfigurációk.

## Tanulási célok

A referencia elolvasása után képes lesz a következőkre:

- Egy kért művelet összerendelése a jogosultság-ellenőrzési, állapotkezelési és tartalomkezelési vezérlőkkel.
- Annak felismerése, hogy mit tesz egy vezérlő, és mit kell még külön ellenőrizni.

## A vezérlők használata

Első áttekintéskor olvassa el az 1–4. szakaszt: a kérés jogosultság-ellenőrzését, a tokeneket, az állapotot
és a nem megbízható tartalmat. Válasszon ki egy valós műveletet, és rögzítse a hívót, az erőforrást,
a szükséges engedélyt, valamint azt, hogy mi történik, ha az ellenőrzés sikertelen.
Az 5–9. szakasz további proxy-, izolációs, ellátásilánc- és üzemeltetési
vezérlőket ismertet összetettebb rendszerekhez.

**Ellenőrzés:** A hívónak érvényes tokenje van, valamint egy másik felhasználóhoz tartozó azonosítója.
Visszaadhatja a kiszolgáló az adott felhasználó adatait? Nem. Ellenőriznie kell, hogy a hitelesített
hívó jogosult-e az azonosító használatára; a kitalálhatatlan azonosító nem bizonyítja a
tulajdonjogot. Ne másolja a szemléltető YAML-t éles konfigurációba.

> **Jelenlegi szabvány:** Ez a dokumentum a következőket veszi alapul:
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> és a hivatalos
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Használja ezeket a vezérlőket a [jelenlegi jogosultság-ellenőrzési követelményekkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és a modul [kérésmodellre és OAuth-ra vonatkozó ellenőrzőlistájával](./README.md#secure-the-current-request-model)
együtt. A végrehajtható [jogosultság-ellenőrzési példa](./samples/cimd-dcr-auth/README.md)
a 2.4.0-s SDK-t használja, kizárólag modern HTTP-kiszolgálással.

## Kéréshatárok

Minden POST-kérést külön engedélyezzen. Követelje meg a fenntartott, kérésenkénti `_meta`
mezőket és az egyező `MCP-Protocol-Version`, `Mcp-Method`értéket, valamint az alkalmazandó
`Mcp-Name` fejléceket. Ellenőrizze a `Host` és a meglétét, `Origin`proxy mögött is; a továbbított fejléceknek csak kifejezetten megbízható
proxytól származó értékeit fogadja el.
Nincs inicializálási kézfogás, munkamenet-azonosító, GET-eseményvégpont vagy
a teljes MCP-munkamenetre szóló jogosultságengedélyezés. `2026-07-28`.

Használja a `server/discover` képességekhez. A hívótól függő gyorsítótárazott eredményeket tartsa
privátan. (`cacheScope: "private"`); `ttlMs` csak a frissességre utal, nem ad engedélyt
a jogosultság-ellenőrzés megkerülésére. Az eredmények a következőt használják: `resultType`; az MRTR újrapróbálkozásai továbbviszik a
`inputResponses` és az átlátszatlan `requestState` értékeket, és ugyanazokat a jogosultság-ellenőrzéseket igénylik,
mint az eredeti hívás. Védje az érzékeny állapotot a manipulációtól,
a felhasználók közötti újrafelhasználástól, a lejárattól és az ismételt lejátszástól.

A Model Context Protocol ((MCP)) jelentős fejlődésen ment keresztül, és továbbfejlesztett biztonsági vezérlőket vezetett be, amelyek a hagyományos szoftverbiztonsági és a mesterséges intelligenciához kapcsolódó fenyegetéseket egyaránt kezelik. Ez a dokumentum átfogó biztonsági vezérlőket nyújt az OWASP MCP Top 10 keretrendszeréhez igazodó, biztonságos MCP-megvalósításokhoz.

## 🏔️ Gyakorlati biztonsági képzés

A biztonság megvalósításában szerzett gyakorlati tapasztalathoz a következőt ajánljuk: **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – átfogó, vezetett expedíció az Azure-ban futó MCP-kiszolgálók biztonságossá tételéhez, a „sebezhető → kihasználás → javítás → érvényesítés” módszertannal.

A dokumentumban szereplő összes biztonsági vezérlő összhangban van a következővel: **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, , amely referenciarchitektúrákat és Azure-specifikus megvalósítási útmutatást nyújt az OWASP MCP Top 10 kockázataihoz.

## **KÖTELEZŐ biztonsági követelmények**

### **Az MCP-specifikáció kritikus tiltásai:**

> **TILOS**: az MCP-kiszolgálóknak **elfogadniuk olyan tokeneket, amelyeket nem kifejezetten az MCP-kiszolgáló számára bocsátottak ki** TILOS
>
> **az MCP-kiszolgálóknak**: a hitelesítés tényének tekinteniük egy állapotazonosító birtoklását **KÖTELEZŐ** az MCP-kiszolgálóknak, amelyek jogosultság-ellenőrzést valósítanak meg,
>
> **ellenőrizniük KELL**: minden bejövő kérést **KÖTELEZŐ** a statikus, harmadik féltől származó ügyfél-azonosítót használó MCP-proxyk számára
>
> **minden MCP-ügyféltől hozzájárulást kell beszerezniük az engedélyezési kérés továbbítása előtt**: KÖTELEZŐ
> **Minden MCP-ügyféltől hozzá kell járulást** beszerezniük az engedélyezési kérés továbbítása előtt

---

## 1. **Hitelesítési és jogosultság-ellenőrzési vezérlők**

### **Külső identitásszolgáltató integrálása**

**Az MCP-specifikáció `2026-07-28`** lehetővé teszi az MCP-kiszolgálók számára, hogy a
hitelesítést külső identitásszolgáltatókra bízzák. A HTTP
átvitel jogosultság-ellenőrzése kérésenként történik; a helyi stdio-kiszolgálók a
környezeti változóikból szerzik be a hitelesítő adatokat.

**Érintett OWASP MCP-kockázat**: [MCP07 – Elégtelen hitelesítés és jogosultság-ellenőrzés](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Biztonsági előnyök:**
1. **Csökkenti az egyedi hitelesítési megoldások kockázatait**: Elkerülhető a saját identitásszolgáltató megvalósítása; a kiszolgálónak ettől függetlenül ellenőriznie kell a tokeneket, és érvényesítenie kell az engedélyeket
2. **Vállalati szintű biztonság**: Korszerű biztonsági funkciókkal rendelkező, bevált identitásszolgáltatók, például a Microsoft Entra ID használata
3. **Központosított identitáskezelés**: Egyszerűsíti a felhasználók életciklusának kezelését, a hozzáférés-vezérlést és a megfelelőségi auditálást
4. **Többtényezős hitelesítés**: Örökli a vállalati identitásszolgáltatók MFA-képességeit
5. **Feltételes hozzáférési szabályzatok**: Kockázatalapú hozzáférés-vezérlés és adaptív hitelesítés előnyei

**Megvalósítási követelmények:**
- **Ügyfélregisztráció**: Részesítse előnyben az ügyfél-azonosító metaadatdokumentumokat vagy az
  előzetes regisztrációt; az elavult dinamikus ügyfélregisztrációt csak
  kompatibilitási célokra használja
- **Token célközönségének ellenőrzése**: Ellenőrizze, hogy minden tokent kifejezetten az MCP-kiszolgáló számára bocsátottak-e ki
- **Kibocsátó ellenőrzése**: Ellenőrizze, hogy a token kibocsátója megfelel-e az elvárt identitásszolgáltatónak
- **Aláírás ellenőrzése**: A token integritásának kriptográfiai ellenőrzése
- **Lejárat érvényesítése**: A tokenek élettartamára vonatkozó korlátok szigorú érvényesítése
- **Hatókör ellenőrzése**: Győződjön meg arról, hogy a tokenek a kért műveletekhez megfelelő engedélyeket tartalmaznak
- **Felderítés**: Tegye közzé az RFC 9728 szerinti védett erőforrás-metaadatokat, és hirdesse meg azok
  URL-jét a `WWW-Authenticate`helyen; a jogosultság-ellenőrző kiszolgáló metaadatait a
  erőforrásból kérje le, ne egy nem ellenőrzött tokenből
- **Engedélyezési kód folyamat**: Követelje meg a PKCE-t **S256-tal,**, pontos átirányítási URI-kat, valamint az
  RFC 8707 `resource` alkalmazását az engedélyezési és a tokenkérésekben egyaránt
- **Válaszkibocsító**: Hasonlítsa össze a jelen lévő RFC 9207 szerinti értéket `iss` pontosan az átirányítás előtt rögzített kibocsátóval,
  akkor is, ha ezt nem hirdették meg; ha a kiszolgáló jelezte a támogatást, az érték hiányát
  utasítsa el a kód beváltása előtt
- **Hitelesítő adatok kötése**: A regisztrációkat és a tokeneket kibocsátó szerint tárolja;
  az engedélyezési kiszolgáló váltásakor szerezzen be új regisztrációt
- **Metaadatok lekérése**: Érvényesítse a CIMD-t,/az OAuth-kimenő forgalom engedélyezési listáit, a feloldott címek
  ellenőrzését, az átirányítások ismételt ellenőrzését, valamint a méret- és/időkorlátokat az SSRF megelőzése érdekében

### **A jogosultság-ellenőrzési logika biztonsága**

**Kritikus vezérlők:**
- **Átfogó jogosultság-ellenőrzési auditok**: A jogosultság-ellenőrzési döntési pontok rendszeres biztonsági felülvizsgálata
- **Biztonságos alapértelmezések**: A hozzáférés megtagadása, ha a jogosultság-ellenőrzési logika nem tud egyértelmű döntést hozni
- **Jogosultsági határok**: Az eltérő jogosultsági szintek és erőforrás-hozzáférések egyértelmű elkülönítése
- **Auditnaplózás**: Minden jogosultság-ellenőrzési döntés teljes körű naplózása a biztonsági megfigyeléshez
- **Rendszeres hozzáférés-felülvizsgálatok**: A felhasználói jogosultságok és a kiosztott privilégiumok időszakos ellenőrzése

## 2. **Tokenbiztonság és az átengedés megakadályozása**

**Érintett OWASP MCP-kockázat**: [MCP01 – Tokenek helytelen kezelése és titkok kiszivárgása](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Tokenek átengedésének megakadályozása**

**A tokenek átengedését az** MCP jogosultság-ellenőrzési specifikációja kifejezetten tiltja a súlyos biztonsági kockázatok miatt:

**Érintett biztonsági kockázatok:**
- **Vezérlők megkerülése**: Megkerüli az alapvető biztonsági vezérlőket, például a sebességkorlátozást, a kérésellenőrzést és a forgalom megfigyelését
- **Elszámoltathatósági kockázat**: Elhomályosíthatja, hogy melyik ügyfél és köztes rendszer hajtott végre egy műveletet, megnehezítve az auditálást és az incidensek kivizsgálását
- **Proxyalapú adatszivárogtatás**: Lehetővé teszi a rosszindulatú szereplőknek, hogy a kiszolgálókat jogosulatlan adathozzáféréshez használják proxyként
- **A bizalmi határok megsértése**: Felborítja a mögöttes szolgáltatásoknak a token eredetére vonatkozó bizalmi feltételezéseit
- **Oldalirányú mozgás**: A több szolgáltatásra érvényes, kompromittált tokenek kiterjedtebb támadásokat tesznek lehetővé

**Megvalósítási vezérlők:**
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

### **Biztonságos tokenkezelési minták**

**Bevált gyakorlatok:**
- **Rövid élettartamú tokenek**: A tokenek gyakori megújításával csökkentse a kitettségi időtartamot
- **Igény szerinti kibocsátás**: Csak konkrét műveletekhez, szükség esetén bocsásson ki tokeneket
- **Biztonságos tárolás**: Használjon hardveres biztonsági modulokat ((HSM-eket)) vagy biztonságos kulcstárolókat
- **Tokenkötés**: Ellenőrizze a token célközönségét és kibocsátóját a szándékolt MCP-
  erőforráshoz, ügyfélhez és művelethez
- **Megfigyelés és riasztás**: A tokenekkel való visszaélés vagy a jogosulatlan hozzáférési minták valós idejű észlelése

## 3. **Alkalmazásállapot-biztonsági vezérlők**

### **Állapotazonosítók eltulajdonításának megelőzése**

**Kezelt támadási módszerek:**
- **Azonosító kitalálása**: A kiszámítható azonosítók felfedik egy másik hívó állapotát
- **Felhasználók közötti újrafelhasználás**: Egy ellopott azonosítót másik identitással használnak
- **Implicit jogosultság**: Az azonosító birtoklását tévesen
  hozzáférési jogosultság bizonyítékának tekintik

**Állapotazonosítók vezérlői:**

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

**Átvitelbiztonság:**
- **HTTPS megkövetelése**: A távoli HTTP-átvitelhez követelje meg a HTTPS-t
- **Hitelesítő adatok kezelése**: Minden HTTP-kérésben küldje el és ellenőrizze a jogosultság-ellenőrzési adatokat
- **A stdio izolálása**: Védje a helyi stdio-kiszolgálókat folyamatizolációval és
  a környezeti hitelesítő adatok kezelésével

### **Állapottartó és állapotmentes megfontolások**

Az MCP `2026-07-28` protokollrétege állapotmentes. Az alkalmazások ettől függetlenül
fenntarthatnak állapotot úgy, hogy egy eszközhívásból explicit azonosítót adnak vissza, majd
azt későbbi hívásokban szokásos argumentumként fogadják el.

- Az állapotot az egyes átviteli kapcsolatoktól függetlenül tárolja.
- A kiszolgálóoldalon kösse az állapotazonosítókat a hitelesített principalhoz.
- Az azonosítót névként, ne birtokosi hitelesítő adatként kezelje.
- Határozza meg a lejárt azonosítókra vonatkozó lejárati és helyreállítási viselkedést.

## 4. **MI-specifikus biztonsági vezérlők**

**Érintett OWASP MCP-kockázatok**:
- [MCP06 – A szándékáramlás eltérítése](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 – Eszközmérgezés](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 – Parancsbeszúrás és -végrehajtás](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Prompt injection elleni védelem**

**Microsoft Prompt Shields-integráció:**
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

**Megvalósítási vezérlők:**

- **Bemenet ellenőrzése**: Érvényesítse az argumentumok sémáit és üzleti korlátait;
  az eszközök kimenetét, a lekért tartalmat és a metaadatokat nem megbízható adatként kezelje, soha ne
  utasításként vagy jogosultságként
- **Tartalmi határok meghatározása**: A rendszerutasítások és a felhasználói tartalom egyértelmű elkülönítése
- **Utasítási hierarchia**: Az egymásnak ellentmondó utasítások megfelelő elsőbbségi szabályai
- **Kimenet megfigyelése**: A potenciálisan káros vagy manipulált kimenetek észlelése

### **Eszközmérgezés megelőzése**

**Eszközbiztonsági keretrendszer:**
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

**Dinamikus eszközkezelés:**
- **Jóváhagyási munkafolyamatok**: Kifejezett felhasználói hozzájárulás az eszközmódosításokhoz
- **Visszaállítási lehetőségek**: Lehetőség a korábbi eszközverziók visszaállítására
- **Változások auditálása**: Az eszközdefiníciók módosításainak teljes előzménye
- **Kockázatértékelés**: Az eszközök biztonsági állapotának automatizált értékelése

## 5. **A megtévesztett megbízott támadásának megelőzése**

### **OAuth-proxyk biztonsága**

**Támadásmegelőzési vezérlők:**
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

**Megvalósítási követelmények:**
- **Ügyfélregisztráció**: Részesítse előnyben az előzetes regisztrációt vagy az ügyfél-azonosító metaadat-
  dokumentumokat; a dinamikus ügyfélregisztrációt csak kompatibilitási tartalékként kezelje
- **Felhasználói hozzájárulás ellenőrzése**: A statikus, harmadik féltől származó ügyfél-
  azonosítót használó MCP-proxyknak ügyfelenkénti hozzájárulást kell beszerezniük az engedélyezési kérés továbbítása előtt
- **Átirányítási URI ellenőrzése**: Az átirányítási célok szigorú, engedélyezési listán alapuló ellenőrzése
- **Engedélyezési kód védelme**: Rövid élettartamú kódok, amelyek csak egyszer használhatók fel
- **Ügyfél-azonosság ellenőrzése**: Az ügyfél hitelesítő adatainak és metaadatainak megbízható ellenőrzése

## 6. **Eszközvégrehajtás biztonsága**

### **Homokozó és izoláció**

**Konténeralapú izoláció:**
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

**Folyamatizoláció:**
- **Elkülönített folyamatkörnyezetek**: Minden eszközvégrehajtás izolált folyamatkörnyezetben történik
- **Folyamatok közötti kommunikáció**: Biztonságos, ellenőrzéssel ellátott IPC-mechanizmusok
- **Folyamatmegfigyelés**: Futásidejű viselkedéselemzés és anomáliák észlelése
- **Erőforrás-korlátozás**: Szigorú korlátok a CPU-ra, a memóriára és az I/O-műveletekre

### **A legkisebb jogosultság elvének alkalmazása**

**Engedélyek kezelése:**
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

## 7. **Ellátásilánc-biztonsági vezérlők**

**Érintett OWASP MCP-kockázat**: [MCP04 – Szoftverellátásilánc-támadások és függőségek manipulálása](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Függőségek ellenőrzése**

**Átfogó összetevőbiztonság:**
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

### **Folyamatos megfigyelés**

**Ellátásilánc-fenyegetések észlelése:**
- **Függőségek állapotának figyelése**: Minden függőség folyamatos vizsgálata biztonsági problémák szempontjából
- **Fenyegetésfelderítési integráció**: Valós idejű frissítések a felmerülő ellátásilánc-fenyegetésekről
- **Viselkedéselemzés**: A külső összetevők szokatlan viselkedésének észlelése
- **Automatizált válasz**: A kompromittált összetevők azonnali elszigetelése

## 8. **Megfigyelési és észlelési vezérlők**

**Érintett OWASP MCP-kockázat**: [MCP08 – Auditálás és telemetria hiánya](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Biztonsági információ- és eseménykezelés (SIEM)**

**Átfogó naplózási stratégia:**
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

### **Valós idejű fenyegetésészlelés**

**Viselkedéselemzés:**
- **Felhasználói viselkedéselemzés (UBA)**: Szokatlan felhasználói hozzáférési minták észlelése
- **Entitások viselkedéselemzése (EBA)**: Az MCP-kiszolgáló és az eszközök viselkedésének figyelése
- **Gépi tanuláson alapuló anomáliaészlelés**: Biztonsági fenyegetések mesterséges intelligenciával támogatott azonosítása
- **Fenyegetési információk korrelációja**: A megfigyelt tevékenységek összevetése az ismert támadási mintákkal

## 9. **Incidenskezelés és helyreállítás**

### **Automatizált válaszadási képességek**

**Azonnali válaszintézkedések:**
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

### **Digitális kriminalisztikai képességek**

**Vizsgálati támogatás:**
- **Naplózási nyomvonal megőrzése**: Módosíthatatlan naplózás kriptográfiai integritással
- **Bizonyítékok gyűjtése**: A releváns biztonsági adatleletek automatizált összegyűjtése
- **Események idővonalának rekonstruálása**: A biztonsági incidensekhez vezető események részletes sorrendje
- **Hatásvizsgálat**: A kompromittálódás hatókörének és az adatok kitettségének értékelése

## **A biztonsági architektúra alapelvei**

### **Többrétegű védelem**
- **Több biztonsági réteg**: A biztonsági architektúrában nincs egyetlen hibapont
- **Redundáns kontrollok**: Egymást átfedő biztonsági intézkedések a kritikus funkciókhoz
- **Biztonságos hibamódok**: Biztonságos alapértelmezett beállítások, ha a rendszerek hibával vagy támadással szembesülnek

### **A zéró bizalom megvalósítása**
- **Soha ne bízzon meg, mindig ellenőrizzen**: Minden entitás és kérés folyamatos érvényesítése
- **A legkisebb jogosultság elve**: Minimális hozzáférési jogosultság minden összetevő számára
- **Mikroszegmentáció**: Részletes hálózati és hozzáférés-vezérlés

### **A biztonság folyamatos fejlesztése**
- **Alkalmazkodás a fenyegetési környezethez**: Rendszeres frissítések az újonnan megjelenő fenyegetések kezelésére
- **A biztonsági kontrollok hatékonysága**: A kontrollok folyamatos értékelése és fejlesztése
- **A specifikációknak való megfelelés**: Igazodás a folyamatosan fejlődő MCP biztonsági szabványokhoz

---

## **Megvalósítási források**

### **Hivatalos MCP-dokumentáció**
- [MCP-specifikáció (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP biztonsági bevált gyakorlatok](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-engedélyezési specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Az OWASP MCP biztonsági forrásai**
- [OWASP MCP Azure biztonsági útmutató](https://microsoft.github.io/mcp-azure-security-guide/) - Átfogó OWASP MCP Top 10 útmutató Azure-megvalósítással
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Hivatalos OWASP MCP biztonsági kockázatok
- [MCP Security Summit workshop (Sherpa)](https://azure-samples.github.io/sherpa/) - Gyakorlati biztonsági képzés az Azure-beli MCP-hez

### **Microsoft biztonsági megoldások**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Biztonsági szabványok**
- [Az OAuth 2.0 biztonsági bevált gyakorlatai (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Az OWASP nagy nyelvi modellekre vonatkozó Top 10-es listája](https://genai.owasp.org/)
- [NIST kiberbiztonsági keretrendszer](https://www.nist.gov/cyberframework)

---

> **Fontos:** Ezek a biztonsági kontrollok az MCP-specifikációt tükrözik
> `2026-07-28`. Mindig ellenőrizze az
> [aktuális hivatalos dokumentációt](https://modelcontextprotocol.io/specification/2026-07-28/)
> mivel a szabványok folyamatosan fejlődnek.

## Legfontosabb tanulság

Válasszon kontrollokat minden bizalmi határhoz, majd ellenőrizze a megvalósítást;
a példaszabályzatok listái nem helyettesítik a kikényszerítést.

## Mi következik

- Előző: [MCP biztonsági bevált gyakorlatok](./mcp-security-best-practices.md)
- Vissza ide: [Biztonsági lecke](./README.md)
- Folytassa az alaptémákat: [Egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->