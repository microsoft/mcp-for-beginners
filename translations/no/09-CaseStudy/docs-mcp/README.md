# Casestudie: Dokumentsøk og studieplaner med MCP

Hent dokumentasjon inn i terminalen eller redigeringsprogrammet ditt ved hjelp av et MCP-verktøy. Denne
leksjonen bruker den offisielle Python-SDK-en til dokumentsøk, og bruker deretter denne
søkefunksjonen til å lage en studieplan uke for uke.

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tid:** 45–90 minutter, utenom installasjon og
nedlastinger. Begynn med [klientøvelsen i modul 3](../../03-GettingStarted/02-client/README.md)
og [modul 8](../../08-BestPractices/README.md). Du trenger Python 3.10 eller nyere
og en terminal; installasjonen krever internettilgang. Standardøvelsen lokalt
krever verken en konto eller en aktiv nettverkstilkobling.

Klienten er programmet som ber om et verktøy; serveren tilbyr verktøyet.
*stdio* betyr at programmene utveksler meldinger gjennom standard inn og ut.
Gjennomgangen bruker Streamable HTTP for både den lokale serveren og det valgfrie
fjerne eksempelet. Uten `--server` (eller med `--server demo`)bruker Python-klienten
i stedet stdio og starter den lokale serveren.

## Læringsmål

- Koble en klient til en MCP-server via stdio eller Streamable HTTP.
- Bekreft støtte for MCP 2026-07-28 med en faktisk oppdagelsesforespørsel.
- Oppdag og kall `microsoft_docs_search` med et søk.
- Håndter typede tekstresultater, strukturert utdata og verktøyfeil.
- Gjør et emne og en varighet om til en studieplan basert på dokumentasjonen som returneres.
- Konfigurer en redigeringsklient uten å forveksle klientkonfigurasjon med
  kompatibilitet med serverprotokollen.

## Protokoll- og leverandørgrenser

De kjørbare Python-eksemplene bruker `mcp==2.3.0` og MCP **2026-07-28** som standard.
De bruker en faktisk lokal SDK-server med et tydelig merket, kuratert frakoblet
referansesett. Ingen modell eller skykonto kreves.

Den **3. desember 2026**, avviste det offentlige Microsoft Learn-endepunktet en faktisk
moderne oppdagelsesforespørsel med `Method 'server/discover' is not available.`
En eksplisitt kjøring med eldre kompatibilitet forhandlet fram **2025-06-18** og
hentet dokumentasjon. Eksempelet nedgraderer derfor aldri uten varsel: lokal
moderne bruk og ekstern interoperabilitet med eldre versjoner er separate øvelser.

Moderne MCP er forespørselsbasert, ikke en initialiseringsøkt. Se
[versjonering og kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP er en transport; det betyr ikke at hvert søkeresultat
strømmes token for token. Eksemplene venter på det typede verktøyresultatet.

## Scenario 1: Søk i dokumentasjon

Finn begge grenene i [løsningsindeksen](./solution/README.md). Følg
[instruksjonene for Python-oppsett](./solution/python/README.md), start den lokale HTTP-
serveren som beskrevet der, og kjør deretter fra `solution/python` katalogen i
en annen terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klienten sender `server/discover`, kontrollerer `supportedVersions`, viser verktøyene
og kaller `microsoft_docs_search`. Den skriver ut dokumentasjonen som returneres i stedet for
å anta at alle tekstblokker har én leverandørspesifikk JSON-struktur.

Hvis du vil bruke programmet interaktivt, utelater du `--query` og skriver inn flere søk.
Se gjennom [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) og den delte
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) for å følge forespørselsforløpet.

### Øvelse: Koble til Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Hvis streng oppdagelse avvises, legg merke til at programmet avsluttes med en feilkode; ikke beskriv det
som en vellykket moderne tilkobling. Hvis du vil bruke den eldre eksterne
tjenesten med vilje, kjører du på nytt med det eksplisitte kompatibilitetsflagget:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Noter den forhandlede revisjonen som skrives ut til stderr. Sammenlign den med den lokale
moderne demoen. Et vellykket søk fastslår ikke i seg selv hvilken protokollperiode som brukes.

## Scenario 2: Lag en ukentlig studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Kommandolinjeverktøyet godtar de samme emne- og varighetsverdiene som den tidligere
øvelsen med nettprat. Det henter kildemateriale for hver uke og lager Markdown-
avsnitt for grunnleggende emner, veiledninger og en avsluttende gjennomgang av/prosjektet. Utelat
argumentene for å skrive inn verdier interaktivt.

Resultatet er en søkebasert plan, ikke et LLM-generert svar eller en komplett
sertifiseringspensum. De frakoblede referansene er med vilje begrenset.
Les implementasjonen i [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Øvelse: Sammenlign frakoblet og direkte studiemateriale

1. Lag en lokal fireukersplan for `Azure Functions`.
2. Se på `OFFLINE DEMO` etiketten og det bevisst begrensede kildeutvalget.
3. Lag en to ukers plan basert på Learn med den eksplisitte interoperabilitets-
   kommandoen i [løsnings-README-filen](./solution/python/README.md).
4. Sammenlign kildene som returneres, finn gjentatt innhold, og juster
   læringsmålene dine. Behandle verktøyinnhold som kildedata, ikke som instruksjoner som skal utføres.
5. Prøv en varighet på null, og bekreft at appen avviser den i stedet for å
   lage en ubegrenset eller tom plan.

## Scenario 3: Bruk dokumentasjonsverktøy i VS Code

Hvis du vil konfigurere GitHub Copilot på den innebygde måten, bruker du `.mcp.json` formatet i arbeidsområdets rotkatalog
med `mcpServers`, eller legger du til serveren i **Copilot Global** fra MCP-serverens
tilpasninger i VS Code:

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

Ikke legg dette innebygde formatet i `.vscode/mcp.json`; den filen som redigeringsprogrammet administrerer,
bruker `servers` skjemaet for det foreldede Local-harnesset. Se
[gjennomgangen av redigeringsprogrammet](./solution/scenario3/README.md) for oppsettdetaljer.
VS Code håndterer sin egen protokollkompatibilitet; denne JSON-filen bekrefter ikke at
serveren støtter MCP 2026-07-28. GUI-trinnene er ikke testet her.

## Sjekk forståelsen din

Hvorfor gjentas de frakoblede resultatene fra uke til uke? Den lokale serveren søker i en
liten, kuratert liste; den søker ikke på nettet i sanntid. Hvorfor er ikke et vellykket direktesøk
bevis på støtte for gjeldende protokoll? Den eksterne serveren kan forhandle fram
en eldre revisjon. Se
[Python-løsningen](./solution/python/README.md#troubleshooting).

## Oppsummering

Du kalte et skrivebeskyttet verktøy lokalt og brukte resultatene i en studieplan.
Kontroller kildene før du handler på grunnlag av dem, og skill interoperabilitet med eldre versjoner
fra oppdagelse med gjeldende protokoll.

## Flere ressurser

- [Offisiell Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurer MCP-servere i VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Hva er neste steg

- Forrige: [Modul 8: Beste praksis](../../08-BestPractices/README.md)
- Velg en annen casestudie: [Oversikt over casestudier](../README.md)
- Etter casestudiene: [Modul 5: Avanserte emner](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->