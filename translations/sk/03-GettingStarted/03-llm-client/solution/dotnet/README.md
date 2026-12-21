# Spustenie tejto ukážky

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite klienta .NET, ktorý pripája model k lokálnemu serveru kalkulačky.

## Čo sa naučíte

Previesť nástroje MCP na definície nástrojov modelu a spustiť vybraný nástroj.

## Požiadavky

> [!NOTE]
> Nasaďte aktívny model, napríklad `gpt-5.1` v Microsoft Foundry, a nakonfigurujte
> jeho koncový bod, kľúč API a názov nasadenia.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Použite súpravu SDK [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Použite úplný klon úložiska a príkazy spúšťajte z tohto adresára. Požiadavky poskytovateľa
môžu byť spoplatnené. Pevne daný aritmetický prompt a definície nástrojov
sa odosielajú poskytovateľovi modelu; ak ich zmeníte, používajte neobzvlášť citlivé príklady.
Argumenty volaní nástrojov sa vypisujú, preto výstup pred zdieľaním skontrolujte.

Klient MCP napevno nastavuje verziu protokolu `2026-07-28` aby sa zisťovanie nástrojov a metadáta jednotlivých požiadaviek potichu nevrátili k zastaranému nadviazaniu spojenia. Klient OpenAI volá model priamo; táto ukážka nepoužíva vzorkovanie MCP iniciované serverom.

## Zostavenie servera

Klient spúšťa skompilovaný server .NET z adresára `02-client/solution/server`, preto ho najskôr zostavte:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Inštalácia knižníc

```sh
dotnet restore
```

Týmto sa nainštaluje klient OpenAI .NET a súprava SDK Model Context Protocol.

## Spustite

```sh
dotnet run
```

Ak model vyberie `add` nástroj, skontrolujte jeho názov a argumenty a
zadajte `y` na schválenie. Zamietnutie alebo neinteraktívny vstup spôsobí bezpečné zlyhanie. Výstup
môže vyzerať takto; výber aj odpoveď modelu sa môžu líšiť.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klient vypíše nástroje servera, poskytne ich definície modelu
a vypíše výsledok, keď model vyberie nástroj. Táto ukážka neodosiela
výsledok nástroja späť modelu, aby vytvoril ďalšiu odpoveď.

## Testovanie bez cloudových poverení

V úplnom klone úložiska postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Testovacia súprava spustí lokálny koncový bod zástupného modelu, skontroluje vygenerovanú definíciu nástroja a overí, že neinteraktívne volanie nástroja sa odmietne. Neuskutočňuje žiadne volania cloudu a nevyžaduje poverenia.

Spustenie v Microsoft Foundry vyžaduje poverenia a aktívne nasadenie.
Zástupný model neoveruje autorizáciu v cloude ani dostupnosť modelu.

## Riešenie problémov

Ak klient nedokáže spustiť server, skontrolujte, či sa `dotnet build` dokončilo v
adresári servera. V prípade chýb poskytovateľa skontrolujte koncový bod, názov nasadenia
a kľúč API v tom istom termináli; kľúč nikomu neposielajte.

## Overte si, čo ste sa naučili

Overuje offline zástupný model prístup k vášmu cloudovému nasadeniu? Nie. Testuje
klienta a server MCP bez odoslania požiadavky do cloudu.

## Zhrnutie

Klient poskytuje modelu definície nástrojov MCP a volá server.

## Ďalší postup

Pokračujte témou [používania servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->