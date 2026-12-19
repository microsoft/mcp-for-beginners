# Klient LLM kalkulačky

> [!NOTE]
> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Používá LangChain4j 1.24.1 a Spring Boot 4.1.2. Klient výslovně vybírá
> `2026-07-28`, takže nikdy tiše nepřejde na starší navazování spojení.
> Spusťte server z kapitoly 1 se Spring AI 2.1.0 a jeho `MODERN` transportem.

Java aplikace, která ukazuje, jak pomocí LangChain4j připojit ke službě MCP (Model Context Protocol) kalkulačky prostřednictvím API MiniMax kompatibilního s OpenAI.
LLM je velký jazykový model. Definice nástroje modelu říká, které
operace jsou k dispozici a jaké argumenty přijímají.

## Co se naučíte

Připojit model k serveru kalkulačky a prohlédnout si jeho odpovědi.

## Požadavky

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (nebo použijte přiložený Maven wrapper)
- Klíč API MiniMax
- Server [kalkulačky](../../../01-first-server/solution/java/README.md)
  spuštěný na adrese `http://127.0.0.1:8080/mcp`

Příkazy spouštějte z tohoto adresáře. Požadavky poskytovateli mohou být zpoplatněny.
Ukázkové dotazy a definice nástrojů se odesílají do MiniMax; pokud je změníte, používejte
necitelné ukázkové údaje.

U každého volání nástroje navrženého modelem zkontrolujte zobrazený název a argumenty.
Zadejte `y` pro schválení; jakákoli jiná odpověď nebo spuštění bez interaktivní
konzole volání zamítne. Schválení neznamená, že je nástroj bezpečný.

## Získání klíče API

Tato aplikace používá API MiniMax kompatibilní s OpenAI. Klíč a koncový bod získáte podle následujících kroků:

### 1. Vyberte koncový bod
1. Použijte `https://api.minimax.io/v1` pro globální koncový bod
2. Použijte `https://api.minimaxi.com/v1` pro koncový bod v Číně

### 2. Vytvořte klíč API
1. Vytvořte klíč API MiniMax ve svém účtu MiniMax
2. Uložte klíč na bezpečné místo

### 3. Nastavte proměnné prostředí

#### V systému Windows (Příkazový řádek):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### V systému Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### V systému macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Nastavení a instalace

1. **Naklonujte projekt nebo přejděte do jeho adresáře**

2. **Nainstalujte závislosti**:
   ```cmd
   mvnw clean install
   ```
   V systému macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Nebo pokud máte Maven nainstalovaný globálně:
   ```cmd
   mvn clean install
   ```

3. **Nastavte proměnné prostředí** (viz výše část „Získání klíče API“)

4. **Spusťte službu MCP Calculator**:
   Než spustíte klienta, spusťte propojený server kalkulačky. Jeho koncový bod Streamable HTTP
   je `http://127.0.0.1:8080/mcp`.

## Spuštění aplikace

V systému Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

V systému macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Co aplikace dělá

Aplikace ukazuje tři hlavní způsoby interakce se službou kalkulačky:

1. **Sčítání**: Vypočítá součet čísel 24.5 a 17.3
2. **Druhá odmocnina**: Vypočítá druhou odmocninu ze 144
3. **Nápověda**: Zobrazí dostupné funkce kalkulačky

## Očekávaný výstup

Při úspěšném spuštění by se měl zobrazit výstup podobný tomuto:
Formulace modelu a výběr nástrojů se mohou lišit.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Řešení problémů

### Časté problémy

1. **"OPENAI_API_KEY proměnná prostředí není nastavena"**
   - Nastavte `OPENAI_API_KEY` ve stejném terminálu, ve kterém aplikaci spouštíte.
   - Pokud otevřete nový terminál, před spuštěním aplikace proměnnou nastavte znovu.

2. **Připojení k `127.0.0.1:8080`**
   - Zkontrolujte, zda služba MCP kalkulačky běží na portu 8080
   - Ověřte, zda port 8080 nepoužívá jiná služba

3. **"Ověření neproběhlo úspěšně"**
   - Ověřte, zda je váš klíč API platný
   - Zkontrolujte, zda `OPENAI_BASE_URL` odpovídá koncovému bodu, který chcete používat

4. **Chyby sestavení Maven**
   - Ujistěte se, že používáte Java 25 LTS: `java -version`
   - Zkuste vyčistit sestavení: `mvnw clean`

### Ladění

Chcete-li zapnout protokolování ladění, přidejte při spuštění následující argument JVM:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Protokoly mohou obsahovat data požadavků; používejte necitlivé ukázkové údaje a před sdílením je
zkontrolujte.

## Konfigurace

Aplikace je nakonfigurována tak, aby:

- ve výchozím nastavení používala `MiniMax-M3.1-Flash` ; nastavte `MINIMAX_MODEL_ID=MiniMax-M3` pro
  jiný aktuální model
- zachovala výslovně nakonfigurované starší nebo vlastní hodnoty `MINIMAX_MODEL_ID` ;
  dostupnost závisí na vašem koncovém bodu
- připojila se k `OPENAI_BASE_URL` pokud je nastaveno; jinak použila `https://api.minimaxi.com/v1` když `MINIMAX_REGION=cn_zh`, nebo `https://api.minimax.io/v1` ve výchozím nastavení
- Připojit se ke službě MCP na adrese `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Používat pro požadavky časový limit 60 sekund

## Závislosti

Hlavní závislosti použité v tomto projektu:
- **LangChain4j**: Pro integraci AI a správu nástrojů
- **LangChain4j MCP**: Pro podporu protokolu Model Context Protocol
- **LangChain4j OpenAI official**: Pro integraci s API MiniMax kompatibilním s OpenAI
- **Spring Boot**: Pro aplikační framework a vkládání závislostí

## Testování bez cloudových přihlašovacích údajů

Spusťte `mvn clean verify` a proveďte testy požadavků modelu s místními napodobeninami,
a také test s MCP fixture používajícím aktuální protokol, který ověřuje továrnu
produkčního klienta. Neodesílají se žádné požadavky do MiniMax ani Azure. Živá volání modelu vyžadují vaše
vlastní přihlašovací údaje a offline sada testů je neověřuje.

## Licence

Podrobnosti najdete v [licenci](../../../../../../LICENSE) repozitáře.

## Ověřte si znalosti

Dokazuje offline test, že vaše přihlašovací údaje poskytovatele fungují? Ne. Živá volání
vyžadují vaše vlastní přihlašovací údaje a dostupné nasazení.

## Shrnutí

Klient připojuje model k nástrojům kalkulačky zpřístupněným serverem MCP.

## Co dál

Pokračujte částí [o použití serveru ve VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->