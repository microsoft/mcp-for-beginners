# Glosariusz MCP

Skorzystaj z tego glosariusza, gdy nie znasz danego terminu, a następnie wróć do
[przewodnika do nauki](../study_guide.md) lub [wprowadzenia](./README.md).
Definicje opisują MCP, a nie interfejs konkretnej aplikacji hosta.
Ostatnie trzy hasła dotyczą produktów Microsoft Foundry i schematu kursu.

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Poniższe odwołania do protokołu sprawdzono 3 grudnia 2026 r.

## Znajdź termin

[MCP](#model-context-protocol-mcp), [Host](#host), [Klient](#client),
[Serwer](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Narzędzie](#tool), [Zasób](#resource), [Prompt](#prompt),
[Kontekst](#context), [Transport](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schemat](#schema), [SDK](#software-development-kit-sdk),
[Wykrywanie](#discovery), [Możliwość](#capability),
[Metadane żądania](#request-metadata), [Typ wyniku](#result-type),
[Bezstanowy](#stateless), [Wywoływanie](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Rozszerzenie](#extension),
[Zadanie](#task), [Uwierzytelnianie](#authentication),
[Autoryzacja](#authorization), [OAuth](#oauth), [Token](#access-token),
[Zakres](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Wstrzykiwanie promptów](#prompt-injection), [Adnotacja narzędzia](#tool-annotation),
[Stronicowanie](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Osadzenie](#embedding), [Korzenie](#roots), [Próbkowanie](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Most MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Otwarty protokół wymiany kontekstu i wywoływania funkcji między
aplikacjami a serwerami. MCP standaryzuje granicę między klientem a/serwerem, a nie
interfejs API używany do wywoływania modelu. Zacznij od [wprowadzenia](./README.md).

## Host

Aplikacja koordynująca interfejs użytkownika, dostęp do modeli, uprawnienia
i klientów MCP. Na przykład edytor może być hostem. Host decyduje, czy
wysłać zaproponowane przez model wywołanie narzędzia; sam model nie jest klientem MCP.

## Klient

Składnik protokołu tworzony przez hosta w celu komunikacji z jednym serwerem MCP.
Host może zarządzać wieloma klientami, z których każdy jest powiązany z innym serwerem.
Dowiedz się, czym się różnią, w [podstawowych pojęciach](../01-CoreConcepts/README.md).

## Serwer

Proces lokalny lub usługa zdalna udostępniająca funkcje MCP, takie jak narzędzia,
zasoby i prompty. Serwer kalkulatora może udostępniać `add` narzędzie bez
uruchamiania LLM. Wypróbuj [pierwszy serwer](../03-GettingStarted/01-first-server/README.md).

## Duży model językowy (LLM)

Model przetwarzający i generujący język. Aplikacja może przekazać LLM-owi
opisy narzędzi i poprosić go o zaproponowanie wywołań. Aplikacja nadal kontroluje
wykonanie i to, jakie wyniki są udostępniane modelowi.

## Agent

Przepływ pracy aplikacji wykorzystujący model do wyboru działań prowadzących do celu.
Agent może korzystać z narzędzi MCP, ale MCP nie definiuje jego mechanizmu planowania ani
nie przyznaje mu automatycznie uprawnień do działania.

## Narzędzie

Nazwana operacja, którą klient może wywołać, przekazując ustrukturyzowane argumenty, na przykład
`add(a, b)` lub wyszukiwanie dokumentów. Narzędzia mogą wywoływać skutki uboczne. Schemat wejściowy
opisuje prawidłowe argumenty; nie przyznaje uprawnień do ich użycia.

## Zasób

Dane udostępniane przez serwer za pośrednictwem URI, takie jak dokument lub schemat bazy danych.
Szablon zasobu opisuje rodzinę identyfikatorów URI z parametrami. Znajomość
URI zasobu nie przyznaje dostępu do jego zawartości.

## Prompt

W typowym zastosowaniu AI dane wejściowe lub instrukcje przekazywane modelowi. Natomiast **prompt MCP**
to udostępniany przez serwer szablon wiadomości wielokrotnego użytku, który klient może pobrać,
opcjonalnie wraz z argumentami. Samo pobranie promptu nie wywołuje modelu.
Porównaj [narzędzia, zasoby i prompty](../04-PracticalImplementation/README.md).

## Kontekst

Informacje przekazywane modelowi lub aplikacji, aby pomóc w wykonaniu zadania, takie jak
fragment dokumentu lub wynik narzędzia. Kontekst nie jest automatycznie wiarygodny i
nie zastępuje uprawnień. Poznaj
[jawny kontekst](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Mechanizm przesyłania wiadomości protokołu. MCP definiuje powiązania stdio i Streamable
HTTP; oba przenoszą tę samą semantykę podstawowych wiadomości. Zobacz oficjalny
[przegląd transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardowe wejście i standardowe wyjście, używane do wymiany wiadomości z
podprocesem uruchomionym przez klienta. Dzienniki diagnostyczne wysyłaj na standardowe wyjście błędów, (`stderr`),
a nie na standardowe wyjście protokołu (`stdout`). Wypróbuj
[lekcję o stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Standardowy transport HTTP dla MCP. Każda wiadomość jest żądaniem HTTP POST wysyłanym do punktu
końcowego MCP; odpowiedź może być w formacie JSON lub strumieniem SSE ograniczonym do żądania. Nie
wymaga sesji protokołu MCP. Wypróbuj
[strumieniowanie HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Zdarzenia wysyłane przez serwer (SSE)

Format odpowiedzi HTTP umożliwiający strumieniowe przesyłanie zdarzeń z serwera. Streamable HTTP
może używać ramek SSE; nie jest to jednak to samo co przestarzały transport HTTP+SSE.
Odpowiedź SSE nie dowodzi, że model strumieniuje wygenerowany tekst.

## JSON-RPC

Ustrukturyzowany format wiadomości obejmujący żądania, odpowiedzi, błędy i powiadomienia.
MCP używa JSON-RPC 2.0. Żądanie ma identyfikator, który umożliwia dopasowanie odpowiedzi;
powiadomienie nie wymaga odpowiedzi.

## Schemat

Odczytywalny maszynowo opis struktury danych. Schematy wejściowe narzędzi używają
JSON Schema do opisywania argumentów, takich jak wymagane właściwości i typy liczbowe.
Walidacja sprawdza strukturę, a nie to, czy dana operacja jest dozwolona.

## Zestaw narzędzi do tworzenia oprogramowania (SDK)

Biblioteka i narzędzia pomocnicze służące do implementacji klienta lub serwera w danym
języku programowania. Wersje pakietów SDK i rewizje specyfikacji MCP
to różne identyfikatory. Osobno sprawdź zależności przykładu i obsługiwaną
rewizję protokołu w sekcji [Pierwsze kroki](../03-GettingStarted/README.md).

## Wykrywanie

Ustalanie wersji i funkcji deklarowanych przez serwer za pośrednictwem
`server/discover`. Wykrywanie nie jest uwierzytelnianiem, a deklarowana obsługa nie oznacza
uprawnienia do wywołania narzędzia. Zobacz
[wykrywanie serwera](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Możliwość

Deklaracja, że klient lub serwer obsługuje daną funkcję. Klienci podają swoje
możliwości w każdym żądaniu; serwery deklarują je podczas wykrywania.
Korzystanie z funkcji opcjonalnej wymaga odpowiedniej obsługi po obu stronach.
Zobacz oficjalny opis [architektury](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadane żądania

Informacje o protokole przekazywane w polach `_meta` żądania, w tym jego
wersja i możliwości klienta. Streamable HTTP umieszcza wybrane pola także w nagłówkach.
Metadane nie potwierdzają tożsamości wywołującego.

## Typ wyniku

Pole `resultType` wskazujące rodzaj pomyślnego wyniku protokołu,
na przykład `complete` lub `input_required`. Błąd JSON-RPC jest odrębną odpowiedzią błędu,
a nie pomyślnym wynikiem. Dowiedz się więcej w
[lekcji o funkcjach protokołu](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bezstanowy

Każde żądanie protokołu jest samodzielne, zamiast polegać na wcześniejszym
uzgadnianiu inicjalizacji lub sesji protokołu. Aplikacje nadal mogą jawnie zarządzać
stanem, na przykład za pomocą autoryzowanych uchwytów. Bezstanowość nie oznacza,
że każdą operację można bezpiecznie powtarzać lub ponawiać.

## Wywoływanie

Sposób, w jaki serwer może poprosić o dodatkowe dane od użytkownika w ramach odpowiedzi.
Host wyświetla żądanie i zbiera zatwierdzone dane. W obecnym
protokole wykorzystuje się wzorzec MRTR, a nie niezamówione wywołanie zwrotne serwera.

## Żądania wymagające wielu rund (MRTR)

Wzorzec, w którym serwer zwraca `input_required`, klient pobiera
żądane dane wejściowe, a następnie ponawia operację, przekazując odpowiedzi
na żądanie oraz nieprzezroczysty stan żądania. Nowe żądanie nadal wymaga autoryzacji.
Zobacz oficjalną [definicję MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Rozszerzenie

Opcjonalny dodatek do MCP wymagający jawnej obsługi zadeklarowanej w ramach możliwości.
Rozszerzenia nie są automatycznie dostępne w każdym hoście ani serwerze.
Przykłady obejmują Tasks i MCP Apps; zobacz
[przegląd specyfikacji](https://modelcontextprotocol.io/specification/2026-07-28).

## Zadanie

W opcjonalnym rozszerzeniu Tasks długotrwała operacja reprezentowana przez
uchwyt, którego klient może użyć do sprawdzenia postępu i pobrania wyniku.
Nie jest to to samo co zwykłe wywołanie narzędzia ani ćwiczenie kursowe.
Przeczytaj [podstawowe pojęcia](../01-CoreConcepts/README.md) przed użyciem rozszerzenia.

## Uwierzytelnianie

Ustalanie, kto lub co wysyła żądanie. Na przykład weryfikacja danych uwierzytelniających
może potwierdzić tożsamość wywołującego. To coś innego niż określenie, jakie
konkretne operacje może wykonać ta tożsamość.

## Autoryzacja

Określanie, do czego uwierzytelniony wywołujący może uzyskać dostęp lub co może zrobić. Stosuj ją do każdej
operacji i żądanego zasobu, a nie tylko w chwili nawiązania połączenia.
Zacznij od [zabezpieczeń MCP](../02-Security/README.md).

## OAuth

Struktura delegowanego dostępu z użyciem tokenów dostępu. W przepływie autoryzacji MCP przez HTTP
serwer MCP jest serwerem zasobów chronionych, a klient MCP uzyskuje tokeny z serwera
autoryzacji. Sam OAuth nie jest protokołem logowania użytkownika; OpenID Connect dodaje warstwę tożsamości.
Zobacz
autoryzację MCP [i](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ćwiczenie OAuth [ćwiczenie OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token dostępu

Dane uwierzytelniające przedstawiane chronionej usłudze. Serwer musi zweryfikować
token, w tym jego wystawcę, przeznaczonego odbiorcę, termin ważności i odpowiednie
uprawnienia. Nigdy nie zapisuj tokenów w dziennikach ani nie przekazuj tokenu przeznaczonego dla jednej usługi
innej usłudze na skróty.

## Zakres

Nazwane uprawnienie wymagane lub przyznane w ramach przepływu autoryzacji.
Zakres ogranicza dostęp; nie zastępuje kontroli dotyczących konkretnych danych ani
operacji. Żądaj tylko niezbędnych uprawnień.

## Klucz dowodu dla wymiany kodu (PKCE)

Mechanizm ochrony OAuth wiążący wymianę kodu autoryzacyjnego z tajnym ciągiem wygenerowanym przez
klienta, nazywanym weryfikatorem kodu. Żądanie autoryzacji wysyła
pochodne wyzwanie; żądanie tokenu potwierdza znajomość weryfikatora.
W autoryzacji MCP używana jest metoda wyzwania S256.

## JSON Web Token (JWT)

Format reprezentowania roszczeń, często używany dla tokenów dostępu. Podpisany token JWT
nie jest wiarygodny tylko dlatego, że można go zdekodować: przed zaakceptowaniem sprawdź jego podpis, wystawcę,
odbiorcę, termin ważności i odpowiednie uprawnienia.
Zobacz [proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md).

## Dokument metadanych identyfikatora klienta (CIMD)

Dokument metadanych klienta OAuth pobierany z adresu URL HTTPS używanego jako identyfikator klienta.
Serwer autoryzacji weryfikuje dokument i zarejestrowane adresy przekierowania.
Dokument opisuje klienta; nie przyznaje dostępu do danych.
Zobacz [autoryzację MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamiczna rejestracja klienta (DCR)

Mechanizm OAuth umożliwiający programową rejestrację klienta. DCR jest przestarzały
w MCP 2026-07-28; nowe integracje powinny w miarę potrzeb korzystać z dokumentów metadanych identyfikatora klienta
lub wstępnej rejestracji. Przykład
[porównawczy](../02-Security/samples/cimd-dcr-auth/README.md)
zachowuje starszą ścieżkę do celów nauki, a nie jako domyślną opcję dla nowych rozwiązań.

## Wstrzykiwanie promptów

Niezaufana treść próbująca odwieść model lub aplikację od zamierzonych
instrukcji. Pobrana strona lub wynik narzędzia może zawierać taką
treść. Traktuj tekst zewnętrzny jako dane, a uprawnienia egzekwuj poza modelem.
Poznaj [mechanizmy bezpieczeństwa](../02-Security/mcp-security-controls.md).

## Adnotacja narzędzia

Wskazówki w metadanych dotyczące narzędzia, takie jak `readOnlyHint`, `destructiveHint`, lub
`idempotentHint`. Wskazówki pomagają klientowi objaśniać wywołania lub nimi zarządzać; nie są
mechanizmem egzekwowania zabezpieczeń ani dowodem, że narzędzie jest bezpieczne.

## Stronicowanie

Zwracanie ograniczonej części listy wraz z kursorem umożliwiającym pobranie kolejnej strony.
Ogranicza rozmiar odpowiedzi i pozwala klientom pobierać resztę w kontrolowany sposób.
Wypróbuj [paginację](../04-PracticalImplementation/pagination/README.md).

## Generowanie wspomagane wyszukiwaniem (RAG)

Wzorzec aplikacji, który wyszukuje istotne informacje i przekazuje je
modelowi przed wygenerowaniem odpowiedzi. MCP może udostępniać narzędzia lub dane do wyszukiwania,
ale nie definiuje jakości potoku RAG ani jej nie gwarantuje.
Poznaj [laboratoria baz danych i RAG](../11-MCPServerHandsOnLabs/README.md).

## Osadzenie

Numeryczna reprezentacja treści używana między innymi do wyszukiwania
podobieństwa. Podobieństwo nie dowodzi poprawności ani uprawnienia do dostępu do wyniku.
Wypróbuj [wyszukiwanie semantyczne](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Przestarzała funkcja MCP służąca do opisywania odpowiednich lokalizacji w systemie plików.
Roots miały charakter informacyjny i nie stanowiły granicy kontroli dostępu. W nowych rozwiązaniach przekazuj
zatwierdzone ścieżki za pomocą argumentów narzędzi, identyfikatorów URI zasobów lub konfiguracji serwera,
a dostęp kontroluj niezależnie.

## Sampling

Przestarzała funkcja MCP, dzięki której serwer mógł zażądać od klienta wygenerowania tekstu
przez model. Nie oznacza to, że zwykłe generowanie tekstu przez model jest przestarzałe.
W nowych integracjach po stronie serwera używaj jawnie autoryzowanego
interfejsu API dostawcy modelu; zobacz [bezpośrednie generowanie przez dostawcę](../05-AdvancedTopics/mcp-sampling/README.md).
Oficjalny [rejestr wycofanych funkcji](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
rozróżnia funkcje przestarzałe od usuniętych.

## Foundry Toolkit

Microsoft Foundry Toolkit for Visual Studio Code: rozszerzenie do tworzenia
i testowania agentów, modeli oraz serwerów MCP w edytorze. To
narzędzie deweloperskie, a nie punkt końcowy MCP, choć może wygenerować kod początkowy
dla [Foundry Toolbox](#foundry-toolbox). Nie jest to [most MCP](#mcp-bridge).
Wypróbuj lekcję [Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
lub przeczytaj [omówienie w Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Zarządzany punkt końcowy MCP w projekcie Microsoft Foundry. Udostępnia agentom jeden
punkt końcowy dla wielu narzędzi, takich jak serwery MCP, OpenAPI, A2A i wyszukiwanie w sieci,
i wymaga (płatnych zasobów). Narzędzie oznaczone `require_approval=always`
nie blokuje `tools/call`; kod agenta musi najpierw poprosić użytkownika o zgodę.
Nie przetestowano zgodności z MCP 2026-07-28
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Porównaj [Foundry Toolkit](#foundry-toolkit) i [most MCP](#mcp-bridge), lub
przeczytaj [omówienie Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Most MCP

W tym kursie kod hosta udostępnia narzędzia serwera MCP agentowi Foundry
jako narzędzia funkcji. Host sprawdza listę dozwolonych elementów, prosi o zatwierdzenie każdego
wywołania, wykonuje je za pomocą klienta MCP i zwraca wynik. To wzorzec
stosowany w kursie, a nie produkt Microsoftu; różni się od
[Foundry Toolbox](#foundry-toolbox) i [Foundry Toolkit](#foundry-toolkit).
Zobacz [lekcję 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
oraz [wywoływanie funkcji Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Kontynuuj naukę

Wróć do [pięcioetapowej ścieżki nauki](../study_guide.md#five-stage-learning-path)
lub [podstawowych pojęć](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->