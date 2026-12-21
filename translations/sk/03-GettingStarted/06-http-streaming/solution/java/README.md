# Streamovanie priebehu výpočtu MCP cez HTTP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite server a klienta v jazyku Java, ktoré streamujú priebeh výpočtu cez HTTP.

## Predpoklady

Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 a MCP Java SDK 2.2.0.
Najprv si prečítajte [lekciu Streamable HTTP](../../README.md) .

## Čo sa naučíte

- Sprístupnite aritmetiku ako skutočný nástroj MCP cez Streamable HTTP.
- Odosielajte oznámenia o priebehu ešte pred dokončením výpočtu.
- Pomocou oficiálneho SDK prijímajte streamovaný priebeh a konečný výsledok.
- Pri neplatných operáciách vracajte explicitné chyby nástroja.

**Poznámka k zastaranému riešeniu:** Predchádzajúca provizórna `GET /calculate` ukážka SSE bola
nahradená `POST /mcp`. SSE naďalej rámcuje streamovanú odpoveď POST; nejde o samostatný zastaraný prenos ani o obnoviteľné spojenie GET.
Nejde o samostatný zastaraný prenos ani o obnoviteľné spojenie GET.

## Nastavenie

V `calculator-server` priečinku:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Server sa naviaže na `127.0.0.1:8080` a povoľuje iba hlavičky Host a Origin zo spätnej slučky
hlavičky. Nevyžaduje reláciu ani inicializačné podanie ruky.
Tento miestny príklad nemá autentifikáciu; nevystavujte ho verejne.

V inom termináli z `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

V systémoch macOS a Linux použite `/` v cestách k súborom JAR.

## Ako funguje streamovanie

`CalculatorController.calculate` je `@McpTool` metóda. Jej
`McpSyncNotifier` parameter informuje Spring AI, že má streamovať odpoveď.
`notifier.progress` odosiela oznámenia o priebehu ešte predtým, než nástroj vráti
konečný výsledok MCP. SDK sa postará o rámcovanie HTTP a metadáta požiadavky.

Klient zistí informácie o serveri a zavolá:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Uvidíte `Calculating: 7.0 mul 5.0`, `Calculation complete`a konečný
výsledok nástroja obsahujúci `35.0`. Každý výsledok obsahuje `resultType`.

## Operácie a chyby

Nástroj `calculate` vyžaduje číselný `a`číselný `b`a `op` reťazec:
`add`, `sub`, `mul`, alebo `div`. Delenie nulou a neznáme operácie spôsobia
chyby nástroja namiesto úspešného `NaN`.

## Testy

`mvn clean verify` v serveri spustí náhodný miestny port a spustí klienta
oficiálneho SDK. Overuje zisťovanie informácií o serveri, zoznam nástrojov, všetky štyri operácie,
zoradené udalosti priebehu, chybové prípady a prázdne zoznamy prostriedkov/a výziev.
Nie sú potrebné žiadne prihlasovacie údaje ani externé služby.

Keď server beží, skontrolujte nástroj z príkazového riadka:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Explicitne určená éra protokolu zabraňuje použitiu staršieho predvoleného nastavenia Inspectora pre provizórne
ciele. Obsah konečného výsledku nástroja je `35.0`.

Klient používa `127.0.0.1:8080` ako pevný koncový bod. Ak je port 8080
obsadený, zastavte inú službu, ak ju vlastníte, a potom spustite server. Zastavte
aplikácie stlačením Ctrl+C v termináloch, v ktorých sú spustené.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server beží na
`127.0.0.1:8080`. Ak príkazy Maven nefungujú, nainštalujte Maven 3.9.16 a
skontrolujte, či je v ceste.

## Overte si svoje znalosti

Kedy klient prijíma oznámenia o priebehu? Počas požiadavky,
pred konečným výsledkom nástroja.

## Zhrnutie

Server streamuje oznámenia o priebehu ešte pred vrátením výsledku nástroja.

## Čo ďalej

Pokračujte lekciou [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->