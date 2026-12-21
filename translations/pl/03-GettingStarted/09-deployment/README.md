# Wdrażanie serwerów MCP

Ta lekcja jest przeznaczona dla osób znających [specyfikację MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Szacowany czas:** 60–120 minut, bez uwzględnienia konfiguracji
i przygotowania środowiska. **Wymagania wstępne:** [Testowanie](../08-testing/README.md) oraz etapu
związanego z bezpieczeństwem, opisanego w [ścieżce nauki](../README.md#your-learning-path).

**Ścieżka nauki:** [Poprzedni etap: Testowanie](../08-testing/README.md) |
[Następny etap: Praktyczna implementacja](../../04-PracticalImplementation/README.md).

Przed wyborem platformy hostingowej przygotuj pakiet aktualnego serwera MCP. Samo
zaktualizowanie pakietu nie wystarczy: wdrożeni klienci muszą korzystać z nowoczesnego mechanizmu wykrywania i
wysyłać metadane żądań oraz nagłówki routingu HTTP przy każdym wywołaniu.

## Cele nauki

- Wybierz między lokalnym podprocesem a usługą sieciową.
- Przygotuj w kontenerze pakiet aktualnego serwera z repozytorium.
- Określ mechanizmy kontroli autoryzacji i sieci wymagane przed wdrożeniem w chmurze.

## Lokalne podprocesy

Host stdio sam uruchamia serwer. Najpierw zbuduj
[pierwszy serwer w TypeScript](../01-first-server/solution/typescript/README.md)
za pomocą Node.js 26.14.0 LTS:
Uruchom te polecenia z `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Skonfiguruj hosta tak, aby uruchamiał `node` ze ścieżką bezwzględną do `build/index.js`.
Korzystaj z hosta obsługującego `2026-07-28`; niestandardowi klienci muszą przypiąć tę wersję.
Nie wypisuj komunikatów diagnostycznych podczas uruchamiania na stdout.

## Lokalne kontenery HTTP

Użyj znajdującego się w repozytorium [kalkulatora w Javie](../samples/java/calculator/README.md),
implementującego nowoczesny protokół MCP, a nie niezwiązanego z nim, starszego serwera pogodowego.
Jego plik Dockerfile buduje aplikację w oparciu o Java 25 i Maven 3.9.16.

W katalogu `03-GettingStarted/samples/java/calculator`uruchom:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Nadpisanie adresu pozwala usłudze odbierać ruch **wewnątrz kontenera**.
Port hosta pozostaje dostępny tylko przez loopback. Nie zmieniaj mapowania portu hosta na
`0.0.0.0` ani nie udostępniaj go w internecie: ten lokalny kalkulator nie jest
zdalną usługą z uwierzytelnianiem.

Połącz się z Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Nowoczesny transport Streamable HTTP wykorzystuje samodzielne żądania POST, a nie `/sse`,
`initialize`, identyfikatory sesji ani samodzielny strumień GET powiadomień. SDK
ustawia `MCP-Protocol-Version`, `Mcp-Method`, a w przypadku nazwanych operacji także
`Mcp-Name`, zgodnie z treścią JSON-RPC.

## Wdrażanie w chmurze

Usługi kontenerowe, Kubernetes i odpowiednie platformy serverless mogą obsługiwać
ten sam protokół. Zanim udostępnisz ten lokalny przykład, zaimplementuj i zweryfikuj:

1. HTTPS i autoryzację zgodne z
   [aktualnymi wymaganiami dotyczącymi autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Dokładne zasady dotyczące zaufanych nagłówków Host i Origin dla wdrożonego punktu końcowego.
1. Przechowywanie sekretów, weryfikację odbiorcy tokenu i autoryzację przy każdej operacji.
1. Limity żądań, anulowanie, limity czasu, sondy kondycji oraz logowanie do stderr lub telemetrii.
1. W razie potrzeby współdzielone, trwałe miejsce przechowywania jawnych uchwytów aplikacji, z
   powiązaniem z wywołującym, terminem wygaśnięcia i autoryzacją dla każdej operacji.

Nie używaj sesji protokołu jako tożsamości ani mechanizmu autoryzacji. Skonfiguruj
klienta dla wdrożonego `/mcp` punktu końcowego i zweryfikuj wykrywanie, każde udostępnione
narzędzie, odrzucanie nieprawidłowych nagłówków routingu oraz błąd nieobsługiwanej wersji `-32022`.

**Ograniczenia weryfikacji:** lokalne testy protokołu w Javie można uruchomić bez zasobów chmurowych.
Budowanie obrazu Dockera, przygotowanie platformy, publiczny ruch przychodzący i bieżące
działanie autoryzacji w chmurze nadal wymagają sprawdzenia w Twoim środowisku.
To ćwiczenie nie obejmuje wdrożenia w chmurze ani tworzenia płatnych zasobów.

## Rozwiązywanie problemów

Jeśli lokalny kontener nie chce się uruchomić, sprawdź komunikaty Dockera i to, czy port
8080 nie jest już zajęty. Jeśli Inspector nie może się połączyć, sprawdź, czy kontener
działa i czy port hosta jest powiązany z adresem loopback.

## Sprawdź swoją wiedzę

1. Dlaczego przykład kontenera wiąże port hosta z `127.0.0.1`?
2. Czy sesja protokołu MCP jest mechanizmem uwierzytelniania?

Powiązanie z adresem loopback ogranicza dostęp z innych hostów. Sesje protokołu nie są
mechanizmem uwierzytelniania; zamiast tego stosuj autoryzację przy każdej operacji.

## Podsumowanie

Uruchamiaj serwery lokalne z ograniczonym dostępem i przed wdrożeniem serwera z dostępem zdalnym zweryfikuj
kontrolę transportu i autoryzacji.

## Dodatkowe materiały

- [Omówienie Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Wymagania dotyczące transportu MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Najlepsze praktyki bezpieczeństwa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Co dalej

Przejdź do [praktycznej implementacji](../../04-PracticalImplementation/README.md).
Jeśli chcesz zgłębić temat, zapoznaj się z [zaawansowanymi zagadnieniami dotyczącymi serwerów](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->