# Kör det här exemplet

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här exemplet använder det officiella Rust-SDK:t `rmcp` 3.12.1.

Kör en klient som kopplar en modell till en lokal kalkylatorserver.

## Det här får du lära dig

Låt en modell välja ett verktyg och returnera verktygsresultatet för ett slutligt svar.

## Förkunskaper

Använd Rust 1.100.1 (edition 2024); se [den officiella installationsguiden](https://www.rust-lang.org/tools/install).
Använd en fullständig klon av repot som innehåller den intilliggande Rust-servern och en Microsoft
Foundry-modelldistribution. Kör kommandon från den här katalogen. Anrop till leverantören
kan medföra avgifter.
Den fasta aritmetikprompten och verktygsdefinitionerna skickas till leverantören, liksom
verktygsresultatet när modellen väljer ett verktyg. Använd exempel som inte innehåller känslig information
om du ändrar prompten.

Klienten anropar en distribuerad Microsoft Foundry-modell via Azure OpenAI-
v1-slutpunkten.

> [!NOTE]
> Värdet som skickas som `model` är namnet på din Foundry-distribution, inte nödvändigtvis
> namnet på den underliggande modellen.

## -0- Konfigurera Microsoft Foundry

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

## -1- Bygg exemplet

```bash
cargo build --locked
```

## -2- Kör exemplet

```bash
cargo run --locked
```

Klienten startar kalkylatorns MCP-server från `01-first-server/solution/rust`
själv (med `cargo run`), hämtar dess verktygslista och ber den distribuerade modellen att
lägga till två tal. Om modellen väljer `add`visar klienten det föreslagna
namnet och argumenten för godkännande. Ange `y` för att köra
det; alla andra svar, eller körning utan en interaktiv terminal, nekar
anropet. Godkännande innebär inte att ett verktyg är säkert. Om anropet godkänns skickar klienten
tillbaka resultatet till modellen och skriver ut det slutliga svaret. Formuleringar och modellens
beteende kan variera. Utdata kan se ut ungefär så här:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP-anslutningen använder `server/discover` utan en initieringshandskakning.
SDK:t bifogar versions- och klientfunktioner till varje begäran.

## -3- Testa utan molnuppgifter

```bash
cargo test --locked
```

Testet använder en lokal modellmock av modellens slutpunkt och den riktiga Rust MCP-servern.
Det kontrollerar att ett verktyg som modellen valt nekas när indata inte är interaktiv.
Godkännandefunktionen testas också med godkända, avvisade och tomma svar.
Den anropar inte Azure och kräver ingen nyckel. En live-
körning med Foundry kräver en egen distribution och autentiseringsuppgifter.

## Det här har du lärt dig

Konvertera MCP-verktygsscheman till modellens funktionsdefinitioner och returnera verktygsresultat till modellen.

## Felsökning

Om servern inte kan starta kontrollerar du att den fullständiga klonen innehåller den intilliggande Rust-
servern. Kontrollera slutpunkten, distributionen och nyckeln i
samma terminal utan att dela nyckeln.

## Kontrollera dina kunskaper

Anropar `cargo test` molnmodellen? Nej. Den använder en lokal modellmock.

## Sammanfattning

Klienten kör verktyget som modellen valt och returnerar resultatet till modellen.

## Nästa steg

Fortsätt med [med en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->