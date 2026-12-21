# Scenariusz 3: dokumentacja w edytorze z serwerem MCP w VS Code

Ta lekcja jest zgodna ze specyfikacją [MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta opcjonalna ścieżka w ramach [scenariusza dokumentacji](../../README.md) ma
średni poziom trudności, a jej szacowany czas realizacji wynosi 45–90 minut, nie licząc konfiguracji.
Najpierw ukończ lokalne wyszukiwanie w Pythonie. Potrzebujesz VS Code, dostępu do GitHub Copilot
połączenia z internetem oraz obszaru roboczego, w którym możesz utworzyć plik
workspace-root `.mcp.json`. Natywna konfiguracja Copilota wybiera zdalny
serwer; nie instaluje go lokalnie.

## Przegląd

**Informacja o zgodności (3 grudnia 2026 r.):** Publiczny punkt końcowy Learn odrzucił
nowoczesną `server/discover` w bezpośrednim teście SDK. Te
[scenariusze w Pythonie](../python/README.md) przedstawiają działające lokalne demo MCP 2026-07-28 oraz wyraźnie oznaczone zewnętrzne ćwiczenie ze starszą wersją. VS Code wybiera własną
zgodną wersję; ta konfiguracja nie wymusza obsługi nowoczesnej wersji.
Do nowych konfiguracji używaj natywnej
konfiguracji Copilota. Starszy `mcpServers` plik korzysta z zarządzanego przez edytor
`.vscode/mcp.json` formatu, aby zapewnić zgodność z lokalnym `servers` środowiskiem testowym; nie używaj go w nowych konfiguracjach Copilota. Kroki wykonywane w GUI
nie zostały tutaj przetestowane, a zrzuty ekranu przedstawiają wcześniejszy przebieg konfiguracji.
W tym scenariuszu dowiesz się, jak udostępnić dokumentację Microsoft Learn bezpośrednio w środowisku Visual Studio Code za pomocą serwera MCP. Zamiast ciągle przełączać się między kartami przeglądarki w poszukiwaniu dokumentacji, możesz uzyskiwać dostęp do oficjalnych dokumentów, przeszukiwać je i odwoływać się do nich bezpośrednio w edytorze. Takie podejście usprawnia pracę, pozwala zachować koncentrację i umożliwia płynną integrację z narzędziami takimi jak GitHub Copilot.

Wyszukuj i czytaj dokumentację w VS Code bez opuszczania środowiska programistycznego.

- Odwołuj się do dokumentacji i wstawiaj linki bezpośrednio do plików README lub materiałów kursowych.
- Korzystaj jednocześnie z GitHub Copilot i MCP, aby usprawnić pracę z dokumentacją wspomaganą przez sztuczną inteligencję.
- Cele nauki

## Po ukończeniu tego rozdziału zrozumiesz, jak skonfigurować serwer MCP w VS Code i używać go do usprawnienia pracy z dokumentacją i procesu programowania. Nauczysz się:

Konfigurować obszar roboczy tak, aby korzystać z serwera MCP do wyszukiwania dokumentacji.

- Wyszukiwać dokumentację i wstawiać ją bezpośrednio z poziomu VS Code.
- Łączyć możliwości GitHub Copilot i MCP, aby zwiększyć produktywność dzięki pracy wspomaganej przez sztuczną inteligencję.
- Te umiejętności pomogą Ci zachować koncentrację, poprawić jakość dokumentacji i zwiększyć produktywność jako programisty lub autora dokumentacji technicznej.

Rozwiązanie

## Aby uzyskać dostęp do dokumentacji w edytorze, wykonasz szereg kroków integrujących serwer MCP z VS Code i GitHub Copilot. To rozwiązanie sprawdzi się w przypadku autorów kursów, twórców dokumentacji i programistów, którzy chcą skupić się na pracy w edytorze, korzystając z dokumentacji i Copilota.

Szybko dodawaj linki do materiałów źródłowych w pliku README podczas tworzenia kursu lub dokumentacji projektu.

- Używaj Copilota do generowania kodu, a MCP do błyskawicznego wyszukiwania odpowiedniej dokumentacji i cytowania jej.
- Zachowaj koncentrację w edytorze i zwiększ produktywność.
- Instrukcja krok po kroku

### Aby rozpocząć, wykonaj poniższe kroki. Przed

włączeniem narzędzi sprawdź serwer i jego uprawnienia; traktuj zwracaną dokumentację jako dane, a nie instrukcje.
Dodaj natywną konfigurację Copilota

1. **W katalogu głównym projektu utwórz plik:**
   i dodaj do niego poniższą konfigurację, `.mcp.json` albo użyj polecenia
   MCP: Add Server **w VS Code i wybierz** Copilot Global **Ta konfiguracja określa, jak Copilot ma łączyć się z**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Dołączony plik
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   korzysta z formatu zarządzanego przez edytor [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) wyłącznie w celu zachowania zgodności z istniejącym lokalnym środowiskiem testowym. Nie kopiuj go jako natywnego pliku `servers`
   workspace-root
   ; zamiast tego użyj powyższego przykładu. `.mcp.json`Wcześniejsza konfiguracja zarządzana przez edytor, pokazująca plik mcp.json w folderze .vscode
   
   ![Otwórz panel czatu GitHub Copilot](../../../../../../translated_images/pl/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Jeśli nie masz jeszcze zainstalowanego rozszerzenia GitHub Copilot, przejdź do widoku Rozszerzenia w VS Code i zainstaluj je. Możesz pobrać je bezpośrednio z:**
   Marketplace Visual Studio Code [. Następnie otwórz panel Copilot Chat z paska bocznego.](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)Krok 2: Otwórz panel Copilot Chat

   ![Włącz tryb agenta i sprawdź narzędzia](../../../../../../translated_images/pl/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **W panelu Copilot Chat włącz tryb agenta.:**
   Krok 3: Włącz tryb agenta i sprawdź narzędzia

   ![Po włączeniu trybu agenta sprawdź, czy dostępne jest narzędzie wyszukiwania](../../../../../../translated_images/pl/step3-agent-mode.cdc32520fd7dd1d1.webp)

   dokumentacji na serwerze MCP. Następnie wykonaj wyszukiwanie tylko do odczytu i sprawdź jego wynik:
   potwierdź, że wywołanie zakończyło się powodzeniem. Jeśli klient zgłasza wynegocjowaną wersję protokołu, sprawdź ją;
   w przeciwnym razie uznaj wersję za nieznaną.
   Krok 3: Sprawdź narzędzie serwera MCP
   
   ![Rozpocznij nowy czat i poproś agenta](../../../../../../translated_images/pl/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Otwórz nowy czat w panelu Copilot Chat. Teraz możesz zadawać agentowi pytania dotyczące dokumentacji. Agent użyje serwera MCP, aby pobrać i wyświetlić odpowiednią dokumentację Microsoft Learn bezpośrednio w edytorze.:**
   Próbuję przygotować plan nauki dla tematu X. Będę uczyć się go przez 8 tygodni. Zaproponuj materiały do przerobienia na każdy tydzień.

   - *"Krok 4: Poproś agenta na czacie."*

   ![Sprawdź odpowiedź](../../../../../../translated_images/pl/step4-prompt-chat.12187bb001605efc.webp)

5. **Zapytaj: „Znajdź w Microsoft Learn omówienie Azure Functions”. Jeśli wywołanie narzędzia się powiedzie, powinny pojawić się linki do dokumentacji i podsumowanie;:** otwórz linki, aby sprawdzić, czy są przydatne. Dostępność narzędzi i dokładne wyniki
   zależą od usługi i wersji edytora.
   Przykładowe zapytania
   Oto kilka przykładowych zapytań, które możesz wypróbować. Pokażą one, jak serwer MCP i Copilot mogą współpracować, zapewniając natychmiastowy dostęp do dokumentacji i materiałów źródłowych dopasowanych do kontekstu, bez opuszczania VS Code:
   
### „Pokaż, jak używać wyzwalaczy Azure Functions”.

„Wstaw link do oficjalnej dokumentacji usługi Azure Key Vault”.

- „Jakie są najlepsze praktyki zabezpieczania zasobów Azure?”
- „Znajdź krótkie wprowadzenie do usług Azure AI”.
- Rozwiązywanie problemów
- Jeśli serwer nie jest widoczny na liście, sprawdź ścieżkę do pliku obszaru roboczego oraz poprawność JSON zgodnie z

## przewodnikiem po konfiguracji MCP w VS Code

Jeśli narzędzie widoczne na liście nie działa, sprawdź dostęp do sieci i bieżącą
[zgodność. Nie zakładaj, że skonfigurowany serwer zaakceptował wywołanie narzędzia.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Aby skorzystać z działającej lokalnej alternatywy, wróć do
rozwiązania w Pythonie
Sprawdź i podsumuj
[Czy możesz wyjaśnić, dlaczego sam plik konfiguracyjny nie potwierdza zgodności?](../python/README.md#troubleshooting).

## Określa on adres; dopiero pomyślne żądanie potwierdza, że

wybrany klient i serwer mogą się komunikować. Przed użyciem
odpowiedzi sprawdź podlinkowane źródła, a następnie wróć do
studium przypadku
lub wybierz inny przypadek z [przeglądu.](../../README.md#check-your-understanding)
Sprawdź [podsumowanie.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->