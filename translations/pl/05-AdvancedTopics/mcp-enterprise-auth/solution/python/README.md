# Uwierzytelnianie korporacyjne w Pythonie

> Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

delegowanie użytkownika, rozszerzenie poświadczeń klienta i zarządzane przez przedsiębiorstwo
autoryzację wobec lokalnego IdP, lokalnego serwera autoryzacji MCP i dwóch
lokalnych serwerów MCP. Najpierw przeczytaj [omówienie lekcji](../../README.md) .

> [!CAUTION]
> To przykładowe elementy dydaktyczne, a nie kod produkcyjny. Podpisują tokeny za pomocą
> jednorazowych kluczy ES256 generowanych w pamięci, używają ustalonego zegara i kierują
> żądania „HTTP” przez wywołania funkcji. Nie publikują JWKS, nie rotują
> kluczy, nie przechowują bezpiecznie sekretów ani nie otwierają gniazda. W rzeczywistych wdrożeniach używaj dostawcy tożsamości i
> obsługi OAuth z MCP SDK.

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/Linuxie aktywuj środowisko poleceniem `source .venv/bin/activate` zamiast tego.
Jedyną przypiętą zależnością jest MCP SDK 2.3.0. Instaluje on również PyJWT i `cryptography`, których
przykładowe elementy używają do podpisywania tokenów. Aby uruchamiać testy za pomocą pytest, zainstaluj również
`"pytest>=9.2.0,<10"`. Działa też `unittest` moduł uruchamiający z biblioteki standardowej.

## Uruchom

```powershell
python -W error demo.py
```

Demo uruchamia osiem scenariuszy i wyświetla jeden raport JSON. Raport nigdy nie
zawiera tokenu. Porównaj go z
[oczekiwanym wynikiem](../../README.md#expected-output).

Aby ponownie wygenerować transkrypcje HTTP w `../../transcripts`, uruchom:

```powershell
python -W error demo.py --write-transcripts
```

Test porównuje zatwierdzone transkrypcje z nowym wynikiem, dlatego generuj je ponownie
za każdym razem, gdy zmienisz przykładowy element.

## Weryfikacja

```powershell
python -W error -m pytest -q
```

Lub, bez pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Oczekiwany wynik to 33 zaliczone testy. Nie wymagają dostępu do sieci: jeden test wyłącza gniazda i
uruchamia każdy scenariusz. Każdy test kończy się audytem sprawdzającym każdy wydany lub
zaakceptowany token pod kątem limitów określonych w konfiguracji, więc przepływ, który rozszerza
dostęp, powoduje niezaliczenie testu, w którym został uruchomiony. Zobacz
[Weryfikacja działania](../../README.md#verify-the-behavior) — testy przypisane
do poszczególnych kryteriów.

## Zawartość tego katalogu

| Plik | Opis działania |
| --- | --- |
| `idp.py` | IdP przedsiębiorstwa. Uwierzytelnia użytkowników, a następnie wymienia token ID na ID-JAG (RFC 8693) w ramach zasad grupy. |
| `authorization_server.py` | Serwer autoryzacji MCP z wydawcą zawierającym ścieżkę. Obsługuje `authorization_code` z PKCE, `refresh_token`, `client_credentials`, a także grant JWT bearer dla ID-JAG. Odrzuca tokeny odświeżania, chyba że zostały skonfigurowane. |
| `resource_server.py` | Warstwa HTTP serwera MCP. Sprawdza `typ`, `iss`, `aud`, zakres i `Mcp-Method` oraz `Mcp-Name` nagłówki, a także udostępnia metadane chronionego zasobu. |
| `discovery.py` | Buduje adresy URL metadanych w kolejności SEP-2351 i sprawdza metadane `issuer`. |
| `client.py` | Trzech klientów: delegowanie użytkownika, usługa i agent EMA. Obejmuje też weryfikację RFC 9207, negocjowanie rozszerzeń, mechanizm awaryjny oraz poświadczenia przypisane do wydawcy. |
| `world.py` | Łączy strony w jeden świat działający w pamięci, kieruje żądania według hosta i ścieżki oraz odrzuca każdy host, którego nie obsługuje. |
| `tokens.py` | Pomocnicze funkcje do podpisywania i weryfikacji JWT, przeznaczone wyłącznie do celów dydaktycznych. |
| `wire.py` | Proste typy żądań i odpowiedzi przypominające HTTP. |
| `asgi.py` | Adapter ASGI umożliwiający dostawcom OAuth z MCP SDK wywoływanie przykładowych elementów w tym samym procesie. |
| `demo.py` | Uruchamia scenariusze, wyświetla raport i renderuje transkrypcje. |
| `test_enterprise_auth.py` | Testy. |

## Wypróbuj inne ustawienie przykładowego elementu

`world.build_world()` przyjmuje argumenty nazwane, które pozwalają zmieniać jedną rzecz naraz.
Na przykład wyłącz profil ID-JAG w metadanych serwera autoryzacji
i skonfiguruj klienta awaryjnego dla agenta EMA. W tym katalogu:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Oczekiwany wynik:

```text
200 ['fallback:authorization_code']
```

Bez `fallback=`, agent zgłasza wyjątek `ExtensionUnavailable` zanim wyśle
jakiekolwiek żądanie tokenu. Więcej informacji znajdziesz `build_world` w `world.py` o pozostałych ustawieniach, takich
jak `metadata_location`, `issue_refresh_tokens`, `include_iss`, oraz
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->