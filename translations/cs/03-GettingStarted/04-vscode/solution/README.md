# Příklad konfigurace VS Code

Tato lekce se řídí [specifikací MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nakonfigurujte místní server pro Copilot ve VS Code a poté porovnejte zastaralý
formát konfigurace spravovaný editorem.

## Co se naučíte

Přidat server stdio a ověřit výsledek volání nástroje.

## Požadavky

Používejte VS Code s Copilotem a [první server v TypeScriptu](../../01-first-server/solution/typescript/README.md)
vytvořený v úplném klonu repozitáře.

## Aktuální nastavení Copilotu

Sestavte [první server v TypeScriptu](../../01-first-server/solution/typescript/README.md).
V relaci Copilotu spusťte **MCP: Add Server**, vyberte **Command (stdio)**,
a zadejte `node` a poté absolutní cestu k sestavenému `build/index.js`.
Pojmenujte ho `hello-mcp` a zvolte **Global** > **Copilot Global**. Požádejte Copilot
aby použil svůj `add` nástroj a ověřte výsledek. Úplný postup najdete v [lekci](../README.md)
s kompletním postupem.

## Příklad zastaralé konfigurace

Níže uvedená konfigurace je starší příklad spravovaný editorem pro zastaralý
Local harness. Způsobilé položky lze předávat Copilotu, ale
místní výzvu ke vstupu specifickou pro příklad .NET předávat nelze. Viz
[referenční příručka ke konfiguraci](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
než ji znovu použijete.

### Zastaralý soubor mcp.json spravovaný editorem

Tento soubor slouží jako reference, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Zkopírujte ho do `.vscode` složky v pracovním prostoru, který otevřete ve VS Code.

Podle potřeby změňte položku serveru tak, aby odkazovala na váš server, včetně úplného příkazu pro jeho spuštění. Použijte absolutní cestu nebo `${workspaceFolder}`: relativní cestu, například `build/index.js` funguje pouze tehdy, když je otevřený pracovní prostor přímo složkou serveru.

V uvedeném příkladovém souboru vypadá položka serveru takto. Předpokládá se, že jste jako pracovní prostor otevřeli tento repozitář a spouštíte server TypeScriptu ze složky [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), proto tento server nejprve sestavte:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Možná budete muset zadat kořenovou složku repozitáře GitHub, kterou lze získat příkazem, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Položka node.js odpovídá spuštění `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Položka .NET funguje také s `${workspaceFolder}` namísto `${input:repository-root}` když jste jako pracovní prostor otevřeli repozitář.

- Upravte tuto položku serveru podle umístění souboru serveru nebo podle toho, co je potřeba ke spuštění serveru s ohledem na zvolený běhový modul a umístění serveru.

## Používání funkcí zastaralého serveru

- Klikněte na ikonu `play` poté, co přidáte *mcp.json* do složky *.vscode* ,

    Všimněte si, že se změní ikona nástrojů a zvýší se počet dostupných nástrojů. Ikona nástrojů se nachází přímo nad polem chatu v GitHub Copilotu.

## Spuštění nástroje ve starším rozhraní

- Do okna chatu napište výzvu odpovídající popisu nástroje. Chcete-li například spustit nástroj `add` zadejte něco jako „přičti 3 k 20“.

    Nad textovým polem chatu by se měl zobrazit nástroj, který můžete vybrat ke spuštění, jako na tomto obrázku:

    ![Starší rozhraní chatu žádající o schválení spuštění nástroje add.](../../../../../translated_images/cs/vscode-agent.d5a0e0b897331060.webp)

    Po výběru nástroje by se měl zobrazit číselný výsledek „23“, pokud jste zadali výzvu, jakou jsme zmínili výše.

## Řešení potíží

Pokud Copilot nemůže spustit server, ověřte, že byl server sestaven a že
nakonfigurovaná absolutní cesta odkazuje na `build/index.js`.

## Ověřte své znalosti

Na co odkazuje `${workspaceFolder}` v příkladu konfigurace spravované editorem? Je to
složka, kterou jste otevřeli ve VS Code, takže cesta k serveru musí být relativní k této
složce. Nativní konfigurace Copilotu používá jiný formát.

## Shrnutí

Aktuální nastavení Copilotu a zastaralá konfigurace spravovaná editorem používají různé
formáty pro registraci serveru.

## Co dál

Pokračujte s přenosem [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->