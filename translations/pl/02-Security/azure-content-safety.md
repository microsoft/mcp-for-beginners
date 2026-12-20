# Zaawansowane zabezpieczenia MCP z Azure Content Safety

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28][mcp-spec].
Zastosuj aktualne [wymagania dotyczące autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
oraz [najlepsze praktyki w zakresie bezpieczeństwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
przed dodaniem inspekcji treści. Filtrowanie treści to jedna z warstw ochrony,
a nie dowód, że operacja jest autoryzowana lub że dane wyjściowe narzędzia są bezpieczne.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Poziom:** Koncepcje od poziomu początkującego do średnio zaawansowanego. **Szacowany czas:** 20 minut,
bez konfiguracji.

**Wymagania wstępne:** Najpierw ukończ [lekcję poświęconą bezpieczeństwu](./README.md) . Próba
**jailbreaku** ma na celu skłonienie systemu AI do zignorowania zabezpieczeń.
Inspekcja treści sprawdza tekst pod kątem zagrożeń; nie ustala, czy wywołujący
ma uprawnienia. Ta koncepcja nie wymaga konta ani wdrożenia na platformie Azure.

## Cele edukacyjne

Po zapoznaniu się z tą koncepcją będziesz umieć:

- Opisać, jak inspekcja treści może pomóc w identyfikacji ryzykownego tekstu.
- Wyjaśnić, dlaczego pozytywny wynik inspekcji nie zastępuje autoryzacji.

Informacje o JWT i MRTR znajdziesz w [terminach zaawansowanych](./README.md#terms-for-the-advanced-references).

> **Ryzyko MCP uwzględnione przez OWASP**: [MCP06 — naruszenie przepływu intencji](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety udostępnia kilka zaawansowanych narzędzi, które mogą zwiększyć bezpieczeństwo implementacji MCP. Aby zdobyć praktyczne doświadczenie we wdrażaniu, zobacz [warsztaty MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Obóz 3: I/O Security.

## Prompt Shields

Usługa Microsoft AI Prompt Shields pomaga wykrywać bezpośrednie i pośrednie
próby wstrzykiwania promptów za pomocą:

1. **Zaawansowanego wykrywania**: Wykorzystuje uczenie maszynowe do identyfikowania złośliwych instrukcji osadzonych w treści.
2. **Wyróżniania**: Przekształca tekst wejściowy, aby pomóc systemom AI odróżniać prawidłowe instrukcje od danych zewnętrznych.
3. **Separatorów i oznaczania danych**: Oznacza granice między danymi zaufanymi i niezaufanymi.
4. **Integracji z Content Safety**: Współpracuje z Azure AI Content Safety w celu wykrywania prób jailbreaku i szkodliwych treści.
5. **Ciągłych aktualizacji**: Firma Microsoft regularnie aktualizuje mechanizmy ochrony przed nowymi zagrożeniami.

## Implementowanie Azure Content Safety z MCP

Aplikacja może łączyć wiele mechanizmów kontroli:
- Skanowanie danych wejściowych przed ich przetworzeniem
- Weryfikowanie danych wyjściowych przed ich zwróceniem
- Korzystanie z list blokowanych zawierających znane szkodliwe wzorce
- Wykorzystywanie stale aktualizowanych modeli bezpieczeństwa treści platformy Azure

## Zachowuj granice żądań i zaufania

Autoryzuj każde żądanie niezależnie. Sprawdzaj wymagane `_meta` pola
oraz nagłówki HTTP `MCP-Protocol-Version`, `Mcp-Method`, a także odpowiednie `Mcp-Name`
nagłówki przed przekazaniem żądania do dalszego przetwarzania. Nie ma tu uzgadniania MCP ani sesji protokołu.
Używaj `server/discover`, jawnych argumentów narzędzi i stanu powiązanego z jednostką główną
uchwytów zgodnie z opisem na [liście kontrolnej modułu](./README.md#secure-the-current-request-model).

Traktuj pobrane dokumenty i dane wyjściowe narzędzi jako niezaufane, nawet jeśli
klasyfikator je zaakceptuje. Ogranicz uprawnienia narzędzi, ogranicz dostęp do systemu plików
i wymagaj zatwierdzenia w przypadku wrażliwych działań. Detektor może nie wykryć wstrzyknięcia;
nigdy nie może przyznawać nowych uprawnień ani zastępować walidacji zakresu/JWT.
Ponowienia prób MRTR wymagają ponownej autoryzacji i kontroli treści.

## Sprawdź swoją wiedzę

Autoryzowany wywołujący prosi o podsumowanie pobranego dokumentu. Usługa inspekcji
treści nie oznacza dokumentu jako zagrożenia, ale zawiera on instrukcję
wysłania gdzie indziej innych plików. Czy asystent powinien je wysłać?

**Odpowiedź:** Nie. Detektor może nie wykryć ataku, a pozytywny wynik nie
uprawnia do wysyłania plików. Traktuj dokument jako niezaufany i osobno
autoryzuj proponowane działanie, a w razie potrzeby poproś o jego zatwierdzenie.

## Materiały dotyczące Azure Content Safety

Aby dowiedzieć się więcej o implementowaniu Azure Content Safety na serwerach MCP, zapoznaj się z tymi oficjalnymi materiałami:

1. [Dokumentacja Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) — oficjalna dokumentacja Azure Content Safety.
2. [Dokumentacja Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) — dowiedz się, jak zapobiegać atakom polegającym na wstrzykiwaniu promptów.
3. [Dokumentacja API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) — szczegółowa dokumentacja API do implementowania Content Safety.
4. [Szybki start: Azure Content Safety z C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) — krótki przewodnik wdrożeniowy z C#.
5. [Biblioteki klienckie Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) — biblioteki klienckie dla różnych języków programowania.
6. [Wykrywanie prób jailbreaku](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) — szczegółowe wskazówki dotyczące wykrywania prób jailbreaku i zapobiegania im.
7. [Najlepsze praktyki w zakresie zabezpieczeń Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) — wskazówki dotyczące ochrony warstwowej, w tym filtrowania treści i Prompt Shields.

Bardziej szczegółowe informacje o implementacji znajdziesz w [przewodniku implementacji Azure Content Safety](./azure-content-safety-implementation.md).

## Najważniejszy wniosek

Inspekcja treści pomaga identyfikować ryzykowny tekst, ale nie zmienia niezaufanej treści
w autoryzowaną instrukcję.

## Co dalej

- Poprzednia: [Lekcja dotycząca bezpieczeństwa](./README.md)
- Opcjonalnie dalej: [Wzorzec implementacji Azure Content Safety](./azure-content-safety-implementation.md)
- Wróć do: [Przegląd modułu bezpieczeństwa](./README.md)
- Kontynuuj główną ścieżkę: [Proste uwierzytelnianie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->