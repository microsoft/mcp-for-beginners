# Narzędzia MCP

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ostatni etap: odkrywaj dalej

**Poprzednia lekcja:** [laboratoriów MCP dotyczących baz danych i RAG](../11-MCPServerHandsOnLabs/README.md)

**Poziom:** Średnio zaawansowany. **Czas:** 20–40 minut na zapoznanie się z tym omówieniem i
jego zasobami, bez uwzględnienia instalacji, pobierania plików i aprowizacji w chmurze.

Skorzystaj z tego opcjonalnego ostatniego etapu po laboratoriach dotyczących baz danych i RAG, aby połączyć serwery MCP
z aplikacją hosta:
programem, który udostępnia narzędzia serwera agentowi AI. Do tych ćwiczeń nie potrzebujesz
wdrożenia na platformie Azure ani działającej bazy danych.

Powinieneś już znać klientów, serwery, narzędzia i bezpieczne korzystanie z narzędzi z zakresu
[podstawowych pojęć](../01-CoreConcepts/README.md) oraz
[bezpieczeństwa](../02-Security/README.md). Jeśli któreś z tych pojęć jest Ci obce,
najpierw zapoznaj się z tymi modułami.

## Wybierz kolejny krok

1. Skorzystaj z [korzystania z serwerów MCP w aplikacji GitHub Copilot](./01-copilot-app/README.md)
   aby połączyć publiczny serwer dokumentacji i lokalny kalkulator, a następnie sprawdzić
   rzeczywisty wynik działania narzędzia. Przewodnik zajmuje 45–90 minut, nie licząc konfiguracji.
2. Porównaj działanie hosta i serwera z aktualną specyfikacją. Samo
   pomyślne wywołanie narzędzia nie dowodzi, której wersji protokołu użyto.
3. Skorzystaj z poniższych zasobów, aby poznać serwer przydatny w Twojej pracy. Przed połączeniem sprawdź
   jego wydawcę, uprawnienia i wskazówki dotyczące bezpieczeństwa.

## Sprawdź swoją wiedzę

Zanim przejdziesz dalej, wyjaśnij różnicę między odpowiedzią AI a wynikiem
działania narzędzia. Odpowiedź może zostać wygenerowana bez wywołania serwera; wynik
działania narzędzia wskazuje na wywołanie serwera i zwrócone przez niego dane.

## Oficjalne zasoby MCP

- 📘 [Dokumentacja MCP](https://modelcontextprotocol.io/) –
  Szczegółowe samouczki i podręczniki użytkownika
- 📜 [Specyfikacja MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Architektura protokołu i dokumentacja techniczna
- 🧑‍💻 [Organizacja MCP w serwisie GitHub](https://github.com/modelcontextprotocol) –
  Otwarte pakiety SDK, narzędzia i przykładowy kod
- 🌐 [Społeczność MCP](https://modelcontextprotocol.io/community/communication) –
  Dołącz do dyskusji i współtwórz społeczność
- 🔒 [Przewodnik bezpieczeństwa MCP na platformie Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Najlepsze praktyki w zakresie bezpieczeństwa i sposoby ograniczania ryzyka

## Społeczność i pomoc

### Uzyskaj pomoc

- **Discord Azure AI**: [Dołącz, aby uzyskać pomoc ekspertów](https://discord.com/invite/ByRwuEEgH4)
- **Społeczność MCP**: [Dołącz do szerszej dyskusji o MCP](https://modelcontextprotocol.io/community/communication)

## Dokończ tę ścieżkę

Po zakończeniu przewodnika wybierz zadanie, które chcesz usprawnić za pomocą MCP, określ
minimalny zestaw potrzebnych narzędzi i danych oraz sprawdź ich uprawnienia przed połączeniem
serwera. Wróć na [stronę główną programu nauczania](../README.md) aby ponownie zapoznać się z wybranym tematem lub
podzielić się zdobytą wiedzą ze społecznością powyżej.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->