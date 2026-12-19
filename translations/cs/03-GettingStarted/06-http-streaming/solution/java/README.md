# Streamování průběhu výpočtu MCP přes HTTP

Tato lekce odpovídá specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte server a klienta v Javě, které streamují průběh výpočtu přes HTTP.

## Požadavky

Použijte Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 a MCP Java SDK 2.2.0.
Nejprve si projděte [lekci o Streamable HTTP](../../README.md) .

## Co se naučíte

- Zpřístupnit aritmetiku jako skutečný nástroj MCP přes Streamable HTTP.
- Odesílat oznámení o průběhu ještě před dokončením výpočtu.
- Zpracovat streamovaný průběh a konečný výsledek pomocí oficiálního SDK.
- Vrátit explicitní chyby nástroje pro neplatné operace.

**Poznámka ke starší verzi:** Dřívější ad hoc `GET /calculate` demonstrace SSE byla
nahrazena `POST /mcp`. SSE stále rámuje streamovanou odpověď POST; nejde o
samostatný starší přenosový protokol ani o připojení GET s možností obnovení.

## Nastavení

V adresáři `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Server se naváže na `127.0.0.1:8080` a povoluje pouze hlavičky Host a Origin odkazující na místní počítač
. Nevyžaduje relaci ani inicializační handshake.
Tento místní příklad nemá ověřování; nezpřístupňujte ho veřejně.

V dalším terminálu z adresáře `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

V systémech macOS a Linux použijte `/` v cestách k souborům JAR.

## Jak funguje streamování

`CalculatorController.calculate` je `@McpTool` metoda. Její
`McpSyncNotifier` parametr říká Spring AI, aby streamovalo odpověď.
`notifier.progress` odesílá oznámení o průběhu předtím, než nástroj vrátí
konečný výsledek MCP. SDK se postará o rámování HTTP a metadata požadavku.

Klient vyhledá server a zavolá:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Uvidíte `Calculating: 7.0 mul 5.0`, `Calculation complete`a konečný
výsledek nástroje obsahující `35.0`. Každý výsledek obsahuje `resultType`.

## Operace a chyby

Nástroj `calculate` vyžaduje číselné `a`, číselné `b`a řetězcovou `op` :
`add`, `sub`, `mul`, nebo `div`. Dělení nulou a neznámé operace způsobí
chyby nástroje namísto úspěšného `NaN`.

## Testy

`mvn clean verify` v serveru spustí náhodný místní port a spustí klienta
oficiálního SDK. Kontroluje vyhledání serveru, seznam nástrojů, všechny čtyři operace,
seřazené události průběhu, chybové případy a prázdné seznamy prostředků/a výzev.
Nejsou potřeba žádné přihlašovací údaje ani externí služby.

Když server běží, zkontrolujte nástroj z příkazového řádku:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Explicitní určení verze protokolu zabrání použití staršího výchozího nastavení Inspectoru pro ad hoc
Cíle. Konečný obsah nástroje je `35.0`.

Klient používá `127.0.0.1:8080` jako pevný koncový bod. Pokud je port 8080
obsazený, zastavte jinou službu, pokud ji vlastníte, a pak spusťte server. Zastavte
aplikace pomocí Ctrl+C v příslušných terminálech.

## Řešení problémů

Pokud se klient nemůže připojit, zkontrolujte, zda server běží na
`127.0.0.1:8080`. Pokud příkazy Maven nejsou nalezeny, nainstalujte Maven 3.9.16 a
zkontrolujte, zda je dostupný v cestě.

## Ověřte si znalosti

Kdy klient obdrží oznámení o průběhu? Během požadavku,
před konečným výsledkem nástroje.

## Shrnutí

Server streamuje oznámení o průběhu před vrácením výsledku nástroje.

## Co dál

Pokračujte lekcí [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->