# Tilstandsløs kjerne i TypeScript

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær moderne forhandling, metadata per kall, eksplisitte håndtak og round-robin
ruting. Les [leksjonen og advarselen om identitet kun lokalt](../../README.md)
før du kjører HTTP-modus.

## Forutsetninger og oppsett

Bruk Node.js 26.14.0 og Python 3.13.17 for testkjøreren i standardbiblioteket.
I denne katalogen:

```powershell
npm ci
npm run build
```

Modulære klient/server/kjernepakker er låst til 2.4.0, Node-adapteren til
2.1.2, Zod til 4.6.7 og TypeScript til 6.0.3. Den nedre grensen for støtte i den modulære SDK-en
er 2.0.0; eksemplet bruker det nyere målet i repositoriet.

Den `cross-spawn` overstyringen låser til oppstrømsutgivelses-commiten 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i tråd med konvensjonen i repositoriet
for den oppdaterte avhengigheten for oppstart av Windows-prosesser. npm bekrefter
arkivintegriteten i lockfilen; det er ikke nødvendig å omgå TLS.

## Kjør

```powershell
npm run client
```

Klienten undersøker en ekte STDIO-server med automatisk forhandling som bare støtter moderne versjoner.
Forvent oppdagelse, de to verktøynavnene og et resultat som inneholder `guide`.

For HTTP lar du denne serveren kjøre:

```powershell
npm start -- --http
```

I en annen terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Forvent `guide` i resultatet. Testene bekrefter at den returnerte replikaen er forskjellig
fra replikaen som ble opprettet. Stopp serveren med Ctrl+C.

## Bekreft

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Forvent fem beståtte tester fra `test_protocol.py`, deretter én bestått test fra
den delte `test_transcript.py`, og to oppførte verktøy. Testene starter og stopper
sine egne servere. API-opphav og begrensninger for dokumentasjonen finner du i [leksjonen](../../README.md#inspector-and-source-provenance).

## Hvorfor serveren pakker inn STDIO-transporten

Spesifikasjonen sier at en server **MÅ** besvare en forespørsel hvis protokollversjon den
ikke implementerer, med `UnsupportedProtocolVersionError` (`-32022`), og at
den godtar eller avviser hver forespørsel uavhengig
([Forhandling av protokollversjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0s `serveStdio` kontrollerer versjonen bare når tilkoblingen åpnes.
Etter den første moderne forespørselen sender den senere forespørsler videre uten å kontrollere dem.

`server.ts` sender derfor en liten `VersionCheckedStdio` transport til
`serveStdio`. Den returnerer `-32022` for enhver forespørsel som oppgir en protokollversjon som ikke støttes
versjon og videresender alt annet. I den delte transkripsjonen
`unsupported-version` mislykkes trinnet uten den. HTTP-behandleren kontrollerer allerede hver
forespørsel, så den trenger ingen wrapper. Den
[TypeScript-migreringsoversikten](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
har detaljene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->