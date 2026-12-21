# Overvåking og observerbarhet

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfrie Inspector **2.18.0**.
Start med telemetrien som allerede sendes ut av
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) og [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Beregn 45–90 minutter, utenom oppsett og klargjøring. Fullfør
[testingen](../08-Testing/README.md); den valgfrie skyøvelsen krever også
en godkjent Azure Monitor-ressurs og en separat konfigurert eksportør.

## Læringsmål

- Planlegg integrering med Application Insights.
- Utform strukturerte logger som ivaretar personvernet.
- Samle inn meningsfulle ytelsesmålinger.
- Konfigurer handlingsrettede varsler.
- Bygg driftsdashbord.
- Etabler runbooks for feilsøking av hendelser.

## Observer den implementerte lokale banen

Verktøyoperasjonens wrapper måler forløpt tid med en monoton klokke og
logger et stabilt verktøynavn og varighet til stderr. Forventede feil logger en feil
type; database-/leverandøradaptere redigerer private svardetaljer fra den
verktøyrettede feilmeldingen. Prosessen skriver aldri diagnostikk til MCPs stdout-
kanal.

`tool_finished` betyr at operasjonen ble avsluttet, **ikke** at den var vellykket. Korrelér
med `tool_failed` og verktøyresultatet; ikke bruk antallet fullførte hendelser
som et mål på suksess. En produksjonseksportør bør registrere en eksplisitt, avgrenset
utfallsmerking og forespørselskorrelasjon i ett hendelses-/spor.

Rapportverktøyet skriver også et renset radantall (`sales_summary row_count=N`)
til stderr via den samme operatørloggeren. Det sender ikke protokollens logg-
varsler, fordi MCPs loggefunksjon er foreldet i 2026-07-28.
En forespørsel som oppgir `io.modelcontextprotocol/logLevel` metadata-nøkkelen
mottar fortsatt ingen varsler, og ingenting endrer operatørloggingen eller oppretter
vedvarende loggetilstand.

Kjør wire-testen for å observere denne atferden. Den fanger opp serverens stderr
og kontrollerer at stdout bare inneholder JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Dette er driftssignaler, ikke et varig hendelseslager av revisjonskvalitet eller
uavhengig bevis på autorisasjon. Inkluder aldri SQL-verdier, rå prompter,
vektorer, tokens, DSN-er, kundedata eller sensitive verktøyresultater i telemetrien.

## Legg til Application Insights som en eksplisitt øvelse

En **eksportør** sender telemetri fra et program til en observerbarhetstjeneste.
Application Insights er Azure-tjenesten som brukes i denne valgfrie øvelsen.
Et **histogram** grupperer målinger i intervaller og gjør det enklere å se fordelingen deres.

For et godkjent Azure-miljø følger du den gjeldende
[Azure Monitor OpenTelemetry-veiledningen for Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Velg og lås en kompatibel Azure Monitor-distribusjon i en separat, gjennomgått
avhengighetsendring, og konfigurer den én gang ved oppstart av prosessen. Denne lokale appen
installerer ikke en skyeeksportør og gir ikke inntrykk av å ha sendt telemetri.

1. Identifiser den godkjente Application Insights-ressursen og retningslinjene for/tilgang
   og oppbevaring. Oppgi eksportørkonfigurasjonen gjennom beskyttede prosessinnstillinger.
1. Instrumenter verktøyets start/og avslutning, tilkoblingspoolhenting, SQL-kjøring og leverandør-
   kall med overordnede/og underordnede spor. Ikke registrer databasesetninger eller forespørsels-
   innhold som inneholder sensitive verdier.
1. Knytt lokale hendelser for utfall og/varighet til tellere og histogrammer med avgrensede
   verktøy-/statusetiketter. Hold butikk-/kunde-/og produkt-ID-er utenfor måleetikettene.
1. Bekreft kontekstoverføring ved samtidige forespørsler og kansellering; ingen bruker-
   eller leietakerkontekst skal forbli knyttet til en gjenbrukt tilkoblings-/oppgave.
1. Generer en syntetisk vellykket forespørsel, en avvist butikk, et tidsavbrudd og en leverandørfeil.
   Bekreft mottak, redigering, sampling og oppførsel ved/avslutning og tømming av buffer.

Denne øvelsen krever at du installerer og konfigurerer en eksportør og bekrefter
at Application Insights mottar hendelsene. Følg de installerte
SDK-/eksportørens gjeldende API-er i stedet for å kopiere spekulær instrumentering.

## Velg målinger som gir svar på driftsrelaterte spørsmål

| Spørsmål | Signal | Kontroller før varsling |
| --- | --- | --- |
| Mottar brukerne rapporter? | Kall per verktøy/utfall og feilandel | Minimum antall forespørsler og manglende telemetri |
| Er databasen overbelastet? | Ventetid på tilkoblingspool og kommandovarighet | Antall replikaer, maksimal poolstørrelse og grense for databasetilkoblinger |
| Blir søket tregere? | Leverandørforsinkelse/429-feil og spørringsvarighet | Kvoter, størrelsen på vektorkorpuset og indeksplan |
| Blir en grense forsøkt omgått? | Avvist butikk/token/opprinnelseshendelser | Korrelasjon og falske positiver uten å eksponere hemmeligheter |
| Førte en utgivelse til regresjon? | Forsinkelse/sammenligning av feil etter revisjon | Lignende forespørselsmiks, tidsvindu og utvalgsstørrelse |

Et dashbord bør vise forespørselsvolum, feil, persentiler for forsinkelse, ventetid i
databasen, struping hos leverandøren og distribusjonsrevisjon. Skill mellom ingen aktivitet
og manglende telemetri. Bruk målte grunnlinjer og tjenestenivåmål,
ikke oppdiktede prosentvise/forsinkelsesterskler kopiert fra et eksempel.

## Lag en handlingsrettet runbook

For hvert varsel bør du registrere den berørte tjenesten, alvorlighetsgraden, ansvarlig, triagespørring,
trygg skadebegrensning, eskaleringsvei og verifisering av gjenoppretting.

Ved økte verktøyfeil bør du sammenligne verktøyutfall med feil i tilkoblingspoolen/og hos leverandøren.
Ved trege svar bør du skille mellom henting fra tilkoblingspoolen, databasetid, innebyggingstid
og tid i vertens/gateway. Ved bekymring for isolasjon bør du begrense tilgangen gjennom den
godkjente prosessen og bevare rensede bevis; deaktiver aldri RLS for å gjenopprette
tilgjengeligheten.

En eksportørfeil må ikke i det stille fremstå som sunn inaktivitet. Overvåk
eksport-/feil ved tømming av buffer uavhengig, og definer en avgrenset policy for å/forkaste data.
Revisjons- og overvåkingslegitimasjon må ha minst mulige rettigheter og begrenset oppbevaringstid.

## Øvelse

Registrer en lokalt vellykket rapport, en avvist butikk og en avhengighetsfeil
uten å registrere private argumenter. Lag et dashbord og en varslingsregel basert på
disse hendelsesfeltene. For skyøvelsen observerer du de samme syntetiske tilfellene
i den tiltenkte ressursen.

Sjekk forståelsen din: `tool_finished` omfatter både vellykkede og mislykkede
operasjoner. Det kan ikke i seg selv fungere som en teller for vellykkede operasjoner.

## Dette har du lært

Telemetri er nyttig når den ivaretar forespørselsgrenser, personvern og betydningen av
utfallet. [Forrige: distribusjon](../10-Deployment/README.md) |
[Neste: anbefalte fremgangsmåter](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->