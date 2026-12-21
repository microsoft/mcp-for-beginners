# Zwracanie multimodalnych treści MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17** i `mcp` **2.3.0**, przypiętych w
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i udostępniania zasobów w chmurze. Ukończ [Moduł 09](../../09-CaseStudy/README.md),
a następnie przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Treści multimodalne łączą różne formaty, takie jak tekst, obrazy i dźwięk.
Typ MIME identyfikuje format treści, taki jak `image/png`.
Fałszowanie żądań po stronie serwera (SSRF) powoduje, że serwer pobiera niezamierzony
cel sieciowy.
Modulacja kodowo-impulsowa (PCM) reprezentuje dźwięk jako serię próbek cyfrowych.

## Cele nauki

- Rozróżniaj transport obrazów/i dźwięku od analizy lub generowania przez model.
- Zwracaj wiele bloków treści o określonych typach z jednego narzędzia.
- Zachowuj typy MIME oraz sprawdzaj rozmiar i pochodzenie ładunków.
- Zaprojektuj dostępny tekstowy odpowiednik treści nietekstowych.

## Uruchom przykład

Narzędzie `media_preview` w [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
zwraca rzeczywisty obiekt `CallToolResult` zawierający tekst, obraz PNG zakodowany w base64 oraz
krótki plik WAV z dźwiękiem PCM. SDK serializuje `mimeType` i wymagane pole
`resultType: "complete"` .

Dane multimedialne są wyraźnie **syntetyczne**: to obraz o rozmiarze jednego piksela i 0,1 sekundy
ciszy. Nie oznacza to, że obraz został zrozumiany, mowa rozpoznana ani że treść została wygenerowana przez dostawcę
na żywo. Dołączony tekst dokładnie opisuje zwrócone dane.

Z katalogu `05-AdvancedTopics`, uruchom:

```powershell
python -m pytest tests\test_advanced.py -q
```

Klient oficjalnego SDK wywołuje narzędzie; test dekoduje zwrócony obraz
i plik WAV, sprawdza sygnaturę PNG i odczytuje liczbę ramek audio. Aby poznać
serwer interaktywnie, skonfiguruj hosta MCP tak, by uruchamiał
`samples\advanced_server.py` w tym samym środowisku Pythona.
Oczekuj podsumowania zaliczeń/i niepowodzeń pytest; pomyślny test potwierdza dane tej
próbki, a nie to, że model je rozumie. Jeśli `mcp` nie można zaimportować,
aktywuj środowisko w [konfiguracji modułu](../README.md#run-and-validate).

## Granice analizy i generowania

Bloki treści MCP przenoszą dane o określonych typach. Dostawca nadal musi przeprowadzić analizę obrazu,
transkrypcję lub syntezę. Użyj skonfigurowanego wdrożenia, które
obsługuje daną modalność i jej udokumentowane API. Nie zakładaj, że każdy model czatu lub
Responses obsługuje audio lub generowanie obrazów.

Lekcja dotycząca [bezpośredniego dostawcy](../mcp-sampling/README.md) pokazuje izolację poświadczeń
i wstrzykiwanie dostawcy za pomocą przetestowanego narzędzia do generowania tekstu. Stosuj
te same granice przy dodawaniu dostawcy multimediów: testuj dokładny kształt żądania, możliwości
modelu/wdrożenia, konwersję odpowiedzi i ścieżkę błędu. Lokalny
przykład nie testuje analizy ani generowania obrazów lub dźwięku na żywo; do tego
potrzebny jest skonfigurowany dostawca.

## Bezpieczeństwo i użyteczność

Umieść obsługiwane typy MIME na liście dozwolonych i dekoduj/oraz waliduj ładunki przed przetwarzaniem.
Ustal limity rozmiaru zakodowanych danych, wymiarów po dekodowaniu, czasu trwania audio i kosztów dostawcy. Nie wczytuj dowolnych ścieżek ani nie otwieraj adresów URL mediów podanych przez model bez
autoryzacji i zabezpieczeń przed SSRF. W razie potrzeby skanuj niezaufane kodeki lub przetwarzaj je w izolacji
zgodnie z wymaganiami
wdrożenia.

Traktuj osadzony tekst i transkrybowaną mowę jako niezaufane dane wejściowe. Mogą zawierać
instrukcje, ale nie mają one pierwszeństwa przed zasadami aplikacji.
Nie umieszczaj wrażliwych materiałów w logach i uzyskaj zgodę przed wysłaniem ich do
zewnętrznego dostawcy. Zwracaj użyteczny tekstowy odpowiednik i, w stosownych przypadkach, zachowuj
informacje o źródle i znaczniki czasu.

## Ćwiczenie

Zastąp syntetyczny obraz lokalnym plikiem testowym z listy dozwolonych. Dodaj limit rozmiaru
oraz testy nieprawidłowego ładunku i typu MIME. Następnie zaprojektuj narzędzie do transkrypcji
oparte na dostawcy, z jasno określonymi wymaganiami dotyczącymi przechowywania danych i zatwierdzania;
nie oznaczaj go jako zweryfikowanego, dopóki nie przetestujesz działającego API.

## Sprawdzenie i podsumowanie

Czy otrzymanie bloku treści PNG oznacza, że model zinterpretował obraz? Nie.
MCP przenosi treść o określonym typie; analizę przeprowadza osobny model lub dostawca.
Próbka zawiera jeden syntetyczny piksel, ciszę i tekstowy
odpowiednik, który je opisuje.

## Co dalej

**Poprzednia:** [integracja](../mcp-integration/README.md) ·
**Następna:** [jawny kontekst](../mcp-root-contexts/README.md).
Aby odświeżyć wiedzę o autoryzacji, wróć do [lekcji OAuth z etapu 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->