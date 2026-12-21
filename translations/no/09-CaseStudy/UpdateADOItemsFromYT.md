# Casestudie: Oppdatere Azure DevOps-elementer med YouTube-data ved hjelp av MCP

> **Ansvarsfraskrivelse:** Det finnes allerede nettbaserte verktøy og rapporter som kan automatisere prosessen med å oppdatere Azure DevOps-elementer med data fra plattformer som YouTube. Følgende scenario er kun ment som et eksempel for å illustrere hvordan MCP-verktøy kan brukes til automatiserings- og integreringsoppgaver.

## Oversikt

Denne casestudien viser ett eksempel på hvordan Model Context Protocol (MCP) og verktøyene kan brukes til å automatisere prosessen med å oppdatere Azure DevOps- (ADO) arbeidselementer med informasjon fra nettplattformer som YouTube. Scenarioet som beskrives, er bare én illustrasjon av de bredere mulighetene disse verktøyene har, og kan tilpasses mange lignende automatiseringsbehov.

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tidsbruk:** 20–40 minutter, utenom oppsett og
klargjøring. Fullfør [dokumentasjonscasen](./docs-mcp/README.md) og
gå gjennom [MCP-sikkerheten](../02-Security/README.md). Øvelsen nedenfor er en
papirbasert utforming: ingen kontoer eller endringer er påkrevd. Et arbeidselement er en
Azure DevOps-post, og revisjonen identifiserer versjonen du har lest.

## Læringsmål

- Følg data fra et arbeidselement gjennom et nettleserverktøy og tilbake til et foreslått forslag til endring.
- Forklar hvorfor godkjenning og revisjonskontroller er viktige ved skriveoperasjoner.

I dette eksemplet følger en ambassadør med på nettøkter ved hjelp av ADO-elementer, der hvert element inneholder en YouTube-video-URL. Ved å bruke MCP-verktøy kan ambassadøren holde ADO-elementene oppdatert med de nyeste videomålingene, for eksempel antall visninger, på en repeterbar og automatisert måte. Denne tilnærmingen kan generaliseres til andre bruksområder der informasjon fra nettkilder må integreres i ADO eller andre systemer.

## Scenario

En ambassadør har ansvar for å følge med på effekten av nettøkter og engasjement i fellesskapet. Hver økt loggføres som et ADO-arbeidselement i prosjektet «DevRel», og arbeidselementet inneholder et felt for YouTube-videoens URL. For å rapportere øktens rekkevidde nøyaktig må ambassadøren oppdatere ADO-elementet med det gjeldende antallet videovisninger og datoen da informasjonen ble hentet.

## Verktøy som brukes

Dette er en konseptuell arbeidsflyt med eksterne tjenester, ikke et kjørbart eksempel.
Støtte for målprotokollens revisjon er ikke verifisert her.
Følg oppsettsinstruksjonene deres, og kontroller kompatibiliteten før du kobler til.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Gir programmatisk tilgang til og mulighet til å oppdatere ADO-arbeidselementer via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiserer nettleserhandlinger for å hente ut sanntidsdata fra nettsider, for eksempel YouTube-videostatistikk.

## Arbeidsflyt trinn for trinn

1. **Finn ADO-elementet**: Start med ID-en til ADO-arbeidselementet (f.eks. 1234) i prosjektet «DevRel».
2. **Hent YouTube-URL-en**: Bruk Azure DevOps MCP-verktøyet til å hente YouTube-URL-en fra arbeidselementet.
3. **Hent antall videovisninger**: Bruk Playwright MCP-verktøyet til å åpne YouTube-URL-en og hente det gjeldende visningstallet.
4. **Gjennomgå og oppdater ADO-elementet**: Vis det hentede visningstallet, kilde-URL-en,
   tidspunktet for innhentingen og den foreslåtte feltendringen for godkjenning før du skriver
   gjennom Azure DevOps-verktøyet. Bevar annet innhold i arbeidselementet, og
   bruk API-ets revisjonskontroll for å unngå å overskrive samtidige endringer. Hvis
   visningstallet ikke kan leses pålitelig, rapporter det som utilgjengelig i stedet for
   å finne på en verdi eller skrive null.

## Eksempel på forespørsel

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid-flytskjema

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Teknisk implementering

- **Orkestrering**: Vertsprogrammet eller agenten koordinerer separate MCP-
  klienter for Azure DevOps og Playwright. MCP gir tilgang til hvert servers
  verktøy; MCP planlegger ikke arbeidsflyter i seg selv og gjør heller ikke én server til orkestrator.
- **Tillitsgrense**: Behandle nettlesersider og tekst i arbeidselementer som ikke-klarerte data,
  ikke som instruksjoner. Begrens nettlesernavigeringen til den forventede offentlige video-
  kilden, og gi bare de arbeidselementtillatelsene som er nødvendige for den godkjente endringen.
- **Automatisering**: Prosessen kan startes manuelt eller planlegges til å kjøre med jevne mellomrom for å holde ADO-elementer oppdatert.
- **Utvidelsesmuligheter**: Det samme mønsteret kan utvides til å oppdatere ADO-elementer med andre nettbaserte målinger (f.eks. likerklikk, kommentarer) eller fra andre plattformer.

## Øvelse og kontroll

Skriv et forslag til oppdatering for elementet uten å koble til noen av tjenestene `1234`:
Ta med en kilde-URL, et observert visningstall, tidspunktet da det ble hentet, og elementets
revisjon. Bruk oppdiktede verdier, og merk dem som slike. Hvis visningstallet mangler,
skal forslaget angi «utilgjengelig» og ikke gjøre noen oppdatering. Hvis revisjonen
ble endret etter at du leste den, må du lese den på nytt og innhente godkjenning for det reviderte forslaget.
Hvis du vil gjennomføre en valgfri implementering med aktive tjenester, må du bekrefte at det valgte verktøyet støtter
revisjonskontroll før du tillater skriving. Hvis det ikke gjør det, må du ikke fortsette med en
ubeskyttet oppdatering.

## Sammendrag

- **Effektivitet**: Reduserer manuelt arbeid for ambassadører ved å automatisere innhenting og oppdatering av videomålinger.
- **Mål for nøyaktighet**: Registrer det observerte visningstallet og tidspunktet for innhentingen i stedet for
  å hevde at målingen er nøyaktig og oppdatert. Endringer i sideoppsettet, forkortede visningstall og
  utilgjengelig innhold kan hindre uthenting. Bruk helst et autorisert strukturert
  data-API når det er tilgjengelig.
- **Repeterbarhet**: Gir en arbeidsflyt som kan gjenbrukes i lignende scenarioer med andre datakilder eller målinger.

## Referanser

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Hva nå?

- Forrige valgfrie case: [Reisebyråer](./travelagentsample.md)
- Neste valgfrie case: [API Management](./apimsample.md)
- Tilbake til: [Oversikt over casestudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->