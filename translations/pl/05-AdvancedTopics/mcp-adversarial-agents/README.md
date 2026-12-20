# Adwersarialne rozumowanie wielu agentów z MCP

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj Pythona **3.13.17**, `mcp` **2.3.0**, i `openai` **3.44.0**, przypięto w
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etap 5 · Zaawansowany · Szacowany czas: 60–120 minut**, bez konfiguracji, pobierania
i konfigurowania chmury. Ukończ [Moduł 09](../../09-CaseStudy/README.md)
i przygotuj [lokalne środowisko testowe](../README.md#run-and-validate).
Tutaj „adwersarialne” oznacza, że agenci celowo rozważają przeciwstawne argumenty;
nie oznacza to, że mogą omijać zabezpieczenia narzędzi.
Wartość bazowa to podejście porównawcze, na przykład odpowiedzi jednego agenta na te same pytania,
z którym porównujesz debatę.

## Cele edukacyjne

- Przypisz niezależnym agentom przeciwstawne role w rozumowaniu opartym na wspólnych dowodach z MCP.
- Zachowaj pochodzenie danych, utrzymując oddzielne konwersacje poszczególnych agentów.
- Dodaj ograniczony etap oceny, który informuje o niepewności.
- Odróżniaj zgodność agentów w debacie od poprawności i centralnie egzekwuj zasady korzystania z narzędzi.

## Poznaj przykład

Funkcja [debate](../../../../05-AdvancedTopics/samples/debate.py) korzysta z bieżącego SDK dostawcy i
oficjalnego MCP `Client`. Pobiera te same dane tylko do odczytu za pośrednictwem
`route_query`, a następnie przekazuje je do dwóch niezależnych wywołań Responses:

| Rola | Instrukcja |
| --- | --- |
| Za | Argumentuj na rzecz tezy, przytaczając źródło i wskazując niepewność |
| Przeciw | Argumentuj przeciwko tezie, korzystając z tych samych dowodów |
| Sędzia | Porównaj oba argumenty z dowodami; zgodność nie jest dowodem |

`asyncio.TaskGroup` ogranicza równoległe zadania argumentacyjne do dwóch i anuluje
drugie zadanie, jeśli jedno z nich się nie powiedzie. Trzecie, osobne wywołanie dostawcy ocenia wyniki.
Każdy argument ma limit 400 tokenów wyjściowych, a ocena — 500 tokenów.
Nie ma rekurencyjnego uruchamiania agentów ani nieograniczonej pętli debaty.

Dowody pochodzą z jawnego syntetycznego zestawu testowego w pliku
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Nie są przedstawiane jako
aktualna pogoda ani jako zamiennik używany po awarii dostawcy. W ćwiczeniu badawczym
z danymi bieżącymi zastąp go celowo
[przetestowanym serwerem wyszukiwania](../web-search-mcp/README.md), zachowując adresy URL i daty.

## Uruchamianie i testowanie

W katalogu `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test wywołuje `debate` za pomocą rzeczywistego, nowoczesnego klienta MCP i zamockowanego
dostawcy. Sprawdza wspólne dowody, przeciwstawne role, odrębne wywołania,
dane wejściowe oceny, limity wyjścia oraz obsługę błędów. Most
[Foundry](../mcp-foundry-agent-integration/README.md) zapewnia wzorzec
wdrażania i zarządzania poświadczeniami dla aplikacji hosta działającej na żywo.

Aby wywołać debatę z tego hosta, przekaż skonfigurowany klient dostawcy,
`Client(..., mode="2026-07-28")`, nazwę wdrożenia i ograniczoną tezę.
Nie umieszczaj poświadczeń dostawcy w promptach ani argumentach narzędzi.
Lokalne testy nie obejmują debat z działającymi modelami ani nie potwierdzają
poprawy jakości czy zachowania rozliczeń za usługi w chmurze. Ich ocena wymaga poświadczeń
i zbioru danych ewaluacyjnych.

## Ograniczenia i bezpieczeństwo

Dwaj agenci mogą podzielać to samo fałszywe założenie. Sędzia może przedkładać płynność wypowiedzi
nad dowody. Oceń ten wzorzec w porównaniu z bazowym podejściem jednego agenta, używając
pytań ze znanymi odpowiedziami, kontroli cytowań i weryfikacji przez człowieka. Mierz także dodatkowe
opóźnienia i koszty, a nie tylko współczynnik błędów.

Dostęp do narzędzi nadal zależy od polityki/hosta/serwera. Przeciwstawne role nie dają
uprawnień do wykonywania kodu, przeglądania prywatnych zasobów ani omijania zatwierdzeń.
W tym przykładzie celowo nie udostępniono narzędzia do dowolnego wykonywania kodu.
Pobrany tekst pozostaje niezaufanymi danymi, nawet jeśli cytują go obaj agenci.

MCP nie ma sesji protokołu, która niejawnie udostępniałaby historię agentów. Ta
funkcja przekazuje jawny pakiet dowodów do oddzielnych wywołań dostawcy.
Jeśli zachowujesz artefakty debaty, powiąż uchwyty z uwierzytelnionym podmiotem,
ogranicz czas przechowywania i ponownie autoryzuj odczyty.

## Ćwiczenie

Przygotuj niewielki zbiór ewaluacyjny zawierający niejednoznaczne i fałszywe tezy. Porównaj wyniki
uzyskane przez jednego agenta, w debacie i po weryfikacji przez człowieka. Dodaj przypadek awarii dostawcy
i sprawdź, czy aplikacja zgłasza błąd, zamiast wymyślać
argument lub ogłaszać konsensus.

## Sprawdzenie i podsumowanie

Czy zgodność obu agentów dowodzi prawdziwości tezy? Nie. Mogą podzielać fałszywe założenie
lub opierać się na mylących dowodach. Sprawdź źródła niezależnie i porównaj debatę
z podejściem bazowym; host nadal egzekwuje te same uprawnienia narzędzi.

## Co dalej

**Poprzednie::** [funkcje protokołu](../mcp-protocol-features/README.md) ·
**Następnie::** wróć do [indeksu zaawansowanych tematów](../README.md) i wybierz inny temat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->