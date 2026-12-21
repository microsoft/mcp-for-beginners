# Vidhibiti vya usalama vya MCP

Somo hili linahusu [Vipimo vya MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Kiwango:** Marejeleo ya kina. **Muda unaokadiriwa:** Dakika 40, bila kujumuisha usanidi.

**Masharti ya awali:** Kamilisha [somo la usalama](./README.md) na
[marejeleo ya mbinu bora za usalama](./mcp-security-best-practices.md) kwanza.
Ya tokeni **hadhira** hubainisha huduma iliyokusudiwa; **wigo** hutaja
operesheni inayoruhusiwa. Maneno ya kina [ya kina](./README.md#terms-for-the-advanced-references)
hufafanua istilahi za OAuth na modeli ya ombi zinazotumika hapa chini. Vizuizi vya YAML ni
sera za mfano, si usanidi unaoweza kutekelezwa.

## Malengo ya kujifunza

Baada ya kusoma marejeleo haya, utaweza:

- Kuhusisha operesheni iliyoombwa na vidhibiti vya uidhinishaji, hali na ushughulikiaji wa maudhui.
- Kutambua kazi ya kidhibiti na yale ambayo bado yanahitaji uthibitishaji huru.

## Tumia vidhibiti

Kwa ukaguzi wa kwanza, soma sehemu ya 1–4: uidhinishaji wa ombi, tokeni, hali,
na maudhui yasiyoaminika. Chagua operesheni halisi na urekodi mpigaji,
rasilimali, ruhusa inayohitajika na kinachotokea uthibitishaji unaposhindwa.
Sehemu ya 5–9 inashughulikia vidhibiti vya ziada vya proksi, utenganishaji, mnyororo wa ugavi na shughuli
kwa mifumo changamano zaidi.

**Jaribu uelewa:** Mpigaji ana tokeni halali na kitambulisho kinachomilikiwa na mtumiaji mwingine.
Je, seva inaweza kurejesha data ya mtumiaji huyo? Hapana. Lazima ihakikishe kuwa mpigaji
aliyethibitishwa ameidhinishwa kutumia kitambulisho hicho; kitambulisho kisichoweza kukisiwa si uthibitisho wa
umiliki. Usinakili YAML ya mfano katika usanidi wa uzalishaji.

> **Kiwango cha sasa:** Hati hii inaakisi
> [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> na rasmi
> [Mbinu Bora za Usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Tumia [mahitaji ya sasa ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [orodha hakiki ya modeli ya ombi na OAuth](./README.md#secure-the-current-request-model)
pamoja na vidhibiti hivi. Mfano unaotekelezeka wa [uidhinishaji](./samples/cimd-dcr-auth/README.md)
unatumia SDK 2.4.0 na huduma ya HTTP ya kisasa pekee.

## Mipaka ya maombi

Idhinisha kila POST kivyake. Hitaji sehemu zilizohifadhiwa za kila ombi `_meta`
zinazohusiana na `MCP-Protocol-Version`, `Mcp-Method`na vichwa vinavyotumika vya
`Mcp-Name` Thibitisha `Host` na `Origin`iliyopo, ikiwemo nyuma ya
proksi; amini vichwa vilivyotumwa tu kutoka kwa proksi inayoaminika waziwazi.
Hakuna mabadilishano ya kuanzisha, kitambulisho cha kipindi, sehemu ya mwisho ya matukio ya GET, wala
ruhusa ya kipindi kizima katika MCP `2026-07-28`.

Tumia `server/discover` kwa uwezo. Hifadhi matokeo yaliyoakibishwa yanayotegemea mpigaji yakiwa
binafsi (`cacheScope: "private"`); `ttlMs` ni kidokezo cha ubichi wa data, si ruhusa
ya kupita uidhinishaji. Matokeo hutumia `resultType`; majaribio mapya ya MRTR hubeba
`inputResponses` na thamani isiyo wazi `requestState` na yanahitaji ukaguzi sawa wa uidhinishaji
na ule wa ombi la awali. Linda hali nyeti dhidi ya kuchezewa,
kutumiwa tena na watumiaji tofauti, kuisha muda na kurudiwa.

Itifaki ya Muktadha wa Modeli (MCP) imekomaa kwa kiasi kikubwa ikiwa na vidhibiti vilivyoimarishwa vya usalama vinavyoshughulikia usalama wa kawaida wa programu na vitisho mahususi vya AI. Hati hii inatoa vidhibiti kamili vya usalama kwa utekelezaji salama wa MCP, vinavyolingana na mfumo wa OWASP MCP Top 10.

## 🏔️ Mafunzo ya Usalama kwa Vitendo

Kwa uzoefu wa vitendo wa kutekeleza usalama, tunapendekeza **[Warsha ya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - safari elekezi ya kina ya kulinda seva za MCP katika Azure kwa kutumia mbinu ya “dhaifu → tumia udhaifu → rekebisha → thibitisha”.

Vidhibiti vyote vya usalama katika hati hii vinaendana na **[Mwongozo wa Usalama wa OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, unaotoa usanifu wa marejeleo na mwongozo wa utekelezaji mahususi wa Azure kwa hatari za OWASP MCP Top 10.

## **Mahitaji ya Lazima ya Usalama**

### **Makatazo Muhimu katika Vipimo vya MCP:**

> **IMEKATAZWA**: Seva za MCP **HAZIRUHUSIWI** kukubali tokeni zozote ambazo hazikutolewa waziwazi kwa seva ya MCP
>
> **IMEZUILIWA**: Seva za MCP **HAZIRUHUSIWI** kuchukulia kuwa na kishikio cha hali ni uthibitishaji
>
> **INAHITAJIKA**: Seva za MCP zinazotekeleza uidhinishaji **LAZIMA** zithibitishe maombi YOTE yanayoingia
>
> **NI LAZIMA**: seva za proksi za MCP zinazotumia kitambulisho tuli cha mteja wa mtu mwingine
> **LAZIMA** zipate idhini kwa kila mteja wa MCP kabla ya kusambaza uidhinishaji

---

## 1. **Vidhibiti vya Uthibitishaji na Uidhinishaji**

### **Ujumuishaji wa Mtoa Huduma wa Utambulisho wa Nje**

**Vipimo vya MCP `2026-07-28`** huruhusu seva za MCP kukasimu
uthibitishaji kwa watoa huduma wa utambulisho wa nje. Uidhinishaji wa usafirishaji wa
HTTP hutathminiwa kwa kila ombi; seva za stdio za ndani hupata hati tambulishi
kutoka kwenye mazingira yao badala yake.

**Hatari ya OWASP MCP Inayoshughulikiwa**: [MCP07 - Uthibitishaji na Uidhinishaji Usiofaa](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Faida za Usalama:**
1. **Hupunguza Hatari za Uthibitishaji Maalum**: Huepusha kujenga mtoa huduma wa utambulisho mwenyewe; seva yako bado lazima ithibitishe tokeni na kutekeleza ruhusa
2. **Usalama wa Kiwango cha Biashara**: Hutumia watoa huduma wa utambulisho waliothibitishwa kama Microsoft Entra ID wenye vipengele vya kina vya usalama
3. **Usimamizi wa Utambulisho wa Kati**: Hurahisisha usimamizi wa mzunguko wa maisha ya mtumiaji, udhibiti wa ufikiaji na ukaguzi wa uzingatiaji
4. **Uthibitishaji wa Vipengele Vingi**: Hufaidika na uwezo wa MFA wa watoa huduma wa utambulisho wa biashara
5. **Sera za Ufikiaji wa Masharti**: Hufaidika na vidhibiti vya ufikiaji vinavyotegemea hatari na uthibitishaji unaobadilika

**Mahitaji ya Utekelezaji:**
- **Usajili wa Mteja**: Pendelea Hati za Metadata za Kitambulisho cha Mteja au
  usajili wa awali; tumia Usajili Inayobadilika ya Mteja iliyopitwa na wakati kwa
  uendani pekee
- **Uthibitishaji wa Hadhira ya Tokeni**: Thibitisha kuwa tokeni zote zilitolewa waziwazi kwa seva ya MCP
- **Uthibitishaji wa Mtoaji**: Thibitisha kuwa mtoaji wa tokeni analingana na mtoa huduma wa utambulisho anayetarajiwa
- **Uthibitishaji wa Sahihi**: Uthibitishaji wa kriptografia wa uadilifu wa tokeni
- **Utekelezaji wa Muda wa Kuisha**: Utekelezaji mkali wa vikomo vya muda wa tokeni
- **Uthibitishaji wa Wigo**: Hakikisha tokeni zina ruhusa zinazofaa kwa operesheni zilizoombwa
- **Ugunduzi**: Chapisha Metadata ya Rasilimali Iliyolindwa ya RFC 9728 na tangaza
  URL yake katika `WWW-Authenticate`; gundua metadata ya seva ya uidhinishaji kutoka kwa
  rasilimali, wala si kutoka kwa tokeni isiyothibitishwa
- **Mtiririko wa msimbo wa uidhinishaji**: Hitaji PKCE **S256**, URI sahihi za kuelekeza upya, na
  RFC 8707 `resource` katika maombi ya uidhinishaji na tokeni
- **Mtoaji katika jibu**: Linganisha thamani ya RFC 9207 `iss` sawasawa na mtoaji
  aliyerekodiwa kabla ya kuelekeza upya, hata bila kutangazwa; kataa kutokuwepo kwake
  ikiwa seva ilitangaza usaidizi, kabla ya kubadilisha msimbo
- **Ufungamanishaji wa Hati Tambulishi**: Hifadhi usajili na tokeni zikiwa zimefungamanishwa na mtoaji;
  pata usajili mpya unapobadilisha seva za uidhinishaji
- **Upakuaji wa metadata**: Tekeleza CIMD/orodha za ruhusa za OAuth za trafiki inayotoka, anwani zilizotatuliwa
  uthibitishaji, uthibitishaji upya wa uelekezaji upya na vikomo vya ukubwa/na muda ili kuzuia SSRF

### **Usalama wa Mantiki ya Uidhinishaji**

**Vidhibiti Muhimu:**
- **Ukaguzi Kamili wa Uidhinishaji**: Ukaguzi wa mara kwa mara wa usalama katika sehemu zote za kufanya maamuzi ya uidhinishaji
- **Chaguomsingi Salama**: Kataa ufikiaji wakati mantiki ya uidhinishaji haiwezi kufanya uamuzi wa uhakika
- **Mipaka ya Ruhusa**: Utenganishaji wazi kati ya viwango tofauti vya haki na ufikiaji wa rasilimali
- **Kumbukumbu za Ukaguzi**: Kurekodi kikamilifu maamuzi yote ya uidhinishaji kwa ajili ya ufuatiliaji wa usalama
- **Ukaguzi wa Mara kwa Mara wa Ufikiaji**: Uthibitishaji wa mara kwa mara wa ruhusa za watumiaji na ugawaji wa haki

## 2. **Usalama wa Tokeni na Vidhibiti Dhidi ya Upitishaji**

**Hatari ya OWASP MCP Inayoshughulikiwa**: [MCP01 - Usimamizi Mbaya wa Tokeni na Kufichuliwa kwa Siri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Kuzuia Upitishaji wa Tokeni**

**Upitishaji wa tokeni umepigwa marufuku waziwazi** katika Vipimo vya Uidhinishaji vya MCP kutokana na hatari muhimu za usalama:

**Hatari za Usalama Zinazoshughulikiwa:**
- **Kukwepa Vidhibiti**: Hukwepa vidhibiti muhimu vya usalama kama vile udhibiti wa kasi, uthibitishaji wa ombi na ufuatiliaji wa trafiki
- **Hatari ya Uwajibikaji**: Inaweza kuficha ni mteja na mpatanishi gani aliyefanya kitendo, na kufanya ukaguzi na uchunguzi wa tukio kuwa mgumu zaidi
- **Uchujaji Kupitia Proksi**: Huwawezesha watendaji hasidi kutumia seva kama proksi kupata data bila idhini
- **Ukiukaji wa Mipaka ya Uaminifu**: Huvunja dhana za uaminifu za huduma za chini kuhusu asili ya tokeni
- **Usogezaji wa Kando**: Tokeni zilizohujumiwa katika huduma nyingi huwezesha kupanuka kwa mashambulizi

**Vidhibiti vya Utekelezaji:**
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

### **Miundo Salama ya Usimamizi wa Tokeni**

**Mbinu Bora:**
- **Tokeni za Muda Mfupi**: Punguza muda wa hatari kwa kuzungusha tokeni mara kwa mara
- **Utoaji kwa Wakati Unaohitajika**: Toa tokeni pale tu zinapohitajika kwa operesheni mahususi
- **Hifadhi Salama**: Tumia moduli za usalama za maunzi (HSM) au hifadhi salama za funguo
- **Ufungamanishaji wa Tokeni**: Thibitisha hadhira na mtoaji wa tokeni kwa MCP iliyokusudiwa
  rasilimali, mteja na operesheni
- **Ufuatiliaji na Arifa**: Ugunduzi wa wakati halisi wa matumizi mabaya ya tokeni au mifumo ya ufikiaji usioidhinishwa

## 3. **Vidhibiti vya Usalama wa Hali ya Programu**

### **Kuzuia Utekaji wa Kishikio cha Hali**

**Njia za Mashambulizi Zinazoshughulikiwa:**
- **Kukisia Kishikio**: Vitambulisho vinavyotabirika hufichua hali ya mpigaji mwingine
- **Matumizi Tena Kati ya Watumiaji**: Kishikio kilichoibwa kinatumika pamoja na utambulisho tofauti
- **Uidhinishaji Usio Dhahiri**: Kuwa na kishikio kunachukuliwa kimakosa kuwa
  uthibitisho wa ufikiaji

**Vidhibiti vya Kishikio cha Hali:**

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

**Usalama wa Usafirishaji:**
- **Utekelezaji wa HTTPS**: Hitaji HTTPS kwa usafirishaji wa HTTP wa mbali
- **Ushughulikiaji wa Hati Tambulishi**: Tuma na uthibitishe uidhinishaji katika kila ombi la HTTP
- **Utenganishaji wa stdio**: Linda seva za stdio za ndani kwa kutenganisha michakato na
  vidhibiti vya hati tambulishi za mazingira

### **Mazingatio ya Hali na Bila Hali**

MCP `2026-07-28` haina hali katika tabaka la itifaki. Hata hivyo, programu zinaweza
kuhifadhi hali kwa kurejesha kishikio dhahiri kutoka kwa mwito mmoja wa zana na kukipokea
kama hoja ya kawaida katika miito inayofuata.

- Hifadhi hali bila kuitegemeza kwenye muunganisho mmoja wa usafirishaji.
- Fungamanisha vishikio vya hali na mkuu aliyethibitishwa upande wa seva.
- Chukulia kishikio kama jina, si kama hati tambulishi ya mtoaji.
- Bainisha muda wa kuisha na tabia ya urejeshaji kwa vishikio vilivyopitwa na wakati.

## 4. **Vidhibiti vya Usalama Mahususi kwa AI**

**Hatari za OWASP MCP Zinazoshughulikiwa**:
- [MCP06 - Upotoshaji wa Mtiririko wa Dhamira](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Uwekaji Sumu wa Zana](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Uingizaji na Utekelezaji wa Amri](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Ulinzi Dhidi ya Uingizaji wa Maagizo**

**Ujumuishaji wa Microsoft Prompt Shields:**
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

**Vidhibiti vya Utekelezaji:**

- **Uthibitishaji wa Ingizo**: Tekeleza michoro ya data na masharti ya biashara kwenye hoja;
  chukulia matokeo ya zana, maudhui yaliyorejeshwa na metadata kama data isiyoaminika, kamwe
  si kama maagizo au mamlaka
- **Ufafanuzi wa Mipaka ya Maudhui**: Utenganishaji wazi kati ya maagizo ya mfumo na maudhui ya mtumiaji
- **Uongozi wa Maagizo**: Sheria sahihi za kipaumbele kwa maagizo yanayokinzana
- **Ufuatiliaji wa Matokeo**: Ugunduzi wa matokeo yanayoweza kuwa na madhara au yaliyochezewa

### **Kuzuia Uwekaji Sumu wa Zana**

**Mfumo wa Usalama wa Zana:**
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

**Usimamizi Unaobadilika wa Zana:**
- **Mtiririko wa Uidhinishaji**: Idhini ya wazi ya mtumiaji kwa marekebisho ya zana
- **Uwezo wa Kurejesha**: Uwezo wa kurejea kwenye matoleo ya awali ya zana
- **Ukaguzi wa Mabadiliko**: Historia kamili ya marekebisho ya ufafanuzi wa zana
- **Tathmini ya Hatari**: Tathmini ya kiotomatiki ya hali ya usalama wa zana

## 5. **Kuzuia Mashambulizi ya Naibu Aliyechanganyikiwa**

### **Usalama wa Proksi ya OAuth**

**Vidhibiti vya Kuzuia Mashambulizi:**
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

**Mahitaji ya Utekelezaji:**
- **Usajili wa Mteja**: Pendelea usajili wa awali au Metadata ya Kitambulisho cha Mteja
  Nyaraka; chukulia Usajili Inayobadilika ya Mteja kama njia mbadala ya uendani
- **Uthibitishaji wa Idhini ya Mtumiaji**: Proksi za MCP zinazotumia mteja tuli wa mtu mwingine
  wa Kitambulisho lazima zipate idhini ya kila mteja kabla ya kusambaza uidhinishaji
- **Uthibitishaji wa URI ya Kuelekeza Upya**: Uthibitishaji mkali wa maeneo ya kuelekeza upya kwa kutumia orodha nyeupe
- **Ulinzi wa Msimbo wa Uidhinishaji**: Misimbo ya muda mfupi inayotumika mara moja pekee
- **Uthibitishaji wa Utambulisho wa Mteja**: Uthibitishaji thabiti wa hati tambulishi na metadata za mteja

## 6. **Usalama wa Utekelezaji wa Zana**

### **Uwekaji katika Mazingira Tenga na Utenganishaji**

**Utenganishaji Unaotegemea Kontena:**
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

**Utenganishaji wa Mchakato:**
- **Mazingira Tenga ya Michakato**: Kila utekelezaji wa zana katika nafasi ya mchakato iliyotengwa
- **Mawasiliano Kati ya Michakato**: Mbinu salama za IPC zenye uthibitishaji
- **Ufuatiliaji wa Mchakato**: Uchambuzi wa tabia wakati wa utekelezaji na ugunduzi wa hitilafu
- **Utekelezaji wa Vikomo vya Rasilimali**: Vikomo vikali kwa CPU, kumbukumbu na/operesheni za I/O

### **Utekelezaji wa Haki za Kiwango cha Chini**

**Usimamizi wa Ruhusa:**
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

## 7. **Vidhibiti vya Usalama wa Mnyororo wa Ugavi**

**Hatari ya OWASP MCP Inayoshughulikiwa**: [MCP04 - Mashambulizi ya Mnyororo wa Ugavi wa Programu na Uchezewaji wa Vitegemezi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Uthibitishaji wa Vitegemezi**

**Usalama Kamili wa Vipengele:**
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

### **Ufuatiliaji Endelevu**

**Ugunduzi wa Vitisho vya Mnyororo wa Ugavi:**
- **Ufuatiliaji wa Hali ya Vitegemezi**: Tathmini endelevu ya vitegemezi vyote ili kubaini masuala ya usalama
- **Ujumuishaji wa Taarifa za Vitisho**: Masasisho ya wakati halisi kuhusu vitisho vipya vya mnyororo wa ugavi
- **Uchambuzi wa Tabia**: Ugunduzi wa tabia isiyo ya kawaida katika vipengele vya nje
- **Jibu la Kiotomatiki**: Kutenga mara moja vipengele vilivyohujumiwa

## 8. **Vidhibiti vya Ufuatiliaji na Ugunduzi**

**Hatari ya OWASP MCP Inayoshughulikiwa**: [MCP08 - Ukosefu wa Ukaguzi na Telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Usimamizi wa Taarifa za Usalama na Matukio (SIEM)**

**Mkakati Kamili wa Kuweka Kumbukumbu:**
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

### **Utambuzi wa Vitisho kwa Wakati Halisi**

**Uchanganuzi wa Tabia:**
- **Uchanganuzi wa Tabia za Mtumiaji (UBA)**: Utambuzi wa mifumo isiyo ya kawaida ya ufikiaji wa watumiaji
- **Uchanganuzi wa Tabia za Huluki (EBA)**: Ufuatiliaji wa tabia ya seva na zana za MCP
- **Utambuzi wa Hitilafu kwa Kujifunza kwa Mashine**: Utambuzi wa vitisho vya usalama unaoendeshwa na AI
- **Ulinganishaji na Taarifa za Ujasusi wa Vitisho**: Kulinganisha shughuli zilizozingatiwa na mifumo inayojulikana ya mashambulizi

## 9. **Mwitikio kwa Matukio na Urejeshaji**

### **Uwezo wa Mwitikio wa Kiotomatiki**

**Hatua za Mwitikio wa Haraka:**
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

### **Uwezo wa Uchunguzi wa Kiforensiki**

**Usaidizi wa Uchunguzi:**
- **Uhifadhi wa Rekodi ya Ukaguzi**: Uwekaji kumbukumbu usioweza kubadilishwa wenye uadilifu wa kriptografia
- **Ukusanyaji wa Ushahidi**: Ukusanyaji wa kiotomatiki wa vizalia husika vya usalama
- **Uundaji Upya wa Mfuatano wa Matukio**: Mfuatano wa kina wa matukio yaliyosababisha visa vya usalama
- **Tathmini ya Athari**: Tathmini ya kiwango cha uvunjaji wa usalama na kufichuliwa kwa data

## **Kanuni Muhimu za Usanifu wa Usalama**

### **Ulinzi wa Tabaka Nyingi**
- **Tabaka Nyingi za Usalama**: Hakuna sehemu moja inayoweza kusababisha usanifu wa usalama kushindwa
- **Vidhibiti Vinavyorudiwa**: Hatua za usalama zinazopishana kwa ajili ya utendaji muhimu
- **Mbinu za Kushindwa kwa Usalama**: Mipangilio chaguomsingi salama mifumo inapokumbana na hitilafu au mashambulizi

### **Utekelezaji wa Zero Trust**
- **Usimwamini Kamwe Yeyote, Thibitisha Kila Wakati**: Uthibitishaji endelevu wa huluki na maombi yote
- **Kanuni ya Haki za Chini Zaidi**: Haki za chini kabisa za ufikiaji kwa vipengele vyote
- **Mgawanyo Mdogo wa Mtandao**: Vidhibiti vya kina vya mtandao na ufikiaji

### **Mabadiliko Endelevu ya Usalama**
- **Kuzoea Mabadiliko ya Mazingira ya Vitisho**: Masasisho ya mara kwa mara ili kukabiliana na vitisho vinavyoibuka
- **Ufanisi wa Vidhibiti vya Usalama**: Tathmini na uboreshaji endelevu wa vidhibiti
- **Uzingatiaji wa Vipimo**: Kulingana na viwango vya usalama vya MCP vinavyoendelea kubadilika

---

## **Rasilimali za Utekelezaji**

### **Nyaraka Rasmi za MCP**
- [Vipimo vya MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Mbinu Bora za Usalama za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Vipimo vya Uidhinishaji vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Rasilimali za Usalama za OWASP MCP**
- [Mwongozo wa Usalama wa OWASP MCP kwenye Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Orodha 10 Bora ya OWASP MCP ya kina pamoja na utekelezaji wa Azure
- [Orodha 10 Bora ya OWASP MCP](https://owasp.org/www-project-mcp-top-10/) - Hatari rasmi za usalama za OWASP MCP
- [Warsha ya Mkutano wa Usalama wa MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Mafunzo ya vitendo ya usalama wa MCP kwenye Azure

### **Suluhisho za Usalama za Microsoft**
- [Prompt Shields za Microsoft](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Usalama wa Maudhui wa Azure](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Usalama wa Juu wa GitHub](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Viwango vya Usalama**
- [Mbinu Bora za Usalama za OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Orodha 10 Bora ya OWASP kwa Miundo Mikubwa ya Lugha](https://genai.owasp.org/)
- [Mfumo wa Usalama wa Mtandao wa NIST](https://www.nist.gov/cyberframework)

---

> **Muhimu:** Vidhibiti hivi vya usalama vinaakisi Vipimo vya MCP
> `2026-07-28`. Thibitisha kila wakati kwa kurejelea
> [nyaraka rasmi za sasa](https://modelcontextprotocol.io/specification/2026-07-28/)
> kwa kuwa viwango vinaendelea kubadilika.

## Jambo la Kuzingatia

Chagua vidhibiti kwa kila mpaka wa uaminifu, kisha thibitisha utekelezaji;
orodha za sera za mfano si mbadala wa utekelezaji wa vidhibiti.

## Kinachofuata

- Iliyotangulia: [mbinu bora za usalama za MCP](./mcp-security-best-practices.md)
- Rudi kwenye: [somo la usalama](./README.md)
- Endelea na mfululizo mkuu: [uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->