# Lab 3: Bygg og feilsøk en værserver

Publiser et typet værverktøy, en ressurs og en ledetekst med MCP SDK **2.3.0**,
og undersøk deretter hvordan de fungerer over stdio og Streamable HTTP.
Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Middels. **Tid:** 45–90 minutter, utenom oppsett, nedlastinger,
og klargjøring av skytjenester.

## Læringsmål

- Deklarer begrensninger for inndata og strukturerte verktøyutdata.
- Skill mellom feil under kjøring av verktøy og JSON-RPC-protokollfeil.
- Eksponer en ressurs og en ledetekst sammen med et verktøy.
- Feilsøk en server med gjeldende protokoll uten det eldre håndtrykket.
- Koble til en kompatibel skrivebordsvert uten å anta at genererte Toolkit-filer finnes.

## Forutsetninger

Fullfør [Lab 2](../lab2/README.md). Bruk CPython **3.13.17**, valgfri
debugpy **1.8.22**, og valgfri Inspector **2.18.0** med Node.js **26.14.0 LTS**.
Alle installasjons-/og kjørekommandoene finnes i [værprøvens README](code/weather_mcp/README.md).

## Undersøk serveren

Et MCP- **verktøy** utfører en operasjon, en **ressurs** leverer data identifisert av
en URI, og en **ledetekst** er en gjenbrukbar meldingsmal. Et skjema beskriver
feltene og begrensningene som en klient kan undersøke før den kaller et verktøy.

Åpne [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` er serverklassen på høyt nivå i SDK 2.x; den erstatter 1.x-
`FastMCP` navnet. Funksjonen `get_weather` godtar en avgrenset, ikke-tom
lokasjon og returnerer en Pydantic- `Weather` modell. SDK-et genererer både inndata-
og utdataskjemaer og produserer `structuredContent`.

Verktøyet returnerer deterministiske undervisningsdata i stedet for et tilfeldig værvarsel.
Feltet `source` sier at resultatet ikke er sanntidsvær. Tomme lokasjoner eller lokasjoner som bare inneholder mellomrom,
fører til feil; en feil returneres ikke som en vellykket streng.

Ressursen `weather://guide` beskriver denne begrensningen. Ledeteksten ber modellen om å opplyse om den. Vis og kall alle tre funksjonstypene `weather_report`
med Inspector; ikke forveksle en ledetekstmal med en instruksjon om å kjøre
et verktøy automatisk.
Kjør og koble til

## Følg

oppsettet for eksempelet [Inngangspunktet støtter](code/weather_mcp/README.md#install-and-run).
, og `stdio`, `http`aliaset. `streamable-http` HTTP lytter på
, med eksplisitte Host- `http://127.0.0.1:3001/mcp`og Origin-kontroller,/JSON-svar og tilstandsløse forespørsler.
I en Toolkit Agent Builder med gjeldende protokoll legger du til dette endepunktet som en egendefinert

Streamable HTTP MCP-server og velger en tilgjengelig modelldistribusjon. Spør:
Kontroller at svaret opplyser om at dataene er syntetiske.
`What does the Seattle weather fixture say, and is it a live forecast?`
Hvis du ikke har en godkjent distribusjon, hopper du over Agent Builder og bruker

Inspector eller de automatiserte testene nedenfor. Eksempelet inneholder ingen
automatisk startprofil for Agent Builder.
Feilsøk og verifiser

## Bruk

Inspector-kildeoppsettet og CLI-kommandoene [Finn serveren, vis verktøy](../inspector/README.md).
ressurser/og ledetekster, kall/, les `get_weather`og hent
`weather://guide`med en lokasjonsparameter. `weather_report` Undersøk det strukturerte verktøyinnholdet og tilgjengelige hurtigbufringshint. Inspector-
CLI-et kan utelate wire-konvoluttens
Forvent følgende for Seattle: `resultType: "complete"`.
, og en `temperature_c` 21, `condition` `Sunny`som identifiserer resultatet som et undervisningsdatasett. De samme verdiene er ikke et `source`
værvarsel for noen by.
Feilsøkingsinstruksjonene for

eksempelet [starter bare debugpy på loopback. Sett et stoppunkt i](code/weather_mcp/README.md#debug-and-test)
, koble til `get_weather`VS Code, og kall det fra klienten din. At en feilsøkingsprosess starter, er ikke
bevis på at en visuell vert er koblet til.
Kjør fra valideringsmiljøet i modulens rotmappe:

Dette er faktiske SDK-ruter, ikke bare kall til Python-funksjonen. Testene dekker

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

gjeldende metadata og rutingheadere, ressurser
og ledetekster, ugyldige inndata,/feilen for manglende ressurs
og uavhengige HTTP-forespørsler uten `-32602`initialisering eller økt-ID.
Kontroller og feilsøk

## Hvorfor eksponere både et verktøy og en ressurs? Verktøyet returnerer en strukturert

observasjon for en lokasjon; ressursen forklarer hvordan den skal tolkes. Ledeteksten
er en mal og kaller ikke verktøyet i seg selv. En tom lokasjon er
en feil, ikke et værvarsel.
Hvis HTTP-porten er opptatt eller Inspector ikke kan koble til, stopper du den andre lytteren

og kontrollerer URL-en og transporten i
feilsøkingsveiledningen for eksempelet
[Du har utforsket alle tre funksjonstypene og begrensningene deres. Gå tilbake til](code/weather_mcp/README.md#troubleshooting).

forrige leksjon: Lab 2
[, eller fortsett til](../lab2/README.md)Lab 4: Automatiser en utviklingsarbeidsflyt
[Lab 4: Automatiser en utviklingsarbeidsflyt](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->