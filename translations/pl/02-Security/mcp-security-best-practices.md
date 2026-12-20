# Najlepsze praktyki bezpieczeństwa MCP

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Poziom:** Dokumentacja dla średnio zaawansowanych i zaawansowanych. **Szacowany czas:** 30 minut,
bez czasu na konfigurację.

**Wymagania wstępne:** Najpierw ukończ [lekcję dotyczącą bezpieczeństwa](./README.md) .
**JWT** to format tokenu zawierający oświadczenia; jego odbiorca wskazuje zamierzoną
usługę, a zakres określa dozwolone operacje. W
[zaawansowanych terminach](./README.md#terms-for-the-advanced-references) omówiono MRTR,
PKCE i rejestrację klienta.

## Cele nauki

Po zapoznaniu się z tym dokumentem będziesz umieć:

- Rozróżniać walidację tokenów, własność stanu i kontrole zawartości narzędzi.
- Wybierać sekcje listy kontrolnej bezpieczeństwa stosowane podczas przeglądu serwera.

## Wybór ścieżki przeglądu

Zacznij od bezpieczeństwa tokenów, uchwytów stanu, zagrożeń związanych z AI i uprawnień
(sekcje 1–4). Sekcje 5–12 obejmują opcjonalne praktyki operacyjne i korporacyjne
. Dla każdej kontroli ustal, który komponent ją egzekwuje, oraz jakie
dowody należy sprawdzić; sama lista kontrolna nie zabezpiecza serwera.

**Sprawdź:** Jeśli wywołujący przedstawi prawidłowy token przeznaczony dla innego serwera, czy
ten serwer powinien go zaakceptować? Nie. Token musi być wystawiony dla tego serwera i spełniać jego
wymagania autoryzacyjne, w tym wszelkie wymagane zakresy.

> **Ważne:** Ten dokument odzwierciedla
> [Specyfikację MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> oraz oficjalne
> [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Postępuj zgodnie ze [specyfikacją autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [aktualną listą kontrolną modelu żądań](./README.md#secure-the-current-request-model).
Użyj [działającego przykładu autoryzacji](./samples/cimd-dcr-auth/README.md) aby
przećwiczyć walidację JWT przy każdym żądaniu i zakresy specyficzne dla operacji.

## Aktualne granice protokołu

MCP `2026-07-28` jest bezstanowy: bez `initialize`, nagłówków sesji protokołu ani
samodzielnego strumienia GET. Odkrywaj możliwości za pomocą `server/discover` i wysyłaj
zarezerwowane `_meta` pola przy każdym żądaniu. W HTTP odwzoruj wersję,
metodę i nazwaną operację w `MCP-Protocol-Version`, `Mcp-Method`, oraz
`Mcp-Name`. Weryfikuj `Host` i obecny `Origin`.

Wyniki zawierają `resultType`; przechowuj prywatnie wskazówki pamięci podręcznej zależne od wywołującego i
ponownie autoryzuj odczyty z pamięci podręcznej. Dodatkowe dane wejściowe korzystają z MRTR, a nie z niezależnych
żądań inicjowanych przez serwer. Powiąż chronione integralnościowo `requestState` z
wywołującym, pierwotną operacją i terminem ważności; ponownie autoryzuj ponowienia i egzekwuj
jednorazowe użycie, gdy jest wymagane.

## 🏔️ Praktyczne szkolenie z bezpieczeństwa

Aby zdobyć praktyczne doświadczenie we wdrażaniu, polecamy **[warsztaty MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — kompleksową, prowadzoną wyprawę po zabezpieczaniu serwerów MCP na platformie Azure. Warsztaty obejmują wszystkie zagrożenia z OWASP MCP Top 10, stosując metodologię „podatność → wykorzystanie → naprawa → weryfikacja”.

Wszystkie praktyki opisane w tym dokumencie są zgodne z **[przewodnikiem OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** zawierającym wskazówki dotyczące implementacji specyficznej dla platformy Azure.

## Podstawowe praktyki bezpieczeństwa dla implementacji MCP

Model Context Protocol stawia przed nami wyjątkowe wyzwania związane z bezpieczeństwem, które wykraczają
poza tradycyjne bezpieczeństwo oprogramowania. Te praktyki określają podstawowe
wymagania oraz zagrożenia specyficzne dla MCP, w tym wstrzykiwanie poleceń, zatruwanie
narzędzi, przejmowanie uchwytów stanu, problem zdezorientowanego zastępcy oraz
luki związane z przekazywaniem tokenów.

### **OBOWIĄZKOWE wymagania bezpieczeństwa** 

**Kluczowe wymagania specyfikacji MCP:**

> **NIE WOLNO**: serwerom MCP **NIE WOLNO** akceptować żadnych tokenów, które nie zostały jawnie wystawione dla serwera MCP
> 
> **MUSZĄ**: serwery MCP implementujące autoryzację **MUSZĄ** weryfikować WSZYSTKIE przychodzące żądania
>  
> **NIE WOLNO**: serwerom MCP **NIE WOLNO** traktować posiadania uchwytu stanu jako uwierzytelnienia
>
> **MUSZĄ**: serwery proxy MCP korzystające ze statycznego identyfikatora klienta strony trzeciej **MUSZĄ**
> uzyskać zgodę każdego klienta MCP przed przekazaniem żądania autoryzacji

---

## 1. **Bezpieczeństwo tokenów i uwierzytelnianie**

**Kontrole uwierzytelniania i autoryzacji:**
   - **Rygorystyczny przegląd autoryzacji**: Przeprowadzaj kompleksowe audyty logiki autoryzacji serwera MCP, aby zagwarantować, że do zasobów mają dostęp tylko zamierzeni użytkownicy i klienci
   - **Integracja z zewnętrznym dostawcą tożsamości**: Korzystaj z uznanych dostawców tożsamości, takich jak Microsoft Entra ID, zamiast tworzyć własne uwierzytelnianie
   - **Walidacja odbiorcy tokenu**: Zawsze sprawdzaj, czy tokeny zostały jawnie wystawione dla twojego serwera MCP — nigdy nie akceptuj tokenów pośrednich
   - **Prawidłowy cykl życia tokenu**: Wdrażaj bezpieczną rotację tokenów i zasady ich wygasania oraz zapobiegaj atakom polegającym na ponownym odtwarzaniu tokenów
   - **Odkrywanie zasobów**: Publikuj metadane RFC 9728 i `resource_metadata`
     wyzwanie; uwzględnij RFC 8707 `resource` w żądaniach autoryzacji i tokenu
   - **Powiązanie z wystawcą**: Przechowuj rejestracje i tokeny z kluczem będącym wystawcą oraz
     ponownie rejestruj się po wybraniu nowego serwera autoryzacji

**Bezpieczne przechowywanie tokenów:**
   - Używaj Azure Key Vault lub podobnych bezpiecznych magazynów poświadczeń do przechowywania wszystkich sekretów
   - Szyfruj tokeny zarówno w spoczynku, jak i podczas przesyłania
   - Regularnie rotuj poświadczenia i monitoruj nieautoryzowany dostęp

## 2. **Bezpieczeństwo uchwytów stanu i transportu**

**Bezpieczne praktyki dotyczące stanu aplikacji:**

- **Nieprzezroczyste uchwyty stanu**: Używaj bezpiecznych, niedeterministycznych uchwytów do
   stanu aplikacji zachowywanego między żądaniami
- **Powiązanie z konkretnym użytkownikiem**: Powiąż uchwyty po stronie serwera z uwierzytelnionym
   podmiotem i odrzucaj ponowne użycie przez innego użytkownika
- **Zarządzanie cyklem życia**: Wygaszaj i unieważniaj uchwyty, aby ograniczyć okna
   podatności
- **Autoryzacja każdego żądania**: Nigdy nie traktuj uchwytu stanu jako uwierzytelnienia;
   autoryzuj każde żądanie, w którym jest on przedstawiany

**Bezpieczeństwo warstwy transportowej:**

- Wymagaj HTTPS dla zdalnych transportów HTTP w środowisku produkcyjnym
- Używaj izolacji procesów i poświadczeń środowiskowych dla lokalnych serwerów stdio
- Konfiguruj nowoczesny TLS z prawidłową rotacją i walidacją certyfikatów

## 3. **Ochrona przed zagrożeniami związanymi z AI** 🤖

**Ochrona przed wstrzykiwaniem poleceń:**
   - **Microsoft Prompt Shields**: Wdrażaj AI Prompt Shields, aby zaawansowanie wykrywać i filtrować złośliwe instrukcje
   - **Walidacja danych wejściowych**: Waliduj argumenty i egzekwuj autoryzację; sama walidacja danych wejściowych nie zapobiega wszystkim atakom polegającym na wstrzykiwaniu poleceń ani atakom zdezorientowanego zastępcy
   - **Granice zawartości**: Traktuj dane wyjściowe narzędzi, teksty zasobów i metadane jako
     niezaufane dane. Separatory i klasyfikatory nie są kontrolami autoryzacji

**Zapobieganie zatruwaniu narzędzi:**
   - **Walidacja metadanych narzędzi**: Wdrażaj kontrole integralności definicji narzędzi i monitoruj nieoczekiwane zmiany
   - **Monitorowanie narzędzi dynamicznych**: Monitoruj zachowanie w czasie działania i skonfiguruj alerty dotyczące nieoczekiwanych wzorców wykonywania
   - **Przepływy pracy zatwierdzania**: Wymagaj wyraźnej zgody użytkownika na modyfikacje narzędzi i zmiany możliwości

## 4. **Kontrola dostępu i uprawnienia**

**Zasada najmniejszych uprawnień:**
   - Przyznawaj serwerom MCP wyłącznie minimalne uprawnienia wymagane do zamierzonych funkcji
   - Wdrażaj kontrolę dostępu opartą na rolach (RBAC) z precyzyjnie określonymi uprawnieniami
   - Regularnie weryfikuj uprawnienia i stale monitoruj eskalację uprawnień

**Kontrola uprawnień w czasie działania:**
   - Stosuj limity zasobów, aby zapobiegać atakom wyczerpującym zasoby
   - Używaj izolacji kontenerów dla środowisk wykonywania narzędzi  
   - Ogranicz dostęp do systemu plików do wyznaczonego obszaru po kanonikalizacji i rozwiązaniu dowiązań symbolicznych;
     jawne argumenty ścieżek i identyfikatory URI zasobów nie przyznają uprawnień
   - Wdrażaj dostęp just-in-time do funkcji administracyjnych

## 5. **Bezpieczeństwo i monitorowanie treści**

**Wdrażanie zabezpieczeń treści:**
   - **Integracja z Azure Content Safety**: Używaj Azure Content Safety do wykrywania szkodliwych treści, prób obejścia zabezpieczeń i naruszeń zasad
   - **Analiza zachowania**: Wdrażaj monitorowanie zachowania w czasie działania, aby wykrywać anomalie w działaniu serwera MCP i narzędzi
   - **Kompleksowe rejestrowanie zdarzeń**: Rejestruj wszystkie próby uwierzytelniania, wywołania narzędzi i zdarzenia bezpieczeństwa w bezpiecznym magazynie odpornym na manipulacje

**Ciągłe monitorowanie:**
   - Alerty w czasie rzeczywistym dotyczące podejrzanych wzorców i prób nieautoryzowanego dostępu  
   - Integracja z systemami SIEM w celu scentralizowanego zarządzania zdarzeniami bezpieczeństwa
   - Regularne audyty bezpieczeństwa i testy penetracyjne implementacji MCP

## 6. **Bezpieczeństwo łańcucha dostaw**

**Weryfikacja komponentów:**
   - **Skanowanie zależności**: Używaj automatycznego skanowania podatności wszystkich zależności oprogramowania i komponentów AI
   - **Walidacja pochodzenia**: Weryfikuj pochodzenie, licencje i integralność modeli, źródeł danych oraz usług zewnętrznych
   - **Podpisane pakiety**: Używaj pakietów podpisanych kryptograficznie i weryfikuj podpisy przed wdrożeniem

**Bezpieczny potok programistyczny:**
   - **GitHub Advanced Security**: Wdrażaj skanowanie sekretów, analizę zależności i statyczną analizę CodeQL
   - **CI/bezpieczeństwo CD**: Integruj walidację bezpieczeństwa z automatycznymi potokami wdrażania
   - **Integralność artefaktów**: Wdrażaj kryptograficzną weryfikację wdrożonych artefaktów i konfiguracji

## 7. **Bezpieczeństwo OAuth i zapobieganie problemowi zdezorientowanego zastępcy**

**Implementacja OAuth 2.1:**

- **PKCE**: Używaj przepływu kodu autoryzacyjnego z **S256**
- **Rejestracja klienta**: Preferuj dokumenty metadanych identyfikatora klienta (Client ID Metadata Documents) lub
  wstępną rejestrację; przestarzałej dynamicznej rejestracji klienta używaj tylko jako
  rozwiązania awaryjnego zapewniającego zgodność
- **Wyraźna zgoda**: Serwery proxy MCP korzystające ze statycznego identyfikatora klienta strony trzeciej muszą
  uzyskać zgodę każdego klienta MCP przed przekazaniem żądania autoryzacji
- **Walidacja URI przekierowania**: Wymagaj dokładnego sprawdzania URI przekierowania i identyfikatora klienta
- **Wystawca odpowiedzi**: Porównuj obecny nagłówek RFC 9207 `iss` dokładnie z
  zweryfikowanym wystawcą zapisanym przed przekierowaniem, nawet jeśli nie został on ogłoszony.
  Odrzucaj brakujący nagłówek `iss` gdy obsługa została ogłoszona, jeszcze przed wymianą kodu
- **CIMD i SSRF podczas odnajdywania**: Weryfikuj tożsamość metadanych i URI przekierowania.
  Ogranicz ruch wychodzący, rozwiązane adresy IP, przekierowania, zmiany DNS, rozmiary odpowiedzi i
  limity czasu; nie zakładaj, że adres URL HTTPS można bezpiecznie pobrać

### Uwagi dotyczące starszych rozwiązań

[Roots, Sampling, Logging i DCR są przestarzałe](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
ale nie zostały usunięte z tej wersji. Preferuj jawne argumenty ścieżek z ograniczeniem dostępu,
bezpośrednie interfejsy API dostawcy, stderr/OpenTelemetry oraz CIMD lub wstępną rejestrację.
Jeśli zachowano rejestrowanie zdarzeń protokołu, ustaw `io.modelcontextprotocol/logLevel` w
każdym żądaniu `_meta`; nie używaj trwałego ustawienia poziomu rejestrowania.

**Bezpieczeństwo serwerów proxy:**

- Zapobiegaj obchodzeniu autoryzacji przez wykorzystanie statycznego identyfikatora klienta
- Wdrażaj prawidłowe procesy uzyskiwania zgody na dostęp do interfejsów API stron trzecich
- Monitoruj kradzież kodów autoryzacyjnych i nieautoryzowany dostęp do API

## 8. **Reagowanie na incydenty i odzyskiwanie sprawności**

**Możliwości szybkiego reagowania:**
   - **Automatyczne reagowanie**: Wdrażaj zautomatyzowane systemy rotacji poświadczeń i powstrzymywania zagrożeń
   - **Procedury wycofywania zmian**: Możliwość szybkiego przywrócenia znanych, prawidłowych konfiguracji i komponentów
   - **Możliwości analizy kryminalistycznej**: Szczegółowe ścieżki audytu i rejestrowanie zdarzeń na potrzeby badania incydentów

**Komunikacja i koordynacja:**
   - Jasne procedury eskalacji incydentów bezpieczeństwa
   - Integracja z zespołami reagowania na incydenty w organizacji
   - Regularne symulacje incydentów bezpieczeństwa i ćwiczenia sztabowe

## 9. **Zgodność i zarządzanie**

**Zgodność z przepisami:**
   - Zapewnij zgodność implementacji MCP z wymaganiami branżowymi (GDPR, HIPAA, SOC 2)
   - Wdrażaj klasyfikację danych i mechanizmy ochrony prywatności dla przetwarzania danych przez AI
   - Prowadź kompleksową dokumentację na potrzeby audytów zgodności

**Zarządzanie zmianami:**
   - Formalne procesy przeglądu bezpieczeństwa wszystkich modyfikacji systemów MCP
   - Kontrola wersji i procesy zatwierdzania zmian konfiguracji
   - Regularne oceny zgodności i analizy luk

## 10. **Zaawansowane mechanizmy bezpieczeństwa**

**Architektura Zero Trust:**
   - **Nigdy nie ufaj, zawsze weryfikuj**: Ciągła weryfikacja użytkowników, urządzeń i połączeń
   - **Mikrosegmentacja**: Precyzyjne mechanizmy kontroli sieci izolujące poszczególne komponenty MCP
   - **Dostęp warunkowy**: Mechanizmy kontroli dostępu oparte na ryzyku, dostosowujące się do bieżącego kontekstu i zachowania

**Ochrona aplikacji w czasie działania:**
   - **Samoochrona aplikacji w czasie działania (RASP)**: Wdrażaj techniki RASP w celu wykrywania zagrożeń w czasie rzeczywistym
   - **Monitorowanie wydajności aplikacji**: Monitoruj anomalie wydajności, które mogą wskazywać na ataki
   - **Dynamiczne zasady bezpieczeństwa**: Wdrażaj zasady bezpieczeństwa dostosowujące się do aktualnego krajobrazu zagrożeń

## 11. **Integracja z ekosystemem zabezpieczeń Microsoft**

**Kompleksowe zabezpieczenia Microsoft:**
   - **Microsoft Defender for Cloud**: Zarządzanie stanem zabezpieczeń chmury dla obciążeń MCP
   - **Azure Sentinel**: Natywne dla chmury funkcje SIEM i SOAR służące zaawansowanemu wykrywaniu zagrożeń
   - **Microsoft Purview**: Zarządzanie danymi i zgodnością dla przepływów pracy AI oraz źródeł danych

**Zarządzanie tożsamością i dostępem:**
   - **Microsoft Entra ID**: Korporacyjne zarządzanie tożsamością z zasadami dostępu warunkowego
   - **Zarządzanie tożsamościami uprzywilejowanymi (PIM)**: Dostęp just-in-time i procesy zatwierdzania funkcji administracyjnych
   - **Ochrona tożsamości**: Dostęp warunkowy oparty na ryzyku i automatyczne reagowanie na zagrożenia

## 12. **Ciągły rozwój zabezpieczeń**

**Bądź na bieżąco:**
   - **Monitorowanie specyfikacji**: Regularnie przeglądaj aktualizacje specyfikacji MCP i zmiany wytycznych dotyczących bezpieczeństwa
   - **Analiza informacji o zagrożeniach**: Integracja źródeł informacji o zagrożeniach specyficznych dla AI i wskaźników naruszenia bezpieczeństwa
   - **Zaangażowanie społeczności bezpieczeństwa**: Aktywnie uczestnicz w społeczności zajmującej się bezpieczeństwem MCP i programach ujawniania podatności

**Adaptacyjne zabezpieczenia:**
   - **Bezpieczeństwo uczenia maszynowego**: Używaj wykrywania anomalii opartego na uczeniu maszynowym do identyfikowania nowych wzorców ataków
   - **Predykcyjna analiza bezpieczeństwa**: Wdrażaj modele predykcyjne do proaktywnego identyfikowania zagrożeń
   - **Automatyzacja bezpieczeństwa**: Automatyczne aktualizacje zasad bezpieczeństwa na podstawie informacji o zagrożeniach i zmian specyfikacji

---

## **Kluczowe zasoby dotyczące bezpieczeństwa**

### **Oficjalna dokumentacja MCP**
- [Specyfikacja MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specyfikacja autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Zasoby OWASP dotyczące bezpieczeństwa MCP**
- [Przewodnik OWASP dotyczący bezpieczeństwa MCP w Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Kompleksowe OWASP MCP Top 10 wraz z implementacją w Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Oficjalne zagrożenia bezpieczeństwa MCP opracowane przez OWASP
- [Warsztaty szczytu bezpieczeństwa MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktyczne szkolenie z bezpieczeństwa MCP w Azure

### **Rozwiązania zabezpieczeń firmy Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Zabezpieczenia Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Standardy bezpieczeństwa**
- [Najlepsze praktyki bezpieczeństwa OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 dla dużych modeli językowych](https://genai.owasp.org/)
- [Ramy zarządzania ryzykiem AI NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Przewodniki dotyczące implementacji**
- [Brama uwierzytelniania MCP w Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID z serwerami MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Informacja dotycząca bezpieczeństwa:** Praktyki bezpieczeństwa MCP szybko ewoluują. Zawsze sprawdzaj
> zgodność z aktualną [specyfikacją MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> oraz [oficjalną dokumentacją dotyczącą bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> przed wdrożeniem.

## Najważniejsze wnioski

Weryfikacja tokenów, decyzje dotyczące dostępu, kontrole własności stanu oraz inspekcja treści
chronią różne granice. Żaden z tych mechanizmów nie zastępuje pozostałych.

## Co dalej

- Poprzednia: [Skrócona karta bezpieczeństwa](./mcp-best-practices.md)
- Opcjonalnie dalej: [Mechanizmy kontroli bezpieczeństwa MCP](./mcp-security-controls.md)
- Wróć do: [Przegląd modułu bezpieczeństwa](./README.md)
- Kontynuuj główną ścieżkę: [Proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->