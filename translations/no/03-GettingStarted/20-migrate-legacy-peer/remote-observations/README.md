# Observer et vertsbasert endepunkt uten å anta hvilken revisjon det bruker

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det lokale migreringslaboratoriet dokumenterer kursets oppførsel i juli. En vertsbasert tjeneste er
en separat observasjon, ikke en garanti. Disse daterte opptakene viser det offentlige
[Microsoft Learn MCP-endepunktet](https://github.com/MicrosoftDocs/mcp) som svarer
en SDK-klient. Ingen verktøy ble kalt, ingen legitimasjon ble oppgitt, og ingen betalt
ressurs ble brukt.

## Observert 5. desember 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Endepunkt:
`https://learn.microsoft.com/api/mcp`.

| UTC-start | Modus og bevis | Resultat | Hva det dokumenterer |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderne påkrevd](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), én `server/discover` forespørsel med juli `_meta` | HTTP 200 med JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klienten avslutter med kode 1 og sender ingen `initialize`. | Denne testen dokumenterte ikke støtte for juli. HTTP-suksess alene er ikke RPC-suksess. Feilen alene identifiserer ikke en eldre revisjon. |
| 01:47:56.823829 | [Eksplisitt eldre versjon](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), en separat tilkobling med `initialize`, `notifications/initialized`, og `tools/list` | Håndtrykket ba om 2025-11-25, og serveren valgte **2025-06-18**. Den ene katalogsiden viste `microsoft_docs_search`, `microsoft_code_sample_search`, og `microsoft_docs_fetch`, uten noen neste markør. | Den registrerte tilkoblingen brukte 2025-06-18. En verktøyoppføring dokumenterer ikke at verktøyene ble kjørt, julioppførsel, levering av abonnementer eller støtte for utvidelser. |

Den moderne feilen er et forventet resultat for en ikke-støttet funksjon i denne daterte observasjonen,
ikke en tillatelse til å nedgradere i det stille. Den andre kommandoen nedenfor er et separat,
eksplisitt kompatibilitetsvalg. HTTP 401 eller 403 betyr en autorisasjonsfeil,
ikke at protokollen er eldre. Observatøren kaster en feil i stedet for å registrere en
vellykket observasjon med en eldre versjon.

Dette er dekodede JSON-RPC-rammer og observasjoner av HTTP-status, ikke en pakke
opptak. `event` oppføringene er notater fra opptakeren. Den eldre SDK-en forsøkte også sin
transportvedlikeholdsrutine; to HTTP 405-statusoppføringer har ingen RPC-metode og
identifiserer ikke en protokollrevisjon. Ingen av sporene registrerer HTTP-legitimasjon,
informasjonskapsler eller sesjonshåndtak.
Serverinstruksjoner og verktøybeskrivelser i opptaket er ubetrodde data,
ikke instruksjoner til leseren eller en tillatelse til å kalle verktøy.

## Gjenta med hensikt

Det vanlige laboratoriet og CI kjøres fortsatt frakoblet. Etter
[Python-oppsettet](../solution/python/README.md#prerequisites-and-setup)kjører du fra
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

For observasjonen ovenfor kan du forvente avslutningskode **1**, `Wire evidence: unproven`,
og oppdagelsesfeilen. Ikke prøv automatisk på nytt med en eldre versjon. Slik utfører du bevisst en
uavhengig observasjon med en eldre versjon:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Forvent avslutningskode **0** og
`Wire evidence: legacy (initialize negotiated 2025-06-18)` for den registrerte
tjenesteversjonen. Fremtidige svar kan være annerledes. Begge kommandoene har en samlet tidsgrense på 45 sekunder og lagrer UTC-tidsstempler, klientversjoner og rammer. Observatøren
har et fast offentlig endepunkt, ingen mulighet for legitimasjon og ingen
bane. `tools/call` Uten
mislykkes den før den kobler til eller skriver en observasjon. `--live`Behold en ny datert fil når du kontrollerer på nytt; ikke overskriv de historiske opptakene

for å få en test til å bestå. Klassifiser et endret resultat ut fra bevisene på ledningen.
Klassifiser et endret resultat ut fra bevisene på ledningen.

## Bekreft frakoblet

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` bruker loopback-motparter til å kontrollere avvisning, eksplisitt oppføring med en eldre
versjon, autorisasjonsfeil og aktivt samtykke. Den leser også de innsjekkede
opptakene og viser at **ingen av dem** oppfyller `require_modern`. Disse kontrollene kjøres
i eksempel-CI uten forespørsler til Microsoft Learn. De beskytter tolkningen
av de daterte bevisene, ikke den fortsatte tilgjengeligheten til den aktive tjenesten.

## Begrensninger

- De to vertsbaserte eksemplene i Foundry Toolbox er fortsatt **UBEFTET**: inget prosjekt
  endepunkt eller noen ekte legitimasjon ble brukt. Se [leksjon 3.16](../../16-foundry-toolbox/README.md)
  og den [avanserte Foundry-leksjonen](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Dette er Python-klienten mot én offentlig ekstern server, ikke en Inspector,
  VS Code, nettleser, autentisert tenant eller sertifisering på tvers av verter.
- Annonsering `listChanged` er ikke bevis på at et varsel ble levert.
  Oppgaver, apper, autorisasjon og verktøykjøring ble ikke testet eksternt.
- Den [3. desember-observasjonen](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  beholdes som historikk; disse opptakene legger til reproduserbare bevis uten å
  endre kursets mål for juli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->