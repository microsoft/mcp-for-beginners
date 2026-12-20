# Implementowanie usługi Azure Content Safety z MCP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28][mcp-spec].
Stosuj aktualne [wymagania dotyczące autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [oficjalne najlepsze praktyki w zakresie bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Opisuje wzorzec integracji, a nie gotową do uruchomienia implementację zestawu Azure SDK.
Dołączony lokalny przykład autoryzacji nie wdraża żadnych zasobów platformy Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Poziom:** Średnio zaawansowany materiał referencyjny dotyczący projektu. **Szacowany czas:** 20 minut,
bez czasu na konfigurację.

**Wymagania wstępne:** Zapoznaj się z [podstawowymi informacjami o Azure Content Safety](./azure-content-safety.md)
i ukończ [lekcję poświęconą bezpieczeństwu](./README.md). **Oprogramowanie pośredniczące** to kod, który
działa w ramach przetwarzania żądań; **klasyfikator** analizuje treści pod kątem
potencjalnych zagrożeń. Wynik klasyfikatora nie przyznaje uprawnień. Zobacz
[zaawansowane terminy](./README.md#terms-for-the-advanced-references) dotyczące żądań OAuth
oraz terminy dotyczące żądań OAuth. Na tej stronie opisano, gdzie należy umieszczać kontrole; nie jest to gotowa do uruchomienia implementacja
zestawu Azure SDK. Skorzystaj z podanego łącza do przewodnika Szybki start platformy Azure, aby skonfigurować usługę.

## Cele nauki

Po zapoznaniu się z tym materiałem referencyjnym dotyczącym projektu będziesz umieć:

- Umieszczać kontrolę treści i autoryzację w przepływie żądań.
- Opisać, co zrobić, gdy wymagana kontrola treści przekroczy limit czasu.

> **Zagrożenie z listy OWASP MCP, któremu przeciwdziałamy**: [MCP06 — podważenie przepływu intencji](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Aby zwiększyć bezpieczeństwo MCP i chronić je przed wstrzykiwaniem promptów, zatruwaniem narzędzi oraz innymi zagrożeniami specyficznymi dla AI, zdecydowanie zaleca się integrację z Azure Content Safety. Ten przewodnik implementacji jest zgodny z materiałami [warsztatów MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integracja z serwerem MCP

Aby zintegrować Azure Content Safety z serwerem MCP, dodaj filtr bezpieczeństwa treści jako oprogramowanie pośredniczące w potoku przetwarzania żądań:

1. Zainicjuj filtr podczas uruchamiania serwera.
2. Uwierzytelnij każde żądanie, zweryfikuj zakresy i argumenty oraz sprawdź jego
   `Host`, `Origin`, zarezerwowane `_meta`i odzwierciedlone nagłówki HTTP.
3. Sprawdzaj niezaufane treści przed wykonaniem narzędzia. Uprawnienia do operacji utrzymuj
   niezależnie od decyzji klasyfikatora treści.
4. Sprawdzaj treści wychodzące przed ich zwróceniem, w tym treści uzyskane
   z narzędzi podrzędnych. Zachowaj `resultType` kopertę protokołu.
5. Rejestruj zredagowane zdarzenia dotyczące bezpieczeństwa i wysyłaj alerty o naruszeniach zasad, nie
   rejestrując tokenów, danych osobowych ani surowych, poufnych treści.
6. W razie niepowodzenia kontroli zatrzymaj chronione działanie i zwróć jawny
   błąd. Nigdy nie kontynuuj działania tak, jakby kontrola bezpieczeństwa zakończyła się pomyślnie.

MCP `2026-07-28` nie ma uzgadniania inicjalizacyjnego ani sesji protokołu. Używaj
`server/discover` i jawnych argumentów lub uchwytów powiązanych z podmiotem. W przypadku
MRTR ponownie autoryzuj i sprawdzaj treść przy każdej ponowionej próbie; weryfikuj chroniony
`requestState` przed jego użyciem. Zobacz
[listę kontrolną modelu żądań](./README.md#secure-the-current-request-model).

Kontrola treści może pomóc w wykrywaniu niebezpiecznych lub wrogich tekstów, ale nie może
zagwarantować wykrycia zatruwania narzędzi, eksfiltracji danych ani szkodliwych treści.
Stosuj kontrole integralności narzędzi, mechanizmy kontroli dostępu i obsługę danych wyjściowych jako odrębne
zabezpieczenia.

## Sprawdź scenariusz niepowodzenia

Załóżmy, że usługa kontroli przekracza limit czasu, zanim narzędzie wykona działanie,
które zgodnie z Twoimi zasadami wymaga sprawdzenia. Zatrzymaj to działanie i zwróć
jawny błąd, zamiast traktować przekroczenie limitu czasu jako pomyślny wynik. Ponów próbę dopiero
po autoryzacji nowego żądania i pomyślnym sprawdzeniu treści.

## Najlepsze praktyki integracji z Azure Content Safety

1. **Niestandardowe listy blokowania**: Utwórz niestandardowe listy blokowania przeznaczone specjalnie dla wzorców wstrzykiwania promptów w MCP
2. **Dostosowanie poziomów istotności**: Dostosuj progi poziomów istotności do konkretnego zastosowania i akceptowanego poziomu ryzyka
3. **Kompleksowy zakres**: Stosuj kontrole bezpieczeństwa treści do wszystkich danych wejściowych i wyjściowych
4. **Buforowanie**: Kluczuj wyniki kontroli według treści, zasad/wersji modelu i
   granicy dzierżawcy. Przestrzegaj `ttlMs`/`cacheScope` w przypadku wyników MCP; nie używaj ponownie
   buforowanej treści ani decyzji autoryzacyjnych innego podmiotu.
5. **Postępowanie w przypadku błędów**: W przypadku operacji wymagających kontroli stosuj zasadę odmowy w razie błędu
   w razie przekroczenia limitu czasu lub niedostępności usługi; zwracaj jawny błąd
6. **Informacje zwrotne dla użytkowników**: Przekazuj użytkownikom jasne informacje, gdy treści są blokowane ze względów bezpieczeństwa
7. **Ciągłe doskonalenie**: Regularnie aktualizuj listy blokowania i wzorce w odpowiedzi na pojawiające się zagrożenia

Klasyfikatory nie zapobiegają niezawodnie każdemu przypadkowi wstrzyknięcia promptu. Traktuj zaakceptowane
treści jako niezaufane, stosuj zasadę najmniejszych uprawnień, ograniczaj dostęp do systemu plików po
rozwiązaniu dowiązań symbolicznych i wymagaj zatwierdzenia przez człowieka w przypadku działań poufnych.

## Dodatkowe materiały

### Wytyczne OWASP dotyczące bezpieczeństwa MCP
- [Przewodnik OWASP dotyczący bezpieczeństwa MCP na platformie Azure](https://microsoft.github.io/mcp-azure-security-guide/) — kompleksowe omówienie OWASP MCP Top 10 wraz z implementacją na platformie Azure
- [MCP06 — wstrzykiwanie promptów](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) — szczegółowe wzorce ograniczania ryzyka związanego z wstrzykiwaniem promptów
- [Warsztaty MCP Security Summit](https://azure-samples.github.io/sherpa/) — praktyczne warsztaty Camp 3: I/O Security poświęcone bezpieczeństwu treści

### Dokumentacja platformy Azure
- [Omówienie Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Dokumentacja funkcji Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Przewodnik Szybki start usługi Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Najważniejsze wnioski

Sprawdzaj treści jako osobną warstwę i zatrzymuj chronione działania, gdy wymagana
kontrola zakończy się niepowodzeniem. Nadal autoryzuj żądania i ograniczaj dostęp do narzędzi.

## Co dalej

- Poprzednia: [podstawowe informacje o Azure Content Safety](./azure-content-safety.md)
- Wróć do: [lekcji poświęconej bezpieczeństwu](./README.md)
- Kontynuuj główną ścieżkę: [proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->