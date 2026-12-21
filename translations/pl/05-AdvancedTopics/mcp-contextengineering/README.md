# Inżynieria kontekstu w ekosystemie MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Przykłady kontekstu wykonywalnego korzystają z Pythona **3.13.17** oraz oficjalnego
`mcp` SDK **2.3.0**, przypiętego w pliku [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez uwzględnienia konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
oraz [lekcję o jawnym kontekście](../mcp-root-contexts/README.md).
Tokenizacja dzieli tekst na jednostki przetwarzane przez model; tokeny nie zawsze
odpowiadają pojedynczym słowom.

MCP nie utrwala niejawnie konwersacji ani nie inicjuje sesji protokołu.
Przekazuj wybrany kontekst w argumentach narzędzi lub identyfikatorach URI zasobów i używaj autoryzowanych,
wygenerowanych przez serwer identyfikatorów dla stanu aplikacji współdzielonego między wywołaniami. W
[lekcji o jawnym kontekście](../mcp-root-contexts/README.md) przedstawiono alternatywy
dla przestarzałego mechanizmu Roots. Dzienniki operacyjne zapisuj na stderr lub
w OpenTelemetry, a nie za pomocą przestarzałej funkcji rejestrowania zdarzeń protokołu.

## Przegląd

Inżynieria kontekstu to nowe pojęcie w dziedzinie AI, które dotyczy strukturyzowania, dostarczania i utrzymywania informacji podczas interakcji między klientami a usługami AI. Wraz z rozwojem ekosystemu (Model Context Protocol () ) rośnie znaczenie zrozumienia, jak skutecznie zarządzać kontekstem. W tym module przedstawiono pojęcie inżynierii kontekstu i omówiono jego potencjalne zastosowania w implementacjach MCP.

## Cele nauczania

Po ukończeniu tego modułu będziesz potrafić:

- Zrozumieć nowe pojęcie inżynierii kontekstu i jego potencjalną rolę w aplikacjach MCP
- Wskazać kluczowe wyzwania związane z zarządzaniem kontekstem, którym odpowiada projekt protokołu MCP
- Poznać techniki poprawy wydajności modeli dzięki lepszemu zarządzaniu kontekstem
- Rozważyć sposoby pomiaru i oceny skuteczności kontekstu
- Zastosować te nowe koncepcje, aby ulepszać doświadczenia związane z AI za pomocą platformy MCP

## Wprowadzenie do inżynierii kontekstu

Inżynieria kontekstu to nowa dziedzina skupiająca się na świadomym projektowaniu i zarządzaniu przepływem informacji między użytkownikami, aplikacjami i modelami AI. W odróżnieniu od ugruntowanych dziedzin, takich jak inżynieria promptów, inżynieria kontekstu wciąż jest definiowana przez praktyków pracujących nad rozwiązaniem wyjątkowych wyzwań związanych z dostarczaniem modelom AI właściwych informacji we właściwym czasie.

Wraz z rozwojem dużych modeli językowych ( (LLM) ) znaczenie kontekstu staje się coraz bardziej oczywiste. Jakość, trafność i struktura dostarczanego kontekstu bezpośrednio wpływają na wyniki modelu. Inżynieria kontekstu bada tę zależność i dąży do opracowania zasad skutecznego zarządzania kontekstem.

> „W 2025 roku dostępne modele są niezwykle inteligentne. Ale nawet najmądrzejszy człowiek nie będzie w stanie skutecznie wykonywać swojej pracy bez kontekstu dotyczącego tego, co ma zrobić... «Inżynieria kontekstu» to kolejny poziom inżynierii promptów. Chodzi o automatyzację tego procesu w dynamicznym systemie”. — Walden Yan, Cognition AI

Inżynieria kontekstu może obejmować:

1. **Wybór kontekstu**: Ustalanie, które informacje są istotne dla danego zadania
2. **Strukturyzowanie kontekstu**: Porządkowanie informacji w celu maksymalizacji ich zrozumiałości dla modelu
3. **Dostarczanie kontekstu**: Optymalizowanie sposobu i czasu przekazywania informacji modelom
4. **Utrzymywanie kontekstu**: Zarządzanie stanem i zmianami kontekstu w czasie
5. **Ocena kontekstu**: Mierzenie i poprawianie skuteczności kontekstu

Te zagadnienia są szczególnie istotne dla ekosystemu MCP, który zapewnia aplikacjom ustandaryzowany sposób przekazywania kontekstu do modeli LLM.


## Perspektywa drogi kontekstu

Jednym ze sposobów przedstawienia inżynierii kontekstu jest prześledzenie drogi informacji w systemie MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Kluczowe etapy drogi kontekstu:

1. **Dane wejściowe użytkownika**: Surowe informacje od użytkownika (tekst, obrazy, dokumenty)
2. **Gromadzenie kontekstu**: Łączenie danych wejściowych użytkownika z kontekstem systemowym, historią konwersacji i innymi pobranymi informacjami
3. **Przetwarzanie przez model**: Model AI przetwarza zgromadzony kontekst
4. **Generowanie odpowiedzi**: Model tworzy wyniki na podstawie dostarczonego kontekstu
5. **Zarządzanie stanem**: System aktualizuje swój stan wewnętrzny na podstawie interakcji

Ta perspektywa podkreśla dynamiczny charakter kontekstu w systemach AI i skłania do zadania ważnych pytań o to, jak najlepiej zarządzać informacjami na każdym etapie.

## Nowe zasady inżynierii kontekstu

Wraz z kształtowaniem się dziedziny inżynierii kontekstu zaczynają wyłaniać się pierwsze zasady opracowywane przez praktyków. Mogą one pomóc w podejmowaniu decyzji dotyczących implementacji MCP:

### Zasada 1: Udostępniaj istotny, autoryzowany kontekst

Zapewnij spójność dowodów potrzebnych do podjęcia decyzji między komponentami
uprawnionymi do jej podjęcia. Nie udostępniaj całej historii, danych uwierzytelniających
ani prywatnych dokumentów tylko po to, by uniknąć fragmentacji. Wybieraj istotne dowody,
zachowuj informacje o ich pochodzeniu i egzekwuj uprawnienia każdego odbiorcy.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

W aplikacjach MCP przekazuj jawne zestawy dowodów między autoryzowanymi
obszarami. Spójność nie uchyla zasady najmniejszych uprawnień.

### Zasada 2: Pamiętaj, że działania wiążą się z niejawnymi decyzjami

Każde działanie podejmowane przez model wiąże się z niejawnymi decyzjami dotyczącymi interpretacji kontekstu. Gdy różne komponenty działają na podstawie różnych kontekstów, te niejawne decyzje mogą być sprzeczne, prowadząc do niespójnych wyników.

Ta zasada ma istotne konsekwencje dla aplikacji MCP:
- Złożone zadania przetwarzaj sekwencyjnie zamiast równolegle, z podzielonym kontekstem
- Zapewnij każdemu punktowi decyzyjnemu dostęp do istotnych informacji, które ma prawo odczytać
- Zachowuj wcześniejsze decyzje i identyfikatory źródeł, nie przekazując poufnych danych

### Zasada 3: Równoważ szczegółowość kontekstu z ograniczeniami okna

Wraz z wydłużaniem się konwersacji i procesów okna kontekstu w końcu się zapełniają. Skuteczna inżynieria kontekstu bada sposoby godzenia kompleksowego kontekstu z ograniczeniami technicznymi.

Badane potencjalne rozwiązania obejmują:
- Kompresję kontekstu, która zmniejsza liczbę tokenów, zachowując najważniejsze informacje
- Stopniowe wczytywanie kontekstu w zależności od jego przydatności do bieżących potrzeb
- Podsumowywanie wcześniejszych interakcji z zachowaniem kluczowych decyzji i faktów

## Wyzwania związane z kontekstem a projekt protokołu MCP

Model Context Protocol ( (MCP) ) zaprojektowano z uwzględnieniem wyjątkowych wyzwań związanych z zarządzaniem kontekstem. Zrozumienie tych wyzwań pomaga wyjaśnić kluczowe aspekty projektu protokołu MCP:


### Wyzwanie 1: Ograniczenia okna kontekstu
Większość modeli AI ma okna kontekstu o stałym rozmiarze, co ogranicza ilość informacji, które mogą przetworzyć jednocześnie.

**Odpowiedź w projekcie MCP:** 
- Protokół obsługuje ustrukturyzowany kontekst oparty na zasobach, do których można się efektywnie odwoływać
- Zasoby można stronicować i wczytywać stopniowo

### Wyzwanie 2: Ustalanie istotności
Trudno ustalić, które informacje są najistotniejsze i należy uwzględnić je w kontekście.

**Odpowiedź w projekcie MCP:**
- Elastyczne narzędzia umożliwiają dynamiczne pobieranie potrzebnych informacji
- Ustrukturyzowane prompty ułatwiają spójne porządkowanie kontekstu

### Wyzwanie 3: Utrwalanie kontekstu
Zarządzanie stanem między interakcjami wymaga starannego śledzenia kontekstu.

**Odpowiedź w projekcie MCP:**
- Brak niejawnej sesji protokołu i historii konwersacji
- Jawny stan aplikacji przekazywany jako argumenty lub autoryzowane identyfikatory
- Ponowna autoryzacja, wygasanie i unieważnianie przy pobieraniu zapisanych danych za pomocą identyfikatora

### Wyzwanie 4: Kontekst multimodalny
Różne typy danych (tekst, obrazy, dane strukturalne) wymagają różnego traktowania.

**Odpowiedź w projekcie MCP:**
- Projekt protokołu uwzględnia różne typy treści
- Ustandaryzowana reprezentacja informacji multimodalnych

### Wyzwanie 5: Bezpieczeństwo i prywatność
Kontekst często zawiera poufne informacje, które należy chronić.

**Odpowiedź w projekcie MCP:**
- Wyraźny podział obowiązków klienta i serwera
- Możliwości przetwarzania lokalnego ograniczające ujawnianie danych

Zrozumienie tych wyzwań i sposobów, w jakie MCP sobie z nimi radzi, stanowi podstawę do poznania bardziej zaawansowanych technik inżynierii kontekstu.

## Nowe podejścia do inżynierii kontekstu

Wraz z rozwojem dziedziny inżynierii kontekstu wyłania się kilka obiecujących podejść. Odzwierciedlają one obecny sposób myślenia, a nie ustalone najlepsze praktyki, i prawdopodobnie będą się zmieniać wraz ze zdobywaniem doświadczenia w implementowaniu MCP.

### 1. Sekwencyjne przetwarzanie jednowątkowe

W przeciwieństwie do architektur wieloagentowych, które rozdzielają kontekst, niektórzy praktycy zauważają, że sekwencyjne przetwarzanie jednowątkowe daje bardziej spójne wyniki. Jest to zgodne z zasadą utrzymywania jednolitego kontekstu.
Poniższy diagram przedstawia zadanie przechodzące przez trzy kolejne etapy
przetwarzania przed uzyskaniem wyniku.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Przetwarzanie sekwencyjne pozwala każdemu etapowi otrzymać wyniki poprzedniego. To, czy
jest bardziej niezawodne lub wydajne od przetwarzania równoległego, zależy od zadania;
porównaj oba podejścia na tym samym zestawie ewaluacyjnym.

### 2. Dzielenie kontekstu na fragmenty i ustalanie priorytetów

Dzielenie dużych kontekstów na łatwiejsze do obsługi części i nadawanie priorytetu najważniejszym informacjom.

Zacznij od działającego [serwera kontekstu](../../../../05-AdvancedTopics/samples/advanced_server.py) i
[klienta](../../../../05-AdvancedTopics/samples/advanced_client.py). Serwer udostępnia listę dozwolonych elementów
oraz szablon zasobu dokumentu; klient wybiera dokument i
przekazuje jawny identyfikator między wywołaniami narzędzi. Zestaw przykładowy nie implementuje dzielenia na fragmenty, rankingowania ani generowania.

W przypadku większego zbioru dokumentów najpierw autoryzuj dokumenty, a następnie uszereguj je, podziel na
fragmenty o ograniczonym rozmiarze, uporządkuj względem zapytania i zachowaj identyfikatory źródeł podczas
gromadzenia wybranego kontekstu. Zmierz kompletność wyszukiwania i wykorzystanie tokenów na podstawie
stałego zestawu ewaluacyjnego. To logika pobierania danych aplikacji, a nie
funkcja MCP. Udostępniaj tylko istotny, autoryzowany kontekst, a nie każdy dostępny
dokument.

Uruchom `05-AdvancedTopics`i wykonaj przykład:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Zestaw przykładowy korzysta z publicznych dokumentów lokalnych; nie odpytuje aktywnego indeksu
wyszukiwania ani nie ocenia wyników modelu. Aby ocenić je osobno, skonfiguruj
dostawców i porównaj wyniki z zestawem danych ewaluacyjnych.

Sprawdź wyniki pod kątem wpisów katalogu `security` oraz `weather`, a następnie
wybranego dokumentu o pogodzie i krótkiego tekstu dla początkujących. Identyfikator kontekstu
wskazuje na stan przechowywany przez serwer; nie jest daną uwierzytelniającą ani sesją protokołu.
Jeśli klient nie może zaimportować `mcp`, aktywuj środowisko zgodnie z instrukcjami
[konfiguracji modułu](../README.md#run-and-validate) i uruchom go ponownie.

Sprawdź: jeśli pytanie dotyczy pogody, który zestaw przykładowy należy
wybrać i czy należy przesłać cały katalog jako prywatny kontekst? Wybierz
`weather` i przesyłaj tylko istotne, autoryzowane informacje. Katalog jest
syntetyczny; jego wybór nie potwierdza jakości działającego systemu wyszukiwania.

### 3. Stopniowe wczytywanie kontekstu

Stopniowe wczytywanie kontekstu w miarę potrzeb zamiast wczytywania wszystkiego od razu.
Na poniższym diagramie aplikacja wysyła początkowe żądanie, serwer
zadaje modelowi pytanie z minimalnym kontekstem i, jeśli to konieczne, dodaje kontekst przed
zwróceniem użytkownikowi końcowej odpowiedzi.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Stopniowe wczytywanie kontekstu zaczyna się od minimalnej ilości informacji i rozszerza ją tylko w razie potrzeby. Może to znacznie zmniejszyć liczbę tokenów używanych przy prostych zapytaniach, zachowując możliwość obsługi złożonych pytań.

### 4. Kompresja i podsumowywanie kontekstu

Zmniejszanie rozmiaru kontekstu przy zachowaniu najważniejszych informacji.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Kompresja kontekstu skupia się na:
- Usuwaniu zbędnych informacji
- Podsumowywaniu długich treści
- Wydobywaniu kluczowych faktów i szczegółów
- Zachowywaniu istotnych elementów kontekstu
- Optymalizacji pod kątem efektywnego wykorzystania tokenów

To podejście może być szczególnie przydatne do utrzymywania długich konwersacji w granicach okna kontekstu lub sprawnego przetwarzania dużych dokumentów. Niektórzy praktycy używają wyspecjalizowanych modeli przeznaczonych do kompresji kontekstu i podsumowywania historii konwersacji.


## Eksploracyjne zagadnienia związane z inżynierią kontekstu

Badając nową dziedzinę inżynierii kontekstu, warto pamiętać o kilku kwestiach związanych z pracą nad implementacjami MCP. Nie są to nakazowe najlepsze praktyki, lecz obszary badań, które mogą przynieść ulepszenia w konkretnych zastosowaniach.

### Określ cele dotyczące kontekstu

Zanim wdrożysz złożone rozwiązania do zarządzania kontekstem, jasno określ, co chcesz osiągnąć:
- Jakich konkretnych informacji potrzebuje model, aby skutecznie wykonać zadanie?
- Które informacje są niezbędne, a które uzupełniające?
- Jakie są ograniczenia wydajności (opóźnienie, limity tokenów, koszty)?

### Poznaj podejścia oparte na warstwach kontekstu

Niektórzy praktycy osiągają dobre wyniki, porządkując kontekst w warstwy pojęciowe:
- **Warstwa podstawowa**: Niezbędne informacje, których model zawsze potrzebuje
- **Warstwa sytuacyjna**: Kontekst właściwy dla bieżącej interakcji
- **Warstwa pomocnicza**: Dodatkowe informacje, które mogą się przydać
- **Warstwa awaryjna**: Informacje pobierane tylko w razie potrzeby

### Zbadaj strategie pobierania informacji

Skuteczność kontekstu często zależy od sposobu pobierania informacji:
Osadzenie to reprezentacja liczbowa używana do porównywania podobieństwa semantycznego.

- Wyszukiwanie semantyczne i osadzenia ułatwiające znajdowanie informacji powiązanych pojęciowo
- Wyszukiwanie oparte na słowach kluczowych w celu znalezienia konkretnych informacji faktograficznych
- Podejścia hybrydowe łączące różne metody wyszukiwania
- Filtrowanie metadanych w celu zawężenia zakresu na podstawie kategorii, dat lub źródeł

### Eksperymentuj ze spójnością kontekstu

Struktura i przepływ kontekstu mogą wpływać na zrozumienie go przez model:
- Grupowanie powiązanych informacji
- Stosowanie spójnego formatowania i porządkowania
- Zachowywanie logicznego lub chronologicznego porządku tam, gdzie jest to właściwe
- Unikanie sprzecznych informacji

### Rozważ kompromisy związane z architekturami wieloagentowymi

Choć architektury wieloagentowe są popularne w wielu środowiskach AI, wiążą się z poważnymi wyzwaniami w zakresie zarządzania kontekstem:
- Fragmentacja kontekstu może prowadzić do niespójnych decyzji podejmowanych przez różnych agentów
- Przetwarzanie równoległe może powodować trudne do pogodzenia konflikty
- Koszt komunikacji między agentami może zniwelować zyski wydajnościowe
- Utrzymanie spójności wymaga złożonego zarządzania stanem

W wielu przypadkach podejście jednoagentowe z kompleksowym zarządzaniem kontekstem może dawać bardziej niezawodne wyniki niż korzystanie z wielu wyspecjalizowanych agentów pracujących na podzielonym kontekście.

### Opracuj metody ewaluacji

Aby z czasem usprawniać inżynierię kontekstu, zastanów się, jak będziesz mierzyć sukces:
- Testy/A/B porównujące różne struktury kontekstu
- Monitorowanie użycia tokenów i czasu odpowiedzi
- Śledzenie zadowolenia użytkowników i odsetka ukończonych zadań
- Analizowanie, kiedy i dlaczego strategie kontekstu zawodzą

Te zagadnienia stanowią aktywne obszary badań nad inżynierią kontekstu. Wraz z dojrzewaniem tej dziedziny prawdopodobnie wyłonią się bardziej konkretne wzorce i praktyki.

## Pomiar skuteczności kontekstu: rozwijające się ramy

Wraz z pojawieniem się koncepcji inżynierii kontekstu praktycy zaczynają badać, jak można mierzyć jej skuteczność. Nie istnieją jeszcze ustalone ramy, ale rozważa się różne miary, które mogą pomóc ukierunkować przyszłe prace.

### Potencjalne wymiary pomiaru


#### 1. Zagadnienia związane z efektywnością danych wejściowych

- **Stosunek kontekstu do odpowiedzi**: Ile kontekstu potrzeba w stosunku do rozmiaru odpowiedzi?
- **Wykorzystanie tokenów**: Jaki odsetek tokenów dostarczonego kontekstu wpływa na odpowiedź?
- **Redukcja kontekstu**: Jak skutecznie można kompresować surowe informacje?

#### 2. Kwestie wydajności

- **Wpływ na opóźnienie**: Jak zarządzanie kontekstem wpływa na czas odpowiedzi?
- **Ekonomia tokenów**: Czy optymalizujemy wykorzystanie tokenów?
- **Precyzja wyszukiwania**: Jak trafne są pobrane informacje?
- **Wykorzystanie zasobów**: Jakie zasoby obliczeniowe są potrzebne?

#### 3. Kwestie jakości

- **Trafność odpowiedzi**: W jakim stopniu odpowiedź odpowiada na zapytanie?
- **Poprawność faktograficzna**: Czy zarządzanie kontekstem zwiększa poprawność faktograficzną?
- **Spójność**: Czy odpowiedzi na podobne zapytania są spójne?
- **Częstość halucynacji**: Czy lepszy kontekst ogranicza halucynacje modelu?

#### 4. Kwestie związane z doświadczeniem użytkownika

- **Częstość pytań uzupełniających**: Jak często użytkownicy potrzebują wyjaśnień?
- **Realizacja zadań**: Czy użytkownicy skutecznie osiągają swoje cele?
- **Wskaźniki zadowolenia**: Jak użytkownicy oceniają swoje doświadczenia?

### Eksploracyjne metody pomiaru

Eksperymentując z inżynierią kontekstu w implementacjach MCP, rozważ następujące eksploracyjne metody:

1. **Porównania z poziomem bazowym**: Przed przetestowaniem bardziej zaawansowanych metod ustal poziom bazowy przy użyciu prostych rozwiązań kontekstowych

2. **Zmiany wprowadzane stopniowo**: Zmieniaj jeden aspekt zarządzania kontekstem naraz, aby wyodrębnić jego wpływ

3. **Ocena zorientowana na użytkownika**: Łącz wskaźniki ilościowe z jakościowymi opiniami użytkowników

4. **Analiza niepowodzeń**: Analizuj przypadki, w których strategie kontekstowe zawodzą, aby znaleźć potencjalne usprawnienia

5. **Ocena wielowymiarowa**: Uwzględniaj kompromisy między wydajnością, jakością a doświadczeniem użytkownika

To eksperymentalne, wieloaspektowe podejście do pomiaru odpowiada wciąż rozwijającemu się charakterowi inżynierii kontekstu.

## Uwagi końcowe

Inżynieria kontekstu to rozwijający się obszar badań, który może okazać się kluczowy dla skutecznych aplikacji MCP. Przemyślane zarządzanie przepływem informacji w systemie może pomóc tworzyć rozwiązania AI wydajniejsze, dokładniejsze i bardziej wartościowe dla użytkowników.

Techniki i podejścia przedstawione w tym module to wstępne przemyślenia na ten temat, a nie sprawdzone praktyki. Wraz z rozwojem możliwości AI i pogłębianiem naszej wiedzy inżynieria kontekstu może przekształcić się w bardziej zdefiniowaną dziedzinę. Na razie najbardziej produktywnym podejściem wydają się eksperymenty połączone z uważnym pomiarem.

## Możliwe kierunki rozwoju

Inżynieria kontekstu jest wciąż na wczesnym etapie rozwoju, ale wyłania się kilka obiecujących kierunków:

- Zasady inżynierii kontekstu mogą znacząco wpływać na wydajność modeli, efektywność, doświadczenie użytkownika i niezawodność
- W wielu zastosowaniach podejścia jednowątkowe z kompleksowym zarządzaniem kontekstem mogą przewyższać architektury wieloagentowe
- Wyspecjalizowane modele kompresji kontekstu mogą stać się standardowymi komponentami potoków AI
- Napięcie między kompletnością kontekstu a ograniczeniami liczby tokenów prawdopodobnie będzie napędzać innowacje w zarządzaniu kontekstem
- Wraz ze wzrostem zdolności modeli do sprawnej komunikacji przypominającej ludzką rzeczywista współpraca wielu agentów może stać się bardziej realna
- Implementacje MCP mogą ewoluować w kierunku standaryzacji wzorców zarządzania kontekstem wyłaniających się z obecnych eksperymentów

Poniższy diagram przedstawia cykl: eksploracja prowadzi do pojawiających się
wzorców, walidacja do sprawdzonych praktyk, a zastosowanie do nowych wyzwań,
zaś innowacje ponownie prowadzą do eksploracji.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Zasoby

### Oficjalne zasoby MCP
- [Witryna Model Context Protocol](https://modelcontextprotocol.io/)
- [Specyfikacja Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Dokumentacja MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK MCP dla Pythona](https://github.com/modelcontextprotocol/python-sdk)
- [SDK MCP dla TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Narzędzie wizualne do testowania serwerów MCP

### Artykuły o inżynierii kontekstu
- [Nie twórz systemów wieloagentowych: zasady inżynierii kontekstu](https://cognition.ai/blog/dont-build-multi-agents) - Przemyślenia Waldena Yana na temat zasad inżynierii kontekstu
- [Praktyczny przewodnik po tworzeniu agentów](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Przewodnik OpenAI dotyczący skutecznego projektowania agentów
- [Tworzenie skutecznych agentów](https://www.anthropic.com/engineering/building-effective-agents) - Podejście Anthropic do tworzenia agentów

### Powiązane badania
- [Dynamiczne wzbogacanie dużych modeli językowych za pomocą wyszukiwania](https://arxiv.org/abs/2310.01487) - Badania nad dynamicznymi metodami wyszukiwania
- [Zagubieni w środku: jak modele językowe wykorzystują długie konteksty](https://arxiv.org/abs/2307.03172) - Ważne badania nad wzorcami przetwarzania kontekstu
- [Hierarchiczne generowanie obrazów uwarunkowane tekstem z wykorzystaniem ukrytych reprezentacji CLIP](https://arxiv.org/abs/2204.06125) - Artykuł o DALL-E 2 zawierający przemyślenia na temat strukturyzowania kontekstu
- [Badanie roli kontekstu w architekturach dużych modeli językowych](https://aclanthology.org/2023.findings-emnlp.124/) - Najnowsze badania nad obsługą kontekstu
- [Współpraca wielu agentów: przegląd](https://arxiv.org/abs/2304.03442) - Badania nad systemami wieloagentowymi i związanymi z nimi wyzwaniami

### Dodatkowe zasoby
- [Zarządzanie historią konwersacji i oknami kontekstu](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynamiczny wybór społeczności](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentacja Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Zestaw narzędzi Microsoft Foundry dla Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Co dalej 

**Poprzednia:** [Integracja agentów Foundry](../mcp-foundry-agent-integration/README.md) ·
**Następna:** [Niestandardowy transport MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->