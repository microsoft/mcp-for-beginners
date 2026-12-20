# Kieruj żądania narzędzi MCP

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17** i `mcp` **2.3.0** z modułu
[wymagań](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania plików
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Routing wybiera miejsce docelowe, które obsługuje żądanie.
Mechanizm kontroli przeciążenia spowalnia lub odrzuca nowe zadania, gdy usługa osiąga limit swojej przepustowości.
Operację idempotentną można powtarzać bez wywoływania dodatkowego efektu.

## Cele nauki

- Zaimplementuj routing oparty na zawartości do znanych usług.
- Odróżnij routing aplikacyjny od routingu według metody HTTP/i nazwy.
- Zaplanuj równoważenie obciążenia z uwzględnieniem limitów czasu, kontroli kondycji i mechanizmu kontroli przeciążenia.
- Zastosuj autoryzację przed wyborem zaplecza.

## Uruchom przykład

Zaawansowany [serwer](../../../../05-AdvancedTopics/samples/advanced_server.py) udostępnia
`route_query` narzędzie za pośrednictwem oficjalnego SDK MCP. Jego wyliczenie tematów wybiera
jedno z dwóch znanych zapleczy, `weather` lub `security`, a także zwraca tekst i
identyfikator źródła. Nieobsługiwane miejsca docelowe powodują błąd walidacji schematu.

Za pomocą `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klient wyświetla informacje o wykrywaniu protokołu i dokumenty testowe; nie
wywołuje `route_query`. Test wywołuje to narzędzie z `security` i sprawdza, czy
wynikowe `source` ma wartość `security`; sprawdza też, czy dowolny adres URL zostaje
odrzucony. Oczekuj podsumowania testów zakończonych powodzeniem/i niepowodzeniem. Jeśli `mcp` nie można zaimportować,
aktywuj środowisko w konfiguracji [modułu](../README.md#run-and-validate).

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
pokazuje, jak model wybiera to narzędzie, z jawną listą dozwolonych narzędzi i zatwierdzeniem
zanim host wykona wywołanie. Model nie może podać dowolnego
docelowego adresu URL ani zmienić listy dozwolonych narzędzi.

## Warstwy routingu

| Warstwa | Odpowiedzialność |
| --- | --- |
| Transport HTTP MCP | Dopasowuje `Mcp-Method`/`Mcp-Name` do operacji |
| Zasady aplikacji | Sprawdza tożsamość, uprawnienia, dane wejściowe i miejsca docelowe |
| Router oparty na zawartości | Wybiera kwalifikujące się zaplecze dla żądanego tematu |
| Moduł równoważenia obciążenia | Wybiera sprawną replikę w ramach autoryzowanego zaplecza |
| Klient dostawcy | Ogranicza żądania; używa poświadczeń właściwych dla usługi |

Nagłówki routingu nie potwierdzają tożsamości. Nie używaj nagłówków generowanych przez model
do omijania zasad. Temat lub nazwa dokumentu określają kontekst, a nie uprawnienia.

## Bezpieczne skalowanie decyzji

Przed wprowadzeniem klasyfikatora opartego na modelu zastosuj jawne reguły routingu.
Oceń błędy klasyfikatora, opóźnienia i koszty na podstawie oznaczonych zapytań. Jeśli
klasyfikator nie potrafi dokonać pewnego wyboru, jawnie odrzuć nieobsługiwane żądanie
albo poproś o doprecyzowanie za pośrednictwem
[żądania wymagającego wielu rund (MRTR)](../mcp-protocol-features/README.md). W przypadku
MRTR serwer prosi o dane wejściowe, a klient ponawia próbę, przekazując odpowiedź.
Nie wysyłaj po cichu wrażliwych danych do innego dostawcy.

W ramach autoryzowanego zaplecza równoważ obciążenie na podstawie zmierzonej długości kolejki, opóźnienia i stanu
usługi. Ogranicz współbieżność i ponowienia; wywołanie narzędzia powodujące zewnętrzne
skutki uboczne wymaga idempotencji przed przełączeniem awaryjnym. Wyłączniki obwodu muszą zgłaszać
niedostępność usługi, a nie zwracać zmyślone wyniki.

MCP nie zapewnia już sesji protokołu umożliwiającej zachowanie przywiązania do tego samego połączenia. Umieść wymagany
stan między wywołaniami we współdzielonym autoryzowanym zapleczu i przekaż
[uchwyt wygenerowany przez serwer](../mcp-root-contexts/README.md). Wykrywanie i katalogi
narzędzi nie mogą się różnić w zależności od połączenia.

## Ćwiczenie

Dodaj trzeci dozwolony temat, a następnie przetestuj jego trasę i odrzucanie
dowolnego adresu URL. Zaprojektuj zaplecze z dwiema replikami i określ jego limit czasu,
limit współbieżności, zasady kontroli kondycji i reguły ponowień. Lokalny przykład nie
mierzy obciążenia ani nie testuje rozproszonego przełączania awaryjnego; przetestuj te kwestie w swoim
wdrożeniu, zanim zaczniesz na nich polegać.

## Sprawdzenie i podsumowanie

Czy model może w tym przykładzie wybrać dowolny adres URL zaplecza? Nie. Narzędzie
akceptuje tylko tematy `weather` i `security` . Routing wybiera
miejsce docelowe po sprawdzeniu zasad; sam wybór trasy nie jest autoryzacją.

## Co dalej

**Poprzedni temat:** [jawny kontekst](../mcp-root-contexts/README.md) ·
**Następny temat:** [bezpośrednie wywołanie modelu](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->