# Korzystanie z serwerów MCP w aplikacji GitHub Copilot

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poprzednia:** [Omówienie modułu 12](../README.md)

**Poziom:** Średnio zaawansowany. **Czas:** 45–90 minut, bez instalacji,
pobierania zależności i aprowizacji zasobów w chmurze.

Połącz serwer dokumentacji i lokalny kalkulator z
[aplikacją GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikacja jest **hostem**: jej klient MCP łączy się z każdym serwerem i udostępnia agentowi wybrane
narzędzia. A **narzędzie** to operacja oferowana przez serwer, taka
jak dodawanie dwóch liczb. Sam prompt nie dowodzi, że narzędzie zostało uruchomione; sprawdź
wywołanie narzędzia i jego wynik.

Ćwiczenia wykorzystują dwa sposoby komunikacji, nazywane **transportami**. HTTP łączy
z punktem końcowym sieci, czyli adresem URL. W przypadku **stdio**, aplikacja uruchamia lokalny proces serwera
i wymienia z nim komunikaty za pośrednictwem standardowego wejścia i wyjścia.

## Cele nauki

- Znajdź serwery MCP w aplikacji i zarządzaj nimi.
- Połącz się z hostowanym serwerem dokumentacji i sprawdź wyniki jego narzędzi.
- Zarejestruj lokalny serwer stdio, podając plik wykonywalny i argumenty.
- Rozróżniaj ustawienia transportu, uwierzytelnianie i zgodność z protokołem.

## Zanim zaczniesz

Potrzebujesz [aplikacji GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
zalogowanego konta z uprawnieniami do korzystania z niej oraz uprawnień do dodawania serwerów MCP.
Ćwiczenie z Microsoft Learn wymaga dostępu do Internetu. Ćwiczenie z kalkulatorem
wymaga lokalnej sesji, sklonowanego repozytorium i CPython 3.13.17.
Nie są potrzebne zasoby w chmurze ani klucze API.

W przypadku ćwiczenia lokalnego utwórz środowisko wirtualne i zainstaluj
[zależności przykładu kalkulatora](../../03-GettingStarted/samples/python/README.md).
Aplikacja może nie odziedziczyć aktywowanego środowiska ani bieżącego katalogu z terminala,
dlatego zapisz bezwzględne ścieżki do pliku wykonywalnego Pythona oraz do
`mcp_calculator_server.py`.

Kroki są zgodne z [instrukcjami dostosowywania aplikacji](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Zrzuty ekranu przedstawiają starszy układ. Nie przetestowano tu bieżącego interfejsu aplikacji ani jej połączenia
z tymi serwerami, dlatego etykiety i monity mogą się różnić.
Jeśli ogranicza Cię polityka organizacji, poproś administratora o pomoc.

## Krok 1. Znajdź ustawienia MCP

1. Na pasku bocznym aplikacji wybierz **Dostosuj**, a następnie **MCP**.
2. Przejrzyj dostępne serwery lub wybierz opcję dodania serwera niestandardowego.
3. Aby zarządzać już zainstalowanym serwerem, otwórz **Zainstalowane**.

Zgodnie z oficjalnymi instrukcjami aplikacja może też korzystać z serwerów MCP skonfigurowanych w repozytorium i za pomocą interfejsu CLI.
Przed zmianą sprawdź zakres konfiguracji:
instalacja osobista i serwer zdefiniowany w repozytorium to różne
ustawienia. Nie kopiuj ustawień VS Code do aplikacji ani nie zakładaj, że każdy klient
korzysta z tego samego schematu konfiguracji.

Przed instalacją sprawdź wydawcę serwera, źródło, wymagany dostęp i polecenie uruchamiające.
Serwer lokalny uruchamia kod na komputerze, na którym jest uruchamiany.
Włączaj tylko narzędzia potrzebne do ćwiczenia i sprawdź ich uprawnienia przed
zezwoleniem na wykonanie. Nie zakładaj, że dodanie serwera zapewnia nieograniczony dostęp
ani że każda wersja aplikacji wymaga ponownego uruchomienia; sprawdź jego stan i instrukcje
ponownego wczytywania.

## Krok 2. Połącz się z Microsoft Learn

Serwer MCP [Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
wyszukuje oficjalną dokumentację oraz pobiera artykuły i przykłady kodu. Jego
opublikowany punkt końcowy korzysta z Streamable HTTP i nie wymaga uwierzytelniania.
Streamable HTTP może zwracać odpowiedź w postaci strumienia zdarzeń. Server-sent events
((SSE)) to format używany w takim strumieniu; starszy transport SSE jest
osobną opcją.

1. W sekcji **Dostosuj** > **MCP**, wyszukaj Microsoft Learn. Jeśli jest na liście, wybierz
   go i sprawdź monity instalacyjne. Jeśli nie ma go na liście, dodaj serwer
   niestandardowy, używając następujących wartości:

   | Ustawienie | Wartość |
   | --- | --- |
   | Nazwa | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), a nie starszy transport SSE |
   | Adres URL | `https://learn.microsoft.com/api/mcp` |
   | Uwierzytelnianie | Brak; nie dodawaj danych logowania |

2. Potwierdź punkt końcowy i dokończ instalację. W sekcji **Zainstalowane**, sprawdź
   stan połączenia oraz zgłoszone błędy.
3. Na czacie, w którym dostępny jest serwer, wpisz:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Sprawdź wywołanie narzędzia, jego argumenty i zwrócone odnośniki do dokumentacji.
   Odpowiedź modelu bez wyniku narzędzia nie dowodzi, że
   to połączenie działa. Jeśli narzędzie jest niedostępne, sprawdź stan serwera,
   ograniczenia zasad i błędy, zamiast uznawać odpowiedź za sukces.

Punkt końcowy zwracał wyniki przy użyciu starszej `2025-03-26` wersji.
Obsługa `2026-07-28` nie została potwierdzona; udane wyszukiwanie
nie pozwala ustalić, której wersji użyła aplikacja.

Otwarcie punktu końcowego w przeglądarce nie jest testem MCP. Dokumentacja Learn
informuje, że dostęp przez przeglądarkę może zwrócić HTTP 405. Nieudane połączenie nie jest też
powodem, by wyłączać weryfikację TLS lub dodawać dane logowania do tego publicznego punktu końcowego.

## Krok 3. Połącz własny serwer stdio

Użyj [kalkulatora w Pythonie](../../03-GettingStarted/samples/python/README.md).
Udostępnia on `add`, `subtract`, `multiply`oraz `divide`, i nie wymaga klucza API
ani bazy danych.

1. W terminalu przejdź do katalogu `03-GettingStarted/samples/python` w sklonowanym repozytorium,
   aktywuj środowisko wirtualne opisane w pliku README przykładu i uruchom:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Po aktywowaniu środowiska te same polecenia działają w systemach macOS i Linux.
   Oczekiwany wynik to `1 passed`. Test uruchamia kalkulator za pomocą opcji Pythona `-u` zapewniającej
   niebuforowane wyjście. Sprawdza działanie kalkulatora przez stdio, a nie jego połączenie
   z aplikacją. Przed kontynuowaniem rozwiąż problemy z zależnościami lub błędy testów.
2. W sekcji **Dostosuj** > **MCP**, dodaj serwer niestandardowy z następującymi ustawieniami.
   Dokładne nazwy pól zależą od wersji aplikacji; na starszym zrzucie ekranu poniżej
   transport stdio jest opisany jako **Lokalny**.

   | Ustawienie | Wartość |
   | --- | --- |
   | Nazwa | `Calculator` |
   | Transport | stdio (Lokalny), a nie HTTP ani starszy SSE |
   | Polecenie | Bezwzględna ścieżka do pliku wykonywalnego Pythona w środowisku wirtualnym |
   | Argumenty | `-u`, a następnie bezwzględna ścieżka do `mcp_calculator_server.py`jako dwa osobne argumenty |
   | Zmienne środowiskowe | Ten przykład nie wymaga żadnych |

   Na przykład w systemie Windows polecenie może wyglądać tak:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a argument skryptu może wyglądać tak:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Zastąp obie ścieżki rzeczywistymi. Jeśli ścieżka zawiera spacje, oddziel
   plik wykonywalny od argumentów. Wpisz `-u` przed ścieżką skryptu,
   a ścieżkę skryptu zachowaj jako jeden argument, stosując zasady wprowadzania argumentów
   obowiązujące w formularzu. Ta konfiguracja serwera aplikacji jest niezależna od testu.

   ![Zrzut ekranu starszego formularza serwera niestandardowego przedstawiający transport Local, polecenie, argumenty i zmienne środowiskowe.](../../../../translated_images/pl/config-stdio.7f605ca4d41a23a1.webp)

   Przykładowe ścieżki do systemu plików widoczne na zrzucie ekranu nie są wartościami dla tego
   ćwiczenia z kalkulatorem. Host uruchamia proces stdio; nie uruchamiaj
   osobnego nasłuchującego serwera HTTP ani nie wpisuj adresu URL. W systemie innym niż Windows wybierz plik wykonywalny Pythona
   ze środowiska wirtualnego przeznaczony dla danego systemu operacyjnego.

3. Zapisz konfigurację i sprawdź stan serwera oraz udostępnione narzędzia.
4. Na czacie, w którym dostępny jest serwer, wpisz:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Sprawdź, czy `add` wywołanie faktycznie się wykonało z tymi argumentami i
   zwróciło `8`. Opcjonalnie powtórz test z `divide`, używając `a=10` i `b=0`, aby
   sprawdzić błąd narzędzia, zamiast interpretować go jako prawidłowy wynik.

W przypadku stdio komunikaty MCP są przesyłane przez stdout. Diagnostyka serwera powinna trafiać na stderr,
a nie na stdout. Proces oczekujący w terminalu na dane wejściowe MCP nie dowodzi ani niepowodzenia, ani
sukcesu; użyj klienta MCP, aby sprawdzić wykrywanie, listowanie i wywoływanie narzędzi.

Nie przetestowano tu połączenia aplikacji z kalkulatorem ani sposobu prezentowania przez nią błędów.
Test samodzielny nie pozwala ustalić, której wersji będzie używać
zainstalowana aplikacja.

## Krok 4. Skonfiguruj uwierzytelnianie i zmienne środowiskowe

W przypadku serwera HTTP wymagającego uwierzytelniania postępuj zgodnie z instrukcjami
jego dostawcy. Jeśli dostawca wymaga OAuth, preferuj obsługiwany przez hosta proces logowania OAuth. OAuth to
protokół przyznawania usłudze ograniczonego dostępu. Identyfikator klienta OAuth
identyfikuje klienta; nie jest
tokenem dostępu, a samo jego wprowadzenie nie kończy autoryzacji.

Jeśli dostawca wyraźnie wymaga nagłówka z kluczem API, wpisz go wyłącznie w
przeznaczonej do tego konfiguracji serwera i sprawdź, jak host go przechowuje. Nie wklejaj
tokenów do promptów, zrzutów ekranu, kodu źródłowego ani udostępnianej konfiguracji. Używaj
protokołu HTTPS dla zdalnych punktów końcowych; lokalny nasłuchujący serwer HTTP na potrzeby programowania
powinien być powiązany z interfejsem loopback komputera, na którym działa klient.

![Zrzut ekranu starszego formularza serwera HTTP przedstawiający adres URL, nagłówki i opcjonalne pole identyfikatora klienta OAuth.](../../../../translated_images/pl/config-http.b30537274d2c549a.webp)

Ten starszy formularz ilustruje pola zależne od transportu, a nie potwierdzoną obsługę
procesu OAuth każdego dostawcy. Nie przetestowano tu przechowywania danych logowania, rejestracji OAuth,
odświeżania tokenów ani uwierzytelnionych połączeń.

W przypadku stdio wymagane zmienne środowiskowe przekazuj procesowi potomnemu,
zamiast umieszczać sekrety w argumentach polecenia. Nie zakładaj, że proces dziedziczy dowolne
zmienne z powłoki interaktywnej. Kalkulator nie wymaga sekretów.
Sprawdź uprawnienia serwera nawet wtedy, gdy nie wymaga on danych logowania.

## Sprawdź osobno zgodność z protokołem

Specyfikacja [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
stanowi punkt odniesienia, a nie ogólne zapewnienie zgodności każdego hosta i zewnętrznej usługi.

- [Wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  każde współczesne żądanie zawiera metadane protokołu; nie ma `initialize`
  uzgadniania wersji. Serwery implementują `server/discover`, których klienci mogą używać, aby
  poznać obsługiwane wersje i możliwości.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  korzysta z żądań POST, nagłówków wersji i metody oraz zgodnych metadanych żądania.
  `tools/call` Wymaga również `Mcp-Name`. Sesje protokołu i stary strumień SSE GET
  zostały usunięte. Odpowiedź na żądanie może nadal być strumieniem SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  lokalny proces potomny komunikuje się za pośrednictwem stdin i stdout. Sam wybór stdio
  nie oznacza wyboru nowoczesnego protokołu.

Opcja transportu **SSE** nie jest tym samym co odpowiedź SSE na
żądanie Streamable HTTP. Używaj jej tylko wtedy, gdy celowo łączysz się ze starszą
usługą za pomocą zgodnego klienta. Każde starsze połączenie odnotuj jako starsze,
a nie jako dowód zgodności z nowoczesnym protokołem.

Samodzielny test kalkulatora sprawdza nowoczesne wykrywanie i wywoływanie narzędzi; nie
dowodzi, której wersji użyła aplikacja. W przypadku własnego połączenia zapisuj wersję kompilacji hosta,
wersję serwera, transport, zaobserwowaną wersję protokołu, argumenty narzędzia
oraz wynik lub błąd. Wersje SDK i zielony wskaźnik połączenia nie stanowią
dowodu na poziomie przesyłanych danych.

## Rozwiązywanie problemów

| Objaw | Co sprawdzić |
| --- | --- |
| Microsoft Learn nie ma na liście | Dodaj go jako niestandardowy serwer HTTP, używając powyższego adresu URL; sprawdź zasady organizacji i dostęp do sieci. |
| Kalkulator nie uruchamia się | Sprawdź bezwzględne ścieżki do Pythona i skryptu, wybrany transport stdio oraz to, czy zależności są zainstalowane w tym środowisku Pythona. Ponownie uruchom polecenie pytest. |
| Test kalkulatora przekracza limit czasu w `server/discover` | Sprawdź wersje Pythona i SDK, a następnie powtórz test. Test uruchamia serwer z `-u`; jeśli nadal się nie powiedzie, zapisz błąd, zamiast zakładać, że połączenie działa. |
| Połączenie aplikacji z kalkulatorem przekracza limit czasu | Sprawdź, czy `-u` poprzedza ścieżkę skryptu w argumentach serwera aplikacji. Jeśli połączenie nadal nie działa, sprawdź stan serwera i błąd. |
| Narzędzie jest niedostępne na czacie | Sprawdź stan serwera i włączone narzędzia w sekcji **Zainstalowane**, a następnie przejrzyj monity o uprawnienia i błędy. Upewnij się, że czat korzysta ze środowiska, w którym dostępny jest serwer. |
| Odpowiedź nie zawiera wywołania narzędzia | Poproś wyraźnie o użycie nazwanego narzędzia i sprawdź wywołanie. Nie uznawaj odpowiedzi bez użycia narzędzia za udane połączenie. |
| Dzielenie przez zero zwraca błąd | To oczekiwane zachowanie: przykład odrzuca dzielnik równy zero. Aby uzyskać prawidłowy wynik, użyj niezerowego dzielnika. |

Nie wyłączaj weryfikacji TLS ani nie udostępniaj danych logowania, aby obejść błąd.

## Podsumowanie

Nauczysz się konfigurować hostowany serwer HTTP i lokalny serwer stdio,
a następnie odróżniać rzeczywiste wywołanie narzędzia od niezweryfikowanej odpowiedzi. Traktuj
uwierzytelnianie, uprawnienia narzędzi i zgodność z protokołem jako osobne kwestie
podczas łączenia własnych usług.

Na koniec wyjaśnij, dlaczego prawidłowy wynik `add` nie dowodzi, że aplikacja
użyła `2026-07-28`: zgodne starsze połączenie mogłoby zwrócić ten sam wynik.
Po zakończeniu wyłącz lub usuń serwer kalkulatora w sekcji **Dostosuj** >
**Zainstalowane** jeśli nie jest już potrzebny.

Wróć do [omówienia modułu](../README.md#finish-the-journey) i wybierz
kolejny projekt albo podziel się tym, czego się nauczyłeś.

## Dodatkowe materiały

- [Dostosowywanie aplikacji GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Dokumentacja konfiguracji repozytorium aplikacji](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Używa `.github/github-app.yml` do ustawień repozytorium aplikacji; nie zakładaj, że jest to
  schemat konfiguracji serwera MCP.
- [Serwer MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Kanały komunikacji społeczności MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->