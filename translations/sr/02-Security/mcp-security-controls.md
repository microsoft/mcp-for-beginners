# Безбедносне мере MCP-а

Ова лекција обрађује [спецификацију MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Ниво:** Напредни референтни материјал. **Процењено време:** 40 минута, не рачунајући подешавање.

**Предуслови:** Најпре прођите кроз [лекцију о безбедности](./README.md) и
[референтни материјал о најбољим безбедносним праксама](./mcp-security-best-practices.md) .
Циљна **публика** означава намењену услугу; **обим** наводи
дозвољену операцију. У [напредним терминима](./README.md#terms-for-the-advanced-references)
дефинисани су термини за OAuth и модел захтева који се користе у наставку. YAML блокови су
илустративне смернице, а не извршива конфигурација.

## Циљеви учења

Након читања овог референтног материјала моћи ћете да:

- Повежете захтевану операцију са контролама ауторизације, стања и обраде садржаја.
- Утврдите шта контрола ради и шта је још потребно независно проверити.

## Коришћење контрола

За први преглед прочитајте одељке 1–4: ауторизација захтева, токени, стање
и непоуздан садржај. Изаберите стварну операцију и забележите позиваоца,
ресурс, потребну дозволу и шта се дешава када провера не успе.
Одељци 5–9 обухватају додатне контроле за проксије, изолацију, ланац снабдевања и операције
за сложеније системе.

**Провера:** Позивалац има важећи токен и идентификатор који припада другом кориснику.
Може ли сервер да врати податке тог корисника? Не. Мора да провери да ли је аутентификовани
позивалац овлашћен да користи тај идентификатор; то што га је тешко погодити не доказује
власништво. Не копирајте илустративни YAML у производну конфигурацију.

> **Важећи стандард:** Овај документ је усклађен са
> [Спецификацијом MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> и званичним документом
> [Најбоље безбедносне праксе за MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Уз ове контроле користите [актуелне захтеве за ауторизацију](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
и контролну листу модула за [модел захтева и OAuth](./README.md#secure-the-current-request-model)
Званични [пример ауторизације који се може извршавати](./samples/cimd-dcr-auth/README.md)
користи SDK 2.4.0 са HTTP сервером који подржава само модерни режим.

## Границе захтева

Одвојено ауторизујте сваки POST. Захтевајте резервисана поља за сваки захтев `_meta`
и одговарајућа `MCP-Protocol-Version`, `Mcp-Method`, као и применљива
`Mcp-Name` заглавља. Проверите `Host` и постојање `Origin`, укључујући и иза
проксија; прослеђеним заглављима верујте само ако потичу од изричито поузданог проксија.
У MCP-у не постоје иницијална руковања, ID сесије, крајња тачка GET за догађаје нити
дозвола додељена за целу сесију `2026-07-28`.

Користите `server/discover` за могућности. Кеширане резултате који зависе од позиваоца држите
приватним (`cacheScope: "private"`); `ttlMs` је само наговештај о свежини, а не дозвола
за заобилажење ауторизације. Резултати користе `resultType`; поновљени MRTR захтеви носе
`inputResponses` и непрозирне `requestState` и захтевају исте провере ауторизације
као и првобитни позив. Заштитите осетљиво стање од неовлашћеног мењања,
поновне употребе између корисника, истека и поновног репродуковања.

Протокол контекста модела (MCP) значајно је сазрео, уз побољшане безбедносне контроле које обухватају и традиционалне претње безбедности софтвера и претње специфичне за вештачку интелигенцију. Овај документ пружа свеобухватне безбедносне контроле за безбедне имплементације MCP-а, усклађене са оквиром OWASP MCP Top 10.

## 🏔️ Практична обука из безбедности

За практично искуство у примени безбедносних мера, препоручујемо **[радионицу MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — свеобухватну вођену експедицију за обезбеђивање MCP сервера у Azure-у, применом методологије „рањивост → експлоатација → исправка → валидација“.

Све безбедносне контроле у овом документу усклађене су са документом **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, који садржи референтне архитектуре и упутства за имплементацију специфична за Azure, за ризике из OWASP MCP Top 10.

## **ОБАВЕЗНИ безбедносни захтеви**

### **Кључне забране из спецификације MCP-а:**

> **ЗАБРАЊЕНО**: MCP сервери **НЕ СМЕЈУ** да прихватају токене који нису изричито издати за MCP сервер
>
> **ЗАБРАЊЕНО**: MCP сервери **НЕ СМЕЈУ** да присуство идентификатора стања третирају као аутентификацију
>
> **ОБАВЕЗНО**: MCP сервери који имплементирају ауторизацију **МОРАЈУ** да провере СВЕ долазне захтеве
>
> **ОБАВЕЗНО**: MCP прокси сервери који користе статички ID клијента треће стране
> **МОРАЈУ** да прибаве сагласност сваког MCP клијента пре прослеђивања захтева за ауторизацију

---

## 1. **Контроле аутентификације и ауторизације**

### **Интеграција са спољним добављачем идентитета**

**Спецификација MCP-а `2026-07-28`** дозвољава MCP серверима да делегирају
аутентификацију спољним добављачима идентитета. Ауторизација за HTTP
транспорте проверава се за сваки захтев; локални stdio сервери прибављају акредитиве
из свог окружења.

**Обрађени ризик OWASP MCP-а**: [MCP07 — недовољна аутентификација и ауторизација](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Безбедносне предности:**
1. **Смањује ризике прилагођене аутентификације**: Избегава потребу да сами имплементирате добављача идентитета; сервер и даље мора да проверава токене и спроводи дозволе
2. **Безбедност пословног нивоа**: Користи проверене добављаче идентитета као што је Microsoft Entra ID, са напредним безбедносним функцијама
3. **Централизовано управљање идентитетима**: Поједностављује управљање животним циклусом корисника, контролу приступа и ревизију усклађености
4. **Вишефакторска аутентификација**: Наслеђује могућности MFA-а од добављача идентитета предузећа
5. **Смернице условног приступа**: Користи контроле приступа засноване на ризику и адаптивну аутентификацију

**Захтеви за имплементацију:**
- **Регистрација клијента**: Предност дајте документима метаподатака ID-а клијента или
  предрегистрацији; зарад компатибилности користите застарелу динамичку регистрацију клијената само
  када је неопходно
- **Провера публике токена**: Проверите да ли су сви токени изричито издати за MCP сервер
- **Провера издаваоца**: Проверите да ли се издавалац токена подудара са очекиваним добављачем идентитета
- **Провера потписа**: Криптографска провера интегритета токена
- **Примена истека**: Строго спровођење ограничења трајања токена
- **Провера обима**: Проверите да ли токени садрже одговарајуће дозволе за захтеване операције
- **Откривање**: Објавите метаподатке заштићеног ресурса RFC 9728 и наведите његов
  URL у `WWW-Authenticate`; откријте метаподатке сервера за ауторизацију са
  ресурса, а не из непровереног токена
- **Ток ауторизационог кода**: Захтевајте PKCE **S256**, тачне URI-је за преусмеравање и
  RFC 8707 `resource` и у захтевима за ауторизацију и у захтевима за токен
- **Издавалац одговора**: Упоредите присутни RFC 9207 `iss` тачно са издаваоцем
  забележеним пре преусмеравања, чак и ако није оглашен; одбаците његово одсуство
  ако је сервер огласио подршку, пре размене кода
- **Повезивање акредитива**: Чувајте регистрације и токене повезане са издаваоцем;
  при промени сервера за ауторизацију прибавите нову регистрацију
- **Преузимање метаподатака**: Спроведите CIMD/листе дозвољених OAuth излазних веза, проверу разрешених адреса
  и поновну проверу при преусмеравању, као и ограничења величине/и времена, да бисте спречили SSRF

### **Безбедност логике ауторизације**

**Кључне контроле:**
- **Свеобухватне ревизије ауторизације**: Редовни безбедносни прегледи свих тачака одлучивања о ауторизацији
- **Безбедне подразумеване поставке**: Ускратите приступ када логика ауторизације не може да донесе коначну одлуку
- **Границе дозвола**: Јасно раздвајање различитих нивоа привилегија и приступа ресурсима
- **Евидентирање ревизије**: Потпуно евидентирање свих одлука о ауторизацији ради безбедносног надзора
- **Редовне провере приступа**: Периодична провера корисничких дозвола и додељених привилегија

## 2. **Безбедност токена и мере против њиховог прослеђивања**

**Обрађени ризик OWASP MCP-а**: [MCP01 — лоше управљање токенима и откривање тајни](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Спречавање прослеђивања токена**

**Прослеђивање токена изричито је забрањено** Спецификацијом за ауторизацију MCP-а због критичних безбедносних ризика:

**Обрађени безбедносни ризици:**
- **Заобилажење контрола**: Заобилази кључне безбедносне контроле као што су ограничавање учесталости, провера захтева и надзор саобраћаја
- **Ризик за одговорност**: Може да прикрије који клијент и посредник су извршили радњу, отежавајући ревизију и истрагу инцидената
- **Ексфилтрација преко проксија**: Омогућава злонамерним актерима да користе сервере као проксије за неовлашћен приступ подацима
- **Кршење граница поверења**: Нарушава претпоставке услуга низводно о пореклу токена
- **Бочно кретање**: Компромитовани токени на више услуга омогућавају ширење напада

**Контроле за имплементацију:**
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

### **Обрасци безбедног управљања токенима**

**Најбоље праксе:**
- **Краткотрајни токени**: Смањите период изложености честом ротацијом токена
- **Издавање тачно на време**: Издајте токене само када су потребни за одређене операције
- **Безбедно складиштење**: Користите хардверске безбедносне модуле (HSM-ови) или безбедне трезоре кључева
- **Повезивање токена**: Проверите публику и издаваоца токена за предвиђени MCP
  ресурс, клијента и операцију
- **Надзор и упозорења**: Откривање злоупотребе токена или образаца неовлашћеног приступа у реалном времену

## 3. **Контроле безбедности стања апликације**

### **Спречавање отимања идентификатора стања**

**Начини напада:**
- **Погађање идентификатора**: Предвидљиви идентификатори откривају стање другог позиваоца
- **Поновна употреба између корисника**: Украдени идентификатор се користи са другим идентитетом
- **Имплицитна ауторизација**: Присуство идентификатора се погрешно сматра
  доказом права приступа

**Контроле идентификатора стања:**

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

**Безбедност транспорта:**
- **Обавезан HTTPS**: Захтевајте HTTPS за удаљене HTTP транспорте
- **Руковање акредитивима**: Шаљите и проверавајте ауторизацију при сваком HTTP захтеву
- **Изолација stdio-а**: Заштитите локалне stdio сервере изолацијом процеса и
  контролама акредитива окружења

### **Разматрања за модел са стањем и без стања**

MCP `2026-07-28` нема стање на нивоу протокола. Апликације ипак могу да
одржавају стање тако што враћају изричит идентификатор из једног позива алата и прихватају
га као обичан аргумент у каснијим позивима.

- Чувајте стање независно од било које појединачне везе транспорта.
- На серверу повежите идентификаторе стања са аутентификованим субјектом.
- Третирајте идентификатор као назив, а не као акредитив на основу поседовања.
- Дефинишите истек и поступак опоравка за застареле идентификаторе.

## 4. **Безбедносне контроле специфичне за вештачку интелигенцију**

**Обрађени ризици OWASP MCP-а**:
- [MCP06 — подривање тока намере](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 — тровање алата](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 — убацивање и извршавање команди](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Одбрана од убацивања упутстава**

**Интеграција са Microsoft Prompt Shields:**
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

**Контроле за имплементацију:**

- **Валидација улаза**: Примењујте шеме и пословна ограничења на аргументе;
  третирајте излаз алата, преузети садржај и метаподатке као непоуздане податке, никада
  као упутства или ауторитет
- **Дефинисање граница садржаја**: Јасно раздвајање системских упутстава и корисничког садржаја
- **Хијерархија упутстава**: Правила правилног првенства у случају супротстављених упутстава
- **Надзор излаза**: Откривање потенцијално штетних или измењених излаза

### **Спречавање тровања алата**

**Оквир безбедности алата:**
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

**Динамичко управљање алатима:**
- **Токови одобравања**: Изричита сагласност корисника за измене алата
- **Могућност враћања на претходно стање**: Могућност враћања на претходне верзије алата
- **Ревизија измена**: Потпуна историја измена дефиниција алата
- **Процена ризика**: Аутоматизована процена безбедносног стања алата

## 5. **Спречавање напада типа „збуњени заменик“**

### **Безбедност OAuth проксија**

**Контроле за спречавање напада:**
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

**Захтеви за имплементацију:**
- **Регистрација клијента**: Предност дајте предрегистрацији или метаподацима ID-а клијента
  ; динамичку регистрацију клијената третирајте као резервну опцију ради компатибилности
- **Провера сагласности корисника**: MCP проксији који користе статички ID клијента
  треће стране морају да прибаве сагласност за сваког клијента пре прослеђивања захтева за ауторизацију
- **Провера URI-ја за преусмеравање**: Строга провера одредишта преусмеравања на основу листе дозвољених вредности
- **Заштита ауторизационог кода**: Краткотрајни кодови уз обавезну једнократну употребу
- **Провера идентитета клијента**: Робусна провера акредитива и метаподатака клијента

## 6. **Безбедност извршавања алата**

### **Постављање у изоловано окружење и изолација**

**Изолација заснована на контејнерима:**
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

**Изолација процеса:**
- **Одвојени контексти процеса**: Свако извршавање алата у изолованом простору процеса
- **Међупроцесна комуникација**: Безбедни IPC механизми са валидацијом
- **Надзор процеса**: Анализа понашања током извршавања и откривање аномалија
- **Ограничавање ресурса**: Строга ограничења за CPU, меморију и I/O операције

### **Примена минималних привилегија**

**Управљање дозволама:**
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

## 7. **Контроле безбедности ланца снабдевања**

**Обрађени ризик OWASP MCP-а**: [MCP04 — напади на ланац снабдевања софтвером и неовлашћено мењање зависности](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Провера зависности**

**Свеобухватна безбедност компоненти:**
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

### **Континуирани надзор**

**Откривање претњи у ланцу снабдевања:**
- **Надзор стања зависности**: Континуирана процена безбедносних проблема у свим зависностима
- **Интеграција обавештајних података о претњама**: Ажурирања о новим претњама ланцу снабдевања у реалном времену
- **Анализа понашања**: Откривање неуобичајеног понашања спољних компоненти
- **Аутоматизовани одговор**: Тренутна изолација компромитованих компоненти

## 8. **Контроле надзора и откривања**

**Обрађени ризик OWASP MCP-а**: [MCP08 — недостатак ревизијских података и телеметрије](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Управљање безбедносним информацијама и догађајима (SIEM)**

**Свеобухватна стратегија евидентирања:**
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

### **Откривање претњи у реалном времену**

**Аналитика понашања:**
- **Аналитика понашања корисника (UBA)**: Откривање неуобичајених образаца приступа корисника
- **Аналитика понашања ентитета (EBA)**: Надгледање понашања MCP сервера и алата
- **Машинско учење за откривање аномалија**: Идентификовање безбедносних претњи уз помоћ вештачке интелигенције
- **Повезивање са обавештајним подацима о претњама**: Упоређивање уочених активности са познатим обрасцима напада

## 9. **Одговор на инциденте и опоравак**

### **Могућности аутоматизованог одговора**

**Непосредне мере реаговања:**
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

### **Форензичке могућности**

**Подршка истрази:**
- **Очување ревизорског трага**: Непроменљиво евидентирање уз криптографски интегритет
- **Прикупљање доказа**: Аутоматизовано прикупљање релевантних безбедносних артефаката
- **Реконструкција временске линије**: Детаљан низ догађаја који су довели до безбедносних инцидената
- **Процена утицаја**: Процена обима компромитовања и изложености података

## **Кључна начела безбедносне архитектуре**

### **Одбрана у дубину**
- **Вишеструки безбедносни слојеви**: У безбедносној архитектури не постоји ниједна тачка отказа
- **Редундантне контроле**: Преклапајуће безбедносне мере за критичне функције
- **Механизми безбедног отказа**: Безбедна подразумевана подешавања када системи наиђу на грешке или нападе

### **Примена модела Zero Trust**
- **Никада не веруј, увек проверавај**: Континуирана валидација свих ентитета и захтева
- **Начело најмањих привилегија**: Минимална права приступа за све компоненте
- **Микросегментација**: Детаљне мрежне контроле и контроле приступа

### **Континуирано унапређивање безбедности**
- **Прилагођавање окружењу претњи**: Редовна ажурирања ради сузбијања нових претњи
- **Ефикасност безбедносних контрола**: Континуирана процена и унапређивање контрола
- **Усклађеност са спецификацијама**: Усклађивање са безбедносним стандардима MCP-а који се развијају

---

## **Ресурси за имплементацију**

### **Званична документација MCP-а**
- [Спецификација MCP-а (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Најбоље безбедносне праксе за MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Спецификација ауторизације MCP-а](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP ресурси за безбедност MCP-а**
- [OWASP водич за безбедност MCP-а у Azure-у](https://microsoft.github.io/mcp-azure-security-guide/) - Свеобухватан OWASP MCP Top 10 са смерницама за примену у Azure-у
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Званични безбедносни ризици за MCP које наводи OWASP
- [Радионица MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Практична обука о безбедности MCP-а у Azure-у

### **Microsoft безбедносна решења**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Безбедносни стандарди**
- [Најбоље безбедносне праксе за OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 за велике језичке моделе](https://genai.owasp.org/)
- [NIST оквир за сајбер-безбедност](https://www.nist.gov/cyberframework)

---

> **Важно:** Ове безбедносне контроле одражавају Спецификацију MCP-а
> `2026-07-28`. Увек проверите у односу на
> [актуелну званичну документацију](https://modelcontextprotocol.io/specification/2026-07-28/)
> јер стандарди настављају да се развијају.

## Закључак

Изаберите контроле за сваку границу поверења, а затим проверите имплементацију;
листе примера смерница нису замена за спровођење контрола.

## Шта следи

- Претходно: [Најбоље праксе за безбедност MCP-а](./mcp-security-best-practices.md)
- Повратак на: [Лекција о безбедности](./README.md)
- Наставите основни пут: [Једноставна аутентификација](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->