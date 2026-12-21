# Ćwiczenie opcjonalne: lokalne wyszukiwanie kodu przez stdio

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj CPythona **3.13.17** i **mcp==2.3.0**, tak jak w
[konfiguracji klienta Python](../README.md). Potrzebny będzie również Git.

Utwórz tymczasowe repozytorium Git, jawnie je wybierz i użyj klienta
MCP, aby wykryć lokalne narzędzie wyszukiwania i je wywołać. Nie jest potrzebne konto w chmurze.
Po zainstalowaniu przypiętej wersji zależności ćwiczenie nie wymaga dostępu do sieci.

## Przygotuj tymczasowe repozytorium

W tym katalogu wybierz **nowy, pusty** folder. Poniższe przykłady tworzą
folder o nazwie `lookup-fixture` w systemowym katalogu tymczasowym i kopiują do niego
wyłącznie dołączony przykład. Jeśli ta ścieżka już istnieje, wybierz inną.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS lub Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klient uruchamia `server.py` z wybranym katalogiem, wysyła rzeczywiste
`server/discover`, wyświetla listę `find_symbol`i wywołuje je dla `parse_config`.
Wynik wskazuje definicję w wierszu 1 i wywołanie w wierszu 6 w
`load_config`Spróbuj edytować tymczasowe `example.py` i ponownie uruchomić klienta.
Po zakończeniu usuń tylko utworzony przez siebie tymczasowy katalog.

## Poznaj ograniczenia

- Wybór katalogu nie oznacza izolacji w piaskownicy. Proces serwera ma uprawnienia systemowe
  użytkownika, który go uruchomił. Używaj tymczasowego katalogu,
  sprawdzaj każdy serwer przed uruchomieniem i w razie potrzeby zastosuj izolację na poziomie systemu operacyjnego.
- Ta próbka odczytuje tylko `example.py` i nie tworzy indeksu ani pamięci podręcznej.
  Inne lokalne serwery wyszukiwania kodu mogą zapisywać indeksy lub pamięci podręczne. `git init`
  sam zapisuje `.git` jako katalog.
- Ten klient nie łączy się z modelem. Klient połączony z modelem może wysyłać
  zwrócone wiersze kodu źródłowego do swojego dostawcy. Przed
  włączeniem takiej integracji sprawdź dane i uprawnienia; nie wysyłaj sekretów.
- Narzędzie analizuje składnię Pythona bez wykonywania pliku. Wykrywa bezpośrednie
  wywołania nazw, a nie kompletny ani zweryfikowany graf wywołań: aliasy, metody,
  wywołania dynamiczne, importy i zachowanie w czasie wykonywania wymagają odrębnej analizy.
  Wywołania w dekoratorach funkcji i wartościach domyślnych są przypisywane do otaczającej je
  funkcji lub do zakresu modułu, jeśli nie ma takiej funkcji. Narzędzie odczytuje najwyżej 64 KiB
  i odrzuca dowiązanie symboliczne `example.py`.

Uruchom [wspólne testy Python z Modułu 03](../../../../tests/python/README.md)
aby przetestować wykrywanie narzędzi, wywołania i obsługę błędów. Jako przykład społecznościowy
[Sem](https://github.com/Ataraxy-Labs/sem) jest serwerem wyszukiwania kodu o otwartym kodzie źródłowym,
który stosuje podobne pomysły w rzeczywistych repozytoriach. To ćwiczenie nie wymaga tego serwera ani go
nie rekomenduje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->