# Mechanizmy bezpieczeństwa MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Poziom:** Zaawansowany materiał referencyjny. **Szacowany czas:** 40 minut, bez czasu na konfigurację.

**Wymagania wstępne:** Najpierw ukończ [lekcję o bezpieczeństwie](./README.md) oraz zapoznaj się z
[materiałem referencyjnym dotyczącym najlepszych praktyk bezpieczeństwa](./mcp-security-best-practices.md) .
Odbiorcy **tokenu** określa usługę, dla której jest przeznaczony; **zakres** wskazuje
dozwolone działanie. Poniższe [zaawansowane pojęcia](./README.md#terms-for-the-advanced-references)
definiują terminy dotyczące OAuth i modelu żądań, używane poniżej. Bloki YAML to
przykładowe zasady, a nie wykonywalna konfiguracja.

## Cele nauczania

Po zapoznaniu się z tym materiałem będziesz umieć:

- Powiązać żądane działanie z mechanizmami kontroli autoryzacji, stanu i obsługi treści.
- Określić, co zapewnia dany mechanizm kontroli i co nadal wymaga niezależnej weryfikacji.

## Stosowanie mechanizmów kontroli

Przy pierwszym przeglądzie przeczytaj sekcje 1–4: autoryzacja żądań, tokeny, stan
i niezaufana zawartość. Wybierz rzeczywistą operację i zanotuj wywołującego,
zasób, wymagane uprawnienie oraz zachowanie w przypadku niepowodzenia weryfikacji.
Sekcje 5–9 obejmują dodatkowe mechanizmy kontroli proxy, izolacji, łańcucha dostaw i operacyjne
przeznaczone dla bardziej złożonych systemów.

**Sprawdź:** Wywołujący ma prawidłowy token i uchwyt należący do innego użytkownika.
Czy serwer może zwrócić dane tego użytkownika? Nie. Musi sprawdzić, czy uwierzytelniony
wywołujący jest uprawniony do korzystania z tego uchwytu; nieodgadniony uchwyt nie jest dowodem
własności. Nie kopiuj przykładowego YAML do konfiguracji produkcyjnej.

> **Aktualny standard:** Ten dokument odzwierciedla
> [Specyfikację MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> oraz oficjalne
> [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Korzystaj z [aktualnych wymagań dotyczących autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [listy kontrolnej modelu żądań i OAuth z modułu](./README.md#secure-the-current-request-model)
wraz z tymi mechanizmami kontroli. Wykonywalny przykład [autoryzacji](./samples/cimd-dcr-auth/README.md)
korzysta z SDK 2.4.0 i nowoczesnej obsługi wyłącznie przez HTTP.

## Granice żądań

Autoryzuj każde żądanie POST niezależnie. Wymagaj zarezerwowanych pól `_meta`
żądania i ich zgodności z `MCP-Protocol-Version`, `Mcp-Method`, a także wymaganych
`Mcp-Name` nagłówków. Weryfikuj `Host` oraz obecność `Origin`, również za
proxy; ufaj nagłówkom przekazywanym dalej wyłącznie wtedy, gdy pochodzą od jawnie zaufanego proxy.
W MCP nie ma uzgadniania inicjalizacyjnego, identyfikatora sesji, punktu końcowego zdarzeń GET ani
przyznawania uprawnień na całą sesję `2026-07-28`.

Używaj `server/discover` do określania możliwości. Wyniki z pamięci podręcznej zależne od wywołującego przechowuj jako
prywatne (`cacheScope: "private"`); `ttlMs` to wskazówka dotycząca aktualności, a nie uprawnienie
do pomijania autoryzacji. Wyniki używają `resultType`; ponawiane żądania MRTR przenoszą
`inputResponses` i nieprzezroczyste `requestState` oraz wymagają tych samych kontroli autoryzacji
co pierwotne wywołanie. Chroń wrażliwy stan przed modyfikacją,
ponownym użyciem przez innych użytkowników, wygaśnięciem i powtórzeniem.

Model Context Protocol (MCP) znacząco dojrzał, wprowadzając ulepszone mechanizmy bezpieczeństwa, które przeciwdziałają zarówno tradycyjnym zagrożeniom bezpieczeństwa oprogramowania, jak i zagrożeniom specyficznym dla AI. Ten dokument przedstawia kompleksowe mechanizmy bezpieczeństwa dla bezpiecznych implementacji MCP, zgodne z ramami OWASP MCP Top 10.

## 🏔️ Praktyczne szkolenie z bezpieczeństwa

Aby zdobyć praktyczne doświadczenie we wdrażaniu zabezpieczeń, polecamy **[warsztaty MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — kompleksową, prowadzoną wyprawę po zabezpieczaniu serwerów MCP na platformie Azure, wykorzystującą metodologię „podatny → wykorzystanie luki → naprawa → weryfikacja”.

Wszystkie mechanizmy bezpieczeństwa w tym dokumencie są zgodne z **[Przewodnikiem bezpieczeństwa OWASP MCP dla platformy Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, który zawiera architektury referencyjne i wskazówki dotyczące implementacji specyficzne dla platformy Azure, odnoszące się do zagrożeń OWASP MCP Top 10.

## **OBOWIĄZKOWE wymagania bezpieczeństwa**

### **Krytyczne zakazy wynikające ze specyfikacji MCP:**

> **ZAKAZANE**: serwery MCP **NIE MOGĄ** akceptować tokenów, które nie zostały jawnie wystawione dla serwera MCP
>
> **ZAKAZANE**: serwery MCP **NIE MOGĄ** traktować posiadania uchwytu stanu jako uwierzytelnienia
>
> **WYMAGANE**: serwery MCP implementujące autoryzację **MUSZĄ** weryfikować WSZYSTKIE żądania przychodzące
>
> **OBOWIĄZKOWE**: serwery proxy MCP używające statycznego identyfikatora klienta strony trzeciej
> **MUSZĄ** uzyskać zgodę każdego klienta MCP przed przekazaniem żądania autoryzacji

---

## 1. **Mechanizmy kontroli uwierzytelniania i autoryzacji**

### **Integracja z zewnętrznym dostawcą tożsamości**

**Specyfikacja MCP `2026-07-28`** umożliwia serwerom MCP delegowanie
uwierzytelniania zewnętrznym dostawcom tożsamości. Autoryzacja dla transportów
HTTP jest oceniana dla każdego żądania; lokalne serwery stdio pobierają poświadczenia
ze swojego środowiska.

**Uwzględniane ryzyko OWASP MCP**: [MCP07 — niewystarczające uwierzytelnianie i autoryzacja](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Korzyści dla bezpieczeństwa:**
1. **Ograniczenie ryzyka związanego z niestandardowym uwierzytelnianiem**: Pozwala uniknąć samodzielnej implementacji dostawcy tożsamości; serwer nadal musi weryfikować tokeny i egzekwować uprawnienia
2. **Zabezpieczenia klasy korporacyjnej**: Wykorzystuje sprawdzonych dostawców tożsamości, takich jak Microsoft Entra ID, oferujących zaawansowane funkcje bezpieczeństwa
3. **Scentralizowane zarządzanie tożsamością**: Upraszcza zarządzanie cyklem życia użytkowników, kontrolę dostępu i audyt zgodności
4. **Uwierzytelnianie wieloskładnikowe**: Dziedziczy funkcje MFA od korporacyjnych dostawców tożsamości
5. **Zasady dostępu warunkowego**: Korzysta z kontroli dostępu opartej na ryzyku i adaptacyjnego uwierzytelniania

**Wymagania dotyczące implementacji:**
- **Rejestracja klienta**: Preferuj dokumenty metadanych identyfikatora klienta lub
  wstępną rejestrację; używaj przestarzałej dynamicznej rejestracji klienta wyłącznie ze względu na
  zgodność
- **Weryfikacja odbiorcy tokenu**: Sprawdzaj, czy wszystkie tokeny zostały jawnie wystawione dla serwera MCP
- **Weryfikacja wystawcy**: Sprawdzaj, czy wystawca tokenu odpowiada oczekiwanemu dostawcy tożsamości
- **Weryfikacja podpisu**: Kryptograficzna weryfikacja integralności tokenu
- **Egzekwowanie wygaśnięcia**: Ścisłe egzekwowanie limitów czasu życia tokenów
- **Weryfikacja zakresu**: Upewnij się, że tokeny zawierają odpowiednie uprawnienia do żądanych operacji
- **Odnajdywanie**: Udostępniaj metadane chronionego zasobu RFC 9728 i publikuj jego
  adres URL w `WWW-Authenticate`; metadane serwera autoryzacji pobieraj z
  zasobu, a nie z nieweryfikowanego tokenu
- **Przepływ kodu autoryzacyjnego**: Wymagaj PKCE **S256**, dokładnych URI przekierowania oraz
  RFC 8707 `resource` zarówno w żądaniach autoryzacji, jak i tokenu
- **Wystawca odpowiedzi**: Porównuj otrzymany RFC 9207 `iss` dokładnie z wystawcą
  zapisanym przed przekierowaniem, nawet jeśli nie ogłoszono obsługi; odrzucaj jego brak
  przed wymianą kodu, jeśli serwer ogłosił obsługę
- **Powiązanie poświadczeń**: Przechowuj rejestracje i tokeny z kluczem będącym wystawcą;
  uzyskuj nową rejestrację po zmianie serwerów autoryzacji
- **Pobieranie metadanych**: Egzekwuj CIMD/listy dozwolonych połączeń wychodzących OAuth, weryfikację
  rozwiązanych adresów, ponowną weryfikację przekierowań oraz limity/rozmiaru i czasu, aby zapobiec SSRF

### **Bezpieczeństwo logiki autoryzacji**

**Kluczowe mechanizmy kontroli:**
- **Kompleksowe audyty autoryzacji**: Regularne przeglądy bezpieczeństwa wszystkich punktów podejmowania decyzji autoryzacyjnych
- **Domyślne ustawienia bezpieczne**: Odmów dostępu, gdy logika autoryzacji nie może podjąć jednoznacznej decyzji
- **Granice uprawnień**: Wyraźne oddzielenie różnych poziomów uprawnień i dostępu do zasobów
- **Rejestrowanie audytowe**: Kompletne rejestrowanie wszystkich decyzji autoryzacyjnych na potrzeby monitorowania bezpieczeństwa
- **Regularne przeglądy dostępu**: Okresowa weryfikacja uprawnień użytkowników i przypisanych przywilejów

## 2. **Bezpieczeństwo tokenów i mechanizmy zapobiegające przekazywaniu tokenów**

**Uwzględniane ryzyko OWASP MCP**: [MCP01 — niewłaściwe zarządzanie tokenami i ujawnienie sekretów](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Zapobieganie przekazywaniu tokenów**

**Przekazywanie tokenów jest wyraźnie zabronione** w specyfikacji autoryzacji MCP z powodu krytycznych zagrożeń bezpieczeństwa:

**Uwzględniane zagrożenia bezpieczeństwa:**
- **Obejście mechanizmów kontroli**: Omija istotne mechanizmy, takie jak ograniczanie częstotliwości, weryfikacja żądań i monitorowanie ruchu
- **Ryzyko dla rozliczalności**: Może utrudnić ustalenie, który klient i pośrednik wykonali działanie, komplikując audyt i badanie incydentów
- **Eksfiltracja przez proxy**: Umożliwia złośliwym podmiotom używanie serwerów jako serwerów proxy w celu nieautoryzowanego dostępu do danych
- **Naruszenie granic zaufania**: Podważa założenia usług podrzędnych dotyczące zaufania do pochodzenia tokenów
- **Ruch boczny**: Przejęte tokeny używane w wielu usługach umożliwiają rozszerzenie zakresu ataku

**Mechanizmy kontroli implementacji:**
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

### **Bezpieczne wzorce zarządzania tokenami**

**Najlepsze praktyki:**
- **Tokeny krótkotrwałe**: Ograniczaj czas narażenia dzięki częstej rotacji tokenów
- **Wystawianie na żądanie**: Wystawiaj tokeny tylko wtedy, gdy są potrzebne do konkretnych operacji
- **Bezpieczne przechowywanie**: Używaj sprzętowych modułów bezpieczeństwa (HSM) lub bezpiecznych magazynów kluczy
- **Powiązanie tokenu**: Weryfikuj odbiorcę i wystawcę tokenu dla docelowego
  zasobu, klienta i operacji MCP
- **Monitorowanie i alerty**: Wykrywaj w czasie rzeczywistym niewłaściwe użycie tokenów lub wzorce nieautoryzowanego dostępu

## 3. **Mechanizmy kontroli bezpieczeństwa stanu aplikacji**

### **Zapobieganie przejęciu uchwytów stanu**

**Uwzględniane wektory ataku:**
- **Odgadywanie uchwytu**: Przewidywalne identyfikatory ujawniają stan innego wywołującego
- **Ponowne użycie między użytkownikami**: Skradziony uchwyt jest używany z inną tożsamością
- **Niejawna autoryzacja**: Posiadanie uchwytu jest błędnie traktowane jako
  dowód dostępu

**Mechanizmy kontroli uchwytów stanu:**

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

**Bezpieczeństwo transportu:**
- **Wymuszanie HTTPS**: Wymagaj HTTPS dla zdalnych transportów HTTP
- **Obsługa poświadczeń**: Wysyłaj i weryfikuj autoryzację przy każdym żądaniu HTTP
- **Izolacja stdio**: Chroń lokalne serwery stdio za pomocą izolacji procesów i
  mechanizmów kontroli poświadczeń środowiskowych

### **Uwagi dotyczące stanu i bezstanowości**

MCP `2026-07-28` jest bezstanowy na poziomie protokołu. Aplikacje mogą jednak
utrzymywać stan, zwracając jawny uchwyt z jednego wywołania narzędzia i przyjmując
go jako zwykły argument w kolejnych wywołaniach.

- Przechowuj stan niezależnie od pojedynczego połączenia transportowego.
- Powiąż uchwyty stanu po stronie serwera z uwierzytelnionym podmiotem.
- Traktuj uchwyt jako nazwę, a nie poświadczenie typu bearer.
- Określ zachowanie dotyczące wygaśnięcia i odzyskiwania dla nieaktualnych uchwytów.

## 4. **Mechanizmy bezpieczeństwa specyficzne dla AI**

**Uwzględniane zagrożenia OWASP MCP**:
- [MCP06 — podważanie przepływu intencji](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 — zatruwanie narzędzi](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 — wstrzykiwanie i wykonywanie poleceń](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Ochrona przed wstrzykiwaniem promptów**

**Integracja z Microsoft Prompt Shields:**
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

**Mechanizmy kontroli implementacji:**

- **Walidacja danych wejściowych**: Egzekwuj schematy i ograniczenia biznesowe dotyczące argumentów;
  traktuj wyniki narzędzi, pobraną zawartość i metadane jako niezaufane dane, nigdy
  jako instrukcje ani źródło uprawnień
- **Definiowanie granic treści**: Wyraźne oddzielenie instrukcji systemowych od treści użytkownika
- **Hierarchia instrukcji**: Prawidłowe reguły pierwszeństwa dla sprzecznych instrukcji
- **Monitorowanie wyników**: Wykrywanie potencjalnie szkodliwych lub zmanipulowanych wyników

### **Zapobieganie zatruwaniu narzędzi**

**Struktura bezpieczeństwa narzędzi:**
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

**Dynamiczne zarządzanie narzędziami:**
- **Procesy zatwierdzania**: Wyraźna zgoda użytkownika na modyfikacje narzędzi
- **Możliwość wycofania zmian**: Możliwość przywrócenia poprzednich wersji narzędzi
- **Audyt zmian**: Pełna historia modyfikacji definicji narzędzi
- **Ocena ryzyka**: Automatyczna ocena poziomu bezpieczeństwa narzędzi

## 5. **Zapobieganie atakom typu Confused Deputy**

### **Bezpieczeństwo proxy OAuth**

**Mechanizmy zapobiegania atakom:**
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

**Wymagania dotyczące implementacji:**
- **Rejestracja klienta**: Preferuj wstępną rejestrację lub dokumenty metadanych identyfikatora klienta
  ; traktuj dynamiczną rejestrację klienta jako rozwiązanie awaryjne zapewniające zgodność
- **Weryfikacja zgody użytkownika**: Proxy MCP używające statycznego identyfikatora klienta strony trzeciej
  muszą uzyskać zgodę każdego klienta przed przekazaniem żądania autoryzacji
- **Weryfikacja URI przekierowania**: Ścisła weryfikacja miejsc docelowych przekierowań na podstawie listy dozwolonych
- **Ochrona kodu autoryzacyjnego**: Kody krótkotrwałe z wymuszeniem jednokrotnego użycia
- **Weryfikacja tożsamości klienta**: Solidna weryfikacja poświadczeń i metadanych klienta

## 6. **Bezpieczeństwo wykonywania narzędzi**

### **Piaskownica i izolacja**

**Izolacja oparta na kontenerach:**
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

**Izolacja procesów:**
- **Oddzielne konteksty procesów**: Każde narzędzie jest wykonywane w odizolowanej przestrzeni procesowej
- **Komunikacja międzyprocesowa**: Bezpieczne mechanizmy IPC z walidacją
- **Monitorowanie procesów**: Analiza zachowania podczas działania i wykrywanie anomalii
- **Egzekwowanie limitów zasobów**: Twarde limity procesora, pamięci i operacji/wejścia/wyjścia

### **Implementacja zasady najmniejszych uprawnień**

**Zarządzanie uprawnieniami:**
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

## 7. **Mechanizmy kontroli bezpieczeństwa łańcucha dostaw**

**Uwzględniane ryzyko OWASP MCP**: [MCP04 — ataki na łańcuch dostaw oprogramowania i manipulowanie zależnościami](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Weryfikacja zależności**

**Kompleksowe bezpieczeństwo komponentów:**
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

### **Ciągłe monitorowanie**

**Wykrywanie zagrożeń w łańcuchu dostaw:**
- **Monitorowanie kondycji zależności**: Ciągła ocena wszystkich zależności pod kątem problemów bezpieczeństwa
- **Integracja z analizą zagrożeń**: Aktualizacje w czasie rzeczywistym dotyczące pojawiających się zagrożeń w łańcuchu dostaw
- **Analiza behawioralna**: Wykrywanie nietypowego zachowania komponentów zewnętrznych
- **Automatyczna reakcja**: Natychmiastowe izolowanie przejętych komponentów

## 8. **Mechanizmy kontroli monitorowania i wykrywania**

**Uwzględniane ryzyko OWASP MCP**: [MCP08 — brak audytu i telemetrii](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Zarządzanie informacjami i zdarzeniami związanymi z bezpieczeństwem (SIEM)**

**Kompleksowa strategia rejestrowania zdarzeń:**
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

### **Wykrywanie zagrożeń w czasie rzeczywistym**

**Analityka behawioralna:**
- **Analityka zachowań użytkowników (UBA)**: Wykrywanie nietypowych wzorców dostępu użytkowników
- **Analityka zachowań jednostek (EBA)**: Monitorowanie zachowania serwera MCP i narzędzi
- **Wykrywanie anomalii za pomocą uczenia maszynowego**: Identyfikacja zagrożeń bezpieczeństwa wspomagana przez AI
- **Korelacja z informacjami o zagrożeniach**: Dopasowywanie zaobserwowanych działań do znanych wzorców ataków

## 9. **Reagowanie na incydenty i odzyskiwanie sprawności**

### **Możliwości automatycznego reagowania**

**Natychmiastowe działania reagujące:**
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

### **Możliwości analizy kryminalistycznej**

**Wsparcie w prowadzeniu dochodzeń:**
- **Zachowanie ścieżki audytu**: Niezmienialne rejestrowanie z integralnością kryptograficzną
- **Gromadzenie dowodów**: Automatyczne zbieranie odpowiednich artefaktów związanych z bezpieczeństwem
- **Odtwarzanie osi czasu**: Szczegółowa sekwencja zdarzeń prowadzących do incydentów bezpieczeństwa
- **Ocena wpływu**: Ocena zakresu naruszenia bezpieczeństwa i ujawnienia danych

## **Kluczowe zasady architektury bezpieczeństwa**

### **Obrona warstwowa**
- **Wiele warstw zabezpieczeń**: Brak pojedynczego punktu awarii w architekturze bezpieczeństwa
- **Nadmiarowe zabezpieczenia**: Nakładające się środki bezpieczeństwa dla kluczowych funkcji
- **Mechanizmy fail-safe**: Bezpieczne ustawienia domyślne na wypadek błędów lub ataków na systemy

### **Wdrażanie modelu Zero Trust**
- **Nigdy nie ufaj, zawsze weryfikuj**: Ciągła weryfikacja wszystkich jednostek i żądań
- **Zasada najmniejszych uprawnień**: Minimalne uprawnienia dostępu dla wszystkich komponentów
- **Mikrosegmentacja**: Szczegółowa kontrola sieci i dostępu

### **Ciągły rozwój zabezpieczeń**
- **Dostosowywanie do zmieniającego się krajobrazu zagrożeń**: Regularne aktualizacje w celu uwzględnienia nowych zagrożeń
- **Skuteczność zabezpieczeń**: Ciągła ocena i doskonalenie zabezpieczeń
- **Zgodność ze specyfikacjami**: Dostosowanie do zmieniających się standardów bezpieczeństwa MCP

---

## **Materiały wdrożeniowe**

### **Oficjalna dokumentacja MCP**
- [Specyfikacja MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specyfikacja autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Materiały OWASP dotyczące bezpieczeństwa MCP**
- [Przewodnik OWASP dotyczący zabezpieczania MCP na platformie Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Kompleksowe zestawienie OWASP MCP Top 10 wraz z wdrożeniem na platformie Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficjalne zagrożenia bezpieczeństwa MCP opracowane przez OWASP
- [Warsztaty podczas szczytu bezpieczeństwa MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktyczne szkolenie z bezpieczeństwa MCP na platformie Azure

### **Rozwiązania Microsoft Security**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Standardy bezpieczeństwa**
- [Najlepsze praktyki bezpieczeństwa OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 dla dużych modeli językowych](https://genai.owasp.org/)
- [Ramy cyberbezpieczeństwa NIST](https://www.nist.gov/cyberframework)

---

> **Ważne:** Te mechanizmy kontroli bezpieczeństwa odzwierciedlają specyfikację MCP
> `2026-07-28`. Zawsze sprawdzaj je w
> [aktualnej oficjalnej dokumentacji](https://modelcontextprotocol.io/specification/2026-07-28/)
> ponieważ standardy wciąż się zmieniają.

## Najważniejszy wniosek

Dobierz zabezpieczenia do każdej granicy zaufania, a następnie zweryfikuj ich wdrożenie;
przykładowe listy zasad nie zastępują egzekwowania zabezpieczeń.

## Co dalej

- Poprzednia: [Najlepsze praktyki bezpieczeństwa MCP](./mcp-security-best-practices.md)
- Wróć do: [Lekcja o bezpieczeństwie](./README.md)
- Kontynuuj główną ścieżkę: [Proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->