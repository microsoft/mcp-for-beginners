# Spuštění tohoto ukázkového příkladu

Tato lekce cílí na specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Spusťte klienta .NET, který připojí model k místnímu serveru kalkulačky.

## Co se naučíte

Převedete nástroje MCP na definice nástrojů modelu a spustíte vybraný nástroj.

## Požadavky

> [!NOTE]
> Nasaďte aktivní model, například `gpt-5.1` v Microsoft Foundry, a nakonfigurujte
> jeho koncový bod, klíč API a název nasazení.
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

Použijte [SDK .NET 10 verze 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (modul runtime 10.0.15).
Naklonujte celý repozitář a příkazy spouštějte z tohoto adresáře. Požadavky poskytovatele
mohou být zpoplatněny. Pevně nastavený aritmetický pokyn a definice nástrojů
se odesílají poskytovateli modelu; pokud je změníte, používejte necitlivé příklady.
Argumenty volání nástrojů se vypisují, proto výstup před sdílením zkontrolujte.

Klient MCP pevně určuje verzi protokolu `2026-07-28` aby zjišťování a metadata jednotlivých požadavků bez upozornění nepřešla na starší navázání spojení. Klient OpenAI volá model přímo; tento ukázkový příklad nepoužívá vzorkování MCP iniciované serverem.

## Sestavení serveru

Klient spouští zkompilovaný server .NET z `02-client/solution/server`, proto jej nejprve sestavte:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalace knihoven

```sh
dotnet restore
```

Tím se nainstaluje klient .NET pro OpenAI a sada SDK Model Context Protocol.

## Spuštění

```sh
dotnet run
```

U modelu, který vybere `add` nástroj, zkontrolujte jeho název a argumenty a
zadejte `y` pro schválení. Zamítnutí nebo neinteraktivní vstup způsobí bezpečné ukončení. Výstup
může vypadat podobně jako následující; výběr i odpověď modelu se mohou lišit.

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

Klient vypíše nástroje serveru, poskytne jejich definice modelu
a vypíše výsledek, když model vybere nástroj. Tento ukázkový příklad neodesílá
výsledek nástroje zpět modelu, aby vytvořil další odpověď.

## Testování bez cloudových přihlašovacích údajů

V úplné kopii repozitáře postupujte podle pokynů [k testování .NET](../../../tests/dotnet/README.md). Sada testů spustí místní koncový bod simulující model, zkontroluje vygenerovanou definici nástroje a ověří, že neinteraktivní volání nástroje bude odmítnuto. Neprovádí žádná cloudová volání a nevyžaduje přihlašovací údaje.

Spuštění v Microsoft Foundry vyžaduje přihlašovací údaje a aktivní nasazení.
Simulace neověřuje autorizaci ke cloudu ani dostupnost modelu.

## Řešení potíží

Pokud klient nedokáže spustit server, ověřte, že `dotnet build` bylo dokončeno v
adresáři serveru. V případě chyb poskytovatele zkontrolujte koncový bod, název nasazení
a klíč API ve stejném terminálu; klíč nesdílejte.

## Ověřte si porozumění

Ověřuje offline simulace přístup k vašemu cloudovému nasazení? Ne. Testuje
klienta a server MCP bez cloudového požadavku.

## Shrnutí

Klient předává definice nástrojů MCP modelu a volá server.

## Další kroky

Pokračujte tématem [s využitím serveru ve VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->