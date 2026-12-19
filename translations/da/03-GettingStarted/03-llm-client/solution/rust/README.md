# Kør dette eksempel

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksempel bruger det officielle Rust-SDK `rmcp` 3.12.1.

Kør en klient, der forbinder en model med en lokal lommeregnerserver.

## Det lærer du

Lad en model vælge et værktøj, og returnér værktøjets resultat som et endeligt svar.

## Forudsætninger

Brug Rust 1.100.1 (udgave 2024); se [den officielle installationsvejledning](https://www.rust-lang.org/tools/install).
Brug en komplet klon af arkivet, der indeholder den tilhørende Rust-server og en Microsoft
Foundry-modelinstallation. Kør kommandoerne fra denne mappe. Anmodninger til udbyderen
kan medføre omkostninger.
Den faste aritmetikprompt og værktøjsdefinitionerne sendes til udbyderen, ligesom
værktøjsresultatet gør, når modellen vælger et værktøj. Brug eksempler uden følsomme oplysninger,
hvis du ændrer prompten.

Klienten kalder en udrullet Microsoft Foundry-model via Azure OpenAI
v1-endpointet.

> [!NOTE]
> Værdien, der overføres som `model` er navnet på din Foundry-udrulning, ikke nødvendigvis
> navnet på den underliggende model.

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

## -1- Byg eksemplet

```bash
cargo build --locked
```

## -2- Kør eksemplet

```bash
cargo run --locked
```

Klienten starter lommeregnerens MCP-server fra `01-first-server/solution/rust`
selve (med `cargo run`), henter dens værktøjsliste og beder den udrullede model om at
lægge to tal sammen. Hvis modellen vælger `add`, viser klienten det foreslåede
navn og argumenter til godkendelse. Indtast `y` for at køre
det; ethvert andet svar eller kørsel uden en interaktiv terminal afviser
kaldet. Godkendelse er ikke ensbetydende med, at et værktøj er sikkert. Hvis kaldet godkendes,
sender klienten resultatet tilbage til modellen og udskriver det endelige svar. Ordlyd og modellens
adfærd kan variere. Output kan ligne dette:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP-forbindelsen bruger `server/discover` uden et initialiseringshåndtryk.
SDK'et føjer versionsoplysninger og klientfunktioner til hver anmodning.

## -3- Test uden cloud-legitimationsoplysninger

```bash
cargo test --locked
```

Testen bruger en lokal mock af model-endpointet og den rigtige Rust-MCP-server.
Den kontrollerer, at et værktøj valgt af modellen afvises, når input ikke er interaktivt.
Godkendelseshjælperen testes også med godkendte, afviste og tomme svar.
Den kalder ikke Azure og kræver ingen nøgle. En livekørsel med Foundry
kræver din egen udrulning og dine egne legitimationsoplysninger.

## Det har du lært

Konvertér MCP-værktøjsskemaer til funktionsdefinitioner for modellen, og returnér værktøjsresultater til modellen.

## Fejlfinding

Hvis serveren ikke kan starte, skal du kontrollere, at den komplette klon indeholder den tilhørende Rust-
server. Ved fejl fra udbyderen skal du kontrollere endpointet, udrulningen og nøglen i
den samme terminal uden at dele nøglen.

## Kontrollér din forståelse

Kontakter `cargo test` cloudmodellen? Nej. Den bruger en lokal modelmock.

## Opsummering

Klienten kører det værktøj, modellen har valgt, og returnerer resultatet til modellen.

## Næste trin

Fortsæt med [at bruge en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->