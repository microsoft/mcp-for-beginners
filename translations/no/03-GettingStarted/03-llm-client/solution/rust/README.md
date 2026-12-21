# Kjør dette eksemplet

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksemplet bruker den offisielle Rust-SDK-en `rmcp` 3.12.1.

Kjør en klient som kobler en modell til en lokal kalkulators server.

## Dette lærer du

La en modell velge et verktøy, og returner verktøyresultatet for et endelig svar.

## Forutsetninger

Bruk Rust 1.100.1 (utgave 2024); se [den offisielle installasjonsveiledningen](https://www.rust-lang.org/tools/install).
Bruk en fullstendig klone av repositoriet som inneholder den tilhørende Rust-serveren og en Microsoft
Foundry-modellutrulling. Kjør kommandoene fra denne katalogen. Forespørsler til leverandøren
kan medføre kostnader.
Den faste aritmetiske forespørselen og verktøydefinisjonene sendes til leverandøren, og det samme
gjør verktøyresultatet når modellen velger et verktøy. Bruk eksempler uten sensitive data
hvis du endrer forespørselen.

Klienten kaller en utrullet Microsoft Foundry-modell via Azure OpenAI
v1-endepunktet.

> [!NOTE]
> Verdien som sendes som `model` er Foundry-utrullingsnavnet ditt, ikke nødvendigvis
> navnet på den underliggende modellen.

## -0- Konfigurer Microsoft Foundry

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

## -1- Bygg eksemplet

```bash
cargo build --locked
```

## -2- Kjør eksemplet

```bash
cargo run --locked
```

Klienten starter kalkulatorens MCP-server fra `01-first-server/solution/rust`
selv (med `cargo run`), henter verktøylisten og ber den utrullede modellen om å
legge sammen to tall. Hvis modellen velger `add`, viser klienten det foreslåtte
navnet og argumentene for godkjenning. Skriv inn `y` for å kjøre
det; alle andre svar, eller kjøring uten en interaktiv terminal, avviser
kallet. Godkjenning betyr ikke at et verktøy er trygt. Hvis kallet godkjennes, sender klienten
resultatet tilbake til modellen og skriver ut det endelige svaret. Formuleringene og modellens
atferd kan variere. Utdataene kan ligne på:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP-tilkoblingen bruker `server/discover` uten et initialiseringshåndtrykk.
SDK-en legger ved versjon og klientfunksjoner i hver forespørsel.

## -3- Test uten skylegitimasjon

```bash
cargo test --locked
```

Testen bruker en lokal modellering av modellendepunktet og den ekte Rust MCP-serveren.
Den kontrollerer at et verktøy valgt av modellen avvises når inndataene ikke er interaktive.
Godkjenningshjelperen testes også med godkjente, avviste og tomme svar.
Den kaller ikke Azure og krever ingen nøkkel. En live Foundry
-kjøring krever din egen utrulling og legitimasjon.

## Dette har du lært

Konverter MCP-verktøyskjemaer til funksjonsdefinisjoner for modellen, og returner verktøyresultater til modellen.

## Feilsøking

Hvis serveren ikke starter, må du kontrollere at den fullstendige klonen inneholder den tilhørende Rust
serveren. Ved feil fra leverandøren må du kontrollere endepunktet, utrullingen og nøkkelen i
samme terminal uten å dele nøkkelen.

## Sjekk hva du har lært

Kontakter `cargo test` skymodellen? Nei. Den bruker en lokal modellmock.

## Oppsummering

Klienten kjører verktøyet som modellen har valgt, og returnerer resultatet til modellen.

## Hva skjer nå?

Fortsett med [å bruke en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->