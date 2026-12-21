# Forbrug af en server fra GitHub Copilot Agent-tilstand

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Tidsestimat:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [Opret en klient](../02-client/README.md), en lokal MCP
server, Visual Studio Code og GitHub Copilot-udvidelsen.
Øvelsen bruger Node.js 26.14.0 LTS og en fuld klon af et repository.

**Forløb:** [Forrige: Klient med en LLM](../03-llm-client/README.md) |
[Næste: stdio-transport](../05-stdio-server/README.md).

Visual Studio Code med GitHub Copilot er en MCP-vært. Værten opretter en
MCP-klient for hver server, så serverens værktøjer bliver tilgængelige i din
editor. En GitHub MCP-server kan for eksempel lade dig arbejde med GitHub via
prompter i stedet for at skrive hver kommando i en terminal.

## Oversigt

Denne lektion gennemgår, hvordan du forbinder en MCP-server til en Copilot-session i
Visual Studio Code.

## Læringsmål

Når denne lektion er slut, kan du:

- Bruge en MCP-server via Visual Studio Code.
- Køre funktioner som værktøjer via GitHub Copilot.
- Konfigurere Visual Studio Code til at finde og administrere din MCP-server.

## Brug

Brug VS Code-grænsefladen til at føje serveren til en Copilot-session. Gennemgå
serverens kommando og tilladelser, før du starter den.

### Tidligere eksempler på grænsefladen

Disse skærmbilleder viser en tidligere grænseflade. Følg de aktuelle trin
nedenfor for Copilot-sessioner.

![Tidligere chattilstandsmenu med Agent valgt.](../../../../translated_images/da/chat-mode-agent.729a22473f822216.webp)
![Tidligere værktøjsvælger med værktøjerne fra fetch- og memory-serverne.](../../../../translated_images/da/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Tidligere serverliste med stoppede fetch- og memory-servere.](../../../../translated_images/da/mcp-list-servers.fce89eefe3f30032.webp)

Lad os se nærmere på, hvordan vi bruger den visuelle grænseflade i de næste afsnit.

## Fremgangsmåde

Sådan skal vi gribe det an på et overordnet niveau:

- Konfigurer en fil til at finde vores MCP-server.
- Start/Opret forbindelse til serveren, så den kan vise sine funktioner.
- Brug disse funktioner via GitHub Copilot Chat-grænsefladen.

Godt, nu hvor vi forstår forløbet, kan vi prøve at bruge en MCP-server via Visual Studio Code i en øvelse.

## Øvelse: Forbrug af en server

I denne øvelse konfigurerer vi Visual Studio Code til at finde din MCP-server, så den kan bruges fra GitHub Copilot Chat-grænsefladen.

### -1- Byg serveren

Dette eksempel forudsætter, at du har åbnet dette repository i VS Code, og starter
[den første TypeScript-server](../01-first-server/solution/typescript/README.md).
Byg først serveren i dens egen projektmappe:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Føj serveren til Copilot

1. Vælg i en VS Code-chat-session **Copilot** som sessionens mål.
1. Åbn kommandopaletten, kør **MCP: Add Server**, og vælg **Command
   (stdio)**.
1. Indtast `node` efterfulgt af den absolutte sti til den byggede
   `01-first-server/solution/typescript/build/index.js` fil i din checkout.
   Sæt stien i anførselstegn, hvis den indeholder mellemrum.
1. Navngiv serveren `hello-mcp`, og vælg **Global** > **Copilot Global**.
   Gennemgå serverens tillidsmeddelelse, før du accepterer den.

Den guidede opsætning bruger Copilots indbyggede konfiguration. Det ældre
`.vscode/mcp.json` `servers` format administreres af editoren og hører til den
forældede Local-harness; eksisterende poster, der opfylder kravene, kan videresendes, men
bør ikke bruges som standard til en ny Copilot-opsætning. Se
[konfigurationsreferencen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for deling i arbejdsområder og kompatibilitet.

### -3- Kør et værktøj

1. Bed Copilot om at bruge `hello-mcp` additionsværktøjet til at lægge 22 og 1 sammen.
1. Gennemgå og godkend værktøjskaldet, hvis du bliver bedt om det. Kontrollér oplysningerne om værktøjskaldet
   for at bekræfte, at det brugte `add` værktøjet og returnerede 23.

Hvis serveren ikke starter, skal du kontrollere den absolutte sti og bekræfte, at `node` findes på
din PATH, og undersøge serverens output via **MCP: List Servers**. Se
for yderligere hjælp [MCP-fejlfinding](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Opgave

Føj serveren til Copilot, kald dens `add` værktøj, og undersøg resultatet.
Deaktiver derefter serveren, når du ikke længere har brug for den.

## Løsning

[Løsning](./solution/README.md)

## Vigtigste pointer

Dette er kapitlets vigtigste pointer:

- Visual Studio Code med GitHub Copilot er en vært, der opretter en klient for
  hver MCP-server, den opretter forbindelse til.
- GitHub Copilot Chat-grænsefladen er den måde, du interagerer med serverne på.
- Copilots indbyggede konfiguration adskiller sig fra det ældre format, der administreres af editoren.
  Læg ikke API-nøgler i delte konfigurationsfiler.

## Kontrollér din forståelse

Hvorfor skal du kontrollere værktøjskaldet såvel som chatsvaret? Oplysningerne om værktøjskaldet
viser, hvilket MCP-værktøj der blev kaldt, og hvad det returnerede.

## Eksempler

- [Java-beregner](../samples/java/calculator/README.md)
- [.NET-beregner](../samples/csharp/README.md)
- [JavaScript-beregner](../samples/javascript/README.md)
- [TypeScript-beregner](../samples/typescript/README.md)
- [Python-beregner](../samples/python/README.md)

## Yderligere ressourcer

- [Visual Studio-dokumentation](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Hvad er det næste?

- Næste: [Oprettelse af en stdio-server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->