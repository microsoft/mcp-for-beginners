# Spuštění tohoto příkladu

Tato lekce odpovídá [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento klient používá velký jazykový model (LLM) od poskytovatele: vypíše
nástroje serveru MCP, předá je modelu a zavolá nástroj, který model vybere.

## Co se naučíte

Předat definice nástrojů MCP modelu a spustit jím vybraný nástroj.

## Předpoklady

Potřebujete [Node.js](https://nodejs.org/) 26.14.0 LTS a nasazení modelu v
Microsoft Foundry (Azure OpenAI). Použijte podporovanou verzi Node.js LTS.
Následující příkazy spouštějte z tohoto adresáře. Požadavky na poskytovatele mohou být zpoplatněny.

## -1- Instalace závislostí

```bash
npm ci
```

## -2- Konfigurace Microsoft Foundry

Pro offline kontrolu spusťte `npm test`. Sestaví se tím ukázka, simuluje koncový bod modelu na localhostu
a otestuje schválení i neinteraktivní zamítnutí. Tento test
neověřuje funkčnost nasazení v Microsoft Foundry.

Nasaďte aktivní model, například `gpt-5.1` v Microsoft Foundry, a poté nastavte:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

V PowerShellu nastavte stejné hodnoty takto:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Zástupné symboly nahraďte vlastními hodnotami. `AZURE_OPENAI_DEPLOYMENT` je
název nasazení, který se může lišit od názvu modelu. Neukládejte klíče do správy verzí.
Poskytovatel obdrží prompt a popisy nástrojů. Používejte necitlivé
příklady a prostudujte si zásady poskytovatele pro nakládání s daty.

## -3- Sestavení ukázky

```bash
npm run build
```

## -4- Spuštění klienta

```sh
npm run client
```

Klient spustí server (`build/index.js`) přes standardní vstup a
výstup (stdio) a po dokončení skončí. Měl by se zobrazit výsledek podobný tomuto:
Pokud model vybere nástroj, zkontrolujte jeho název a argumenty a zadejte `y` pro
jeho schválení. Při zamítnutí nebo neinteraktivním vstupu se akce bezpečně odmítne. Model může
odpovědět, aniž by vybral nástroj.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Tato ukázka vypíše výsledek nástroje, ale nepošle jej zpět
modelu, aby vytvořil závěrečnou odpověď. Protokoly obsahují argumenty nástrojů i výsledky, proto používejte
necitelné vstupy a před sdílením protokoly zkontrolujte.

## Řešení potíží

Pokud klient hlásí, že `AZURE_OPENAI_ENDPOINT` a
`AZURE_OPENAI_API_KEY` jsou povinné, nastavte obě hodnoty v terminálu, ve kterém spouštíte
klienta. Pokud se nasazení nedaří najít, zkontrolujte koncový bod a
`AZURE_OPENAI_DEPLOYMENT` porovnejte je s nasazením ve Foundry.

## Ověřte si své znalosti

Dokazuje offline test, že vaše nasazení ve Foundry funguje? Ne. Simuluje
koncový bod modelu a nekontroluje autorizaci v cloudu.

## Shrnutí

Model vybere nástroj a klient MCP jej spustí.

## Co dál

Pokračujte tématem [použití serveru ve VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->