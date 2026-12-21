# Jawny kontekst i uchwyty generowane przez serwer

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Przykład wykorzystuje język Python **3.13.17** i oficjalny `mcp` SDK **2.3.0**.

**Etap 5 · Poziom zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
ani aprowizacji chmury. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Uchwyt to nieprzezroczysty identyfikator służący do odwoływania się do stanu przechowywanego na serwerze. OS oznacza
system operacyjny.

## Cele nauki

- Przekazuj kontekst jawnie w argumentach narzędzi i identyfikatorach URI zasobów.
- Rozróżniaj wybór kontekstu od uprawnienia do dostępu do danych.
- Twórz, używaj, wygaszaj i unieważniaj nieprzezroczyste uchwyty kontekstu.
- Projektuj stan współdzielony między wywołaniami bez sesji protokołu.

## Dlaczego to zastępuje Roots

Aplikacja często potrzebuje kilku wywołań odnoszących się do tego samego dokumentu. Nie
wymaga to, by klient deklarował korzenie systemu plików ani by serwer pamiętał
o zainicjowanym połączeniu. Wybierz jeden z trzech obecnie stosowanych wzorców:

| Wymaganie | Wzorzec |
| --- | --- |
| Niewielki kontekst | Przekaż na liście dozwolonych nazwę dokumentu jako argument |
| Treść dostępna pod adresem | Odczyt `lesson://documents/weather` |
| Stan między wywołaniami | Przekaż jako argument nieprzezroczysty uchwyt wygenerowany przez serwer |

Ani identyfikator URI, ani uchwyt nie stanowią decyzji autoryzacyjnej. Podana ścieżka
systemu plików nie daje uprawnień do jej odczytu.

## Uruchom przykład

W środowisku `05-AdvancedTopics`zainstaluj [przypięte wymagania](../../../../05-AdvancedTopics/requirements.txt)
w środowisku wirtualnym, a następnie uruchom:

```powershell
python samples\advanced_client.py
```

Ten [serwer](../../../../05-AdvancedTopics/samples/advanced_server.py) korzysta z niewielkiej publicznej listy dozwolonych dokumentów
zamiast akceptować dowolne ścieżki systemu plików. Klient
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) otwiera `weather`, przekazuje zwrócony
uchwyt do `read_context`i zamyka go w `finally` bloku. Używa
`Client(..., mode="2026-07-28")`; nie ma tu uzgadniania podczas inicjalizacji.

Serwer `ContextStore` wiąże każdy uchwyt z lokalnym podmiotem systemu operacyjnego, wygasza go
po 60 sekundach i przy każdym odczycie ponownie sprawdza listę dozwolonych dokumentów. Unieważnienie
usuwa uchwyt. Nieznane, wygasłe, należące do innego użytkownika i unieważnione uchwyty powodują
ten sam błąd, dzięki czemu wywołujący nie mogą rozpoznać uchwytu innego użytkownika.

To **przykład kontekstu korzystający wyłącznie ze stdio**. Powiązanie z użytkownikiem systemu operacyjnego jest odpowiednie
dla lokalnie uruchamianego podprocesu, a nie współdzielonego zdalnego serwera HTTP. Wdrożona
wersja musi pobierać tożsamość z poprawnie zweryfikowanego oprogramowania pośredniczącego uwierzytelniania,
a nie z argumentu narzędzia, metadanych klienta ani dowolnego nagłówka żądania.
Jeśli uchwyty mają być dostępne dla wielu replik, przechowuj je w autoryzowanym współdzielonym zapleczu.
Zachowaj wygasanie i kontrole autoryzacji przy każdej operacji, nawet jeśli uchwyt jest
nieprzewidywalny kryptograficznie.

## Sprawdź, czy uchwyt wywołującego A jest niedostępny dla wywołującego B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` w
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) uruchamia dwóch klientów w tym samym procesie
wobec jednego współdzielonego `ContextStore`z podmiotami `alice` i `bob`,
oraz uzgadnia `2026-07-28`. Alicja otwiera kontekst i otrzymuje uchwyt. Bob
ponownie używa dokładnie tego uchwytu i otrzymuje ten sam `Context unavailable` błąd co dla
podrobionego uchwytu, więc komunikat o błędzie nie ujawnia, że uchwyt istnieje. Próba Boba z
`close_context` również kończy się niepowodzeniem, a Alicja nadal może później odczytać dane. Usuń
`entry.principal != principal` kontrolę z `ContextStore.read` i ten test
zakończy się niepowodzeniem. Uchwyt wskazuje stan; nigdy nie upoważnia wywołującego.

## MRTR nie jest sesją

Gdy narzędzie potrzebuje dodatkowych, niewrażliwych danych wejściowych, zwróć prośbę o ich uzupełnienie `InputRequiredResult`
i pozwól klientowi ponowić pierwotną operację z `inputResponses`.
Lekcja [dotycząca protokołu](../mcp-protocol-features/README.md) pokazuje ten przepływ.
Jeśli używasz `requestState`powiąż stan chroniony pod względem integralności z podmiotem,
operacją, parametrami i krótkim czasem ważności; jeśli wymaga tego operacja, wymuś po stronie serwera jednokrotne użycie.
Ten przykład nie wymaga `requestState` ponieważ wybór odbiorców wpływa jedynie na krótkie podsumowanie przeznaczone do odczytu.
a nie na nic więcej.

## Ćwiczenie

Uruchom testy kontekstu, a następnie dodaj trzeci dokument do listy dozwolonych na serwerze.
Sprawdź, czy nieznana nazwa, ciąg zawierający próbę przejścia do katalogu nadrzędnego, nieprawidłowy właściciel, wygasły uchwyt
i zamknięty uchwyt powodują błąd. Wyjaśnij, skąd uwierzytelnianie pobierałoby tożsamość w
zdalnym wdrożeniu.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historia: jak dawniej działało Roots

> [!NOTE]
> Przed `2026-07-28`serwer mógł wysłać niezamówione `roots/list` żądanie
> Roots jest przestarzałe w
> `2026-07-28` i może zostać usunięte najwcześniej 2027-07-28; ta
> data nie oznacza, że usunięcie na pewno nastąpi. Serwer, który nadal potrzebuje Roots ze względu na
> zgodność, prosi o nie wewnątrz wyniku `input_required` MRTR, a nie jako
> żądanie inicjowane przez serwer. Roots nigdy nie stanowiło granicy kontroli dostępu:
> klient go nie egzekwuje, więc serwer nadal musi autoryzować każdą ścieżkę.
> Zamiast tego ucz jawnego przekazywania argumentów, identyfikatorów URI zasobów i uchwytów generowanych przez serwer,
> tak jak robi to ta lekcja.

## Sprawdzenie i podsumowanie

Czy posiadanie uchwytu dowodzi, że wywołujący może odczytać dokument? Nie. Serwer
musi sprawdzać wywołującego i czas ważności przy każdym odczycie. Ten lokalny przykład wiąże
uchwyty z użytkownikiem systemu operacyjnego; współdzielona usługa potrzebuje uwierzytelnionego
podmiotu i odpowiedniego współdzielonego magazynu danych.

## Materiały referencyjne

- [Przestarzałe funkcje i ich zamienniki](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Bezstanowy cykl życia](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Żądania obejmujące wiele rund](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Co dalej

**Poprzedni temat:** [treści multimodalne](../mcp-multi-modality/README.md) ·
**Następny temat:** [routing](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->