# Klient LLM pre kalkulačku

> [!NOTE]
> Táto lekcia je určená pre [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Používa LangChain4j 1.24.1 a Spring Boot 4.1.2. Klient explicitne vyberá
> `2026-07-28`, takže nikdy potichu neprejde na zastaraný handshake.
> Spustite server kapitoly 1 so Spring AI 2.1.0 `MODERN` transportom.

Java aplikácia, ktorá ukazuje, ako pomocou LangChain4j pripojiť k MCP (Model Context Protocol) službe kalkulačky cez API kompatibilné s OpenAI od MiniMax.
LLM je veľký jazykový model. Definícia nástroja informuje model o tom, ktoré
operácie sú dostupné a aké argumenty prijímajú.

## Čo sa naučíte

Pripojiť model k serveru kalkulačky a preskúmať jeho odpovede.

## Predpoklady

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (alebo použite pribalený Maven wrapper)
- Kľúč API MiniMax
- Server [kalkulačky](../../../01-first-server/solution/java/README.md)
  spustený na adrese `http://127.0.0.1:8080/mcp`

Spúšťajte príkazy z tohto adresára. Požiadavky poskytovateľovi môžu byť spoplatnené.
Príklady výziev a definície nástrojov sa odosielajú do MiniMax; ak ich upravíte, použite
nedôverné príklady.

Pri každom volaní nástroja navrhnutom modelom skontrolujte zobrazený názov a argumenty.
Zadajte `y` na schválenie; akákoľvek iná odpoveď alebo spustenie bez interaktívnej
konzoly volanie zamietne. Schválenie neznamená, že je nástroj bezpečný.

## Získanie kľúča API

Táto aplikácia používa API kompatibilné s OpenAI od MiniMax. Kľúč a koncový bod získate takto:

### 1. Vyberte koncový bod
1. Použite `https://api.minimax.io/v1` pre globálny koncový bod
2. Použite `https://api.minimaxi.com/v1` pre koncový bod v Číne

### 2. Vytvorte kľúč API
1. Vytvorte kľúč API MiniMax vo svojom účte MiniMax
2. Kľúč uchovávajte na bezpečnom mieste

### 3. Nastavte premenné prostredia

#### Vo Windows (Príkazový riadok):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Vo Windows (PowerShell):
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

3. **Nastavte premenné prostredia** (pozrite časť „Získanie kľúča API“ vyššie)

4. **Spustite službu kalkulačky MCP**:
   Pred klientom spustite prepojený server kalkulačky. Jeho Streamable HTTP
   koncový bod je `http://127.0.0.1:8080/mcp`.

## Spustenie aplikácie

Vo Windows:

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

Aplikácia demonštruje tri hlavné interakcie so službou kalkulačky:

1. **Sčítanie**: Vypočíta súčet čísel 24.5 a 17.3
2. **Druhá odmocnina**: Vypočíta druhú odmocninu zo 144
3. **Pomoc**: Zobrazí dostupné funkcie kalkulačky

## Očakávaný výstup

Pri úspešnom spustení by sa mal zobraziť výstup podobný tomuto:
Formulácia modelu a výber nástrojov sa môžu líšiť.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Riešenie problémov

### Bežné problémy

1. **"OPENAI_API_KEY premenná prostredia nie je nastavená"**
   - Nastavte `OPENAI_API_KEY` v tom istom termináli, v ktorom spúšťate aplikáciu.
   - Ak otvoríte nový terminál, nastavte ju znova pred spustením aplikácie.

2. **Spojenie odmietnuté s `127.0.0.1:8080`**
   - Skontrolujte, či služba kalkulačky MCP beží na porte 8080
   - Skontrolujte, či port 8080 nepoužíva iná služba

3. **"Overenie zlyhalo"**
   - Overte, či je váš kľúč API platný
   - Skontrolujte, či `OPENAI_BASE_URL` zodpovedá koncovému bodu, ktorý ste chceli použiť

4. **Chyby zostavenia Maven**
   - Uistite sa, že používate Java 25 LTS: `java -version`
   - Skúste vyčistiť zostavenie: `mvnw clean`

### Ladenie

Ak chcete zapnúť ladenie, pri spustení pridajte nasledujúci argument JVM:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Protokoly môžu obsahovať údaje požiadaviek; používajte nedôverné príklady a pred
zdieľaním ich skontrolujte.

## Konfigurácia

Aplikácia je nakonfigurovaná tak, aby:

- Používala `MiniMax-M3.1-Flash` predvolene; nastavte `MINIMAX_MODEL_ID=MiniMax-M3` pre
  iný aktuálny model
- Zachovávala explicitne nakonfigurované staršie alebo vlastné `MINIMAX_MODEL_ID` hodnoty;
  dostupnosť závisí od vášho koncového bodu
- Pripájala sa k `OPENAI_BASE_URL` ak je nastavená; inak používala `https://api.minimaxi.com/v1` keď `MINIMAX_REGION=cn_zh`, alebo `https://api.minimax.io/v1` predvolene
- Pripájala sa k službe MCP na adrese `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Používala 60-sekundový časový limit pre požiadavky

## Závislosti

Kľúčové závislosti použité v tomto projekte:
- **LangChain4j**: Na integráciu umelej inteligencie a správu nástrojov
- **LangChain4j MCP**: Na podporu Model Context Protocol
- **LangChain4j OpenAI official**: Na integráciu API kompatibilného s OpenAI od MiniMax
- **Spring Boot**: Pre aplikačný framework a vkladanie závislostí

## Testovanie bez cloudových prihlasovacích údajov

Spustite `mvn clean verify` na vykonanie testov požiadaviek modelu s lokálnymi napodobeninami,
a tiež testovacieho prípravku MCP s aktuálnym protokolom, ktorý preveruje továrenskú
metódu produkčného klienta. Neposielajú sa požiadavky do MiniMax ani Azure. Živé volania modelu vyžadujú vaše
vlastné prihlasovacie údaje a offline sada testov ich funkčnosť nepotvrdzuje.

## Licencia

Pozrite si [licenciu](../../../../../../LICENSE) úložiska, kde nájdete podrobnosti.

## Overte si porozumenie

Potvrdzuje offline test, že prihlasovacie údaje poskytovateľa fungujú? Nie. Živé volania
vyžadujú vaše vlastné prihlasovacie údaje a dostupné nasadenie.

## Zhrnutie

Klient pripája model k nástrojom kalkulačky sprístupneným serverom MCP.

## Čo ďalej

Pokračujte témou [použitím servera vo VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->