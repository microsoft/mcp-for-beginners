# Spustenie tejto ukážky

Táto lekcia je určená pre [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Spustite klienta .NET, ktorý pripája model k lokálnemu serveru kalkulačky.

## Čo sa naučíte

Previesť nástroje MCP na definície nástrojov pre model a spustiť vybraný nástroj.

## Predpoklady

> [!NOTE]
> Nasaďte aktívny model, napríklad `gpt-5.1` v Microsoft Foundry a nakonfigurujte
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

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Použite úplný klon repozitára a spúšťajte príkazy z tohto adresára. Požiadavky poskytovateľa
môžu byť spoplatnené. Pevná aritmetická výzva a definície nástrojov
sa odosielajú poskytovateľovi modelu; ak ich zmeníte, používajte príklady bez citlivých údajov.
Argumenty volaní nástrojov sa vypisujú, preto pred zdieľaním skontrolujte výstup.

Klient MCP pripína verziu protokolu `2026-07-28` aby zisťovanie nástrojov a metadáta jednotlivých požiadaviek potichu neprešli späť na staršie nadviazanie spojenia. Klient OpenAI volá model priamo; táto ukážka nepoužíva vzorkovanie MCP iniciované serverom.

## Zostavenie servera

Klient spúšťa skompilovaný server .NET z `02-client/solution/server`, preto ho najprv zostavte:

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

## Spustenie

```sh
dotnet run
```

Pri použití modelu, ktorý vyberie `add` skontrolujte jeho názov a argumenty a
zadajte `y` na schválenie. Zamietnutie alebo neinteraktívny vstup spôsobí bezpečné zlyhanie. Výstup
môže vyzerať podobne ako nasledujúci; výber a odpoveď modelu sa môžu líšiť.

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
a vypíše výsledok, keď model vyberie nástroj. Táto ukážka neposiela
výsledok nástroja späť modelu, aby vygeneroval ďalšiu odpoveď.

## Testovanie bez cloudových prihlasovacích údajov

V úplnom klone repozitára postupujte podľa [pokynov na testovanie .NET](../../../tests/dotnet/README.md). Testovacia súprava spustí lokálny mock koncový bod modelu, skontroluje vygenerovanú definíciu nástroja a overí, že neinteraktívne volanie nástroja sa odmietne. Nevykonáva žiadne cloudové volania a nevyžaduje prihlasovacie údaje.

Spustenie v Microsoft Foundry naživo vyžaduje prihlasovacie údaje a aktívne nasadenie.
Mock neoveruje cloudovú autorizáciu ani dostupnosť modelu.

## Riešenie problémov

Ak klient nedokáže spustiť server, skontrolujte, či sa `dotnet build` dokončilo v
adresári servera. V prípade chýb poskytovateľa skontrolujte koncový bod, názov nasadenia
a kľúč API v tom istom termináli; kľúč nezdieľajte.

## Overte si, čo ste sa naučili

Overuje offline mock prístup k vášmu cloudovému nasadeniu? Nie. Testuje
klienta a server MCP bez odoslania cloudovej požiadavky.

## Zhrnutie

Klient poskytuje modelu definície nástrojov MCP a volá server.

## Čo ďalej

Pokračujte ďalej [použitím servera vo VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->