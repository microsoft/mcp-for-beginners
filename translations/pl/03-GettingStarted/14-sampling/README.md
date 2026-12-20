# Gdzie przeniesiono lekcję 3.14: pytaj użytkownika lub model

Ta lekcja odnosi się do [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Samodzielne przykłady streszczenia na bloga i opisu produktu zostały
usunięte. Sampling jest przestarzały zgodnie z SEP-2577, nawet gdy jego ładunek jest przesyłany
w żądaniu obejmującym wiele podróży w obie strony (MRTR). Nowe implementacje powinny korzystać z
bezpośrednich interfejsów API dostawców modeli. Zobacz rejestr [przestarzałych funkcji](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
oraz [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Co to zastąpiło

Wybierz wiersz odpowiadający temu, co chcesz zrobić:

| Chcesz… | Przejdź do | Dlaczego |
| --- | --- | --- |
| **Zapytać użytkownika** o brakującą, niewrażliwą wartość | [3.18 Żądania obejmujące wiele podróży w obie strony](../18-multi-round-trip/README.md) | Serwer zwraca `input_required` wynik wraz z żądaniem elicitation, a klient ponawia próbę, przekazując odpowiedź użytkownika. Przykłady w Pythonie, TypeScript i C# można uruchomić. |
| **Zapytać model** o wygenerowanie tekstu na serwerze | [5.6 Bezpośrednie wywołanie modelu](../../05-AdvancedTopics/mcp-sampling/README.md) | Serwer odpowiada za konfigurację dostawcy, limity kosztów i dane uwierzytelniające. Zastępuje to również usunięte bezpośrednie porównanie modeli LLM. |
| **Zapytać model** z poziomu klienta lub hosta | [3.3 Klienci LLM](../03-llm-client/README.md) | Klient przechowuje dane uwierzytelniające dostawcy i wybiera model oraz zatwierdza narzędzia. Przykłady obejmują Python, TypeScript, C#, Java i Rust. |
| **Przekazać serwerowi kontekst**, na przykład informację, którego dokumentu użyć | [3.17 Bezstanowy rdzeń](../17-stateless-core/README.md) oraz [5.4 Jawny kontekst](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Zamiast możliwości Roots używaj argumentów z listy dozwolonych, identyfikatorów URI zasobów i uchwytów powiązanych z wywołującym. |

Zachowuj stan kontynuacji jako nieprzejrzysty i odsyłaj go bez zmian. Integralność stanu i
jego wygaśnięcie nie zastępują autoryzacji wywołującego ani nie zapobiegają zduplikowanym zapisom:
autoryzuj każdą ponowną próbę i stosuj trwałą idempotencję powiązaną z wywołującym przy mutacjach.
Wspólne [testy w Pythonie](../tests/python/README.md#protocol-and-security-checks)
obejmują manipulowanie danymi, wygaśnięcie i wiązanie żądania/wywołującego, a także testy odtwarzania z użyciem
testowego elementu fixture obsługującego wyłącznie elicitation.

Ta ścieżka pozostaje jako informacja zastępcza dla istniejących zakładek. Nie ma tu już
przypisania do Sampling ani uruchamialnego przykładu Sampling.

## Co dalej

Przejdź dalej do [MCP Apps](../15-mcp-apps/README.md) lub wróć do
[ścieżki nauki](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->