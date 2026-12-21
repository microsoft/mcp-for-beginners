# Strategie wdrażania

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Na tym etapie pakujemy [wspólną aplikację lokalną](../solution/README.md), a następnie
definiujemy osobne ćwiczenie polegające na akceptacji zdalnego wdrożenia.
Przeznacz na to 45–90 minut, nie licząc konfiguracji i udostępniania zasobów. Najpierw przeczytaj
[testowanie](../08-Testing/README.md) ; zbudowanie opcjonalnego obrazu wymaga
Dockera; dostęp do rzeczywistej bazy danych wymaga wykonania laboratorium 04. Zdalne wdrożenie to ćwiczenie projektowe
wymagające dodatkowej implementacji i zatwierdzonych zasobów Azure.

## Cele nauki

- Spakować serwer za pomocą wieloetapowego procesu budowania kontenera.
- Zaplanować wdrożenie w Azure Container Apps z bezpieczną siecią.
- Skonfigurować dostępność i odzyskiwanie PostgreSQL.
- Zaplanować potoki wdrożeniowe i bramki promocji.
- Skalować na podstawie zmierzonych limitów zasobów.
- Monitorować wdrożenia i ćwiczyć wycofywanie zmian.

## Pakowanie aplikacji stdio

Przeczytaj plik [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) oraz
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Kompilacja używa CPython 3.13.17,
instaluje przypięte zależności bezpośrednie w wirtualnym środowisku na etapie budowania,
a do końcowego obrazu kopiuje tylko kod źródłowy potrzebny w czasie działania. Pomija `.env`,
pliki testowe, pamięci podręczne i lokalne środowisko wirtualne.

Uruchom `solution`, na maszynie, na której zainstalowano Dockera:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Drugie polecenie uruchamia proces stdio oczekujący na klienta MCP. Nie
udostępnia portu ani nie tworzy usługi HTTP. Uruchom go ze zgodnym hostem
`docker run --rm --interactive` z przekazywaniem zmiennych środowiskowych albo wysyłaj do niego żądania
za pośrednictwem klienta testowego. Nie używaj pseudoterminala, który może zakłócić ramkowanie stdio.

Trasa do bazy danych musi być osiągalna **z kontenera**; kontener
`localhost` nie łączy się z nasłuchującym serwerem PostgreSQL hosta. Użyj zatwierdzonego prywatnego
połączenia i odpowiedniej konfiguracji TLS. Nie udostępniaj współdzielonej bazy danych na
wszystkich interfejsach tylko po to, by przykład mógł się połączyć.

Narzędzia dotyczące schematu/sprzedaży/i stanu zdrowia nie wymagają poświadczeń dostawcy. Wyszukiwanie w kontenerze
wymaga dodatkowo zatwierdzonego, nieinteraktywnego poświadczenia Entra lub
tożsamości zarządzanej na odpowiednim hoście. Logowanie dewelopera do Azure CLI na hoście
nie jest automatycznie dostępne w obrazie. Nigdy nie umieszczaj poświadczeń w warstwach obrazu.

Zbuduj, uruchom i przeskanuj kontener w swoim środowisku. Poprawna składniowo
definicja Dockerfile nie dowodzi, że obraz bazowy, pakiety binarne ani sieć kontenera
będą działać na każdej platformie.

## Projektowanie zdalnego wdrożenia w Container Apps

Azure Container Apps oczekuje obciążenia z nasłuchem/na żądania przychodzące; proces stdio
nie jest serwerem sieciowym. Nie wdrażaj tego obrazu za publicznym punktem wejścia i nie
nazywaj go działającym punktem końcowym MCP. **Punkt wejścia** to trasa, którą żądania sieciowe
docierają do usługi; nasłuchujący **serwer** przyjmuje te żądania na porcie.

W ramach ćwiczenia z rozszerzeniem zdalnym najpierw zaimplementuj i przetestuj
[granicę autoryzacji HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Użyj aktualnej, bezstanowej aplikacji Streamable HTTP z oficjalnego SDK, z tożsamością
przypisaną do żądania. Zgodnie z wymaganiami pozostaw publiczne metadane autoryzacji, chroń trasy narzędzi,
a także weryfikuj nagłówki Host/i Origin na odpowiedniej warstwie. Nie używaj
powinowactwa sesji, pliku cookie sesji ani globalnej dla instancji zmiennej dzierżawcy do przekazywania uprawnień.

Korzystając z zatwierdzonych narzędzi Azure i sprawdzonego szablonu infrastruktury:

1. Wybierz docelową subskrypcję,/grupę zasobów, region, sieć prywatną,
   rejestr i budżet. Przed utworzeniem zasobów sprawdź proponowane zmiany.
1. Zbuduj/i przeskanuj obraz dla rozszerzenia HTTP z uwierzytelnianiem; zapisz jego niezmienny
   digest, rozstrzygnięte zależności, wersję źródłową i dowody zgodności z protokołem.
1. Udostępnij PostgreSQL Flexible Server z łącznością prywatną i TLS,
   włącz zatwierdzoną wersję rozszerzenia pgvector i rozdziel tożsamości do udostępniania zasobów,
   pozyskiwania danych oraz dostępu tylko do odczytu w czasie działania.
1. Skonfiguruj tożsamość zarządzaną na potrzeby dostępu do Azure OpenAI i odwołania do wpisów tajnych dla
   pozostałych poświadczeń. Nie przechowuj parametrów połączenia w systemie kontroli wersji.
1. Skonfiguruj nasłuchujący serwer Container Apps,/docelowy port, jawną politykę punktu wejścia,
   limity czasu żądań, limity zasobów i metadane serwera autoryzacji.
1. Wdróż usługę w środowisku testowym z ograniczonym dostępem i wykonaj testy protokołu, tokenów,
   Origin/Host, izolacji dzierżawców, anulowania i awarii zależności.
1. Promuj wdrożenie dopiero po pomyślnym przejściu tych kontroli; zachowaj poprzedni obraz/i konfigurację
   na potrzeby wycofania zmian. Usuń nieużywane zasoby ćwiczeniowe zgodnie z zatwierdzoną procedurą.

Są to zadania prowadzone przez operatora, a nie wykonywane polecenia udostępniania zasobów ani
gotowy do produkcji szablon infrastruktury. Domyślne testy laboratorium nie tworzą żadnych zasobów Azure ani
płatnego wdrożenia.

## Ogranicz skalowanie i zapewnij dostępność

Oblicz maksymalną łączną liczbę połączeń jako **liczbę replik pomnożoną przez maksymalną wielkość puli,**,
pozostawiając zapas na administrację, migracje i pozyskiwanie danych. Skaluj na podstawie
zmierzonej liczby równoległych zadań, czasu oczekiwania na połączenie z puli, opóźnień i limitów dostawcy, a nie tylko
liczby rdzeni CPU. Unikaj lawiny ponawianych prób po ograniczeniu ruchu przez dostawcę lub awarii bazy danych.

Włącz wymaganą przez organizację wysoką dostępność PostgreSQL ((HA),),
odzyskiwanie do określonego punktu w czasie,
okno konserwacyjne i okres przechowywania kopii zapasowych. Przetestuj przywracanie i przełączanie awaryjne
w rzeczywistej warstwie usługi; wysoka dostępność nie gwarantuje poprawności działania aplikacji.
Transakcje aplikacji tylko do odczytu nadal wymagają bezpiecznych zasad ponawiania prób i
anulowania.

## Zdefiniuj potok wdrożeniowy

Użyj CI do instalowania/i testowania aplikacji, analizowania konfiguracji SQL,/budowania i skanowania
obrazu oraz publikowania niezmiennego artefaktu. Wdrożenie przeprowadź w chronionym etapie
z jawnym zatwierdzeniem środowiska, ograniczonym zakresem tożsamości i kryteriami wycofania zmian.
Nie przekazuj chronionych wpisów tajnych zadaniom uruchamiającym niezaufany kod.

Po wdrożeniu monitoruj odsetek błędów narzędzi, opóźnienie p95, czas oczekiwania na połączenie z puli bazy danych,
ograniczanie ruchu przez dostawcę i odmowy izolacji magazynu. Ponownie zweryfikuj wersję protokołu
na rzeczywistym punkcie wejścia; lokalny test SDK nie potwierdza działania bramy.

## Ćwiczenie

Sporządź protokół akceptacji wdrożenia testowego: wersja źródłowa, digest
obrazu, ustawienia usługi, wystawca uwierzytelniania,/odbiorcy,/zakresy uprawnień, rola bazy danych, limity replik
i połączeń, wykonane testy negatywne, dowody przywracania oraz osoba odpowiedzialna za wycofanie zmian. Nie określaj wdrożenia jako gotowego do
produkcji, dopóki nie zostaną przeprowadzone wymagane
kontrole.

Sprawdź swoją wiedzę: dostarczony obraz obsługuje stdio i nie ma nasłuchującego
serwera HTTP. Samo publiczne udostępnienie punktu wejścia nie zmienia go w uwierzytelniony serwer MCP.

## Opcjonalnie: wykonaj to samo wywołanie na dwóch rzeczywistych replikach

[Wykonaj to samo wywołanie na dwóch rzeczywistych replikach](two-replicas/README.md) (45–60 min)
uruchamia dwa osobne procesy serwera za pośredniczącym proxy równoważącym obciążenie, ze wspólnym magazynem. W trakcie sekwencji
ponownie uruchomisz jedną replikę, bezpiecznie ponowisz próbę z kluczem operacji,
prześledzisz jeden ślad W3C na obu replikach i przeliczysz zmierzone
wartości na dane wejściowe do szacowania kosztów. Szablon Azure Container Apps jest opcjonalny i
ograniczony budżetem; oceniane kontrole wykonuje się lokalnie.

## Czego się nauczysz

Pakowanie, obsługa żądań sieciowych, uwierzytelnianie i operacje w chmurze to odrębne
zadania. [Poprzednia: integracja z VS Code](../09-VS-Code/README.md) |
[Następna: monitorowanie](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->