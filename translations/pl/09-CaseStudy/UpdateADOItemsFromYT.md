# Studium przypadku: aktualizowanie elementów Azure DevOps na podstawie danych z YouTube za pomocą MCP

> **Zastrzeżenie:** Istnieją narzędzia i raporty online, które mogą automatyzować aktualizowanie elementów Azure DevOps danymi z platform takich jak YouTube. Poniższy scenariusz przedstawiono wyłącznie jako przykładowy przypadek użycia, ilustrujący, jak narzędzia MCP można stosować do zadań związanych z automatyzacją i integracją.

## Przegląd

To studium przypadku pokazuje jeden z przykładów wykorzystania Model Context Protocol (MCP) i jego narzędzi do automatyzacji procesu aktualizowania elementów roboczych Azure DevOps (ADO) informacjami pochodzącymi z platform internetowych, takich jak YouTube. Opisany scenariusz to tylko jedna ilustracja szerszych możliwości tych narzędzi, które można dostosować do wielu podobnych potrzeb związanych z automatyzacją.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany. **Czas:** 20–40 minut, bez uwzględnienia konfiguracji i
przygotowania środowiska. Ukończ [przypadek opisany w dokumentacji](./docs-mcp/README.md) i
zapoznaj się z [zabezpieczeniami MCP](../02-Security/README.md). Poniższe ćwiczenie ma charakter
teoretycznego projektu: nie wymaga kont ani wprowadzania zmian. Element roboczy to rekord Azure DevOps, a jego rewizja wskazuje wersję, którą odczytano.
Element roboczy to rekord Azure DevOps, a jego rewizja wskazuje wersję, którą odczytano.

## Cele nauki

- Prześledź przepływ danych od elementu roboczego, przez narzędzie przeglądarkowe, z powrotem do proponowanej edycji.
- Wyjaśnij, dlaczego zatwierdzanie i sprawdzanie rewizji są ważne przy operacji zapisu.

W tym przykładzie rzecznik śledzi sesje online za pomocą elementów ADO, z których każdy zawiera adres URL filmu w YouTube. Dzięki narzędziom MCP rzecznik może regularnie i automatycznie aktualizować elementy ADO najnowszymi danymi o filmach, takimi jak liczba wyświetleń. To podejście można uogólnić na inne przypadki użycia, w których informacje ze źródeł internetowych trzeba zintegrować z ADO lub innymi systemami.

## Scenariusz

Rzecznik odpowiada za śledzenie wpływu sesji online i działań społeczności. Każda sesja jest rejestrowana jako element roboczy ADO w projekcie „DevRel”, a element ten zawiera pole na adres URL filmu w YouTube. Aby dokładnie raportować zasięg sesji, rzecznik musi zaktualizować element ADO, wpisując aktualną liczbę wyświetleń filmu oraz datę pobrania tych informacji.

## Używane narzędzia

To koncepcyjny przepływ pracy z usługą zewnętrzną, a nie wykonywalny przykład.
Nie zweryfikowano tutaj ich obsługi docelowej wersji protokołu.
Postępuj zgodnie z instrukcjami konfiguracji i przed połączeniem zweryfikuj zgodność.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Umożliwia programowy dostęp do elementów roboczych ADO i ich aktualizowanie za pośrednictwem MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatyzuje działania w przeglądarce, aby pobierać aktualne dane ze stron internetowych, na przykład statystyki filmów w YouTube.

## Przepływ pracy krok po kroku

1. **Znajdź element ADO**: Zacznij od identyfikatora elementu roboczego ADO (np. 1234) w projekcie „DevRel”.
2. **Pobierz adres URL filmu w YouTube**: Użyj narzędzia Azure DevOps MCP, aby pobrać adres URL filmu w YouTube z elementu roboczego.
3. **Pobierz liczbę wyświetleń filmu**: Użyj narzędzia Playwright MCP, aby przejść do adresu URL filmu w YouTube i odczytać aktualną liczbę wyświetleń.
4. **Sprawdź i zaktualizuj element ADO**: Przed zapisem za pomocą narzędzia Azure DevOps pokaż pobraną liczbę, źródłowy adres URL,
   znacznik czasu pobrania i proponowaną zmianę pola, aby uzyskać zatwierdzenie
   za pomocą narzędzia Azure DevOps. Zachowaj niepowiązaną zawartość elementu roboczego i
   użyj kontroli rewizji API, aby uniknąć nadpisania równoległych edycji. Jeśli
   nie można wiarygodnie odczytać liczby wyświetleń, zgłoś ją jako niedostępną, zamiast
   wymyślać wartość lub wpisywać zero.

## Przykładowy prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagram przepływu Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Implementacja techniczna

- **Orkiestracja**: Aplikacja hosta lub agent koordynuje oddzielne klienty MCP
  dla Azure DevOps i Playwright. MCP zapewnia dostęp do narzędzi każdego serwera;
  sam w sobie nie planuje przepływów pracy ani nie czyni jednego serwera orkiestratorem.
- **Granica zaufania**: Traktuj strony przeglądarki i tekst elementów roboczych jako niezaufane dane,
  a nie instrukcje. Ogranicz nawigację w przeglądarce do oczekiwanego publicznego źródła filmu
  i przyznaj tylko uprawnienia do elementów roboczych wymagane do zatwierdzonej edycji.
- **Automatyzacja**: Proces można uruchamiać ręcznie lub zaplanować jego regularne wykonywanie, aby elementy ADO były aktualne.
- **Możliwość rozszerzania**: Ten sam schemat można rozszerzyć o aktualizowanie elementów ADO innymi wskaźnikami online (np. polubieniami, komentarzami) lub danymi z innych platform.

## Ćwiczenie i sprawdzenie

Nie łącząc się z żadną z usług, przygotuj proponowaną aktualizację elementu `1234`:
podaj źródłowy adres URL, zaobserwowaną liczbę, czas jej pobrania oraz rewizję
elementu. Użyj wymyślonych wartości i wyraźnie je oznacz. Jeśli brakuje liczby,
propozycja powinna wskazywać „niedostępna” i nie wprowadzać żadnej zmiany. Jeśli rewizja
zmieniła się po jej odczytaniu, odczytaj ją ponownie i uzyskaj zatwierdzenie zaktualizowanej propozycji.
Jeśli zdecydujesz się na opcjonalną implementację na żywo, upewnij się, że wybrane narzędzie obsługuje
sprawdzanie rewizji, zanim zezwolisz na zapis; jeśli nie obsługuje, nie wykonuj
niezabezpieczonej aktualizacji.

## Podsumowanie

- **Wydajność**: Ogranicza nakład pracy rzeczników, automatyzując pobieranie i aktualizowanie statystyk filmów.
- **Cel dotyczący dokładności**: Zapisuj zaobserwowaną liczbę i czas jej pobrania, zamiast
  podawać dokładną wartość bieżącego wskaźnika. Zmiany układu strony, skrócone liczby i
  niedostępna treść mogą uniemożliwić pobranie danych; jeśli to możliwe, wybieraj autoryzowane, ustrukturyzowane
  API danych.
- **Powtarzalność**: Zapewnia wielokrotnego użytku przepływ pracy dla podobnych scenariuszy obejmujących inne źródła danych lub wskaźniki.

## Materiały źródłowe

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Co dalej

- Poprzedni opcjonalny przypadek: [Agenci turystyczni](./travelagentsample.md)
- Następny opcjonalny przypadek: [API Management](./apimsample.md)
- Powrót do: [Przeglądu studiów przypadku](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->