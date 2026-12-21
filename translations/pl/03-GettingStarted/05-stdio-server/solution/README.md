# Rozwiązania serwerowe MCP stdio

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Po [lekcji stdio](../README.md), wybierz rozwiązanie. Każdy przewodnik wyjaśnia
wymagania wstępne dotyczące środowiska uruchomieniowego i sposób uruchomienia. Stdio (standardowe wejście i wyjście)
łączy klienta z lokalnym procesem. Użyj Streamable HTTP w przypadku osobno
hostowanego serwera; starszy HTTP+SSE jest przestarzały.

Wybierz środowisko uruchomieniowe:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Rozwiązania demonstrują narzędzia przez stdio. Stdio pozwala uniknąć lokalnego nasłuchiwania HTTP
ale nie zastępuje bezpiecznej implementacji narzędzi ani autoryzacji. Postępuj zgodnie z
instrukcjami przewodnika dotyczącymi klienta obsługującego docelowy protokół.

## Co dalej

Kontynuuj, korzystając z [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->