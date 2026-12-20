# Projektowanie bazy danych i schematu

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPythona **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
SQL w tej lekcji służy do konfiguracji bazy danych, a nie do tworzenia niezależnego serwera MCP.
Przeznacz 45–90 minut, nie wliczając instalacji i przygotowania. Wykonaj
[konfigurację](../03-Setup/README.md); ćwiczenie praktyczne wymaga dodatkowo
jednorazowej instalacji PostgreSQL, pgvector, `psql`oraz roli do przygotowania.

## Cele nauki

- Zaprojektuj schemat sklepu detalicznego obsługujący wielu dzierżawców.
- Użyj PostgreSQL z pgvector.
- Skonfiguruj RLS w celu izolacji danych.
- Wygeneruj syntetyczne dane testowe.
- Optymalizuj zapytania dotyczące sprzedaży detalicznej na podstawie zmierzonych planów.
- Wdrażaj i weryfikuj kopie zapasowe/oraz procedury odzyskiwania.

## Utwórz spójny model sprzedaży detalicznej

Przeczytaj plik [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) od początku do końca, zanim go zastosujesz.
Tworzy on sześć tabel z kluczami dzierżawcy:

| Tabela | Przeznaczenie | Ważna zależność |
| --- | --- | --- |
| `stores` | Rejestr dzierżawców | `store_id` klucz podstawowy |
| `products` | Katalog, ceny i stany magazynowe | `(store_id, product_id)` |
| `customers` | Syntetyczne dane klientów | `(store_id, customer_id)` |
| `sales` | Zakupy klientów z datami | Złożony klucz obcy klienta |
| `sale_items` | Ilość produktu i cena w chwili sprzedaży | Złożone klucze obce sprzedaży i produktu |
| `product_embeddings` | Wektory wyszukiwania | Złożony klucz obcy produktu |

Cena z chwili sprzedaży powinna być przypisana do pozycji, aby późniejsze zmiany cen w katalogu nie
zmieniały historycznych przychodów. Ograniczenia numeryczne zapobiegają ujemnym cenom,
stanom magazynowym i niepodatnim ilościom sprzedaży. Klucze złożone zapobiegają odwołaniom między sklepami,
nawet jeśli sklepy używają ponownie tych samych numerycznych identyfikatorów produktów/i klientów.

Wszystkie sześć tabel włącza RLS i wymusza jego stosowanie. Polityka SELECT porównuje `store_id`
wartość z ustawieniem lokalnym dla transakcji i nie zwraca żadnych wierszy, jeśli to ustawienie jest
nieobecne/lub `mcp_reader` puste. Rola otrzymuje wyłącznie uprawnienie SELECT.

## Przygotuj jednorazową bazę laboratoryjną

Użyj odizolowanej instalacji PostgreSQL z dostępnym pgvector oraz
nasłuchującym wyłącznie na interfejsie loopback serwerem chronionym hasłem lub zatwierdzoną usługą prywatną. Nie włączaj
uwierzytelniania trust, nie udostępniaj współdzielonego hosta ani nie używaj ponownie produkcyjnej bazy danych.

Jako operator utwórz **nową, pustą, dedykowaną bazę danych** za pomocą zatwierdzonych
narzędzi bazodanowych. Na przykład, jeśli masz zainstalowane narzędzia PostgreSQL, takie jak `createdb` oraz `psql` narzędzia
wybierz najpierw właściwy host i użytkownika odpowiedzialnego za przygotowanie, korzystając z
chronionej konfiguracji libpq. Tożsamość używana do przygotowania musi mieć uprawnienia do
tworzenia bazy danych, ról i rozszerzenia. W klastrze współdzielonym najpierw sprawdź, czy
nazwy ról `mcp_reader` i `mcp_ingest` nie są już używane: role są
wspólne dla całego klastra.

Poniższe polecenia uruchom z poziomu `solution`. Zamiast umieszczać hasło w poleceniu, użyj monitu o hasło lub chronionego
pliku poświadczeń:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` zwykle nic nie wyświetla w razie powodzenia; każde `psql` polecenie kończy się na
`COMMIT`. Przerwij, jeśli którekolwiek polecenie zakończy się niepowodzeniem. Pliki tworzą obiekty; nie usuwają
istniejących baz danych ani po cichu nie nadpisują wcześniejszego środowiska laboratoryjnego. Plik seed wymaga
superużytkownika odpowiedzialnego za przygotowanie, ponieważ wymuszone RLS dotyczy zwykłych właścicieli.

W tym dedykowanym klastrze utwórz niebędącą właścicielem rolę logowania, która dziedziczy uprawnienia
`mcp_reader`. Użyj interaktywnego monitu o hasło, a nie hasła w poleceniu SQL:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

W psql uruchom `\password zava_app`, a następnie w razie potrzeby przyznaj uprawnienie CONNECT do dedykowanej
bazy laboratoryjnej zgodnie z zasadami dostępu do bazy danych. Oddziel role używane do przygotowania i
wprowadzania danych od roli `zava_app`. Sprawdź, czy użytkownik logowania w środowisku wykonawczym nie może
tworzyć obiektów w `public` ani w `retail`. Jeśli domyślne ustawienia klastra nadal na to pozwalają, odbierz uprawnienia do tworzenia obiektów w schemacie publicznym
.

Na potrzeby etapu tworzenia embeddingów utwórz **inną** rolę logowania dziedziczącą uprawnienia `mcp_ingest`
i ustaw jej hasło interaktywnie:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Schemat przyznaje tej grupie uprawnienia do odczytu oraz INSERT/i UPDATE wyłącznie w tabeli embeddingów,
z politykami zapisu ograniczonymi do sklepów. Nie przyznaje uprawnień do zapisu w tabelach sprzedaży/ani klientów, ani
członkostwa w tej grupie użytkownikowi logowania w środowisku wykonawczym. Używaj tego loginu wyłącznie do `INGEST_DATABASE_URL`.

Plik seed zawiera dwa sklepy, trzy produkty, syntetyczne dane klientów i
transakcje sprzedaży o znanych sumach. Nie zawiera **zmyślonych embeddingów**. Uruchom go jako
dedykowany superużytkownik odpowiedzialny za przygotowanie; wymuszone RLS nie jest powodem, by
przyznawać uprawnienia do zapisu roli środowiska wykonawczego.

## Zweryfikuj rzeczywistą izolację

Skonfiguruj `TEST_DATABASE_URL` z ograniczonymi uprawnieniami użytkownika logowania w środowisku wykonawczym i uruchom
[test RLS na żywo](../solution/README.md#verify-real-postgresql-isolation).
Sprawdza on brak kontekstu, oba sklepy w puli z jednym połączeniem, równoczesne
żądania, czyszczenie po wycofaniu transakcji oraz odmowę zapisu.

Testy offline z atrapami transakcji nie dowodzą, że RLS działa. Parser PostgreSQL nie potwierdza,
że rozszerzenie pgvector istnieje ani że uprawnienia ról i polityki działają. Uruchom
test na żywo we własnej bazie danych, aby sprawdzić te właściwości.

## Poznaj przechowywanie wektorów i indeksy

Przykład używa `vector(1536)`, odległości cosinusowej i indeksu HNSW. To
jawny wybór schematu, a nie twierdzenie dotyczące wyników każdego modelu. Embeddingi używane podczas
wprowadzania i zapytań muszą korzystać z tej samej konfiguracji wdrożonego/modelu i tego samego wymiaru.
Zapoznaj się z [wyszukiwaniem semantycznym](../07-Semantic-Search/README.md) przed wygenerowaniem wektorów.
Odległość cosinusowa porównuje kierunki wektorów. Hierarchical Navigable Small World
((HNSW)) to indeks służący do wydajnego wyszukiwania pobliskich wektorów.

Ograniczone zapytanie dotyczące sprzedaży ma indeks `(store_id, sold_on)` . Opisy produktów
mają indeks odwrócony uogólniony ((GIN)) do wyszukiwania pełnotekstowego. Proste
połączone zapytanie rankingu hybrydowego może nie
korzystać optymalnie z indeksu tekstowego ani/wektorowego; w małych środowiskach laboratoryjnych stosuj dokładne sortowanie,
a następnie oceń łączenie wyników wyszukiwania kandydatów/i plany wybierające dane konkretnego dzierżawcy na rzeczywistych danych.

Użyj `EXPLAIN (ANALYZE, BUFFERS)` na reprezentatywnych zapytaniach tylko do odczytu w testowej
bazie danych. Porównaj plany i wyniki przed/oraz po dodaniu indeksów. Nie wymuszaj
`enable_seqscan=off`, nie ustawiaj uprzywilejowanych parametrów serwera na zwykłych połączeniach puli
ani nie podawaj wartości przepustowości bez pomiarów.

## Ćwiczenie z tworzenia kopii zapasowej i odzyskiwania

Korzystając z zatwierdzonych `pg_dump`, utwórz kopię zapasową wyłącznie dedykowanej laboratoryjnej bazy danych w formacie
niestandardowym. Odtwórz ją do **innej, pustej, jednorazowej bazy danych** i przerwij w razie błędów. Role są obiektami na poziomie klastra; odtwórz członkostwo ograniczonej `pg_restore`
roli w przemyślany sposób i po przywróceniu sprawdź uprawnienia.
Zweryfikuj liczbę wierszy, znane sumy przychodów, wymiary wektorów, odmowę RLS przy braku

kontekstu oraz wyniki dla uprawnionego sklepu w odtworzonej bazie danych. Sam fakt, że plik
znajduje się na dysku, nie oznacza pomyślnego testu odzyskiwania. Chroń pliki kopii zapasowych jako
dane wrażliwe i stosuj zasady przechowywania obowiązujące w Twojej organizacji.
Sprawdź swoją wiedzę: użytkownik logowania w środowisku wykonawczym nie może być właścicielem tabel ani omijać

RLS. Plik seed zawiera przychód sklepu w Seattle w wysokości
za dwie kurtki przeciwdeszczowe; `"160.00"` test na żywo weryfikuje tę wartość w rzeczywistej bazie danych.
Czego się nauczysz

## Integralność schematu, zasada najmniejszych uprawnień, RLS i zakres transakcji wzajemnie się

wzmacniają.
Poprzednia: konfiguracja [Następna: implementacja serwera](../03-Setup/README.md) |
[Następna: implementacja serwera](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->