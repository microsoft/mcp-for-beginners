# Dit voorbeeld uitvoeren

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

In dit voorbeeld wordt de officiële Rust-SDK gebruikt `rmcp` 3.12.1.

Voer een client uit die een model verbindt met een lokale calculatorsserver.

## Wat je leert

Een model een tool laten selecteren en het resultaat van de tool laten teruggeven als definitief antwoord.

## Vereisten

Gebruik Rust 1.100.1 (editie 2024); zie de [officiële installatiehandleiding](https://www.rust-lang.org/tools/install).
Gebruik een volledige kloon van de repository met daarin de naastgelegen Rust-server en een Microsoft
Foundry-modelimplementatie. Voer opdrachten vanuit deze map uit. Aanvragen bij de provider
kunnen kosten met zich meebrengen.
De vaste rekenprompt en de tooldefinities worden naar de provider gestuurd, net als
het resultaat van de tool wanneer het model een tool selecteert. Gebruik niet-gevoelige voorbeelden
als je de prompt wijzigt.

De client roept een geïmplementeerd Microsoft Foundry-model aan via het Azure OpenAI
v1-eindpunt.

> [!NOTE]
> De waarde die wordt doorgegeven als `model` is de naam van je Foundry-implementatie, niet noodzakelijkerwijs
> de naam van het onderliggende model.

## -0- Microsoft Foundry configureren

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Het voorbeeld bouwen

```bash
cargo build --locked
```

## -2- Het voorbeeld uitvoeren

```bash
cargo run --locked
```

De client start de calculator-MCP-server vanuit `01-first-server/solution/rust`
zelf (met `cargo run`), haalt de lijst met tools op en vraagt het geïmplementeerde model om
twee getallen op te tellen. Als het model `add`, toont de client ter goedkeuring de voorgestelde
naam en argumenten. Voer `y` in om uit te voeren
; elk ander antwoord, of uitvoeren zonder een interactieve terminal, weigert de
aanroep. Goedkeuring betekent niet dat een tool veilig is. Als de aanroep wordt goedgekeurd,
stuurt de client het resultaat terug naar het model en drukt het definitieve antwoord af. De formulering en het modelgedrag
kunnen variëren. De uitvoer kan er ongeveer zo uitzien:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

De MCP-verbinding gebruikt `server/discover` zonder initialisatiehandshake.
De SDK voegt bij elk verzoek versie- en clientmogelijkheden toe.

## -3- Testen zonder cloudreferenties

```bash
cargo test --locked
```

De test gebruikt een lokale mock van het modeleindpunt en de echte Rust-MCP-server.
Er wordt gecontroleerd dat een door het model geselecteerde tool wordt geweigerd als invoer niet interactief is.
De goedkeuringshelper wordt ook getest met goedgekeurde, afgewezen en lege antwoorden.
De test doet geen aanvraag bij Azure en vereist geen sleutel. Voor een live Foundry-
uitvoering heb je je eigen implementatie en referenties nodig.

## Wat je hebt geleerd

MCP-toolschema's omzetten in modelfunctiedefinities en toolresultaten teruggeven aan het model.

## Problemen oplossen

Als de server niet kan starten, controleer dan of de volledige kloon de naastgelegen Rust-
server bevat. Controleer bij providerfouten het eindpunt, de implementatie en de sleutel in dezelfde
terminal, zonder de sleutel te delen.

## Controleer of je het hebt begrepen

Neemt `cargo test` contact op met het cloudmodel? Nee. Er wordt een lokale modelmock gebruikt.

## Samenvatting

De client voert de door het model geselecteerde tool uit en geeft het resultaat terug aan het model.

## Volgende stappen

Ga verder met [waarbij een server in VS Code wordt gebruikt](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->