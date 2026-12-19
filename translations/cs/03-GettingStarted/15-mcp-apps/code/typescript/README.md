# Spusťte ukázkovou aplikaci MCP Apps

Tato lekce je zaměřena na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte místní server MCP, který poskytuje interaktivní rozhraní aplikací kompatibilnímu
hostiteli.

## Co se naučíte

Spusťte server, připojte hostitele a prohlédněte si výsledek nástroje a jeho rozhraní.

## Požadavky

Dokončete [lekci MCP Apps](../../README.md), použijte Node.js 26.14.0 LTS a
začněte s úplným klonem repozitáře. Budete potřebovat VS Code s Copilotem nebo
přiloženého základního hostitele a prohlížeč.

## Instalace

1. Přejděte do *my-app* složky
1. Spusťte `npm ci` a nainstalujte uzamčené závislosti frontendu a backendu.

Před spuštěním serveru sestavte deklarace backendu a uživatelské rozhraní frontendu:

```sh
npm run build
```

Sestavení provede kontrolu typů backendu a zapíše balíček UI do `dist/mcp-app.html`.
Vygenerovaný výstup se neukládá do repozitáře. Spusťte `npm test` k opětovnému sestavení a vyzkoušení
serveru bez hostitele s podporou UI.

## Spuštění backendu

`npm start` spustí dva procesy: Vite při změnách znovu sestavuje UI aplikace (`mcp-app.html`)
a `tsx` spustí server (`main.ts`). Skript funguje také v
systému Windows.

Tato aplikace má dvě části: backend a hostitelskou část.

Spusťte backend příkazem:

```sh
npm start
```

Tím se spustí backend na adrese `http://127.0.0.1:3001/mcp`. Zpřístupňuje `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`a aplikaci
s názvem nástroje `ping` ((nikoli odstraněnou metodu ping protokolu)). Všechny kromě `ping`
odkazují na prostředek uživatelského rozhraní (`ui://...`) , který hostitel vykreslí.

Ukázka je dostupná pouze přes loopback a povoluje původy prohlížeče `http://127.0.0.1:8080`
a `http://localhost:8080`. Nezpřístupňujte přesměrovaný port veřejně. Vzdálené
nasazení vyžaduje explicitní důvěryhodná nastavení Host/a Origin, HTTPS a
ověřování; nasazení není součástí tohoto místního cvičení.

## Možnost 1: Otestujte aplikaci ve Visual Studio Code

Když backend běží, vyberte **Copilot** jako cíl relace VS Code.
Spusťte **MCP: Add Server**, vyberte **HTTP**, a zadejte
`http://127.0.0.1:3001/mcp`. Pojmenujte server, zvolte **Global** >
**Copilot Global**, a projděte případné výzvy k potvrzení důvěry.

Požádejte Copilota, aby použil nástroj `get-faq` serveru a prohlédněte si výsledek nástroje.
Hostitel s podporou MCP Apps může vykreslit související rozhraní, jako v této
dřívější ukázce ve VS Code:

![Rozhraní FAQ zobrazující odpověď ohledně záruky a pole pro zadání dotazu.](../../../../../../translated_images/cs/vscode-ui.f2771dcfce25ca0f.webp)

## Možnost 2: Otestujte aplikaci s hostitelem

Tato lekce obsahuje kopii základního hostitele z
<https://github.com/modelcontextprotocol/ext-apps> v
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Instaluje se a sestavuje samostatně, takže nemusíte klonovat nadřazené
úložiště. Toto úložiště obsahuje další hostitele, pokud chcete vyzkoušet jiné.

Nechte backend z předchozího kroku spuštěný a v samostatném terminálu:

1. Přejděte do *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Nainstalujte závislosti:

    ```sh
    npm ci
    ```

1. Sestavte a spusťte hostitele:

    ```sh
    npm start
    ```

    Hostitel bude dostupný na adrese `http://localhost:8080` (a jeho sandbox na portu
    8081). Otevřete jej v prohlížeči; připojí se k backendu na adrese
    `http://127.0.0.1:3001/mcp`. Hostitel zobrazuje výběr serveru a nástroje:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/cs/mcp-app.50dd20a779bea32f.webp)

Přiložený hostitel připíná `2026-07-28` a neopakuje požadavek pomocí staršího přenosu SSE
. Použijte Node.js 26.14.0 LTS a hostitele MCP Apps, který podporuje tuto
revizi protokolu.

## Vyzkoušejte aplikaci

Vyzkoušejte aplikaci takto:

- Vyberte **Call Tool** tlačítko s vybraným `get-time` . Vrácená
  časová značka se může lišit:

    ![Výsledek nástroje zobrazující časovou značku a indikátor načítání rozhraní.](../../../../../../translated_images/cs/tool-result.cfec4814ce8e0146.webp)

Před pokračováním zkontrolujte výsledek nástroje a vykreslené rozhraní.

## Řešení problémů

Pokud se hostitel nemůže připojit, zkontrolujte, zda backend stále běží na adrese
`http://127.0.0.1:3001/mcp`. Pokud se rozhraní nezobrazí, ověřte, že
váš hostitel podporuje MCP Apps, a zkontrolujte výsledek nástroje.

## Ověřte své porozumění

Poskytuje místní ukázková aplikace ověřování pro produkční prostředí? Ne. Je navázaná na
loopback a před vzdáleným nasazením potřebuje další ochranná opatření.

## Shrnutí

Hostitel MCP Apps může vykreslit prostředek UI přiřazený k nástroji.

## Co dál

Prohlédněte si [základního hostitele](../../ext-apps/examples/basic-host/README.md) a zjistěte,
jak vykresluje rozhraní aplikací.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->