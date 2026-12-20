# Poznaj podpisane tokeny JWT w TypeScript

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To lokalne ćwiczenie podpisuje i weryfikuje token JSON Web Token (JWT) przy użyciu stałego
sekretu szkoleniowego. Nie uruchamia serwera MCP ani nie implementuje OAuth. Nie używaj
tego sekretu ani wygenerowanych tokenów do prawdziwego uwierzytelniania.

## Czego się nauczysz

Podpisywać token JWT i sprawdzać zwrócone przez weryfikację oświadczenia.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS i najpierw zapoznaj się z
[lekcją o uwierzytelnianiu](../../../README.md) . Z tego katalogu
zainstaluj przypięte zależności:

```sh
npm ci
```

## Uruchamianie kodu

```sh
npm run build
```

```sh
npm start
```

Wynik zawiera wygenerowany token i zdekodowane oświadczenia. Godziny wystawienia i wygaśnięcia
są różne. Jeśli weryfikacja się nie powiedzie, sprawdź błąd wyświetlony przez program; nie
udostępniaj prawdziwych danych uwierzytelniających ani tokenów, prosząc o pomoc.

## Pojęcia

Token JWT zawiera oświadczenia, takie jak podmiot i termin wygaśnięcia. Jego podpis pomaga wykrywać
zmiany tych oświadczeń; podpisanie tokenu nie implementuje logowania OAuth.

## Sprawdź swoją wiedzę

Czy należy używać stałego sekretu z tego ćwiczenia do prawdziwego uwierzytelniania? Nie. To
tylko wartość szkoleniowa.

## Podsumowanie

Przykład podpisuje i weryfikuje token szkoleniowy przy użyciu wspólnego sekretu.

## Co dalej

Zapoznaj się z [lokalnym rozwiązaniem autoryzacji JWT](../../../solution/typescript/README.md),
które używa wygenerowanego sekretu i sprawdza zakres autoryzacji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->