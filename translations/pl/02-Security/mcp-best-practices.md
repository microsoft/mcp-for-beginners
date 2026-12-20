# Skrócona ściągawka dotycząca bezpieczeństwa MCP

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Poziom:** Materiały dla osób średnio zaawansowanych. **Szacowany czas:** 30 minut, nie licząc
konfiguracji.

**Wymagania wstępne:** Najpierw ukończ [lekcję dotyczącą bezpieczeństwa](./README.md) . Odbiorcy
tokena **określają** usługę, dla której jest przeznaczony; jego **zakres**
określa dozwoloną operację. Zobacz [zaawansowane pojęcia](./README.md#terms-for-the-advanced-references)
dotyczące protokołu OAuth i żądań.

## Cele nauki

Po przeczytaniu tego materiału będziesz umieć:

- Wskazać kontrole uwierzytelniania, autoryzacji i obsługi danych wejściowych dla narzędzia.
- Wyjaśnić, dlaczego uchwyt stanu ani filtr treści nie przyznają uprawnień.

## Jak korzystać z tego materiału

Przy pierwszym przeglądzie skup się na obowiązkowych kontrolach, walidacji danych wejściowych,
uwierzytelnianiu i stanie aplikacji. Pozostałe sekcje zawierają opcjonalne
pomysły dotyczące bardziej złożonych wdrożeń, a nie listę produktów, które trzeba zainstalować.
Na przykład, jeśli narzędzie odczytuje plik, sprawdź, czy wywołujący ma prawo go odczytać
i czy rozwiązana ścieżka pozostaje w dozwolonym katalogu.

**Sprawdzenie:** Czy nieprzewidywalny uchwyt pliku wystarczy, aby autoryzować odczyt?
Nie. Przy każdym żądaniu weryfikuj wywołującego i jego uprawnienia dostępu do konkretnego pliku.
Skorzystaj z [materiału o kontrolach](./mcp-security-controls.md) zawierającego dokładniejszy przegląd.

Ten kompleksowy przewodnik przedstawia podstawowe najlepsze praktyki bezpieczeństwa dotyczące
wdrażania systemów Model Context Protocol (MCP) w oparciu o
**specyfikację MCP z 2026-07-28** oraz aktualne standardy branżowe. Te
praktyki uwzględniają zarówno tradycyjne zagrożenia bezpieczeństwa, jak i zagrożenia specyficzne dla AI,
charakterystyczne dla wdrożeń MCP.

Wymagania dotyczące protokołu znajdziesz w [specyfikacji `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[wymaganiach dotyczących autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
oraz [oficjalnych wytycznych dotyczących bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
.

## Aktualny model żądań

W każdym żądaniu wysyłaj zarezerwowaną wersję protokołu, tożsamość klienta i jego możliwości, używając
`_meta` w każdym żądaniu. HTTP wymaga także `MCP-Protocol-Version`,
`Mcp-Method`, a w przypadku nazwanych operacji `Mcp-Name` . Używaj `server/discover`;
— nie ma uzgadniania ani sesji protokołu. Przed przekazaniem żądania dalej sprawdzaj Host i Origin. Używaj
oraz wskazówek dotyczących prywatnej pamięci podręcznej dla danych zależnych od wywołującego. `resultType` i prywatnych wskazówek dotyczących pamięci podręcznej dla danych zależnych od wywołującego.

Używaj MRTR w przypadku dodatkowych danych wejściowych, ponownie autoryzuj każdą ponowioną próbę i wiąż chronione
`requestState` z podmiotem, operacją i terminem ważności. Traktuj wyniki narzędzi i
tekst zasobów jako niezaufane dane. Do przechowywania stanu aplikacji używaj jawnych argumentów i uchwytów powiązanych z podmiotem,
a nie połączenia. Zobacz
[pełną listę kontrolną modelu żądań](./README.md#secure-the-current-request-model)
oraz [przykład autoryzacji](./samples/cimd-dcr-auth/README.md).

## Krytyczne wymagania bezpieczeństwa

### Obowiązkowe kontrole bezpieczeństwa (Wymagania MUST)

1. **Walidacja tokenów**: Serwery MCP **NIE MOGĄ** akceptować tokenów, które nie zostały jawnie wystawione dla danego serwera MCP
2. **Weryfikacja autoryzacji**: Serwery MCP obsługujące autoryzację **MUSZĄ** weryfikować WSZYSTKIE przychodzące żądania
3. **Zgoda użytkownika**: Serwery proxy MCP używające statycznych identyfikatorów klientów stron trzecich **MUSZĄ** uzyskać jawną zgodę na każdego klienta MCP przed przekazaniem dalej procesu autoryzacji
4. **Bezpieczeństwo uchwytów stanu**: Serwery MCP **NIE MOGĄ** uznawać samego posiadania
	uchwytu stanu aplikacji za uwierzytelnienie i **MUSZĄ** autoryzować każde
	żądanie korzystające z takiego uchwytu

## Podstawowe praktyki bezpieczeństwa

### 1. Walidacja i oczyszczanie danych wejściowych
- **Walidacja danych wejściowych**: Waliduj argumenty narzędzi względem schematów i reguł biznesowych. Traktuj pobraną treść jako niezaufaną; sama walidacja nie zapobiega każdemu przypadkowi wstrzyknięcia promptu.
- **Wymuszanie schematów parametrów**: Stosuj ścisłą walidację schematu JSON dla wszystkich parametrów narzędzi i danych wejściowych API
- **Filtrowanie treści**: W razie potrzeby używaj narzędzi wykrywających zagrożenia, takich jak Microsoft Prompt Shields i Azure Content Safety; pozytywny wynik nie gwarantuje, że treść jest bezpieczna
- **Oczyszczanie danych wyjściowych**: Waliduj i oczyszczaj wszystkie wyniki modelu przed przedstawieniem ich użytkownikom lub systemom dalszego przetwarzania

### 2. Doskonałe uwierzytelnianie i autoryzacja  
- **Zewnętrzni dostawcy tożsamości**: Powierzaj uwierzytelnianie sprawdzonym dostawcom tożsamości (takim jak Microsoft Entra ID czy dostawcy OAuth 2.1,) zamiast tworzyć własne rozwiązanie uwierzytelniania
- **Rejestracja klientów**: Preferuj dokumenty metadanych identyfikatora klienta lub wstępną rejestrację; używaj przestarzałej dynamicznej rejestracji klientów wyłącznie w celu zapewnienia zgodności
- **Wykrywanie OAuth**: Publikuj metadane zasobów zgodne z RFC 9728 oraz
  `resource_metadata` wyzwanie. Uwzględniaj RFC 8707 `resource` zarówno w
  żądaniach autoryzacji, jak i tokena
- **PKCE i weryfikacja odpowiedzi**: Używaj S256. Weryfikuj obecny parametr RFC 9207 `iss`
  przez dokładne porównanie przed wymianą tokena, nawet jeśli jego obsługa nie została ogłoszona;
  odrzucaj brakujący parametr `iss` jeśli ogłoszono jego obsługę
- **Dane uwierzytelniające powiązane z wystawcą**: Powiąż rejestracje i tokeny z wystawcą;
  ponownie zarejestruj się przy zmianie serwerów autoryzacji
- **Pobieranie metadanych**: Stosuj kontrolę tożsamości CIMD/przekierowań oraz ochronę przed SSRF
  dla rozstrzygniętych adresów, przekierowań, zmian DNS, rozmiarów i limitów czasu
- **Uprawnienia szczegółowe**: Wdrażaj szczegółowe uprawnienia dla poszczególnych narzędzi, zgodnie z zasadą najmniejszych uprawnień
- **Zarządzanie cyklem życia tokenów**: Używaj krótkotrwałych tokenów dostępu, zapewniaj ich bezpieczną rotację i prawidłowo weryfikuj odbiorców
- **Uwierzytelnianie wieloskładnikowe**: Wymagaj MFA przy administracyjnym dostępie ludzi; w przypadku obciążeń usługowych stosuj odpowiednie dane uwierzytelniające dla procesów nieinteraktywnych

### 3. Bezpieczne protokoły komunikacyjne
- **Bezpieczeństwo warstwy transportowej**: Używaj HTTPS z prawidłową weryfikacją certyfikatów
	w zdalnej komunikacji MCP przez HTTP; w przypadku lokalnych serwerów stdio stosuj izolację procesów i
	dane uwierzytelniające ze środowiska
- **Szyfrowanie end-to-end**: Wdrażaj dodatkowe warstwy szyfrowania dla szczególnie wrażliwych danych przesyłanych i przechowywanych
- **Zarządzanie certyfikatami**: Zapewnij prawidłowe zarządzanie cyklem życia certyfikatów z automatycznym odnawianiem
- **Wymuszanie wersji protokołu**: Używaj MCP `2026-07-28`, uwzględniaj wymagane
	metadane wersji w każdym żądaniu i odrzucaj nieobsługiwane wersje

### 4. Zaawansowane ograniczanie tempa i ochrona zasobów
- **Ograniczanie tempa na wielu poziomach**: Ograniczaj tempo według użytkownika, danych uwierzytelniających,
  operacji, narzędzia i zasobu, aby zapobiegać nadużyciom
- **Adaptacyjne ograniczanie tempa**: Stosuj oparte na uczeniu maszynowym ograniczanie tempa, które dostosowuje się do wzorców użycia i wskaźników zagrożeń
- **Zarządzanie limitami zasobów**: Ustaw odpowiednie limity zasobów obliczeniowych, użycia pamięci i czasu wykonywania
- **Ochrona przed DDoS**: Wdrażaj kompleksowe systemy ochrony przed DDoS i analizy ruchu

### 5. Kompleksowe rejestrowanie i monitorowanie
- **Ustrukturyzowane rejestrowanie audytowe**: Prowadź szczegółowe, przeszukiwalne dzienniki wszystkich operacji MCP, wykonań narzędzi i zdarzeń związanych z bezpieczeństwem
- **Monitorowanie bezpieczeństwa w czasie rzeczywistym**: Wdrażaj systemy SIEM z wykrywaniem anomalii wspomaganym przez AI dla obciążeń MCP
- **Rejestrowanie zgodne z wymogami prywatności**: Rejestruj zdarzenia związane z bezpieczeństwem z poszanowaniem wymogów i przepisów dotyczących prywatności danych
- **Integracja z reagowaniem na incydenty**: Połącz systemy rejestrowania z automatycznymi procesami reagowania na incydenty

### 6. Udoskonalone praktyki bezpiecznego przechowywania
- **Sprzętowe moduły zabezpieczeń**: Korzystaj z przechowywania kluczy opartego na HSM (takiego jak Azure Key Vault czy AWS CloudHSM,) do krytycznych operacji kryptograficznych
- **Zarządzanie kluczami szyfrującymi**: Zapewnij prawidłową rotację kluczy szyfrujących, ich rozdzielenie i kontrolę dostępu
- **Zarządzanie sekretami**: Przechowuj wszystkie klucze API, tokeny i dane uwierzytelniające w dedykowanych systemach zarządzania sekretami
- **Klasyfikacja danych**: Klasyfikuj dane według poziomu wrażliwości i stosuj odpowiednie środki ochrony

### 7. Zaawansowane zarządzanie tokenami
- **Zapobieganie przekazywaniu tokenów**: Wyraźnie zakazuj wzorców przekazywania tokenów, które omijają kontrole bezpieczeństwa
- **Weryfikacja odbiorcy**: Zawsze sprawdzaj, czy deklaracje odbiorcy w tokenie wskazują zamierzony serwer MCP
- **Autoryzacja oparta na deklaracjach**: Wdrażaj szczegółową autoryzację opartą na deklaracjach tokena i atrybutach użytkownika
- **Powiązanie tokena**: Sprawdzaj, czy tokeny są przeznaczone dla właściwego zasobu MCP, i
	powiązuj uchwyty stanu aplikacji po stronie serwera z uwierzytelnionym podmiotem

### 8. Bezpieczny stan aplikacji

- **Uchwyty stanu oparte na kryptografii**: Generuj nieprzezroczyste, niedeterministyczne uchwyty
	dla stanu utrzymywanego między żądaniami
- **Powiązanie z użytkownikiem**: Powiąż każdy uchwyt po stronie serwera z uwierzytelnionym
	podmiotem; nie ufaj identyfikatorowi użytkownika przekazanemu przez klienta
- **Kontrola cyklu życia**: Wygaszaj i unieważniaj uchwyty oraz określ, jak wywołujący mogą
	odzyskać dostęp do nieaktualnego stanu
- **Autoryzacja przy każdym żądaniu**: Ponownie sprawdzaj uprawnienia za każdym razem, gdy przedstawiany jest
	uchwyt; uchwyt jest nazwą, a nie danymi uwierzytelniającymi

### 9. Kontrole bezpieczeństwa specyficzne dla AI
- **Obrona przed wstrzyknięciem promptu**: Wdrażaj Microsoft Prompt Shields, stosując wyróżnianie, delimitery i znakowanie danych
- **Zapobieganie zatruwaniu narzędzi**: Waliduj metadane narzędzi, monitoruj ich dynamiczne zmiany i weryfikuj integralność narzędzi
- **Walidacja wyników modelu**: Skanuj wyniki modeli pod kątem potencjalnego wycieku danych, szkodliwych treści i naruszeń polityk bezpieczeństwa
- **Ochrona okna kontekstu**: Wdrażaj środki zapobiegające zatruwaniu okna kontekstu i atakom manipulacyjnym

### 10. Bezpieczeństwo wykonywania narzędzi
- **Izolowanie wykonywania**: Uruchamiaj narzędzia w skonteneryzowanych, izolowanych środowiskach z limitami zasobów
- **Izolacja systemu plików**: Kanonizuj ścieżki i rozwiązuj dowiązania symboliczne przed egzekwowaniem ograniczenia do
  dozwolonego katalogu; parametr ścieżki ani URI zasobu nie stanowią autoryzacji
- **Rozdzielenie uprawnień**: Uruchamiaj narzędzia z minimalnymi wymaganymi uprawnieniami i na oddzielnych kontach usługowych
- **Izolacja sieci**: Wdrażaj segmentację sieci dla środowisk wykonywania narzędzi
- **Monitorowanie wykonywania**: Monitoruj wykonywanie narzędzi pod kątem anomalii, zużycia zasobów i naruszeń bezpieczeństwa

### 11. Ciągła weryfikacja bezpieczeństwa
- **Automatyczne testowanie bezpieczeństwa**: Integruj testy bezpieczeństwa z potokami CI/i CD, używając narzędzi takich jak GitHub Advanced Security
- **Zarządzanie podatnościami**: Regularnie skanuj wszystkie zależności, w tym modele AI i usługi zewnętrzne
- **Testy penetracyjne**: Regularnie przeprowadzaj oceny bezpieczeństwa ukierunkowane na wdrożenia MCP
- **Przeglądy bezpieczeństwa kodu**: Wymagaj przeglądów bezpieczeństwa wszystkich zmian w kodzie związanych z MCP

### 12. Bezpieczeństwo łańcucha dostaw AI
- **Weryfikacja komponentów**: Weryfikuj pochodzenie, integralność i bezpieczeństwo wszystkich komponentów AI (takich jak modele, wektory osadzeń i API)
- **Zarządzanie zależnościami**: Prowadź aktualny wykaz wszystkich zależności oprogramowania i AI oraz śledź ich podatności
- **Zaufane repozytoria**: Korzystaj wyłącznie ze zweryfikowanych, zaufanych źródeł modeli AI, bibliotek i narzędzi
- **Monitorowanie łańcucha dostaw**: Nieustannie monitoruj dostawców usług AI i repozytoria modeli pod kątem naruszeń

## Zaawansowane wzorce bezpieczeństwa

### Uwagi dotyczące starszych rozwiązań

[Roots, Sampling, Logging i DCR są przestarzałe, ale nie zostały usunięte](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Preferuj jawne argumenty, bezpośrednie API dostawców LLM, stderr,/OpenTelemetry
oraz CIMD lub wstępną rejestrację. Zachowane rejestrowanie protokołu używa wartości dla każdego żądania,
`_meta["io.modelcontextprotocol/logLevel"]`a nie `logging/setLevel`.

### Architektura Zero Trust dla MCP
- **Nigdy nie ufaj, zawsze weryfikuj**: Nieustannie weryfikuj wszystkich uczestników MCP
- **Mikrosegmentacja**: Izoluj komponenty MCP za pomocą szczegółowych kontroli sieci i tożsamości
- **Dostęp warunkowy**: Wdrażaj kontrole dostępu oparte na ryzyku, dostosowujące się do kontekstu i zachowania
- **Ciągła ocena ryzyka**: Dynamicznie oceniaj stan bezpieczeństwa na podstawie aktualnych wskaźników zagrożeń

### Wdrażanie AI z ochroną prywatności
- **Minimalizacja danych**: Udostępniaj tylko minimalną ilość danych niezbędną do każdej operacji MCP
- **Prywatność różnicowa**: Stosuj techniki chroniące prywatność podczas przetwarzania wrażliwych danych
- **Szyfrowanie homomorficzne**: Stosuj zaawansowane techniki szyfrowania do bezpiecznych obliczeń na zaszyfrowanych danych
- **Uczenie federacyjne**: Wdrażaj rozproszone metody uczenia, które zapewniają lokalność i prywatność danych

### Reagowanie na incydenty w systemach AI
- **Procedury reagowania na incydenty związane z AI**: Opracuj procedury reagowania na incydenty dostosowane do zagrożeń specyficznych dla AI i MCP
- **Automatyczne reagowanie**: Wdrażaj automatyczne ograniczanie skutków i usuwanie typowych incydentów bezpieczeństwa AI  
- **Możliwości analizy kryminalistycznej**: Zadbaj o gotowość do analiz kryminalistycznych w przypadku naruszeń systemów AI i wycieków danych
- **Procedury odzyskiwania**: Opracuj procedury odzyskiwania po zatruciu modelu AI, atakach polegających na wstrzyknięciu promptu i naruszeniach usług

## Zasoby i standardy wdrożeniowe

### 🏔️ Praktyczne szkolenia z bezpieczeństwa
- **[Warsztaty MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Kompleksowe warsztaty praktyczne dotyczące zabezpieczania serwerów MCP w Azure
- **[Przewodnik OWASP dotyczący bezpieczeństwa MCP w Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Architektura referencyjna i wytyczne wdrożeniowe OWASP MCP Top 10

### Oficjalna dokumentacja MCP
- [Specyfikacja MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Aktualna specyfikacja protokołu MCP
- [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Oficjalne wytyczne dotyczące bezpieczeństwa
- [Specyfikacja autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Wzorce autoryzacji HTTP
- [Transporty MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Wymagania dotyczące transportu

### Rozwiązania bezpieczeństwa firmy Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Zaawansowana ochrona przed wstrzyknięciem promptu
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Kompleksowe filtrowanie treści AI
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Tożsamość i kontrola dostępu dla przedsiębiorstw
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Bezpieczne zarządzanie sekretami i danymi uwierzytelniającymi
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Skanowanie bezpieczeństwa łańcucha dostaw i kodu

### Standardy i struktury bezpieczeństwa
- [Najlepsze praktyki bezpieczeństwa OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Aktualne wytyczne dotyczące bezpieczeństwa OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Zagrożenia bezpieczeństwa aplikacji internetowych
- [OWASP Top 10 dla LLM](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Zagrożenia bezpieczeństwa specyficzne dla AI
- [Ramy zarządzania ryzykiem AI NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Kompleksowe zarządzanie ryzykiem AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Systemy zarządzania bezpieczeństwem informacji

### Przewodniki wdrożeniowe i samouczki
- [Azure API Management jako brama uwierzytelniania MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Wzorce uwierzytelniania dla przedsiębiorstw
- [Microsoft Entra ID z serwerami MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integracja z dostawcą tożsamości
- [Wdrożenie bezpiecznego przechowywania tokenów](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Najlepsze praktyki zarządzania tokenami
- [Poufna sztuczna inteligencja](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Chroń dane i modele podczas ich używania dzięki poufnemu przetwarzaniu

### Zaawansowane materiały dotyczące bezpieczeństwa
- [Cykl życia bezpiecznego tworzenia oprogramowania Microsoft](https://www.microsoft.com/sdl) - Praktyki bezpiecznego tworzenia oprogramowania
- [Wytyczne dotyczące red teamingu AI](https://learn.microsoft.com/security/ai-red-team/) - Testy bezpieczeństwa specyficzne dla AI
- [Modelowanie zagrożeń dla systemów AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodyka modelowania zagrożeń AI
- [Inżynieria prywatności dla AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Techniki AI chroniące prywatność

### Zgodność i ład korporacyjny
- [Zgodność z RODO w przypadku AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Zgodność systemów AI z przepisami o ochronie prywatności
- [Ramy zarządzania AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Odpowiedzialne wdrażanie AI
- [SOC 2 dla usług AI](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Kontrole bezpieczeństwa dla dostawców usług AI
- [Zgodność z HIPAA w przypadku AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Wymagania dotyczące zgodności AI w ochronie zdrowia

### DevSecOps i automatyzacja
- [Potok DevSecOps dla AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Bezpieczne potoki tworzenia AI
- [Zautomatyzowane testy bezpieczeństwa](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Ciągła weryfikacja bezpieczeństwa
- [Bezpieczeństwo infrastruktury jako kodu](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Bezpieczne wdrażanie infrastruktury
- [Bezpieczeństwo kontenerów dla AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Bezpieczeństwo konteneryzacji obciążeń AI

### Monitorowanie i reagowanie na incydenty  
- [Azure Monitor dla obciążeń AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Kompleksowe rozwiązania do monitorowania
- [Reagowanie na incydenty bezpieczeństwa AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedury reagowania na incydenty specyficzne dla AI
- [SIEM dla systemów AI](https://learn.microsoft.com/azure/sentinel/overview) - Zarządzanie informacjami i zdarzeniami związanymi z bezpieczeństwem
- [Analiza zagrożeń Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integruj źródła informacji o zagrożeniach z monitorowaniem bezpieczeństwa

## 🔄 Ciągłe doskonalenie

### Bądź na bieżąco ze zmieniającymi się standardami
- **Aktualizacje specyfikacji MCP**: Śledź oficjalne zmiany w specyfikacji MCP i zalecenia dotyczące bezpieczeństwa
- **Analiza zagrożeń**: Subskrybuj kanały informacji o zagrożeniach dla AI i bazy danych o podatnościach  
- **Zaangażowanie społeczności**: Bierz udział w dyskusjach i grupach roboczych społeczności ds. bezpieczeństwa MCP
- **Regularna ocena**: Co kwartał oceniaj stan bezpieczeństwa i odpowiednio aktualizuj praktyki

### Wkład w bezpieczeństwo MCP
- **Badania nad bezpieczeństwem**: Wspieraj badania nad bezpieczeństwem MCP i programy zgłaszania podatności
- **Dzielenie się najlepszymi praktykami**: Dziel się ze społecznością wdrożeniami zabezpieczeń i zdobytymi doświadczeniami
- **Opracowywanie standardów**: Bierz udział w opracowywaniu specyfikacji MCP i tworzeniu standardów bezpieczeństwa
- **Tworzenie narzędzi**: Twórz i udostępniaj narzędzia oraz biblioteki bezpieczeństwa dla ekosystemu MCP

---

*Ten dokument przedstawia najlepsze praktyki w zakresie bezpieczeństwa MCP według stanu na 9 września 2026 r.,
na podstawie specyfikacji MCP `2026-07-28`. Praktyki bezpieczeństwa należy regularnie
weryfikować w miarę ewolucji protokołu i krajobrazu zagrożeń.*

## Najważniejsze wnioski

Autoryzuj każdą operację niezależnie, traktuj treści zewnętrzne jako niezaufane
i chroń stan bez polegania na posiadaniu uchwytu.

## Co dalej

- Poprzednia: [Lekcja o bezpieczeństwie](./README.md)
- Opcjonalnie dalej: [Najlepsze praktyki bezpieczeństwa MCP](./mcp-security-best-practices.md)
- Wróć do: [Przegląd modułu bezpieczeństwa](./README.md)
- Kontynuuj główną ścieżkę: [Proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->