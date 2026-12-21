# .NET Streamable HTTP-server

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den offisielle C# SDK 2.4.1.

Kjør en lokal kalkulatorserver over Streamable HTTP.

## Dette lærer du

Finn og kall et HTTP-verktøy for addisjon.

## Forutsetninger

Bruk [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (kjøretid 10.0.15) og [Node.js 26.14.0 LTS](https://nodejs.org/) (for Inspector 2.18.0).
Kjør kommandoene nedenfor fra denne katalogen.
Les gjennom [leksjonen om Streamable HTTP](../../README.md).

SDK-et betjener tilstandsløse forespørsler med `server/discover`, versjons- og funksjonsmetadata per forespørsel, og `resultType` felter. Nåværende HTTP-klienter sender `Mcp-Method` og, for verktøykall, `Mcp-Name`; det finnes ingen initialiseringshåndtrykk eller protokolløkt.

## -1- Installer avhengighetene

```bash
dotnet restore
```

## -2- Kjør eksempelet

```bash
dotnet run
```

Serveren lytter på `127.0.0.1:3001` som standard og betjener MCP over Streamable
HTTP på `/mcp`. Standardlisten over tillatte verter godtar bare navn for loopback og
adresser. Forespørsler uten en `Origin` header godtas; en oppgitt
`Origin` må stemme nøyaktig med forespørselens skjema og autoritet. Denne lokale
demoen har ingen autentisering. Legg til HTTPS og autorisering, og konfigurer
`AllowedHosts` for vertsnavnet du bruker i produksjon før du gjør tjenesten tilgjengelig eksternt.

## -3- Test eksempelet

Start en separat terminal før du kjører kommandoen nedenfor (for å sikre at serveren fortsatt kjører).

Når serveren kjører i én terminal, åpner du en annen terminal og kjører følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dette skal starte en webserver med et visuelt grensesnitt som lar deg teste eksempelet.

> Velg **Streamable HTTP** som transporttype, og angi URL-en `http://127.0.0.1:3001/mcp`.

Når serveren er tilkoblet: 

- prøv å vise verktøylisten og kjør `add_numbers`, med argumentene 2 og 4 skal du se 6 i resultatet.

> [!NOTE]
> C# metoden kalles `AddNumbers`; MCP C# SDK-et publiserer den i snake_case som `add_numbers`.

### Testing i CLI-modus

Du kan starte den direkte i CLI-modus ved å kjøre følgende kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Listen skal inneholde `add_numbers` med heltallsinndata `a` og `b`. Fullstendige
svar inneholder også `resultType`, `ttlMs`, og `cacheScope`.

Slik kaller du et verktøy:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Verktøyresultatet skal inneholde `3`.

> [!TIP]
> Les mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatisert protokolltest

Fra en fullstendig kloning av repositoriet følger du [testinstruksjonene for .NET](../../../tests/dotnet/README.md). Testpakken kontrollerer oppdagelse, oppføring, `add_numbers`, feil for versjoner som ikke støttes, HTTP-metadat headere, fravær av protokolløkter og avvisning av ikke-klarerte opphav, verter som ikke står på listen, og frittstående GET-strømmer.

Hvis npm-registeret ditt ikke inneholder den fastlåste Inspector-utgivelsen, forklarer de tilknyttede
testinstruksjonene hvordan du bygger den fra kildekoden. Behold
`--protocol-era modern` for å unngå CLI-ens eldre standardinnstilling.

## Feilsøking

Hvis Inspector ikke kan koble til, kontrollerer du at serveren kjører på port 3001, og
at du har valgt Streamable HTTP med endepunktet som vises ovenfor.

## Test forståelsen din

Autentiserer denne loopback-demoen innringere? Nei. Legg til passende autorisering
og kontroller for utrulling før du gjør den tilgjengelig eksternt.

## Sammendrag

Den lokale serveren håndterer kalkulatorverktøykall over Streamable HTTP.

## Hva nå

Fortsett med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->