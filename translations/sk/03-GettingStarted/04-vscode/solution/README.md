# Príklad konfigurácie VS Code

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nakonfigurujte lokálny server pre Copilot vo VS Code a potom porovnajte starší
formát konfigurácie spravovaný editorom.

## Čo sa naučíte

Pridajte server stdio a skontrolujte výsledok volania nástroja.

## Predpoklady

Používajte VS Code s Copilotom a [prvý server v TypeScripte](../../01-first-server/solution/typescript/README.md)
zostavený v úplnej kópii repozitára.

## Aktuálne nastavenie Copilotu

Zostavte [prvý server v TypeScripte](../../01-first-server/solution/typescript/README.md).
V relácii Copilot spustite **MCP: Pridať server**, vyberte **Command (stdio)**,
a zadajte `node` a za ním absolútnu cestu k zostavenému `build/index.js`.
Pomenujte ho `hello-mcp` a vyberte **Global** > **Copilot Global**. Požiadajte Copilot
aby použil svoj `add` nástroj a skontrolujte výsledok volania. Pozrite si [lekciu](../README.md)
kde nájdete celý postup.

## Príklad staršej konfigurácie

Nižšie uvedená konfigurácia je starší príklad spravovaný editorom pre zastarané
prostredie Local. Podporované položky možno odovzdať Copilotu, ale
vstupnú výzvu špecifickú pre Local v príklade .NET nemožno. Pozrite si
[referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
skôr, ako ju znova použijete.

### Starší súbor mcp.json spravovaný editorom

Tu je súbor, ktorý môžete použiť ako referenciu, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Skopírujte ho do `.vscode` priečinka v pracovnom priestore, ktorý otvoríte vo VS Code.

Podľa potreby zmeňte položku servera tak, aby odkazovala na váš server, vrátane úplného príkazu na jeho spustenie. Použite absolútnu cestu alebo `${workspaceFolder}`: relatívnu cestu, napríklad `build/index.js` funguje iba vtedy, keď je otvorený pracovný priestor priečinkom samotného servera.

V uvedenom príkladovom súbore vyzerá položka servera takto. Predpokladá sa, že ste tento repozitár otvorili ako pracovný priestor a server TypeScript sa spúšťa z priečinka [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), preto najprv tento server zostavte:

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

Možno bude potrebné zadať koreňový priečinok repozitára GitHub, ktorý možno získať pomocou príkazu `git rev-parse --show-toplevel`.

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

Položka node.js zodpovedá spusteniu `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Položka .NET funguje aj s `${workspaceFolder}` namiesto `${input:repository-root}` keď ste repozitár otvorili ako pracovný priestor.

- Upravte túto položku servera podľa umiestnenia súboru servera alebo podľa toho, čo je potrebné na jeho spustenie, v závislosti od zvoleného prostredia a umiestnenia servera.

## Používanie funkcií staršieho servera

- Kliknite na `play` ikonu po pridaní *mcp.json* do priečinka *.vscode* ,

    Všimnite si, že ikona nástrojov sa zmení a zvýši sa počet dostupných nástrojov. Ikona nástrojov sa v GitHub Copilot nachádza hneď nad poľom na zadávanie správ.

## Spustenie nástroja v staršom rozhraní

- Do okna chatu zadajte výzvu, ktorá zodpovedá popisu nástroja. Ak chcete napríklad spustiť nástroj `add` zadajte niečo ako „pripočítaj 3 k 20“.

    Nad textovým poľom chatu by sa mal zobraziť nástroj, ktorý môžete vybrať a spustiť, ako na tomto obrázku:

    ![Staršie rozhranie chatu so žiadosťou o povolenie spustiť nástroj na sčítanie.](../../../../../translated_images/sk/vscode-agent.d5a0e0b897331060.webp)

    Po výbere nástroja by sa mal zobraziť číselný výsledok „23“, ak ste zadali výzvu podľa predchádzajúceho príkladu.

## Riešenie problémov

Ak Copilot nedokáže spustiť server, skontrolujte, či bol server zostavený a či
nakonfigurovaná absolútna cesta smeruje na `build/index.js`.

## Overte si, čo ste sa naučili

Na čo odkazuje `${workspaceFolder}` v príklade konfigurácie spravovanej editorom? Je to
priečinok, ktorý ste otvorili vo VS Code, takže cesta k serveru musí byť relatívna k tomuto
priečinku. Natívna konfigurácia Copilotu používa iný formát.

## Zhrnutie

Aktuálne nastavenie Copilotu a staršia konfigurácia spravovaná editorom používajú odlišné
formáty na registráciu servera.

## Čo ďalej

Pokračujte témou [prenos stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->