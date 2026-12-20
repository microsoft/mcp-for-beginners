# Uwagi dotyczące Go i Ruby

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To uwagi referencyjne, a nie ścieżka. Kurs nie zawiera rozwiązania w Go ani Ruby,
więc nie ma tu niczego, co można by uruchomić względem wspólnego transkryptu. Każda
uwaga odpowiada na jedno pytanie, które zwykle zadaje zespół migrujący, i zawiera link do
wydania, w którym znajdziesz odpowiedź.

> [!NOTE]
> **NIEZWERYFIKOWANE:** W tym laboratorium nie zainstalowano ani nie uruchomiono Go ani Ruby. Każde
> poniższe stwierdzenie jest cytatem lub parafrazą z oznaczonego tagiem kodu źródłowego i informacji o wydaniu,
> do których prowadzą linki.

## Go 1.9.0: stanowy HTTP po cichu negocjuje niższą wersję

Go SDK 1.9.0 to wydanie zawierające poprawki i ulepszenia zabezpieczeń. Jego
[informacje o wydaniu](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
mówią, że „nie dodaje nowej wersji protokołu: `2026-07-28` pozostaje najnowszą wersją
negocjowaną przez SDK”. Obsługa 2026-07-28 pojawiła się w
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
tym wydaniu wskazano też ustawienie, które należy sprawdzić:

> Transport Streamable HTTP akceptuje żądania w wersji protokołu
> `2026-07-28` wyłącznie wtedy, gdy `StreamableHTTPOptions.Stateless = true`. Jeśli chcesz
> udostępnić nowy protokół przez HTTP, ustaw `Stateless = true`; jeśli chcesz
> zachować sesje stanowe, klienci będą negocjować niższą wersję: `2025-11-25`.

Pole `Stateless bool` w `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 w v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
W komentarzu powiązano je z bezsesyjnym MCP
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). W
trybie bezstanowym procedura obsługi akceptuje tylko `POST`, a `GET` i `DELETE` otrzymują
`405 Method Not Allowed` (L157, L414-423).

**Dlaczego ma to znaczenie w tym laboratorium.** Stanowy serwer Go nie zawodzi nowoczesnego
klienta. Odpowiada, a klient przechodzi na 2025-11-25. Python SDK 2.3.0 ma nawet
komentarz opisujący ten przypadek: serwer, który odpowiada `server/discover` ale
nie reklamuje żadnej nowoczesnej wersji („domyślny stanowy transport Streamable w go-sdk robi
to”) otrzymuje `initialize` wersję zapasową (`mcp/client/_probe.py` L104-111). To
ciche obniżenie wersji, które `require_modern()` zabezpieczenie z tego laboratorium wychwytuje. Jeśli
migrujesz serwer HTTP w Go, ustaw `Stateless = true` i sprawdź ślad, a nie tylko
kompilację.

## Ruby 1.13.0: magistrala subskrypcji dla wielu procesów

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
dodaje wymienną magistralę subskrypcji
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problem,
który rozwiązuje, dotyczy skalowania: `subscriptions/listen` strumień działa w
procesie, który go zaakceptował, więc zmiana opublikowana przez innego workera lub
replikę nigdy do niego nie dociera. W PR nazwano to „ostatnim pozostałym elementem
stanu międzyprocesowego we współczesnym cyklu życia”.

- Przekaż magistralę do transportu Streamable HTTP, podając parametr `subscription_bus:`
  jako słowo kluczowe
  ([`streamable_http_transport.rb` L262 w v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Musi obsługiwać `publish` oraz `subscribe`, w przeciwnym razie transport zgłosi
  `ArgumentError` (L380-382).
- Domyślnie `MCP::Server::SubscriptionBus` działa w obrębie procesu
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Przewodnik po [subskrypcjach](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  przedstawia przykład magistrali opartej na Redisie. SDK nie zawiera adaptera do żadnego brokera.

**Porównaj to z Pythonem.** Lekcja
[poświęcona subskrypcjom](../../19-subscriptions/README.md) korzysta z rozwiązania w Pythonie
`InMemorySubscriptionBus` i zwraca uwagę, że repliki za modułem równoważenia obciążenia potrzebują
rozwiązania `SubscriptionBus` opartego na współdzielonej usłudze publikowania i subskrybowania. W PR dotyczącym Ruby
napisano, że przenosi ten sam punkt rozszerzeń co rozwiązanie w Pythonie `SubscriptionBus` i w TypeScripcie
`ServerEventBus`. We wszystkich trzech przypadkach chodzi o to samo pytanie projektowe: który
proces utrzymuje strumień i jak dociera do niego zmiana wprowadzona gdzie indziej?

## Poziomy nie są obietnicą dostępności funkcji

Na [liście SDK](https://modelcontextprotocol.io/docs/sdk)Go i Ruby mają
oba poziom Tier 1. Strona [poświęcona poziomom SDK](https://modelcontextprotocol.io/community/sdk-tiers)
informuje, że rozszerzenia protokołu, takie jak Tasks, „nie są wymagane na żadnym poziomie”. Sprawdź
informacje o każdym wydaniu, aby znaleźć potrzebną funkcję.

Wróć do [przeglądu lekcji](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->