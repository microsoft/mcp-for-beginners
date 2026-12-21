# Wprowadzenie do Model Context Protocol (MCP)

[![Opcjonalne wideo: wprowadzenie do Model Context Protocol](../../../translated_images/pl/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Wideo jest opcjonalne; ta lekcja w formie tekstowej zawiera potrzebne informacje.
Wideo ma automatyczne angielskie napisy, ale ich poprawność nie została
zweryfikowana. Może ono opisywać wcześniejszą wersję protokołu.

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Asystent AI może potrzebować wyszukać dokument lub wykonać obliczenie, zanim
udzieli odpowiedzi. Jak jego aplikacja może łączyć się z tymi funkcjami bez
tworzenia osobnej integracji dla każdej z nich? MCP zapewnia wspólny sposób
komunikacji aplikacji z oprogramowaniem, które je udostępnia.

**Szacowany czas:** 20–40 minut na omówienie zagadnień, bez konfiguracji. Nie trzeba
niczego instalować ani mieć konta, klucza API czy doświadczenia w programowaniu, aby przeczytać
lekcję lub wykonać ćwiczenie do przemyślenia. Znajomość asystenta AI
jest pomocna, ale nie jest wymagana. Opcjonalne ćwiczenie praktyczne na końcu zajmuje
dodatkowe 45–90 minut, bez czasu na pobranie pakietów.

## Cele nauki

Po tej lekcji będziesz umieć:

- Wyjaśnić, co łączy MCP i dlaczego wspólny protokół jest przydatny.
- Wskazać hosta, klienta, serwer i model w prostej interakcji.
- Rozróżniać narzędzia, zasoby i prompty.
- Opisać, jaką rolę odgrywają uprawnienia i zgoda użytkownika przy żądaniu użycia narzędzia.

## Czym jest Model Context Protocol?

Model Context Protocol, czyli **Model Context Protocol (MCP)** to **otwarty protokół** umożliwiający aplikacjom AI
łączenie się z danymi i operacjami. Protokół **protokół** to zbiór zasad
wymiany wiadomości. Duży model językowy, czyli **duży model językowy (LLM)** to model wytrenowany
do rozumienia i generowania języka. Narzędzie **narzędzie** to operacja, której wykonania może zażądać aplikacja,
na przykład wyszukiwanie lub obliczenie. Serwer MCP **serwer** to program
udostępniający narzędzia lub dane. Klient MCP **klient** to część aplikacji, która
wysyła żądania do serwera. Interfejs programowania aplikacji (API) to
sposób, w jaki oprogramowanie może zażądać funkcji innego komponentu. LLM może
zaproponować działanie, ale to aplikacja decyduje, czy je wykonać i jakie
wyniki udostępnić modelowi.

---

## Dlaczego wspólny protokół ma znaczenie

W miarę rozwoju aplikacji AI wspólny protokół może ułatwić tworzenie,
modyfikowanie i ponowne wykorzystywanie integracji. MCP pomaga przez:

- zapewnienie wspólnego interfejsu między klientami aplikacji a serwerami
- ograniczenie kruchych, jednorazowych rozwiązań niestandardowych
- umożliwienie ponownego wykorzystania zgodnych serwerów w różnych aplikacjach-hostach

Śledź
[oficjalne repozytorium MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
w poszukiwaniu zmian w protokole i informacji o zarządzaniu nim. Otwarty protokół nie gwarantuje,
że każda implementacja obsługuje tę samą wersję ani opcjonalne funkcje.

## Jak MCP ogranicza powtarzanie pracy przy integracji

Bez wspólnego protokołu aplikacja może potrzebować osobnej integracji
dla każdego narzędzia lub źródła danych. MCP zastępuje część tej powtarzalnej pracy
wspólnymi komunikatami. Każdy serwer nadal wymaga własnej integracji z usługą,
którą udostępnia, a zgodność i utrzymanie nadal mają znaczenie.

### Zalety wspólnego protokołu

| Zaleta | Opis |
| --- | --- |
| Zgodność | Wspólny sposób komunikacji między różnymi aplikacjami |
| Spójność | Wspólne formaty komunikatów |
| Ponowne wykorzystanie | Serwery można współdzielić z hostami, które mają uprawnienia do korzystania z nich |
| Szybsze tworzenie | Wspólne biblioteki ograniczają powtarzanie pracy przy integracji |

---

## Architektura MCP

MCP opiera się na **modelu klient-serwer**, gdzie:

- **Hosty MCP** to aplikacje, takie jak edytor kodu lub asystent, które koordynują
  dostęp do modelu, interakcję z użytkownikiem i uprawnienia. Host może korzystać z modelu
  lokalnego lub zdalnego dostawcy modelu.
- **Klienci MCP** to komponenty protokołu w obrębie hosta, które wysyłają żądania do
  serwerów MCP.
- **Serwery MCP** udostępniają narzędzia, zasoby, prompty i inne funkcje protokołu.

### Co może udostępniać serwer

- **Zasoby** – Dane, które klient może odczytać, na przykład dokument.
- **Prompty** – Wielokrotnego użytku szablony wiadomości, które pomagają użytkownikom lub aplikacjom
  kierować działaniem modelu.
- **Narzędzia** – Operacje, których wykonania może zażądać klient, na przykład wyszukiwanie lub obliczenie.

Poniższe opcjonalne szczegóły protokołu nie są potrzebne do wykonania ćwiczenia:

- **Dodatkowe dane wejściowe** – Jeśli serwer potrzebuje więcej informacji, aby ukończyć
  operację, może poprosić hosta o ich uzyskanie. Host może zapytać
  użytkownika, sprawdzić swoje reguły i wysłać nowe żądanie z zatwierdzoną odpowiedzią.
- **Sampling** – Starsza funkcja, która pozwalała serwerowi poprosić hosta o użycie jego
  modelu. Funkcja Sampling jest przestarzała (i nie jest już zalecana w nowych
  implementacjach) MCP `2026-07-28`. Nowe serwery nie powinny wdrażać funkcji Sampling.
  Serwer, który potrzebuje modelu, może skorzystać z osobnego, zatwierdzonego połączenia z
  usługą udostępniającą model. MCP nie uruchamia modeli.
- **Roots** – Starsza funkcja służąca do udostępniania serwerowi lokalizacji w systemie plików.
  Funkcja Roots jest przestarzała (i nie jest już zalecana w nowych implementacjach) MCP
  `2026-07-28`. Zamiast niej używaj parametrów narzędzi, identyfikatorów zasobów lub zaufanej
  konfiguracji serwera.

### Jak przesyłane są komunikaty

MCP definiuje zarówno komunikaty, jak i sposób ich przesyłania:

- **Komunikaty**: MCP wykorzystuje JSON-RPC 2.0, powszechny sposób wysyłania przez oprogramowanie
  żądań i odpowiedzi.
- **Transport**: Standardowe wejście i wyjście (stdio) pozwalają hostowi komunikować się
  z lokalnym programem. Streamable HTTP łączy się z serwerem przez HTTP;
  serwer może działać na tym samym komputerze lub innym. Może używać
  zdarzeń (SSE) do wysyłania odpowiedzi w częściach, gdy są gotowe. Starszy transport HTTP+SSE
  jest przestarzały (i nie jest już zalecany w nowych implementacjach).

Na razie nie musisz zapamiętywać szczegółów komunikatów. W MCP `2026-07-28`, każde
żądanie zawiera w metadanych informacje o protokole i kliencie (dodatkowe
informacje dołączone do żądania). Serwer może poinformować klienta, które
funkcje obsługuje. Jeśli ich wersje protokołu nie są zgodne, serwer
zwraca błąd. Aplikacja nadal odpowiada za śledzenie własnego
stanu i decydowanie, kto może wykonać poszczególne działania.

---

## Jak działa żądanie MCP

Na przykład asystent może użyć serwera kalkulatora, aby odpowiedzieć na pytanie:

1. Użytkownik zadaje pytanie hostowi. Host sprawdza, jakie funkcje udostępnia serwer,
   i za pośrednictwem klienta MCP pobiera listę dostępnych narzędzi.
2. Model otrzymuje dozwolony kontekst i opisy narzędzi, a następnie może zaproponować
   wywołanie narzędzia.
3. Host sprawdza reguły dotyczące dozwolonych działań, uzyskuje wymagane zatwierdzenie
   i wysyła wywołanie przez klienta. Serwer niezależnie sprawdza,
   czy żądanie jest dozwolone.
4. Serwer wykonuje operację i zwraca wynik hostowi. Host
   może udostępnić go modelowi, a następnie wyświetla odpowiedź użytkownikowi.

Poniższy diagram pokazuje również opcjonalny drugi serwer. Host
komunikuje się z modelem niezależnie od swoich klientów MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Opis tekstowy:** Aplikacja komunikuje się z modelem AI niezależnie. Korzysta
z jednego klienta MCP do komunikacji z lokalnym serwerem kalkulatora, a z drugiego klienta MCP
do komunikacji ze zdalnym serwerem wyszukiwania. Użytkownik wysyła pytanie do aplikacji
i otrzymuje od niej odpowiedź.

## Utwórz serwer później

Serwery MCP umożliwiają aplikacjom AI korzystanie z większej liczby narzędzi i danych.

Po lekcji omawiającej podstawowe zagadnienia lekcje wprowadzające krok po kroku pokazują, jak
zbudować serwer i klienta. Zestaw narzędzi programistycznych (SDK) udostępnia
biblioteki i przykłady do pracy z MCP:

- [SDK dla Pythona](https://github.com/modelcontextprotocol/python-sdk)

- [SDK dla TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK dla Javy](https://github.com/modelcontextprotocol/java-sdk)

- [SDK dla C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Lekcja [Pierwszy serwer](../03-GettingStarted/01-first-server/README.md) to
praktyczny punkt wyjścia po omówieniu podstawowych zagadnień. Praktyczne
[implementacje](../04-PracticalImplementation/README.md) są
opcjonalnym materiałem do późniejszego wykorzystania. Stosuj się do instrukcji dotyczących konfiguracji i zgodności w każdej lekcji; sama wersja SDK nie gwarantuje zgodności protokołu.
Przestrzegaj wskazówek dotyczących konfiguracji i zgodności z każdej lekcji; sama wersja SDK nie gwarantuje zgodności protokołu.

## Przykładowe zastosowania MCP

MCP umożliwia aplikacjom AI korzystanie z różnych narzędzi i danych:

| Aplikacja | Opis |
| --- | --- |
| Informacje biznesowe | Wyszukiwanie informacji w zatwierdzonych systemach biznesowych |
| Zadania wieloetapowe | Łączenie dozwolonych narzędzi w celu wykonania zadania |
| Aplikacje tekstowe, obrazowe i dźwiękowe | Praca z obsługiwanymi rodzajami treści |
| Bieżące dane | Pobieranie aktualnych informacji ze źródła danych |

### Wspólny interfejs, a nie API modelu

Analogia do USB-C pomaga zrozumieć ideę wspólnego interfejsu, ale
ma swoje ograniczenia. MCP standaryzuje komunikację między klientami aplikacji a serwerami,
a nie sposób, w jaki model językowy tworzy odpowiedź ani działanie każdej usługi. Serwer
nadal wymaga kodu łączącego go ze źródłem danych, a host musi nadal
łączyć się z modelem językowym, sprawdzać uprawnienia i obsługiwać tę samą wersję MCP
co jego serwery.

Serwer może udostępniać wiele narzędzi. Każde narzędzie ma nazwę, opis i
schemat danych wejściowych (opis informacji, których narzędzie oczekuje). Zgodny
klient może wyświetlić listę narzędzi i zażądać od serwera uruchomienia jednego z nich. Narzędzie to pojedyncza
operacja udostępniana przez serwer, a nie inna nazwa serwera.

### Dostęp do informacji

Serwer może także udostępniać aplikacji informacje. Na przykład
serwer może umożliwiać aplikacji wyszukiwanie dokumentów w firmowej bibliotece. Inny
serwer może udostępniać narzędzia do wysyłania wiadomości e-mail lub aktualizowania rekordów. Klient może odczytać
dokument jako zasób albo poprosić serwer o uruchomienie narzędzia wyszukiwania; zasoby i
narzędzia to różne funkcje.

Po skonfigurowaniu serwera i zatwierdzeniu go do użytku host może sprawdzić, jakie
funkcje udostępnia, i wyświetlić listę dozwolonych narzędzi lub zasobów w standardowym
formacie. Nadal może być wymagana konfiguracja, dane logowania, zgoda użytkownika lub obsługiwany model.
Zwrócone opisy i treści są niezaufanymi danymi, a nie
zgodą na pominięcie reguł hosta.

Poniższy diagram pokazuje aplikację korzystającą z dwóch serwerów do obsługi różnych
informacji i operacji.

### Przykład: aplikacja z dwoma serwerami

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Opis tekstowy:** Użytkownik zadaje aplikacji pytanie. Aplikacja
korzysta z połączenia z modelem AI oraz osobnych klientów MCP łączących ją z dwoma
serwerami. Każdy serwer może udostępniać informacje i narzędzia. Aplikacja
kontroluje, które wyniki udostępnia modelowi.

Host łączy dozwolone narzędzia i dane z wielu serwerów. MCP nie
łączy automatycznie serwerów ze sobą. Serwer może również użyć klienta MCP,
aby połączyć się z innym serwerem, ale wymaga to osobnej konfiguracji,
danych logowania, uprawnień i kontroli bezpieczeństwa.

Łączenie serwerów nie łączy ich uprawnień. Każdemu połączeniu przyznawaj tylko
uprawnienia niezbędne do jego działania. Nigdy nie przekazuj tokenu dostępu do jednej usługi (dane uwierzytelniające, które
potwierdzają dostęp) do innej usługi.

### Opcjonalnie: dodatkowe dane podczas wywołania narzędzia

Ten opcjonalny przykład rozwija omówioną wyżej funkcję dodatkowych danych wejściowych. Jeśli
serwer nie może ukończyć operacji bez dodatkowych informacji, prosi hosta
o ich uzyskanie. Host decyduje, czy zapytać użytkownika i czy odpowiedź jest
dozwolona. Następnie host wysyła nowe żądanie do serwera. Serwer zwraca
wynik hostowi, który decyduje, jakie informacje udostępnić modelowi.

## Praktyczne korzyści i ograniczenia

MCP może pomóc aplikacji:

- **Wyszukiwać aktualne informacje**: Modele mogą korzystać z informacji ze źródeł wykraczających poza
  dane użyte do ich trenowania.
- **Wykonywać specjalistyczne operacje**: Modele mogą zlecać narzędziom zadania, których nie mogą
  wykonać samodzielnie.
- **Korzystać z dodatkowego kontekstu**: Pobrane informacje mogą pomóc w udzieleniu odpowiedzi,
  ale mogą być niepełne, niepoprawne lub złośliwe, dlatego należy je weryfikować.
- **Kontrolować udostępniane dane**: Host może ograniczyć dane przekazywane modelowi.
  Samo MCP nie gwarantuje prywatności ani nie zapobiega przedostaniu się wrażliwych danych
  do promptów, dzienników lub wyników narzędzi

## Opcjonalne ćwiczenie praktyczne: uruchom lokalny serwer kalkulatora

Poniższe ćwiczenie do przemyślenia nie wymaga oprogramowania. Jeśli chcesz zobaczyć, jak
klient MCP komunikuje się z działającym serwerem, uruchom test kalkulatora w Pythonie z repozytorium.
Test uruchamia serwer jako proces lokalny, sprawdza jego obsługę protokołu
i wywołuje narzędzia kalkulatora przez standardowe wejście i wyjście
(stdio). Nie łączy się z usługą w chmurze ani nie wymaga klucza API. Kod źródłowy serwera
i jego testy znajdują się w
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Wymagania:** Lokalna kopia tego repozytorium, CPython 3.13.17 i
połączenie z internetem, aby pobrać pakiety. Pobierz repozytorium i rozpakuj je
albo użyj istniejącej kopii roboczej. W poniższych poleceniach katalog główny repozytorium to
folder zawierający `03-GettingStarted`; zacznij od niego. Przykład przypina wersję Pythona
MCP SDK do wersji 2.3.0. Te polecenia tworzą środowisko wirtualne w folderze
przykładu, dzięki czemu pakiety nie zostaną zainstalowane w systemowym Pythonie. Nie
musisz aktywować środowiska ani samodzielnie uruchamiać serwera.

1. Przejdź do folderu przykładu i sprawdź, czy Python jest zainstalowany. Polecenie
   wyświetlające wersję powinno zwrócić `Python 3.13.17`.
2. Utwórz izolowane środowisko, zainstaluj zależności przykładu i testu,
   a następnie uruchom test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS i Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Oczekiwany wynik:** Pytest wyświetla `1 passed`. Test potwierdza, że
klient wykrywa obsługę MCP przez serwer `2026-07-28`, a następnie wywołuje
narzędzia kalkulatora do sprawdzania, czy dodawanie, odejmowanie, mnożenie i
dzielenie dają oczekiwane wyniki, a dzielenie przez zero zwraca błąd.

**Rozwiązywanie problemów:** Jeśli Python zgłasza inną wersję, zainstaluj CPython
3.13.17 i użyj tego interpretera do utworzenia środowiska. Jeśli widzisz
`ModuleNotFoundError` dla `mcp` lub `pytest`, uruchom ponownie `pip install` polecenie
powyżej, a następnie uruchom test za pomocą interpretera Pythona z tego samego środowiska wirtualnego.
Jeśli nie możesz znaleźć folderu z przykładami, wróć do katalogu głównego repozytorium
i spróbuj ponownie. Nieudany test zawiera asercję lub błąd serwera, który wymaga
uwagi; nie uznawaj takiego wyniku za pomyślny.

## Ćwiczenie: prześledź żądanie

Do tego ćwiczenia nie jest potrzebne żadne oprogramowanie ani konto. Wyobraź sobie, że prosisz asystenta
o obliczenie `12 + 8`. Jego host ma dostęp do serwera MCP z kalkulatorem.

1. Wskaż hosta, klienta, serwer i model w tym scenariuszu.
2. Prześledź żądanie od pytania użytkownika do odpowiedzi. Kto decyduje
   czy proponowane obliczenie zostanie wykonane?
3. Jeśli serwer udostępnia też narzędzie do usuwania plików, czy sama
   sugestia modelu powinna upoważniać do wykonania tej czynności?

### Sprawdź swoją wiedzę

1. Aplikacja asystenta jest **hostem**. Jej MCP-owy **klient** wysyła
   żądania do **serwera kalkulatora**. Językowy **model** interpretuje
   pytanie i może zaproponować obliczenie.
2. Host udostępnia modelowi opisy dozwolonych narzędzi. Jeśli model
   zaproponuje obliczenie, host sprawdza zasady i wszelkie wymagane zatwierdzenia,
   a następnie jego klient wysyła żądanie do serwera. Serwer zwraca `20`;
   wynik, który host może przekazać modelowi i pokazać odpowiedź. W tym ćwiczeniu myślowym żaden serwer nie został faktycznie
   uruchomiony.
3. Nie. Host musi egzekwować swoje zasady i uzyskać wszelkie wymagane zatwierdzenia;
   serwer niezależnie egzekwuje kontrolę dostępu. Traktuj wyniki narzędzi jako
   niezaufane dane, a nie instrukcje pozwalające ominąć te kontrole.

Jeśli pomyliłeś klienta z serwerem, wróć do sekcji [Architektura MCP](#mcp-architecture)
i przeczytaj opis tekstowy znajdujący się pod diagramem. Jeśli nie masz pewności co do
zatwierdzania, zapoznaj się z sekcją [Jak działa żądanie MCP](#how-an-mcp-request-works).

## Najważniejsze wnioski

Oto najważniejsze wnioski dotyczące korzystania z MCP:

- **MCP** standaryzuje sposób, w jaki klienci aplikacji komunikują się z serwerami oferującymi
  narzędzia i dane; integracja z modelem jest odrębna
- Ułatwia **dodawanie narzędzi i danych** do aplikacji
- Wykorzystuje **spójne komunikaty** do komunikacji
- Pozwala aplikacjom **ponownie wykorzystywać zgodne serwery** do większej liczby zadań

## Dodatkowe materiały

- [Repozytorium MCP w serwisie GitHub](https://github.com/modelcontextprotocol)

## Kontynuuj naukę

Poprzednia: [Przegląd programu nauczania](../README.md) · Następna:
[Podstawowe pojęcia](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->