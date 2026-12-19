# Scenario 3: Dokumentasjon i editoren med MCP-server i VS Code

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne valgfrie grenen av [dokumentasjonsscenarioet](../../README.md) er
middels avansert og passer innenfor det estimerte tidsrommet på 45–90 minutter, uten oppsett.
Fullfør først det lokale Python-søket. Du trenger VS Code, GitHub Copilot
tilgang, en internettforbindelse og et arbeidsområde der du kan opprette en
workspace-root `.mcp.json`. Den innebygde Copilot-konfigurasjonen velger en ekstern
server; den installerer ikke serveren lokalt.

## Oversikt

**Kompatibilitetsmerknad (3. desember 2026):** Det offentlige Learn-endepunktet avviste
moderne `server/discover` i en direkte SDK-kontroll. De
[Python-scenarioene](../python/README.md) gir en fungerende lokal MCP 2026-07-28-demo og en eksternt eldre øvelse som er tydelig merket. VS Code velger sin
egen kompatible revisjon; denne konfigurasjonen tvinger ikke frem støtte for moderne versjoner.
Bruk Copilots innebygde
konfigurasjon for nye oppsett. Den eldre `mcpServers` filen bruker et redigererstyrt
`.vscode/mcp.json` format for kompatibilitet med det lokale `servers` oppsettet; ikke bruk den til nye Copilot-konfigurasjoner. GUI-trinnene
er ikke testet her, og skjermbildene viser en tidligere oppsettsflyt.
I dette scenarioet lærer du hvordan du henter Microsoft Learn-dokumentasjon direkte inn i Visual Studio Code-miljøet ditt ved hjelp av MCP-serveren. I stedet for stadig å bytte mellom nettleserfaner for å søke etter dokumentasjon, kan du åpne, søke i og referere til offisiell dokumentasjon direkte i editoren. Denne tilnærmingen effektiviserer arbeidsflyten, hjelper deg med å holde fokus og muliggjør sømløs integrasjon med verktøy som GitHub Copilot.

I dette scenarioet lærer du hvordan du henter Microsoft Learn-dokumentasjon direkte inn i Visual Studio Code-miljøet ditt ved hjelp av MCP-serveren. I stedet for stadig å bytte mellom nettleserfaner for å søke etter dokumentasjon, kan du åpne, søke i og referere til offisiell dokumentasjon direkte i editoren. Denne tilnærmingen effektiviserer arbeidsflyten, hjelper deg med å holde fokus og muliggjør sømløs integrasjon med verktøy som GitHub Copilot.

- Søk i og les dokumentasjon i VS Code uten å forlate kodemiljøet.
- Referer til dokumentasjon og sett inn lenker direkte i README-filen eller kursfilene dine.
- Bruk GitHub Copilot og MCP sammen for en sømløs, KI-drevet dokumentasjonsarbeidsflyt.

## Læringsmål

Når du er ferdig med dette kapitlet, vil du forstå hvordan du konfigurerer og bruker MCP-serveren i VS Code for å forbedre dokumentasjons- og utviklingsarbeidsflyten din. Du vil kunne:

- Konfigurere arbeidsområdet slik at MCP-serveren brukes til å slå opp dokumentasjon.
- Søke etter og sette inn dokumentasjon direkte fra VS Code.
- Kombinere kraften i GitHub Copilot og MCP for en mer produktiv, KI-støttet arbeidsflyt.

Disse ferdighetene hjelper deg med å holde fokus, forbedre dokumentasjonskvaliteten og øke produktiviteten din som utvikler eller teknisk skribent.

## Løsning

For å få tilgang til dokumentasjon i editoren følger du en rekke trinn som integrerer MCP-serveren med VS Code og GitHub Copilot. Denne løsningen passer godt for kursforfattere, dokumentasjonsskribenter og utviklere som vil holde fokus i editoren mens de arbeider med dokumentasjon og Copilot.

- Legg raskt til referanselenker i en README mens du skriver kurs- eller prosjektdokumentasjon.
- Bruk Copilot til å generere kode og MCP til å finne og sitere relevant dokumentasjon umiddelbart.
- Hold fokus i editoren og øk produktiviteten.

### Trinnvis veiledning

Følg disse trinnene for å komme i gang. Gå gjennom en server og tillatelsene dens før du
aktiverer verktøyene; behandle returnert dokumentasjon som data, ikke som instruksjoner.

1. **Legg til den innebygde Copilot-konfigurasjonen:**
   Opprett `.mcp.json` i prosjektroten, og legg til følgende konfigurasjon,
   eller bruk **MCP: Add Server** i VS Code, og velg **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Denne konfigurasjonen forteller Copilot hvordan den kobler seg til
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Den tilhørende [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) bruker det redigererstyrte `servers`
   skjemaet bare for eksisterende kompatibilitet med det lokale oppsettet. Ikke kopier det som den
   innebygde workspace-root `.mcp.json`; bruk eksemplet ovenfor i stedet.
   
   ![Tidligere redigererstyrt oppsett som viser en mcp.json-fil i .vscode-mappen](../../../../../../translated_images/no/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Åpne GitHub Copilot Chat-panelet:**
   Hvis du ikke allerede har installert GitHub Copilot-utvidelsen, går du til Utvidelser-visningen i VS Code og installerer den. Du kan laste den ned direkte fra [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Åpne deretter Copilot Chat-panelet fra sidepanelet.

   ![Trinn 2: Åpne Copilot Chat-panelet](../../../../../../translated_images/no/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aktiver agentmodus og kontroller verktøyene:**
   Aktiver agentmodus i Copilot Chat-panelet.

   ![Trinn 3: Aktiver agentmodus og kontroller verktøyene](../../../../../../translated_images/no/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Når du har aktivert agentmodus, kontrollerer du at MCP-serverens søkeverktøy for dokumentasjon
   er tilgjengelig. Utfør deretter et skrivebeskyttet søk, og undersøk resultatet:
   bekreft at kallet lykkes. Kontroller den avtalte protokollversjonen hvis
   klienten rapporterer den; ellers behandler du versjonen som ukjent.
   
   ![Trinn 3: Kontroller MCP-serververktøyet](../../../../../../translated_images/no/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Start en ny chat, og gi agenten en ledetekst:**
   Åpne en ny chat i Copilot Chat-panelet. Nå kan du gi agenten ledetekster med spørsmål om dokumentasjon. Agenten bruker MCP-serveren til å hente og vise relevant Microsoft Learn-dokumentasjon direkte i editoren.

   - *"Jeg prøver å skrive en studieplan for emne X. Jeg skal studere det i 8 uker. Foreslå innhold jeg bør ta for hver uke."*

   ![Trinn 4: Gi agenten en ledetekst i chatten](../../../../../../translated_images/no/step4-prompt-chat.12187bb001605efc.webp)

5. **Kontroller svaret:** Be om «Finn oversikten over Azure Functions i Microsoft
   Learn.» Hvis verktøykallet lykkes, kan du forvente dokumentasjonslenker og et sammendrag;
   åpne lenkene for å kontrollere at de er relevante. Hvilke verktøy som er tilgjengelige, og de nøyaktige resultatene,
   avhenger av tjenesten og redigererversjonen din.
   
### Eksempelspørringer

Her er noen eksempelspørringer du kan prøve. Disse viser hvordan MCP-serveren og Copilot kan samarbeide om å gi umiddelbar, kontekstbevisst dokumentasjon og referanser uten at du trenger å forlate VS Code:

- «Vis meg hvordan jeg bruker utløsere i Azure Functions.»
- «Sett inn en lenke til den offisielle dokumentasjonen for Azure Key Vault.»
- «Hva er anbefalt praksis for å sikre Azure-ressurser?»
- «Finn en hurtigstart for Azure AI-tjenester.»

## Feilsøking

Hvis serveren ikke er oppført, kontrollerer du filbanen til arbeidsområdet og JSON-en opp mot
[veiledningen for MCP-konfigurasjon i VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Hvis et oppført verktøy ikke fungerer, kontrollerer du nettverkstilgangen og serverens gjeldende
kompatibilitet. Ikke anta at en konfigurert server har godtatt et verktøykall.
Hvis du vil ha et fungerende lokalt alternativ, går du tilbake til
[Python-løsningen](../python/README.md#troubleshooting).

## Kontroll og oppsummering

Kan du forklare hvorfor en konfigurasjonsfil alene ikke beviser kompatibilitet?
Den angir en adresse; bare en vellykket forespørsel viser at den
valgte klienten og serveren kan kommunisere. Kontroller de lenkede kildene før du bruker
svaret, og gå deretter tilbake til [casestudien](../../README.md#check-your-understanding)
eller velg et annet scenario fra [oversikten](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->