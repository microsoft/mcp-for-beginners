# Podstawowe pojęcia MCP: hosty, klienci i serwery

**Poprzednia:** [Wprowadzenie do MCP](../00-Introduction/README.md) ·
**Następna:** [Wersja z 2026-07-28](./mcp-2026-07-28.md)

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Podstawowe pojęcia MCP](../../../translated_images/pl/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Wybierz powyższy obraz, aby obejrzeć opcjonalny film z lekcji. Może on przedstawiać
wcześniejszą wersję protokołu; w tej lekcji opisano aktualny model żądań.

Protokół [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
zapewnia standardowy sposób łączenia aplikacji z zewnętrznymi narzędziami i
danymi. Duży model językowy (LLM) może zasugerować użycie narzędzia, ale
to aplikacja decyduje, czy wysłać żądanie i jakie informacje udostępnić.

**Wymagania wstępne:** Przeczytaj [wprowadzenie](../00-Introduction/README.md). Nie jest wymagane
środowisko programistyczne, konto ani wcześniejsze doświadczenie z MCP, aby wykonać
ćwiczenie pojęciowe.

**Szacowany czas:** 20–40 minut, bez czasu na konfigurację i pobieranie. Przeczytaj informacje o
architekturze, funkcjach serwera, przepływie informacji i najważniejszych wnioskach, a następnie
wykonaj ćwiczenie. Szczegóły protokołu i kod w konkretnych językach to
opcjonalne materiały uzupełniające; wróć do nich po pierwszej lekcji o serwerach.

## Ważne pojęcia

- **Protokół:** uzgodnione reguły wymiany komunikatów.
- **Host:** aplikacja, której używasz. Jej **klient** wysyła komunikaty MCP do
  **serwera**, programu udostępniającego funkcje.
- **Transport:** sposób przesyłania komunikatów. Standardowe wejście/i wyjście (stdio) łączy
  procesy lokalne; Streamable HTTP przesyła komunikaty przez HTTP.
- **JSON-RPC:** format żądań i odpowiedzi zapisanych w JSON. Element
  **schemat** opisuje strukturę i ograniczenia danych, takich jak argumenty narzędzia.
- **Możliwość:** obsługiwana funkcja. **Odkrywanie** pozwala klientowi dowiedzieć się, co obsługuje
  serwer; **URI** to identyfikator zasobu.
- **Żądanie wymagające wielu rund (MRTR):** żądanie, w przypadku którego serwer zwraca wynik
  wymagający danych wejściowych, a klient może ponowić próbę z żądanymi danymi.

## Najważniejsze cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Zrozumieć architekturę klient-serwer MCP.
- Określić role i obowiązki hostów, klientów i serwerów.
- Przeanalizować podstawowe funkcje, dzięki którym MCP jest elastyczną warstwą integracyjną.
- Poznać przepływ informacji w ekosystemie MCP.
- Opisać bezpieczne żądanie narzędzia i sprawdzić swoją wiedzę na przykładzie.

## Architektura MCP: dokładniejsze omówienie

Ekosystem MCP opiera się na modelu klient-serwer. Ta modułowa struktura pozwala aplikacjom AI sprawnie korzystać z narzędzi, baz danych, interfejsów API i zasobów kontekstowych. Przyjrzyjmy się głównym elementom tej architektury.

MCP opiera się na architekturze klient-serwer, w której aplikacja hosta może łączyć się z wieloma serwerami:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Hosty MCP**: Programy takie jak VSCode, Claude Desktop, środowiska IDE lub narzędzia AI, które chcą uzyskiwać dostęp do danych za pośrednictwem MCP
- **Klienci MCP**: Komponenty protokołu utrzymujące jedną logiczną relację
  z serwerem; żądania MCP `2026-07-28` nie zależą od jednego trwałego
  połączenia ani sesji
- **Serwery MCP**: Lekkie programy, z których każdy udostępnia określone funkcje za pośrednictwem ustandaryzowanego Model Context Protocol
- **Lokalne źródła danych**: Pliki, bazy danych i usługi na Twoim komputerze, do których serwery MCP mogą uzyskiwać bezpieczny dostęp
- **Usługi zdalne**: Systemy zewnętrzne dostępne przez internet, z którymi serwery MCP mogą łączyć się za pośrednictwem interfejsów API.

Specyfikacja MCP to rozwijający się standard, w którym stosuje się wersjonowanie oparte na datach
(w formacie RRRR-MM-DD). Aktualna stabilna wersja protokołu to **2026-07-28**
(stan na 3 grudnia 2026 r.). Zobacz
[specyfikację protokołu z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktualne wydanie:** MCP `2026-07-28` sprawia, że protokół jest bezstanowy na
> warstwie transportowej, usuwając `initialize` uzgadnianie połączenia i identyfikatory
> sesji na poziomie protokołu. Formalizuje też strukturę Extensions i oznacza jako przestarzałe
> Roots, Sampling i Logging na rzecz nowszych wzorców. Zobacz
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](./mcp-2026-07-28.md)
> — omówienie i wskazówki dotyczące migracji. Poniższe opcjonalne przykłady kodu
> dotyczą wersji `2026-07-28`; lekcja o tym wydaniu opisuje historyczne porównanie.

### 1. Hosty

W Model Context Protocol ((), **hosty** to aplikacje AI pełniące rolę głównego interfejsu, za pośrednictwem którego użytkownicy korzystają z protokołu. Hosty koordynują współpracę z wieloma serwerami MCP za pomocą dedykowanych klientów — po jednej logicznej relacji klienta na serwer. Przykłady hostów:

- **Aplikacje AI**: Claude Desktop, Visual Studio Code, Claude Code
- **Środowiska programistyczne**: Środowiska IDE i edytory kodu z integracją MCP  
- **Aplikacje niestandardowe**: Wyspecjalizowani agenci i narzędzia AI

**Hosty** to aplikacje koordynujące interakcje z modelami AI. Ich zadania:

- **Koordynowanie modeli AI**: Uruchamianie modeli LLM lub współpraca z nimi w celu generowania odpowiedzi i koordynowania przepływów pracy AI
- **Zarządzanie relacjami z klientami**: Tworzenie jednego klienta MCP i zarządzanie nim dla każdego
  serwera używanego przez hosta
- **Kontrolowanie interfejsu użytkownika**: Obsługa przebiegu konwersacji, interakcji z użytkownikiem i prezentacji odpowiedzi  
- **Egzekwowanie zabezpieczeń**: Kontrolowanie uprawnień, ograniczeń bezpieczeństwa i uwierzytelniania
- **Obsługa zgody użytkownika**: Zarządzanie zgodą użytkownika na udostępnianie danych i wykonywanie narzędzi

### 2. Klienci

**Klienci** to komponenty protokołu tworzone przez hosta dla określonych
serwerów MCP. Jest to relacja logiczna jeden do jednego, a nie wymóg utrzymywania
trwałego połączenia sieciowego. W MCP `2026-07-28`, każde żądanie jest
samodzielne i może zostać obsłużone przez dowolną instancję serwera.

**Klienci** to komponenty łączące w aplikacji hosta. Ich zadania:

- **Komunikacja protokołu**: Wysyłanie żądań JSON-RPC 2.0, takich jak `tools/call`, `resources/read`, oraz `prompts/get`; wiadomość użytkownika na czacie sama w sobie nie jest żądaniem MCP
- **Odkrywanie możliwości**: Korzystanie z `server/discover` w celu poznania obsługiwanych przez serwer
  wersji protokołu, możliwości i rozszerzeń
- **Wykonywanie narzędzi**: Wysyłanie wywołań narzędzi autoryzowanych przez hosta i zwracanie wyników hostowi
- **Aktualizacje w czasie rzeczywistym**: Subskrybowanie obsługiwanych powiadomień o zmianach za pomocą `subscriptions/listen`
- **Przetwarzanie odpowiedzi**: Dekodowanie wyników protokołu; host decyduje, które informacje trafią do modelu i interfejsu użytkownika

### 3. Serwery

**Serwery** to programy udostępniające klientom MCP kontekst, narzędzia i funkcje. Mogą działać lokalnie (na tym samym komputerze co host) lub zdalnie (na platformach zewnętrznych), a ich zadaniem jest obsługa żądań klientów i dostarczanie uporządkowanych odpowiedzi. Serwery udostępniają określone funkcje za pośrednictwem ustandaryzowanego Model Context Protocol.

**Serwery** to usługi udostępniające kontekst i funkcje. Ich zadania:

- **Rejestrowanie funkcji**: Rejestrowanie i udostępnianie dostępnych prymitywów (zasobów, promptów, narzędzi) klientom
- **Obsługa żądań**: Odbieranie i wykonywanie wywołań narzędzi, żądań zasobów i żądań promptów od klientów
- **Udostępnianie kontekstu**: Dostarczanie informacji kontekstowych i danych wzbogacających odpowiedzi modelu
- **Zarządzanie stanem**: Utrzymywanie stanu aplikacji przy użyciu jawnych uchwytów przekazywanych
  w razie potrzeby w żądaniach; MCP `2026-07-28` nie ma sesji na poziomie protokołu
- **Powiadomienia w czasie rzeczywistym**: Wysyłanie powiadomień o zmianach wyłącznie do klientów, którzy je subskrybują za pomocą `subscriptions/listen`; postęp związany z żądaniem pozostaje w strumieniu odpowiedzi pierwotnego żądania

Każdy może tworzyć serwery, aby rozszerzać możliwości modeli o wyspecjalizowane funkcje. Serwery można wdrażać lokalnie i zdalnie.

### 4. Prymitywy serwera

Serwery w Model Context Protocol (() udostępniają trzy podstawowe **prymitywy** stanowiące fundament zaawansowanych interakcji między klientami, hostami i modelami językowymi. Prymitywy te określają rodzaje informacji kontekstowych i działań dostępnych za pośrednictwem protokołu.

Serwery MCP mogą udostępniać dowolną kombinację trzech podstawowych prymitywów:

#### Zasoby

**Zasoby** to źródła danych dostarczające aplikacjom AI informacji kontekstowych. Obejmują treści statyczne lub dynamiczne, które mogą poprawić rozumienie i podejmowanie decyzji przez model:

- **Dane kontekstowe**: Uporządkowane informacje i kontekst przeznaczone do wykorzystania przez model AI
- **Bazy wiedzy**: Repozytoria dokumentów, artykuły, podręczniki i prace naukowe
- **Lokalne źródła danych**: Pliki, bazy danych i informacje z lokalnego systemu  
- **Dane zewnętrzne**: Odpowiedzi interfejsów API, usługi internetowe i dane ze zdalnych systemów
- **Treści dynamiczne**: Dane w czasie rzeczywistym, aktualizowane w zależności od warunków zewnętrznych

Zasoby są identyfikowane za pomocą URI i można je odkrywać przez `resources/list` oraz pobierać za pomocą metod `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Te URI to przykładowe identyfikatory, a nie żądania dostępu do tych systemów.
Zasoby sparametryzowane są ogłaszane za pomocą `resources/templates/list`.
Host wybiera, które treści zasobów uwzględnić w kontekście modelu.

#### Prompty

**Prompty** to szablony wielokrotnego użytku, które pomagają strukturyzować interakcje z modelami językowymi. Udostępniają standardowe wzorce interakcji i przepływy pracy oparte na szablonach:

- **Interakcje oparte na szablonach**: Wstępnie ustrukturyzowane wiadomości i wprowadzenia do rozmowy
- **Szablony przepływów pracy**: Ustandaryzowane sekwencje do typowych zadań i interakcji
- **Przykłady few-shot**: Szablony z przykładami służącymi do instruowania modelu
- **Instrukcje wybierane przez hosta**: Szablony, które host może uwzględnić w kontekście modelu; nie umożliwiają serwerowi zastępowania instrukcji systemowych hosta
- **Szablony dynamiczne**: Sparametryzowane prompty dostosowujące się do konkretnych kontekstów

Prompty obsługują podstawianie zmiennych i można je odkrywać za pomocą `prompts/list` i pobierać za pomocą `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

To przykładowy tekst szablonu, a nie komunikat przesyłany w protokole MCP ani wymagany
sposób interpolacji. Serwer implementuje podstawianie argumentów; użytkownik
zazwyczaj wybiera prompt za pośrednictwem hosta.

#### Narzędzia

**Narzędzia** to funkcje wykonywalne, których użycie może zaproponować model. Host stosuje zasady i sprawdza zgodę, a następnie jego klient MCP wysyła wywołanie do serwera. Narzędzia reprezentują „czasowniki” ekosystemu MCP:

- **Funkcje wykonywalne**: Odrębne operacje, które modele mogą wywoływać z określonymi parametrami
- **Integracja z systemami zewnętrznymi**: Wywołania interfejsów API, zapytania do baz danych, operacje na plikach, obliczenia
- **Unikatowa tożsamość**: Każde narzędzie ma odrębną nazwę, opis i schemat parametrów
- **Ustrukturyzowane wejście/wyjście//**: Narzędzia przyjmują zweryfikowane parametry i zwracają ustrukturyzowane odpowiedzi o określonych typach
- **Możliwości działania**: Umożliwiają modelom wykonywanie działań w rzeczywistym świecie i pobieranie aktualnych danych

Narzędzia definiuje się za pomocą JSON Schema w celu walidacji parametrów i odkrywa przez `tools/list` oraz wykonuje za pomocą `tools/call`. Narzędzia mogą też zawierać **ikony** jako dodatkowe metadane ułatwiające prezentację w interfejsie użytkownika.

**Adnotacje narzędzi**: Narzędzia obsługują adnotacje dotyczące zachowania (np. `readOnlyHint`, `destructiveHint`) opisujące zamierzone działanie. Są to niezaufane wskazówki, a nie przyznane uprawnienia ani dowód bezpieczeństwa.

Ta definicja narzędzia ma charakter poglądowych danych protokołu, a nie wywołania rejestracyjnego SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Serwer weryfikuje argumenty i stosuje wartości domyślne dla pominiętych argumentów w swojej
implementacji; adnotacja JSON Schema `default` nie uzupełnia wartości.
Podczas dostosowywania narzędzi MCP do dostawcy modelu zachowaj cały
`inputSchema`, w tym `$defs`, odwołania i słowa kluczowe służące do składania schematów. Nie
odtwarzaj go wyłącznie na podstawie `properties` i `required`. Jeśli dostawca nie
obsługuje jakiejś funkcji schematu, zgłoś to ograniczenie zamiast po cichu usuwać
ograniczenia. Zachowaj walidację po stronie serwera, nawet jeśli host również waliduje dane.
Zobacz końcowe [zasady dotyczące schematów narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Prymitywy klienta

W Model Context Protocol ((), **klienci** mogą udostępniać prymitywy umożliwiające serwerom żądanie dodatkowych funkcji od aplikacji hosta. Te prymitywy po stronie klienta pozwalają tworzyć bardziej zaawansowane i interaktywne serwery, które mogą korzystać z możliwości modeli AI i obsługiwać interakcje z użytkownikiem.

### Sampling

> **Przestarzałe w MCP `2026-07-28`:** Sampling pozostaje dostępny ze względu na
> zgodność, ale nowe implementacje powinny integrować się bezpośrednio z interfejsem API
> dostawcy LLM. Może zostać usunięty w pierwszej wersji specyfikacji
> opublikowanej 28 lipca 2027 r. lub później. Zobacz
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](./mcp-2026-07-28.md).

**Sampling** pozwala serwerom żądać od aplikacji AI klienta wygenerowania uzupełnień tekstu przez model językowy. Ten prymityw umożliwia serwerom korzystanie z możliwości LLM bez dołączania własnych zależności modelowych:

- **Dostęp niezależny od modelu**: Serwery mogą żądać wygenerowania uzupełnień bez dołączania SDK LLM ani zarządzania dostępem do modeli
- **AI w zakresie żądania**: Serwer może zażądać wygenerowania uzupełnienia podczas obsługi obsługiwanego żądania klienta, z uwzględnieniem zasad hosta
- **Rekurencyjne interakcje z LLM**: Obsługa złożonych scenariuszy, w których serwery potrzebują pomocy AI w przetwarzaniu
- **Dynamiczne generowanie treści**: Umożliwia serwerom tworzenie odpowiedzi kontekstowych z użyciem modelu hosta
- **Obsługa wywoływania narzędzi**: Serwery mogą uwzględniać `tools` i `toolChoice` parametry, aby umożliwić modelowi klienta wywoływanie narzędzi podczas samplingu

W tej wersji sampling zapewniający zgodność osadza `sampling/createMessage` w
żądaniu `InputRequiredResult`; nie jest to niezależne RPC z serwera do klienta.

### Roots

> **Przestarzałe w MCP `2026-07-28`:** Roots pozostają dostępne ze względu na
> zgodność, ale nowe implementacje powinny przekazywać katalogi lub pliki przez
> parametrów narzędzi, identyfikatorów URI zasobów ani konfiguracji serwera. Funkcja Roots kwalifikuje się
> do usunięcia w pierwszej wersji specyfikacji wydanej 28 lipca 2027 r. lub później. Zobacz
> sekcję
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](./mcp-2026-07-28.md).

**Roots** zapewnia ustandaryzowany sposób, w jaki klienci mogą wskazywać lokalizacje systemu plików
istotne dla serwerów:

- **Wskazówki dotyczące systemu plików**: Wskazują katalogi i pliki istotne dla żądania
- **Oddzielna autoryzacja**: Nie przyznają dostępu ani nie ustanawiają granicy bezpieczeństwa
- **Możliwości zależne od żądania**: Klienci deklarują obsługę Roots w metadanych żądania
- **Identyfikacja oparta na URI**: Roots używają `file://` URI do identyfikowania dostępnych katalogów i plików

W MCP `2026-07-28`serwer żąda `roots/list` za pośrednictwem
`InputRequiredResult` podczas przetwarzania obsługiwanego żądania klienta. Klient
zwraca Roots przy ponowieniu pierwotnego żądania.

### Elicitation

**Elicitation** umożliwia serwerom proszenie użytkowników o dodatkowe informacje lub potwierdzenie za pośrednictwem interfejsu klienta:

- **Żądania danych od użytkownika**: Serwery mogą w razie potrzeby prosić o dodatkowe informacje potrzebne do wykonania narzędzia
- **Okna dialogowe potwierdzenia**: Prośba o zgodę użytkownika na operacje wrażliwe lub mające istotne skutki
- **Interaktywne przepływy pracy**: Umożliwiają serwerom tworzenie interakcji z użytkownikiem składających się z kolejnych kroków
- **Dynamiczne zbieranie parametrów**: Zbieranie brakujących lub opcjonalnych parametrów podczas wykonywania narzędzia

Elicitation używa metody `elicitation/create` wewnątrz
`InputRequiredResult` do zbierania danych od użytkownika za pośrednictwem interfejsu klienta.
Host musi deklarować odpowiednią możliwość elicitation. Może odmówić
lub anulować, a serwer nie może zakładać, że nastąpi ponowna próba. Elicitation z użyciem formularza
nie może służyć do zbierania haseł, tokenów ani innych poufnych danych uwierzytelniających.

**Elicitation w trybie URL**: Serwery mogą żądać interakcji internetowej poza pasmem.
Host przedstawia miejsce docelowe do weryfikacji przez użytkownika; ukończenie tej interakcji
samo w sobie nie stanowi autoryzacji do wykonania niezwiązanej operacji narzędzia. W tej
wersji klient poznaje wynik, ponawiając pierwotne żądanie, a nie
za pośrednictwem `notifications/elicitation/complete`.

### Rejestrowanie

> **Wycofane z MCP `2026-07-28`:** Rejestrowanie pozostaje dostępne ze względu na
> zgodność, ale w nowych implementacjach należy używać `stderr` w połączeniu ze stdio oraz
> OpenTelemetry do ustrukturyzowanej obserwowalności. Rejestrowanie kwalifikuje się do usunięcia
> w pierwszej wersji specyfikacji wydanej 28 lipca 2027 r. lub później. Zobacz
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](./mcp-2026-07-28.md).

**Rejestrowanie** umożliwia serwerom wysyłanie do klientów ustrukturyzowanych komunikatów dziennika w celu debugowania, monitorowania i zapewnienia widoczności operacyjnej:

- **Wsparcie debugowania**: Umożliwia serwerom dostarczanie szczegółowych dzienników wykonywania na potrzeby rozwiązywania problemów
- **Monitorowanie operacyjne**: Wysyłanie klientom aktualizacji stanu i metryk wydajności
- **Zgłaszanie błędów**: Dostarczanie szczegółowego kontekstu błędu i informacji diagnostycznych
- **Ścieżki audytu**: Tworzenie kompleksowych dzienników operacji i decyzji serwera

Rejestrowanie zgodne wstecznie wymaga `io.modelcontextprotocol/logLevel` w
żądaniu, które je inicjuje `_meta`; bez tego serwer nie może emitować
`notifications/message`. `logging/setLevel` zostało usunięte. Nigdy nie zapisuj dzienników diagnostycznych
na standardowym wyjściu serwera stdio, które jest zarezerwowane dla komunikatów protokołu.

## Przepływ informacji w MCP

Protokół Model Context (MCP) definiuje ustrukturyzowany przepływ informacji między hostami, klientami, serwerami i modelami. Zrozumienie tego przepływu pomaga wyjaśnić, jak przetwarzane są żądania użytkowników oraz jak zewnętrzne narzędzia i dane są uwzględniane w odpowiedziach modeli.

- **Host tworzy klienta**
  Host tworzy klienta protokołu dla serwera, używając stdio lub Streamable HTTP — dwóch standardowych transportów. Transporty niestandardowe wymagają wyraźnego uzgodnienia; WebSocket nie jest standardowym transportem MCP.

- **Wykrywanie wersji i możliwości**
  Klient może wywołać `server/discover` aby poznać obsługiwane przez serwer wersje i możliwości. Każde żądanie zawiera swoją wersję i możliwości klienta w `_meta`; uzgadnianie inicjujące nie ustanawia sesji.

- **Żądanie użytkownika**  
  Użytkownik wchodzi w interakcję z hostem ((np. wpisuje polecenie lub prompt)). Host koordynuje rozmowę z modelem; klient MCP nie zastępuje hosta ani nie wywołuje modelu w jego imieniu.

- **Użycie zasobu lub narzędzia**  
  - Klient może zażądać od serwera dodatkowego kontekstu lub zasobów ((takich jak pliki, wpisy w bazie danych czy artykuły z bazy wiedzy)) aby wzbogacić wiedzę modelu.
  - Jeśli model zaproponuje użycie narzędzia ((np. pobranie danych lub wykonanie obliczenia)), host sprawdza uprawnienia i wymagane zatwierdzenia, zanim jego klient wyśle do serwera nazwę i argumenty.

- **Wykonanie przez serwer**  
  Serwer otrzymuje żądanie dotyczące zasobu lub narzędzia, wykonuje niezbędne operacje ((takie jak uruchomienie funkcji, odpytanie bazy danych lub pobranie pliku)), a następnie zwraca wyniki klientowi w ustrukturyzowanym formacie.

- **Generowanie odpowiedzi**  
  Klient przekazuje wynik protokołu hostowi. Host traktuje treści serwera jako niezaufane dane i decyduje, co uwzględnić w interakcji z modelem.

- **Prezentacja wyników**  
  Host przedstawia użytkownikowi odpowiedź modelu oraz istotne wyniki narzędzi lub zasobów. MCP nie standaryzuje API dostawcy modelu ani interfejsu użytkownika hosta.

Ten przepływ umożliwia MCP obsługę zaawansowanych, interaktywnych i uwzględniających kontekst aplikacji AI dzięki płynnemu łączeniu modeli z zewnętrznymi narzędziami i źródłami danych.

## Architektura i warstwy protokołu

MCP składa się z dwóch odrębnych warstw architektonicznych, które współpracują, tworząc kompletną strukturę komunikacyjną:

### Warstwa danych

Warstwa **danych** implementuje podstawowy protokół MCP, wykorzystując **JSON-RPC 2.0** jako fundament. Ta warstwa definiuje strukturę i semantykę komunikatów oraz wzorce interakcji:

#### Główne komponenty

- **Protokół JSON-RPC 2.0**: Cała komunikacja odbywa się przy użyciu ustandaryzowanego formatu komunikatów JSON-RPC 2.0 dla wywołań metod, odpowiedzi i powiadomień
- **Wersjonowanie i wykrywanie**: Deklaruje wersję protokołu i możliwości klienta dla każdego żądania; `server/discover` ujawnia obsługiwane możliwości serwera
- **Podstawowe funkcje serwera**: Umożliwia serwerom udostępnianie podstawowych funkcji za pośrednictwem narzędzi, zasobów i promptów
- **Dane wejściowe klienta**: Używa MRTR do pozyskiwania danych od użytkownika (prosząc o dodatkowe dane); Sampling i Roots pozostają wycofanymi funkcjami zgodności wstecznej
- **Powiadomienia**: Oddziela subskrypcje zmian wymagające wyrażenia zgody od postępu związanego z żądaniami

#### Najważniejsze funkcje

- **Uzgadnianie wersji protokołu**: Stosuje wersjonowanie oparte na datach (YYYY-MM-DD) w celu zapewnienia zgodności
- **Wykrywanie możliwości**: Klienci mogą wykrywać możliwości serwera i deklarować własne w każdym żądaniu
- **Jawny stan aplikacji**: Stan jest określany za pomocą zwykłych argumentów, takich jak uchwyt koszyka nadany przez serwer, a nie ukrytych sesji protokołu; uchwyt nigdy nie zastępuje autoryzacji

### Warstwa transportowa

Warstwa **transportowa** zarządza kanałami komunikacji, ramkowaniem komunikatów i uwierzytelnianiem między uczestnikami MCP:

#### Obsługiwane mechanizmy transportu

1. **Transport STDIO**:
   - Używa rozdzielanych znakami nowej linii komunikatów JSON-RPC na standardowym wejściu/i wyjściu, umożliwiając bezpośrednią komunikację między procesami
   - Nadaje się do procesów lokalnych na tym samym komputerze, które nie wymagają nasłuchu HTTP
   - Jest powszechnie używany w lokalnych implementacjach serwerów MCP

2. **Transport Streamable HTTP**:
   - Używa HTTP POST do przesyłania komunikatów od klienta do serwera  
   - Zwraca JSON albo zdarzenia Server-Sent Events ograniczone do danego żądania (SSE) w postaci strumienia zdarzeń przez HTTP; klienci HTTP muszą obsługiwać oba warianty
   - Umożliwia komunikację ze zdalnymi serwerami przez sieci
   - Korzysta ze specyfikacji autoryzacji OAuth MCP w przypadku chronionych serwerów zdalnych
   - Nie ma samodzielnego strumienia zdarzeń GET; zmiany, na które wyrażono zgodę, korzystają ze strumienia odpowiedzi `subscriptions/listen` POST

#### Abstrakcja transportu

Warstwa transportowa ukrywa szczegóły komunikacji przed warstwą danych, umożliwiając używanie tego samego formatu komunikatów JSON-RPC 2.0 we wszystkich mechanizmach transportu. Dzięki tej abstrakcji aplikacje mogą płynnie przełączać się między serwerami lokalnymi i zdalnymi.

### Kwestie bezpieczeństwa

Implementacje MCP muszą przestrzegać kilku kluczowych zasad bezpieczeństwa, aby zapewnić bezpieczne i godne zaufania interakcje we wszystkich operacjach protokołu:

- **Zgoda i kontrola użytkownika**: Przed uzyskaniem dostępu do jakichkolwiek danych lub wykonaniem operacji użytkownicy muszą wyrazić wyraźną zgodę. Powinni mieć jasną kontrolę nad udostępnianymi danymi i autoryzowanymi działaniami, wspieraną przez intuicyjne interfejsy umożliwiające przeglądanie i zatwierdzanie czynności.

- **Prywatność danych**: Dane użytkowników powinny być ujawniane wyłącznie za ich wyraźną zgodą i muszą być chronione odpowiednimi mechanizmami kontroli dostępu. Implementacje MCP muszą zapobiegać nieuprawnionemu przesyłaniu danych i zapewniać ochronę prywatności podczas wszystkich interakcji.

- **Bezpieczeństwo narzędzi**: Udostępniaj widoczne narzędzia i ich wywołania, pozwalaj użytkownikom je odrzucać i wymagaj potwierdzenia operacji wrażliwych lub istotnych. MCP nie wymaga osobnego okna potwierdzenia dla każdego wywołania. Autoryzacja po stronie serwera jest nadal wymagana, nawet jeśli host zatwierdził wywołanie.

Są to obowiązki implementacji, a nie gwarancje zapewniane wyłącznie przez
korzystanie z MCP. W przypadku HTTP sprawdzaj `Origin`, wiąż lokalne nasłuchujące procesy deweloperskie z adresem
loopback i uwierzytelniaj chronione żądania. Zobacz
[wymagania dotyczące bezpieczeństwa transportu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Przykłady kodu: kluczowe komponenty

Te kompletne serwery stdio udostępniają narzędzie `add` . Arytmetyka sprawia, że przykład jest
deterministyczny: nie potrzeba API pogody, danych uwierzytelniających ani konta u dostawcy modeli.
Każdy SDK obsługuje ramkowanie, wykrywanie, metadane dla poszczególnych żądań i koperty wyników.
Użyj klienta skonfigurowanego do obsługi MCP `2026-07-28`, a nie klienta przeznaczonego wyłącznie do `initialize`.
Są to implementacje referencyjne, a nie warunki wstępne do wykonania ćwiczenia
. Aby przeprowadzić konfigurację z instrukcjami, uruchom
[pierwszą lekcję o serwerze](../03-GettingStarted/01-first-server/README.md) zamiast tego;
zawiera ona środowisko i procedurę testowania.

### .NET: atrybuty i wstrzykiwanie zależności

Używając .NET SDK 10, utwórz projekt konsolowy i dodaj przypięte pakiety:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Zastąp `Program.cs` przez:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Skompiluj za pomocą `dotnet build`. Skonfiguruj klienta MCP tak, aby uruchamiał `dotnet` z
skompilowaną ścieżką `ConceptsServer.dll` jako argumentem. Używaj skompilowanego pliku DLL
zamiast `dotnet run` , aby dane wyjściowe kompilacji nie zakłócały standardowego wyjścia.
Atrybuty opisują narzędzie; host ogólny .NET rejestruje je i odpowiada za
zamykanie procesu serwera. Ta abstrakcja hostingu .NET nie jest hostem AI
opisanym wcześniej w tej lekcji.
Jawna wersja protokołu odrzuca starszą inicjalizację.

Źródła: [Szybki start# SDK C# v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
oraz [opcja wersji protokołu](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: nowoczesne funkcje serwera

SDK Java rozdziela nowoczesny protokół na
`io.modelcontextprotocol.modern`. Funkcja narzędzia udostępnia zarówno operację listowania,
jak i wyszukiwanie według nazwy; transport obsługuje protokół bez uzgadniania
inicjującego.

Używając JDK 25 i Mavena, utwórz pusty katalog projektu i umieść w nim
`pom.xml` ten plik:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Utwórz katalogi `src/main/java` wewnątrz projektu, a następnie zapisz ten plik jako
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Skompiluj klasę i skopiuj jej zależności uruchomieniowe:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Skonfiguruj klienta tak, aby uruchamiał `java` z argumentami `-cp`,
`target/classes;target/dependency/*`i `AddServer`, używając katalogu projektu
jako katalogu roboczego. W systemach Linux i macOS użyj `:` zamiast
`;` jako separatora ścieżek klas. Funkcja sprawdza argumenty przed uruchomieniem
procedury obsługi. Utrzymuj proces przy życiu za pomocą `start().block()` aż do zamknięcia stdin.

Aby skorzystać z projektu Java opartego na frameworku i instrukcji kompilacji, użyj rozwiązania
[Java: pierwszy serwer](../03-GettingStarted/01-first-server/solution/java/README.md).
Źródła: [nowoczesny przykładowy serwer stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
oraz [zwalidowana funkcja narzędzia](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: wskazówki typów i dekoratory

Użyj Python 3.13.17 i oficjalnego pakietu `mcp` , a nie osobnego pakietu
innego producenta `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Uruchom polecenie instalacji przy użyciu aktualnej wersji pip obsługującej `--python`albo
aktywuj `.venv` i uruchom `python -m pip install "mcp==2.3.0"`.
Zapisz ten plik jako `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Skonfiguruj klienta tak, aby uruchamiał interpreter Pythona ze środowiska wirtualnego
z bezwzględną ścieżką `server.py` . Wskazówki typów tworzą schemat argumentów;
dekorator rejestruje funkcję. Ten serwer obsługuje nowoczesne żądania;
SDK obsługuje także starszych klientów, dlatego podczas sprawdzania tej lekcji jawnie skonfiguruj klienta do
`2026-07-28` .

Źródło: [minimalny serwer Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
oraz [implementacja serwera](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schematy i fabryka serwera

Użyj Node.js 26.14.0. W pustym katalogu zainstaluj modularny pakiet serwera
i Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Zapisz ten plik jako `server.mjs` (rozszerzenie `.mjs` umożliwia obsługę modułów ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Skonfiguruj klienta tak, aby uruchamiał `node` z bezwzględną ścieżką `server.mjs` .
`registerTool` łączy zwalidowany schemat z jego implementacją.
`serveStdio` wybiera nowoczesny sposób obsługi; bezpośrednie łączenie serwera z
`StdioServerTransport` to starsza ścieżka w tym SDK, nawet jeśli skonfigurowano
. `legacy: "reject"` zapobiega przypadkowemu przejściu na starszy tryb.

Źródła: [przykłady rejestracji w TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
i [nowoczesny punkt wejścia stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Wypróbuj tę samą operację w różnych językach

Jeśli masz już skonfigurowanego nowoczesnego klienta, wyślij `server/discover`, a następnie `tools/list`, i wywołaj `add`
z `{"a": 2, "b": 3}`. Wynik powinien przedstawiać `5`. SDK mogą opakowywać
wynik pierwotny w różny sposób, dlatego sprawdź `content` oraz, jeśli występuje,
`structuredContent` zamiast zakładać, że każde SDK zwraca identyczny tekst.
Wyślij też argument nienumeryczny i upewnij się, że wywołanie kończy się błędem, zamiast zwracać
poprawną sumę. Sprawdź obsługiwane wersje wykrywane przez klienta oraz rzeczywiste metadane
żądania: samo działanie procesu nie dowodzi, z jakiego protokołu korzysta.

Wszystkie cztery serwery wbudowane używają stdio i czekają na dane od klienta; uruchomienie jednego z nich w
zwykłym terminalu nie wyświetli odpowiedzi czatu. Zarezerwuj stdout wyłącznie
na komunikaty MCP, a do diagnostyki używaj stderr. Jeśli klient nie może uruchomić
serwera, sprawdź plik wykonywalny, bezwzględną ścieżkę skryptu lub biblioteki DLL, katalog roboczy
oraz zainstalowaną wersję SDK. Jeśli wykrywanie się nie powiedzie, sprawdź, czy
klient używa `2026-07-28` zamiast starszego uzgadniania inicjalizacyjnego.
Sprawdź stderr serwera, zamiast zakładać, że działający proces
odpowiada. Instrukcję dotyczącą klienta znajdziesz w lekcji
[o kliencie](../03-GettingStarted/02-client/README.md).

## Bezpieczeństwo i autoryzacja

MCP zawiera kilka wbudowanych pojęć i mechanizmów służących do zarządzania bezpieczeństwem i autoryzacją w całym protokole:

1. **Kontrola uprawnień narzędzi**:  
  Klienci mogą określać, których narzędzi model może używać w ramach każdego żądania lub przepływu pracy.
  Ogranicza to przypadkowe udostępnienie modelowi, ale nie jest kontrolą dostępu
  po stronie serwera. Serwer musi niezależnie autoryzować każde żądanie.

2. **Uwierzytelnianie**:  
  Zabezpieczone serwery zdalne stosują specyfikację autoryzacji OAuth MCP.
  Weryfikuj tokeny okaziciela pod kątem zamierzonego zasobu i odróżniaj
  uwierzytelnianie (kto wysyła żądanie) od autoryzacji (co może zrobić).

3. **Walidacja**:  
  Każde narzędzie określa oczekiwane typy i ograniczenia, a serwer musi walidować
  argumenty przed wykonaniem. Sama walidacja schematu nie zapobiega wstrzyknięciom:
  stosuj parametryzowane zapytania do baz danych, bezpieczne interfejsy API podprocesów oraz jawne
  ograniczenia ścieżek w implementacji.

4. **Ograniczanie liczby żądań**:  
  Aby zapobiegać nadużyciom i zapewnić sprawiedliwe wykorzystanie zasobów serwera, serwery MCP mogą
  ograniczać liczbę wywołań narzędzi i dostępu do zasobów. Limity mogą być
  stosowane dla użytkownika, poświadczenia, operacji lub globalnie.

Łącząc te mechanizmy, MCP zapewnia bezpieczne fundamenty integracji modeli językowych z zewnętrznymi narzędziami i źródłami danych, dając użytkownikom i programistom szczegółową kontrolę nad dostępem i wykorzystaniem.

## Komunikaty protokołu i przepływ komunikacji

Komunikacja MCP wykorzystuje ustrukturyzowane komunikaty **JSON-RPC 2.0** zapewniające jasną i niezawodną wymianę danych między hostami, klientami i serwerami. Protokół definiuje określone wzorce komunikatów dla różnych rodzajów operacji:

### Podstawowe typy komunikatów

#### Metadane żądań i wykrywanie

- **Metadane każdego żądania**: Każde `2026-07-28` żądanie jest samowystarczalne.
  Wymagane są wersja protokołu i możliwości klienta w `_meta` . Tożsamość klienta
  tożsamość (`clientInfo`) ma status SHOULD: przykłady w tym kursie wysyłają ją jako
  konwencję i akceptują żądania bez niej. Wszystkie trzy elementy są deklaracjami
  klienta, a nie uwierzytelnieniem; nigdy nie autoryzuj żądania na ich
  podstawie. Krok `identity-is-optional` w
  [transkrypcie komunikacji 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  sprawdza to.
- **`server/discover` Żądanie**: Pobiera obsługiwane wersje protokołu, tożsamość serwera,
  możliwości i rozszerzenia, gdy klient ich potrzebuje.
- **Nagłówki Streamable HTTP**: Żądania HTTP zawierają `MCP-Protocol-Version` oraz
  `Mcp-Method`; `tools/call`, `resources/read`, a także `prompts/get` , odpowiadające
  `Mcp-Name`w treści `name` lub zasobu `uri`. Nagłówek protokołu
  musi być zgodny z metadanymi wersji w treści.

Uzgadnianie `initialize`/`notifications/initialized` i identyfikatory sesji na poziomie protokołu należą
do wcześniejszych wersji protokołu i nie są częścią MCP `2026-07-28`.

#### Komunikaty wykrywania

- **`tools/list` Żądanie**: Wykrywa dostępne narzędzia na serwerze
- **`resources/list` Żądanie**: Wyświetla dostępne zasoby (źródła danych)
- **`prompts/list` Żądanie**: Pobiera dostępne szablony promptów

#### Komunikaty wykonania

- **`tools/call` Żądanie**: Wykonuje określone narzędzie z podanymi parametrami
- **`resources/read` Żądanie**: Pobiera zawartość określonego zasobu
- **`prompts/get` Żądanie**: Pobiera szablon promptu z opcjonalnymi parametrami

#### Żądania danych wejściowych po stronie klienta

- **`elicitation/create`**: Serwer żąda od użytkownika danych wejściowych za pośrednictwem interfejsu klienta
  podczas przetwarzania żądania klienta.
- **`sampling/createMessage`**: Przestarzałe żądanie serwera dotyczące uzupełnienia przez LLM.
- **`roots/list`**: Przestarzałe żądanie serwera dotyczące katalogów głównych systemu plików klienta.

W `2026-07-28`, żądania danych wejściowych od serwera do klienta korzystają ze wzorca
`InputRequiredResult` wielu rund komunikacji, zamiast polegać na trwałej sesji.

#### Komunikaty powiadomień

Powiadomienia o zmianach wymagają obsługiwanego żądania `subscriptions/listen` z
odpowiednim filtrem aktywacji i potwierdzeniem. Nie są rozsyłane
do każdego połączonego klienta:

- **`notifications/tools/list_changed`**: Serwer powiadamia klienta o zmianach narzędzi
- **`notifications/resources/list_changed`**: Serwer powiadamia klienta o zmianach zasobów  
- **`notifications/prompts/list_changed`**: Serwer powiadamia klienta o zmianach promptów

Powiadomienie dotyczące żądania `notifications/progress` wymaga tokenu postępu od
klienta i pozostaje powiązane z żądaniem, które je zainicjowało, a nie ze strumieniem
subskrypcji zmian. Ukończone, możliwe do buforowania wyniki wykrywania, listowania i
odczytu zasobów wymagają `ttlMs` oraz `cacheScope`; stosuj reklamowaną
świeżość i izoluj prywatne pamięci podręczne według kontekstu autoryzacji, a nie tylko
użytkownika. Nie buforuj wyników pośrednich MRTR ani wyników ponowień zawierających
`inputResponses` lub `requestState`. Zobacz
[subskrypcje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
i [buforowanie](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktura komunikatu

Wszystkie komunikaty MCP mają format JSON-RPC 2.0 i zawierają:

- **Komunikaty żądań**: Zawierają `id` oraz `method`; nowoczesne żądania MCP wymagają także `params._meta`, mimo że podstawowa specyfikacja JSON-RPC uznaje je za `params` opcjonalne
- **Komunikaty odpowiedzi**: Zawierają `id` oraz albo `result` albo `error`  
- **Komunikaty powiadomień**: Zawierają `method` i opcjonalne `params` (nie `id` oczekuje się ani)

Obiekty pomyślnych wyników wymagają także `resultType`: `"complete"` w przypadku wyniku końcowego
lub `"input_required"` w przypadku wyniku pośredniego MRTR. Brakujący
`resultType` traktuj jako `"complete"` wyłącznie w przypadku serwera korzystającego z wcześniejszej wersji protokołu
; serwer z 2026-07-28 MUSI go wysyłać. Klient MUSI uznać
`resultType` nierozpoznaną wartość za nieprawidłową. Błędy protokołu
używają błędu JSON-RPC `error`; błąd wykonania narzędzia może być natomiast ukończonym
wynikiem narzędzia z `isError: true`. Żadnego z nich nie traktuj jako pomyślnego wyniku.

Ta ustrukturyzowana komunikacja zapewnia niezawodne, możliwe do śledzenia i rozszerzalne interakcje, obsługując zaawansowane scenariusze, takie jak aktualizacje w czasie rzeczywistym, łańcuchowe wywołania narzędzi i solidna obsługa błędów.

### Rozszerzenie Tasks

W MCP `2026-07-28`, Tasks jest oficjalnym rozszerzeniem, a nie eksperymentalną
funkcją podstawową. Wykorzystuje przeprojektowany `tasks/get`, `tasks/update`, a
`tasks/cancel` cykl życia; `tasks/list` zostało usunięte. Eksperymentalne
`2025-11-25` API Tasks nie jest wstecznie zgodne z tym rozszerzeniem. Zobacz
[Co się zmieniło w MCP: specyfikacja z 2026-07-28](./mcp-2026-07-28.md).

**Tasks** zapewniają trwałe opakowania wykonywania, umożliwiające odroczone pobieranie wyników i
śledzenie stanu:

- **Długotrwałe operacje**: Śledzenie kosztownych obliczeń, automatyzacji przepływów pracy i przetwarzania wsadowego
- **Odroczone wyniki**: Sprawdzanie stanu zadania i pobieranie wyników po zakończeniu operacji
- **Śledzenie stanu**: Monitorowanie postępu zadania za pomocą zdefiniowanych stanów cyklu życia
- **Operacje wieloetapowe**: Obsługa złożonych przepływów pracy obejmujących wiele interakcji

Tasks opakowują standardowe żądania MCP, umożliwiając asynchroniczne wykonywanie operacji, których nie można ukończyć od razu.

## Najważniejsze wnioski

- **Architektura**: MCP korzysta z architektury klient-serwer, w której hosty zarządzają wieloma połączeniami klientów z serwerami
- **Uczestnicy**: Ekosystem obejmuje hosty (aplikacje AI), klientów (łączniki protokołu)i serwery (dostawców możliwości)
- **Mechanizmy transportu**: Komunikacja obsługuje stdio (lokalnie) oraz Streamable
  HTTP (zdalnie); `2026-07-28` usuwa osobny strumień zdarzeń GET
- **Podstawowe elementy**: Serwery udostępniają narzędzia (funkcje wykonywalne), zasoby (źródła danych)oraz prompty (szablony)
- **Elementy po stronie klienta**: Elicitation umożliwia wprowadzanie danych przez użytkownika, natomiast Sampling i
  Roots są zachowane wyłącznie jako przestarzałe funkcje zgodności
- **Rozszerzenia**: Oficjalne rozszerzenie Tasks zapewnia trwałe opakowania
  wykonywania długotrwałych operacji
- **Podstawa protokołu**: Oparty na JSON-RPC 2.0 i wersjonowaniu według dat
  (obecnie: `2026-07-28`)
- **Możliwości czasu rzeczywistego**: Obsługa subskrypcji zmian aktywowanych na żądanie oraz powiadomień o postępie przypisanych do żądania
- **Bezpieczeństwo przede wszystkim**: Wyraźna zgoda użytkownika, ochrona prywatności danych i bezpieczny transport to podstawowe wymagania

## Ćwiczenie

Poćwicz bez instalowania czegokolwiek:

1. Użytkownik prosi asystenta o dodanie 2 i 3. Wskaż hosta, klienta, serwer,
   narzędzie, dane wejściowe i wynik w tym scenariuszu.
2. Wymień jedną czynność, którą host powinien wykonać przed istotnym wywołaniem narzędzia.
3. Zaprojektuj przydatne w Twojej dziedzinie narzędzie. Podaj jego nazwę, parametry wejściowe,
   oczekiwany wynik oraz sytuację, w której model mógłby je zasugerować.

**Sprawdź swoją pracę:** Aplikacja asystenta jest hostem, jej komponent MCP
jest klientem, a program kalkulatora jest serwerem. Jego `add` narzędzie
przyjmuje `2` i `3` i zwraca `5`. Host powinien pokazać działanie i poprosić
o potwierdzenie, gdy jest ono wrażliwe lub istotne; serwer nadal musi
autoryzować żądanie. Odpowiedź dotycząca Twojego narzędzia może być inna.

---

## Co dalej

Przejdź dalej do [wersji z 2026-07-28](./mcp-2026-07-28.md) aby zrozumieć
obecny model żądań i rozpoznawać starsze przykłady. Następnie zbuduj
[pierwszy serwer](../03-GettingStarted/01-first-server/README.md). Dalej znajduje się
[lekcja o bezpieczeństwie](../02-Security/README.md) wprowadzająca do praktycznej
ścieżki.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->