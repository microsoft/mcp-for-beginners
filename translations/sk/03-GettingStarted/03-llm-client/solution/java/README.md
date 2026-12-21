# Klient LLM pre kalkulačku

> [!NOTE]
> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Používa LangChain4j 1.24.1 a Spring Boot 4.1.2. Klient výslovne vyberá
> `2026-07-28`, takže nikdy potichu neprejde na starší spôsob nadviazania spojenia.
> Spustite server z kapitoly 1 so Spring AI 2.1.0 a jeho `MODERN` transportom.

Aplikácia v jazyku Java, ktorá ukazuje, ako pomocou LangChain4j pripojiť LLM k službe kalkulačky MCP (Model Context Protocol) prostredníctvom API MiniMax kompatibilného s OpenAI.
LLM je veľký jazykový model. Definícia nástroja modelu oznamuje, ktoré
operácie sú k dispozícii a aké argumenty prijímajú.

## Čo sa naučíte

Pripojíte model k serveru kalkulačky a preskúmate jeho odpovede.

## Požiadavky

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (alebo použite pribalený Maven wrapper)
- Kľúč API MiniMax
- Server [kalkulačky](../../../01-first-server/solution/java/README.md)
  spustený na adrese `http://127.0.0.1:8080/mcp`

Príkazy spúšťajte z tohto adresára. Požiadavky poskytovateľovi môžu byť spoplatnené.
Ukážkové výzvy a definície nástrojov sa odosielajú do MiniMax; ak ich upravíte, používajte
nes citlivé príklady.

Pri každom volaní nástroja navrhnutom modelom skontrolujte zobrazený názov a argumenty.
Zadajte `y` na schválenie; každá iná odpoveď alebo spustenie bez interaktívnej konzoly volanie zamietne. Schválenie nepotvrdzuje, že je nástroj bezpečný.
Schválenie nepotvrdzuje, že je nástroj bezpečný.

## Získanie kľúča API

Táto aplikácia používa API MiniMax kompatibilné s OpenAI. Podľa týchto krokov získate svoj kľúč a koncový bod:

### 1. Vyberte koncový bod
1. Použite `https://api.minimax.io/v1` pre globálny koncový bod
2. Použite `https://api.minimaxi.com/v1` pre čínsky koncový bod

### 2. Vytvorte kľúč API
1. Vytvorte kľúč API MiniMax vo svojom účte MiniMax
2. Uložte kľúč na bezpečné miesto

### 3. Nastavte premenné prostredia

#### V systéme Windows (Príkazový riadok):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### V systéme Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### V systéme macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Nastavenie a inštalácia

1. **Naklonujte projekt alebo prejdite do jeho adresára**

2. **Nainštalujte závislosti**:
   ```cmd
   mvnw clean install
   ```
   V systéme macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Alebo ak máte Maven nainštalovaný globálne:
   ```cmd
   mvn clean install
   ```

3. **Nastavte premenné prostredia** (pozrite si vyššie uvedenú časť „Získanie kľúča API“)

4. **Spustite službu MCP Calculator**:
   Pred klientom spustite prepojený server kalkulačky. Jeho koncový bod Streamable HTTP
   je `http://127.0.0.1:8080/mcp`.

## Spustenie aplikácie

V systéme Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

V systéme macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Čo aplikácia robí

Aplikácia ukazuje tri hlavné interakcie so službou kalkulačky:

1. **Sčítanie**: Vypočíta súčet čísel 24.5 a 17.3
2. **Druhá odmocnina**: Vypočíta druhú odmocninu zo 144
3. **Pomoc**: Zobrazí dostupné funkcie kalkulačky

## Očakávaný výstup

Pri úspešnom spustení by sa mal zobraziť výstup podobný tomuto:
Formulácie modelu a výber nástrojov sa môžu líšiť.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Riešenie problémov

### Bežné problémy

1. **"OPENAI_API_KEY premenná prostredia nie je nastavená"**
   - Nastavte `OPENAI_API_KEY` v tom istom termináli, v ktorom spúšťate aplikáciu.
   - Ak otvoríte nový terminál, pred spustením aplikácie ju nastavte znova.

2. **Pripojenie odmietnuté k `127.0.0.1:8080`**
   - Skontrolujte, či služba kalkulačky MCP beží na porte 8080
   - Skontrolujte, či port 8080 nepoužíva iná služba

3. **"Overenie zlyhalo"**
   - Overte, či je váš kľúč API platný
   - Skontrolujte, či sa `OPENAI_BASE_URL` zhoduje s koncovým bodom, ktorý chcete použiť

4. **Chyby zostavenia Maven**
   - Uistite sa, že používate Java 25 LTS: `java -version`
   - Skúste vyčistiť zostavenie: `mvnw clean`

### Ladenie

Ak chcete zapnúť zaznamenávanie ladenia, pri spustení pridajte nasledujúci argument JVM:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Záznamy môžu obsahovať údaje požiadaviek; používajte necitlivé príklady a pred zdieľaním ich
skontrolujte.

## Konfigurácia

Aplikácia je nakonfigurovaná tak, aby:

- štandardne používala `MiniMax-M3.1-Flash` ; nastavte `MINIMAX_MODEL_ID=MiniMax-M3` pre
  iný aktuálny model
- Zachovať výslovne nakonfigurované staršie alebo vlastné `MINIMAX_MODEL_ID` hodnoty;
  dostupnosť závisí od vášho koncového bodu
- Pripojiť sa k `OPENAI_BASE_URL` ak je nastavený; inak použiť `https://api.minimaxi.com/v1` ak `MINIMAX_REGION=cn_zh`, alebo `https://api.minimax.io/v1` štandardne
- Pripojiť sa k službe MCP na adrese `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Použiť pri požiadavkách časový limit 60 sekúnd

## Závislosti

Hlavné závislosti použité v tomto projekte:
- **LangChain4j**: Na integráciu umelej inteligencie a správu nástrojov
- **LangChain4j MCP**: Na podporu Model Context Protocol
- **LangChain4j OpenAI official**: Na integráciu s API MiniMax kompatibilným s OpenAI
- **Spring Boot**: Na aplikačný framework a vkladanie závislostí

## Testovanie bez cloudových poverení

Spustite `mvn clean verify` na vykonanie testov požiadaviek modelu voči lokálnym simulovaným službám,
a tiež testovacieho testu MCP s aktuálnym protokolom, ktorý preveruje továrenskú metódu
produkčného klienta. Neodosielajú sa žiadne požiadavky do MiniMax ani Azure. Živé volania modelu vyžadujú vaše
vlastné poverenia a offline testovacia súprava ich funkčnosť neoveruje.

## Licencia

Podrobnosti nájdete v [licencii](../../../../../../LICENSE) úložiska.

## Overte si, čo ste sa naučili

Dokazuje offline test, že vaše poverenia poskytovateľa fungujú? Nie. Živé volania
vyžadujú vaše vlastné poverenia a dostupné nasadenie.

## Zhrnutie

Klient pripája model k nástrojom kalkulačky, ktoré poskytuje server MCP.

## Čo ďalej

Pokračujte témou [použitie servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->