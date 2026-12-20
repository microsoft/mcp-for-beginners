# Buforowanie katalogu w TypeScript

> Ta lekcja jest zgodna z [specyfikacją MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten port [lekcji o buforowaniu](../README.md) udostępnia ten sam katalog za pomocą
TypeScript SDK. Testy zliczają żądania docierające do serwera w każdym
scenariuszu z
[tabeli liczby żądań](../README.md#count-the-requests-that-reach-the-server),
dlatego najpierw ukończ lekcję w Pythonie.

## Wymagania wstępne i konfiguracja

Użyj Node.js 26.14.0. W tym katalogu:

```powershell
npm ci
npm run build
```

Wersje modularnych pakietów client, server i core są przypięte do 2.4.0, a Zod do
4.6.7, `@types/node` wersji 26.0.0, a TypeScript do 6.0.3.

Pakiet `cross-spawn` przypina commit wydania upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, zgodnie z konwencją repozytorium
dotyczącą poprawionej zależności uruchamiającej procesy w systemie Windows. npm weryfikuje
integralność archiwum z pliku blokady; obejście TLS nie jest potrzebne.

## Uruchom

```powershell
npm run client
```

Klient uruchamia serwer przez stdio i wyświetla wyniki każdego odczytu.
Podobnie jak w lekcji Pythona, powtórzony numer odpowiedzi oznacza, że klient obsłużył
ten odczyt z pamięci podręcznej:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Rzeczywiste dane wyjściowe są rozłożone na więcej wierszy z wcięciami. Każdy odczyt raportu obejmuje dwa
żądania: `input_required` rundę, a następnie ponowienie zawierające odpowiedź.
Żadne z nich nie jest buforowane, więc numery przeskakują.

`npm start` udostępnia ten sam katalog przez stdio dowolnemu klientowi MCP.

## Omówienie plików

| Plik | Działanie |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Serwer katalogu, `RequestLog` każdego docierającego do niego żądania oraz punkt końcowy Streamable HTTP w tym samym procesie, chroniony tokenami bearer z zestawu fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` dla kontekstu autoryzacji, `createCatalogClient()`, oraz `readWithInput()` dla rund MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) i [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Powyższe demo stdio. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jeden test dla każdego scenariusza liczby żądań. |

Serwer korzysta z niskopoziomowego `Server` ponieważ katalog sam kontroluje swoje
strony. Ustawia wskazówkę listy dla całego serwera za pomocą `cacheHints` i zwraca
`ttlMs` oraz `cacheScope` przy każdym odczycie, tak jak serwer w Pythonie.

`createCatalogClient()` przypina `2026-07-28`, przekazuje `cachePartition` oraz opcjonalny
współdzielony `responseCacheStore`, a także wyłącza automatyczne spełnianie MRTR.
W następnej sekcji wyjaśniono dlaczego.

## Jak klient TypeScript buforuje dane

Klient TypeScript domyślnie buforuje dane, korzystając z prywatnego magazynu w pamięci dla każdego
klienta. Różni się od klienta Pythona w sposób widoczny w testach:

| Zachowanie | Python `mcp` 2.3.0 | Klient TypeScript 2.4.0 |
| --- | --- | --- |
| Lista bez kursora | Buforuje tylko pierwszą stronę. | Przechodzi przez wszystkie strony i buforuje jedną zbiorczą wartość pod wskazówkami pierwszej strony. Zimne wywołanie listy wysyła tutaj dwa żądania. |
| Lista z kursorem, w tym `""` | Zawsze dociera do serwera. Błąd `-32602` powoduje usunięcie z pamięci podręcznej pierwszej strony. | Zawsze dociera do serwera. Błąd `-32602` nie powoduje usunięcia żadnych danych, więc laboratorium przechodzi `cacheMode: 'refresh'` do ponownego rozpoczęcia. |
| Prywatna partycja | `CacheConfig(partition=...)` | Opcja `cachePartition` . |
| Zegar | `CacheConfig(clock=...)` | `Date.now`, odczytywany podczas tworzenia klienta. Testy podstawiają `Date` najpierw. |
| Zmiana listy lub aktualizacja zasobu w `subscriptions/listen` strumieniu | SDK automatycznie usuwa wpis z pamięci podręcznej. | SDK automatycznie usuwa wpis z pamięci podręcznej. |
| Wynik uzyskany za pomocą `input_required`, lub ponowienie z zainicjowanym buforowaniem | Nigdy nie jest buforowany. | `readResource()` buforuje końcowy wynik automatycznie spełnionej wymiany, używając samego URI jako klucza, i udostępnia ten wpis przy późniejszym ponowieniu z zainicjowanym buforowaniem. |

Specyfikacja mówi, że wyniki ponowienia zawierającego `inputResponses` lub
`requestState` **NIE MOGĄ** być buforowane. Mówi również, że klienci **NIE MOGĄ** udostępniać
buforowanej odpowiedzi na żądanie, którego metoda lub parametry różnią się od
żądania, które ją wygenerowało. Ostatni wiersz narusza obie reguły. Potwierdza to test
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` canary: ponowienie z zainicjowanym `json` buforowaniem otrzymuje z pamięci podręcznej `csv` raport.

Dlatego klient laboratorium ustawia `inputRequired: { autoFulfill: false }`. Następnie
`readResource()` odrzuca wynik `input_required` z
`UNSUPPORTED_RESULT_TYPE`, i `readWithInput()` obsługuje każdą rundę przez
`client.request()`, które nigdy nie odczytuje ani nie zapisuje pamięci podręcznej odpowiedzi. Jeśli
test canary zacznie zawodzić po aktualizacji SDK, sprawdź informacje o wydaniu, zanim
usuniesz to zabezpieczenie.

Specyfikacja opisuje każdą stronę jako niezależnie buforowaną odpowiedź.
Wartość zbiorcza to rozwiązanie przyjęte w SDK; tutaj pozostaje bezpieczne, ponieważ
serwer stosuje jedną `cacheScope` do każdej strony, zgodnie z wymaganiami
specyfikacji.

## Weryfikacja

```powershell
npm test
```

Oczekuj `pass 8` oraz `fail 0`. Testy uruchamiają serwer w tym samym procesie przez
Streamable HTTP z niestandardowym `fetch`, więc nic nie nasłuchuje na porcie. Tokeny
z zestawu fixture `Bearer local-alice` oraz `Bearer local-bob` zastępują
zweryfikowane dane uwierzytelniające; nie są prawdziwym uwierzytelnianiem.

W ramach ćwiczenia spraw, by `cachePartition()` zwracało stałą wartość, i ponownie uruchom
testy. Test przełączania między wywołującymi kończy się niepowodzeniem, ponieważ Bob otrzymuje z pamięci podręcznej profil Alicji:
profil z pamięci podręcznej Alicji:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Przywróć hash przed kontynuowaniem.

## Pochodzenie źródeł

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` i
  `ClientResponseCache` w opublikowanym `dist` pakiecie.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` i `acceptedContent()`.
- [Specyfikacja buforowania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  i [specyfikacja stronicowania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->