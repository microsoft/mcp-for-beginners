# Tworzenie przepływów pracy MCP za pomocą Microsoft Foundry Toolkit

Poprzednia lekcja ścieżki: [Moduł 07: Wnioski z wczesnego wdrażania](../07-LessonsfromEarlyAdoption/README.md).
Zastosuj koncepcje MCP w agencie przeglądarkowym, serwerze pogodowym i przepływie pracy z
autoryzowanym Git/i edytorem.
Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To **średniozaawansowane** rozszerzenie ścieżki dla początkujących. Najpierw ukończ
wcześniejsze lekcje o klientach, serwerach i narzędziach MCP. Każde laboratorium zajmuje
**45–90 minut**, bez uwzględnienia instalacji oprogramowania, pobierania plików i
przygotowywania zasobów w chmurze. Laboratoria bazują na sobie nawzajem; strona Inspector jest
opcjonalnym materiałem referencyjnym wykorzystywanym w laboratoriach 2–4.

Agent **agent** to aplikacja wykorzystująca model i narzędzia do realizacji
zadania. Host **host** uruchamia agenta, klient MCP **klient** łączy go z
**serwerem**, a serwer udostępnia możliwości, takie jak narzędzia. Narzędzie wykonuje
operację; zasób dostarcza dane; prompt udostępnia wielokrotnego użytku szablon wiadomości.
Wdrożenie **wdrożenie** to nazwana instancja modelu u dostawcy.
Na przykład agent w laboratorium przeglądarkowym jest hostem, `mcp.Client` jest
klientem, a adapter przeglądarki — serwerem.
**stdio** łączy lokalnego klienta i serwer za pośrednictwem standardowego wejścia i wyjścia.
Streamable HTTP zamiast tego używa żądań HTTP; `127.0.0.1` to adres lokalny
bieżącego komputera, a nie publiczny adres sieciowy.

## Ścieżka nauki

| Laboratorium | Czego się nauczysz | Przykład do uruchomienia |
| --- | --- | --- |
| [1: Poznaj modele i agentów](lab1/README.md) | Porównaj wdrożenia, projektuj prompty i rozpoznawaj granicę między hostem/klientem/a serwerem | W tym ćwiczeniu, które korzysta wyłącznie z interfejsu użytkownika, nie ma serwera MCP |
| [2: Połącz agenta przeglądarkowego](lab2/README.md) | Odkrywaj narzędzia, automatyzuj Chromium i tłumacz wywołania narzędzi na potrzeby dostawcy modelu | [Adapter przeglądarki i agent](lab2/code/README.md) |
| [3: Zbuduj serwer pogodowy](lab3/README.md) | Udostępniaj typowane narzędzia, zasoby i prompty; debuguj stdio i HTTP | [Przykład serwera pogodowego](lab3/code/weather_mcp/README.md) |
| [4: Zautomatyzuj przepływ pracy programistycznej](lab4/README.md) | Autoryzuj klonowanie z GitHub i uruchamianie edytora; testuj bez zewnętrznych zapisów | [Przykład z/edytorem](lab4/code/github_mcp_server/README.md) |

Oryginalny [film warsztatowy](https://youtu.be/r34Csn3rkeQ) i zrzuty ekranu
pochodzą sprzed tej migracji. Korzystaj z kodu i poleceń znajdujących się w repozytorium zamiast
odtwarzać stare pliki szablonów Toolkit.

## Wersje i wymagania wstępne

Odtwarzalna konfiguracja bazowa to CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, oraz opcjonalny Inspector **2.18.0** z Node.js **26.14.0 LTS**.
Przypięte wersje dostawcy modelu i biblioteki przeglądarkowej to przetestowane, dostępne wersje,
a nie twierdzenie, że są to najnowsze opublikowane pakiety.

Najpierw zainstaluj Python i Git. Do ćwiczeń wizualnych zainstaluj VS Code,
rozszerzenia Python i Python Debugger oraz
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot jest opcjonalny. Do domyślnych przepływów pracy z przeglądarką i
pogodą/ani do testów automatycznych nie jest potrzebny zasób ani poświadczenie platformy Azure.

**Microsoft Foundry** to obecna nazwa produktu. Etykiety interfejsu Toolkit i
dostępność dostawców zależą od wersji rozszerzenia i konta. Nazwa wdrożenia modelu
jest przypisana do Twojego zasobu; nie zastępuj jej nazwą modelu ze
starego zrzutu ekranu. Opcjonalny agent korzysta z
[interfejsu API v1 usługi Azure OpenAI w Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
pod adresem `/openai/v1/`, a nie z wycofanego punktu końcowego GitHub Models ani przestarzałego interfejsu API w wersji zapoznawczej.

## Zainstaluj i przetestuj cały moduł

Uruchom te polecenia PowerShell w tym katalogu. Krótka ścieżka środowiska wirtualnego
pozwala uniknąć starszego, maksymalnego limitu długości ścieżki w systemie Windows w przypadku `pywin32` zależności.
Użyj nowego środowiska zamiast ponownie wykorzystywać interpreter z innego projektu.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Oczekuj niezerowej liczby testów i braku błędów. Domyślne uruchomienie agenta otwiera
Chromium, przechodzi do dołączonej strony i wyświetla `resultType: "complete"` z wartością
`structuredContent.title` równą `MCP browser lesson`. Nie wywołuje modelu.
W systemach macOS/i Linux użyj `python3`, krótkiej ścieżki, takiej jak `/tmp/mcp10-env`, oraz tego
środowiska `bin/python`; wymagania systemowe Playwright dla systemu Linux mogą wymagać
`python -m playwright install --with-deps chromium`.

Zatwierdzone pliki blokad zapisują dokładne wersje zależności i ich skróty. Zamiast pip możesz
zainstalować uv **0.13.10** i uruchomić:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

To lekcje uruchamiane bezpośrednio z kodu źródłowego, a nie zainstalowane dystrybucje Pythona. Jeśli
host pakietów jest niedostępny, użyj zatwierdzonego mirrora lub rozwiąż problem z TLS;
nie wyłączaj weryfikacji certyfikatów. Zobacz
[konfigurację Inspector](inspector/README.md) i opcjonalną ścieżkę kompilacji ze źródeł.

### Zmiana zależności

Utrzymuj `pyproject.toml`, `uv.lock`oraz `requirements.lock` w synchronizacji. Po
celowej zmianie zależności użyj udokumentowanej wersji uv, aby ponownie wygenerować
oba pliki blokad z tego katalogu:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

W razie potrzeby zaktualizuj powyższą bazę wersji. Przepływ pracy Sample validation
sprawdza zgodność manifestu z `uv.lock` oraz zgodność wymagań z kontrolą skrótów z zamrożonym eksportem. Następnie
testuje obie udokumentowane ścieżki instalacji w osobnych, czystych środowiskach, w tym testy
lokalnego klienta HTTP/i serwera
oraz domyślny przepływ pracy agenta przeglądarkowego z lokalną stroną. Te kontrole nie
weryfikują opcjonalnego dostępu do działającego modelu, logowania do Azure ani zewnętrznych zapisów w GitHub.

## Zrozum połączenie

W tych przykładach odkrywanie pozwala klientowi poznać tożsamość serwera,
obsługiwane wersje i możliwości. Klient używa
`Client(..., mode="2026-07-28")` a następnie
`client.session.send_discover("2026-07-28")`, weryfikuje typowaną odpowiedź
i ją przyjmuje. Omija to syntetyczną pamięć podręczną odkrywania, zapełnianą w
trybie jawnego określenia wersji. Sprawdza reklamowaną wersję i nigdy nie
wraca do `initialize`. MCP SDK 2.3.0 obsługuje wersję dla każdego żądania, możliwości klienta,
metadane tożsamości, nagłówki HTTP `Mcp-Method`/`Mcp-Name` , tożsamość serwera, wskazówki dotyczące pamięci podręcznej
oraz `resultType`. Każde żądanie HTTP jest samodzielne;
przykłady nie używają `Mcp-Session-Id`, wznawialnego SSE ani niejawnego stanu połączenia.

Testy obejmują trasy SDK dla narzędzi, zasobów i promptów. Wykorzystują
syntetyczną pogodę, tymczasowe lokalne repozytorium Git, przechwycone
wywołanie edytora i symulowane odpowiedzi dostawcy. Nie tworzą repozytoriów GitHub,
nie otwierają edytora, nie wdrażają niczego na platformie Azure ani nie generują kosztów modeli.

## Bezpieczne łączenie i wdrażanie

W przypadku narzędzi desktopowych preferuj stdio. HTTP nasłuchuje wyłącznie na `127.0.0.1`; jego lista dozwolonych nagłówków Host/i Origin
jest włączona. Agent hostowany w chmurze nie może uzyskać dostępu do lokalnego adresu
loopback. Laboratoria HTTP nie mają uwierzytelniania i nie są usługami produkcyjnymi.
Nie udostępniaj ich przez publiczne tunele ani nie zmieniaj adresu wiązania
na `0.0.0.0` na skróty.

W środowisku produkcyjnym zaimplementuj TLS, autoryzację MCP z tokenami powiązanymi z odbiorcą,
uprawnienia narzędzi dla każdego użytkownika, jawną listę dozwolonych originów, limity, limity czasu
i izolowanych workerów. Nie przekazuj poświadczeń dostawcy serwerom MCP ani nie
traktuj tekstu strony serwera/jako upoważnienia do wykonywania modyfikacji. Przed wdrożeniem zapoznaj się z
[najlepszymi praktykami bezpieczeństwa MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
.

## Rozwiązywanie problemów

- Jeśli `python --version` nie jest równe 3.13.17, zainstaluj tę wersję i odtwórz
  środowisko przed instalacją pliku blokad.
- Jeśli Chromium nie jest zainstalowane, ponownie uruchom polecenie `playwright install chromium` polecenie
  przy użyciu tego samego `$python` interpretera, którego używasz do uruchomienia agenta.
- Jeśli port 3001 jest już używany, zatrzymaj drugi serwer przed uruchomieniem
  następnego albo ustaw `PORT` i zaktualizuj adres URL klienta.
- Jeśli `server/discover` przekroczy limit czasu, sprawdź wersję Pythona, środowisko i
  błędy serwera. Uruchomienie nie zakończyło się powodzeniem, dopóki odkrywanie nie zostanie ukończone.
- Test korzystający z elementu zastępczego nie potwierdza działania aktywnego dostawcy, klonowania z GitHub
  ani hosta desktopowego. Wykonaj osobno opcjonalne kroki na żywo dla każdego laboratorium.

## Następne kroki

Zacznij od [Laboratorium 1](lab1/README.md). Po laboratorium 4 przejdź do
[Modułu 11: Praktyczne laboratoria z serwerem MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->