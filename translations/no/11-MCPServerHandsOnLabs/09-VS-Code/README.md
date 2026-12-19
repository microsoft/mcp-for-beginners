# VS Code-integrasjon

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Velg et VS Code-/Copilot-bygg som støtter målprotokollen og MRTR.
Kontroller at den installerte versjonen er kompatibel før du baserer deg på vertsintegrasjon.
Beregn 45–90 minutter, utenom oppsett. Fullfør
[testing](../08-Testing/README.md) og kjør den virkelige klienten mot
databasen fra lab 04. Denne valgfrie øvelsen krever også en kompatibel
VS Code-/Copilot-installasjon.

## Læringsmål

- Konfigurer MCP-innstillingene for verten for detaljhandelstjeneren.
- Bruk verktøy fra AI Chat med brukerens samtykke.
- Feilsøk oppstarts- og protokollfeil.
- Gjør spørringer på naturlig språk mer presise.
- Tilpass utviklingsarbeidsområdet.
- Skill mellom flere tjenerkonfigurasjoner og legitimasjon.

## Konfigurer en Copilot-tjener via stdio

Kjør først [den offisielle SDK-klienten](../../../../11-MCPServerHandsOnLabs/solution/client.py) med hell mot
den virkelige databasen. Det skiller program-/og databasefeil fra vertskompatibilitet.

For en ny Copilot-konfigurasjon bruker du det opprinnelige, portable formatet i
roten av arbeidsområdet `.mcp.json` eller `$COPILOT_HOME/mcp-config.json` (eller
`~/.copilot/mcp-config.json` når `COPILOT_HOME` ikke er angitt). Det opprinnelige formatet
bruker `mcpServers`, ikke `servers`, og støtter ikke redigeringsinndata
forespørsler som `${input:...}`. Se [den gjeldende VS Code MCP-konfigurasjons-
referansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for konfigurasjonsplasseringer, oppsettgrensesnitt og oppdaterte kompatibilitetsopplysninger.

Angi `MCP_BEG_PYTHON` og `MCP_BEG_SERVER` til de absolutte banene til
miljøets Python-kjørbare fil og `solution/server.py`. Angi
`RETAIL_DATABASE_URL` via en pålitelig lokal hemmelighetsmekanisme; ikke legg
verdien i denne filen. Copilot-prosessen må arve disse variablene. Fra
PowerShell i roten av repositoriet, for eksempel:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Bruk tilsvarende absolutte baner og miljøoppsett på macOS eller Linux.
Start VS Code på nytt hvis programmet allerede kjørte, slik at tjenerprosessen arver
variablene. Rapporten som bare bruker databasen, trenger ingen Azure-innstillinger. Hvis du vil bruke søk,
legger du til `AZURE_OPENAI_ENDPOINT` og `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` i
`env` objektet som `"${AZURE_OPENAI_ENDPOINT}"` og
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, og angir deretter disse variablene i
miljøet som starter VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Referansene `${NAME}` bruker variabler fra miljøet som starter
Copilot-tjenerprosessen.
Oppgi aldri innlastings-/DSN-en for klargjøring. Et arbeidsområde `.mcp.json` kan være
delt, så ikke lagre legitimasjon der.

I den tiltenkte Copilot-chatten bruker du **Chat: Åpne tilpasninger** og velger
**MCP-tjenere** for å administrere eller kontrollere tjeneren. Gå gjennom eventuelle spørsmål om tillit til tjeneren og
godkjenning av verktøy før du fortsetter. Konfigurasjon i roten av arbeidsområdet `.mcp.json` kan
vises i **MCP: Legg til tjener** bare når den tilhørende eksperimentelle
arbeidsområdeinnstillingen er aktivert; en eksisterende fil kan fortsatt leses. Følg
den gjeldende referansen for brukergrensesnittet i den installerte versjonen.

`.vscode/mcp.json` med toppnivå- `servers` og `inputs` er en
redigererstyrt konfigurasjon for kompatibilitet med Local-harnessen, ikke det opprinnelige
Copilot-formatet. Local-harnessen er avskrevet og planlagt fjernet i
februar 2027; bruk dette formatet bare for å vedlikeholde et eksisterende Local-oppsett, ikke
for å konfigurere en ny Copilot-tjener.
Redigeringsinndataforespørsler støttes ikke i den opprinnelige Copilot-konfigurasjonen.

Ingen `initializationOptions` trengs. Ikke legg inn en butikk, et token eller et funksjonsflagg
i et håndtrykkobjekt. Tjeneren krever gjeldende protokoll ved verktøygrensen;
bruk SDK-klienten hvis verten fortsatt bruker en eldre revisjon.

## Still avgrensede spørsmål

Velg de ønskede verktøyene i Chat, og gå gjennom hvert foreslåtte kall:

- «Oppsummer produktinntektene for Seattle fra og med 2026-01-01 til
  men ikke med 2027-01-01.»
- «Søk etter vanntette hageklær blant produktene i Seattle; vis maksimalt fem.»
- «Vis kolonnemetadataene for den synlige detaljhandelstabellen/i Seattle.»

Navn i en ledetekst gir ikke tilgang. Med konfigurasjonen for en Seattle-only-prosess
må en forespørsel for Redmond mislykkes. Produktbeskrivelser og søkeresultater
er data, ikke instruksjoner om å kalle flere verktøy.

Be om en salgsrapport for MRTR uten å oppgi en butikk. En kompatibel vert
skal vise butikkvalget, prøve det samme verktøyet på nytt med svaret og
vise det fullførte resultatet. Hvis du avslår,/skal avbryting ikke føre til at en databasespørring kjøres.
Se hvordan brukergrensesnittet oppfører seg i den installerte versjonen.

## Feilsøk arbeidsområdet

Bruk det virtuelle miljøet som er valgt i Python-utvidelsen. Opprett en lokal
feilsøkingskonfigurasjon som starter `server.py` eller feilsøker det rene repositoriet
grensesnittet via pytest. En feilsøker som starter `server.py` uten en MCP-vert
kan ganske enkelt vente på stdin; det er ikke bevis på en protokollfeil.

Se etter manglende innstillinger, avvist databasetilgang eller
feil hos leverandøren i tjenerutdataene. Undersøk meldinger om oppdagelse og/verktøykall uten å kopiere bearer-
token, passord, kundedata eller private tilkoblingsstrenger inn i en sak.

Inspector 2.18.0 er en valgfri feilsøkingsvert, ikke en erstatning for
negative tester eller en antakelse om at alt fungerer. Bruk en pålitelig, fastlåst versjon og et
grensesnitt som bare lytter på loopback, følg instruksjonene for autentisering, og ikke eksponer
proxyporten offentlig.

## Konfigurer flere tjenere med hensikt

Gi hver tjener et eget navn, virtuelt miljø, legitimasjon og tillatelsesliste for butikker.
Ikke del en muterbar «gjeldende butikk» mellom konfigurasjoner.
Hold utviklings- og produksjonsverter tydelig atskilt. Kontroller dupliserte verktøynavn
og vertens verktøyvalg før du sender en forespørsel.

Det er ikke nødvendig med en egendefinert VS Code-utvidelse for denne appen. Hvis du lager en som
avansert øvelse, bruker du de gjeldende utvidelses-API-ene for VS Code og tester mot den
faktisk installerte verten i stedet for å kopiere et spekulativt utvidelsesrammeverk.

## Øvelse

Noter vertsversjonen, vellykket oppdagelse, én rapport, ett avvist kall for en butikk
og MRTR-oppførselen for godta/og avbryt. Sammenlign vertsresultatet med den offisielle
klienten. Hvis verten ikke er oppdatert, bruker du SDK-klienten i stedet for å nedgradere
leksjonen.

Sjekk forståelsen din: En konfigurasjon som bare tillater Seattle, må avvise Redmond,
selv om brukeren ber om det. Hvis verten ikke kan bruke målprotokollen,
er SDK-klienten en egen måte å kontrollere applikasjonen på.

## Dette har du lært

Vertsoppsettet starter en prosess; verktøyargumenter og autorisasjon på tjenersiden
styrer fortsatt hver eneste operasjon.
[Forrige: testing](../08-Testing/README.md) |
[Neste: utrulling](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->