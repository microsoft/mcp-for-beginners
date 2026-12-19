# Bruke en server fra GitHub Copilot Agent-modus

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Estimert tidsbruk:** 45–90 minutter, oppsett ikke medregnet.
**Forutsetning:** [Opprett en klient](../02-client/README.md), en lokal MCP
-server, Visual Studio Code og GitHub Copilot-utvidelsen.
Øvelsen bruker Node.js 26.14.0 LTS og en fullstendig klone av repositoriet.

**Læringsløp:** [Forrige: Klient med en LLM](../03-llm-client/README.md) |
[Neste: stdio-transport](../05-stdio-server/README.md).

Visual Studio Code med GitHub Copilot er en MCP-vert. Verten oppretter en
MCP-klient for hver server, slik at serverens verktøy blir tilgjengelige i
redigeringsprogrammet. En GitHub MCP-server kan for eksempel gjøre det mulig å arbeide med GitHub gjennom
forespørsler i stedet for å skrive inn hver kommando i en terminal.

## Oversikt

Denne leksjonen handler om hvordan du kobler en MCP-server til en Copilot-økt i
Visual Studio Code.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- bruke en MCP-server via Visual Studio Code.
- kjøre funksjoner, som verktøy, via GitHub Copilot.
- konfigurere Visual Studio Code slik at programmet finner og administrerer MCP-serveren din.

## Bruk

Bruk VS Code-grensesnittet til å legge til serveren i en Copilot-økt. Gå gjennom serverens
kommando og tillatelser før du starter den.

### Tidligere eksempler på grensesnittet

Disse skjermbildene viser et tidligere grensesnitt. Følg de gjeldende trinnene
nedenfor for Copilot-økter.

![Tidligere meny for chatmodus med Agent valgt.](../../../../translated_images/no/chat-mode-agent.729a22473f822216.webp)
![Tidligere verktøyvelger med verktøy fra fetch- og memory-serverne.](../../../../translated_images/no/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Tidligere serverliste med stoppede fetch- og memory-servere.](../../../../translated_images/no/mcp-list-servers.fce89eefe3f30032.webp)

La oss gå nærmere inn på hvordan vi bruker det visuelle grensesnittet i de neste delene.

## Fremgangsmåte

Slik går vi frem på et overordnet nivå:

- Konfigurer en fil slik at den finner MCP-serveren vår.
- Start/og koble til serveren for å få den til å vise funksjonene sine.
- Bruk funksjonene via GitHub Copilot Chat-grensesnittet.

Flott, nå som vi forstår arbeidsflyten, skal vi prøve å bruke en MCP-server gjennom Visual Studio Code i en øvelse.

## Øvelse: Bruke en server

I denne øvelsen konfigurerer vi Visual Studio Code slik at programmet finner MCP-serveren din, så den kan brukes fra GitHub Copilot Chat-grensesnittet.

### -1- Bygg serveren

Dette eksemplet forutsetter at du har åpnet dette repositoriet i VS Code. Det starter med
[den første TypeScript-serveren](../01-first-server/solution/typescript/README.md).
Bygg serveren først i prosjektmappen dens:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Legg til serveren i Copilot

1. Velg **Copilot** som mål for økten i en VS Code-chatsesjon.
1. Åpne kommandopaletten, kjør **MCP: Add Server**, og velg **Command
   (stdio)**.
1. Skriv inn `node` etterfulgt av den absolutte banen til den bygde
   `01-first-server/solution/typescript/build/index.js` filen i arbeidskopien din.
   Sett banen i anførselstegn hvis den inneholder mellomrom.
1. Gi serveren et navn `hello-mcp`og velg **Global** > **Copilot Global**.
   Gå gjennom forespørselen om tillit til serveren før du godtar den.

Den veiledede konfigureringen bruker Copilots innebygde konfigurasjon. Det eldre
`.vscode/mcp.json` `servers` formatet administreres av redigeringsprogrammet og hører til den
foreldede Local harness. Eksisterende oppføringer som oppfyller kravene, kan videresendes, men
bør ikke brukes som standard for et nytt Copilot-oppsett. Se
[konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for deling av arbeidsområder og kompatibilitet.

### -3- Kjør et verktøy

1. Be Copilot om å bruke `hello-mcp` addisjonsverktøyet til å legge sammen 22 og 1.
1. Gå gjennom og godkjenn verktøykallet hvis du blir bedt om det. Sjekk detaljene for verktøykallet
   for å bekrefte at det brukte `add` verktøyet og returnerte 23.

Hvis serveren ikke starter, kontrollerer du den absolutte banen, bekrefter at `node` finnes i
PATH, og undersøker serverutdataene via **MCP: List Servers**. Hvis du trenger
mer hjelp, kan du se [MCP-feilsøking](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Oppgave

Legg til serveren i Copilot, kall verktøyet dens `add` og undersøk resultatet.
Deaktiver deretter serveren når du ikke lenger trenger den.

## Løsning

[Løsning](./solution/README.md)

## Viktig å huske

Dette er det viktigste fra dette kapitlet:

- Visual Studio Code med GitHub Copilot er en vert som oppretter en klient for
  hver MCP-server den kobler til.
- GitHub Copilot Chat-grensesnittet er måten du samhandler med serverne på.
- Copilots innebygde konfigurasjon skiller seg fra det eldre formatet som administreres av redigeringsprogrammet.
  Ikke legg API-nøkler i delte konfigurasjonsfiler.

## Sjekk forståelsen din

Hvorfor bør du kontrollere verktøykallet i tillegg til chattsvaret? Detaljene for verktøykallet
viser hvilket MCP-verktøy som ble kalt, og hva det returnerte.

## Eksempler

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../samples/csharp/README.md)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../samples/python/README.md)

## Flere ressurser

- [Visual Studio-dokumentasjon](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Hva skjer videre?

- Neste: [Opprette en stdio-server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->