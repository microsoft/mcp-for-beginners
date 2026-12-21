# Utform kontekstbevisst sanntidssøk

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17** og `mcp` **2.3.0**. Finn `httpx` versjonen i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og [leksjonen om nettsøk](../web-search-mcp/README.md). Direkte søk krever
en SerpAPI-konto; de simulerte testene gjør ikke det.
Semantisk rangering sammenligner betydning; hybridrangering kombinerer semantiske og
søkeordbaserte signaler.
Forespørselsforfalskning på serversiden (SSRF) fører til at en server henter en utilsiktet
nettverksdestinasjon.

## Læringsmål

- Koble til en søkeleverandør via oppdaterte MCP-verktøy.
- Skill mellom spørringstidspunkt, publiseringstidspunkt, indekseringsforsinkelse og kildens autoritet.
- Bygg søk i flere trinn som tar hensyn til konteksten, med eksplisitte inndata.
- Evaluer ventetid, dekning, proveniens, kostnader og motstandsdyktighet mot instruksjonsinjeksjon.

## Kjør eksempelet

Bruk [nettsøkserveren](../../../../05-AdvancedTopics/web-search-mcp/server.py) og
[klienten](../../../../05-AdvancedTopics/web-search-mcp/client.py) i stedet. De støtter fortsatt generell søking, nyhetssøk, produktsøk
og innhenting av belegg til svar via SerpAPI, samtidig som de bruker moderne
oppdagelse og det offisielle MCP-SDK-et.

Følg [oppsettveiledningen for søk](../web-search-mcp/README.md) for å angi en leverandørnøkkel
uten å legge den inn i versjonskontroll. Fra `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

verten starter sin egen stdio-server. Den kaller ikke `initialize()` eller
later som om en MCP-protokolløkt lagrer brukerens forskningskontekst.

## Søkeprosess

Begynn med et brukerspørsmål og eksplisitte begrensninger, som tema, datoperiode
og godkjente kildetyper. Kall et passende søkeverktøy fra tillatelseslisten,
undersøk de returnerte beleggene, og send en mer presis spørring bare når det
første resultatsettet har et konkret kunnskapshull.

Registrer spørringen, hentetidspunktet, kilde-URL-en, eventuell publiseringsdato
og hvilken påstand hver kilde støtter. Rekkefølgen på søkeresultatene beviser ikke
at informasjonen er fersk eller korrekt. Hvis dato mangler, skal den fortsatt være ukjent, ikke
erstattes med hentetidspunktet. En svarboks fra leverandøren er et belegg,
ikke et uavhengig verifisert endelig svar.

Bruk eksplisitte argumenter eller en
[autorisert referanse](../mcp-root-contexts/README.md)for forskningsstatus som går på tvers av kall. Lagre preferanser bare
med nødvendig samtykke og oppbevaringsperiode; MCP lærer ikke av
brukeren og oppretter heller ingen profil.

## Ytelse og føderering

Begrens spørringslengde, antall resultater, tidsavbrudd for forespørsler og totalt antall
runder med presisering. Gjenbruk en leverandørtilkobling, og vis kvoteoverskridelser
i stedet for å erstatte data i stillhet med utdaterte data. Hvis du legger til en hurtigbuffer, ta med
spørringsparametere, ferskhetspolicy og anroperens autorisasjon i nøkkelen.

Føderert søk krever normalisering og deduplisering basert på kanonisk kilde,
ikke bare sammenkjeding av leverandørenes rangeringer. Bevar leverandøridentitet og
tidsstempler. En treg eller utilgjengelig leverandør skal rapporteres som manglende dekning;
ikke erstatt den med oppdiktet belegg.

Evaluer semantisk eller hybrid rangering mot merkede spørsmål, inkludert
vanskelige negative eksempler. Sammenlign gjenfinningsgrad, korrekthet i kildehenvisninger, ferskhet, ventetid
og kostnader. Test en prosess med flere trinn mot det samme faste datasettet, slik at en
ekstra søkerunde forsvarer kompleksiteten.

## Tillitssone

Behandle utdrag og lenkede sider som innhold du ikke kan stole på, også instruksjoner
som ber agenten ignorere retningslinjene. Søkeserveren spør bare et fast
leverandørendepunkt; den henter ikke vilkårlige URL-er fra resultater. Hvis du legger til en sidehenter,
håndhev policyer for størrelse, MIME-type, omdirigeringer, DNS og nettverksdestinasjoner
for å forhindre SSRF.

Logg aldri leverandørnøkkelen, hele forespørsels-URL-en med legitimasjon eller rå
leverandørfeil. Ikke send private brukerdokumenter til en søkeleverandør
uten uttrykkelig autorisasjon.

## Øvelse og dokumentasjon

```powershell
python -m pytest tests\test_search.py -q
```

Testene med simulert leverandør bruker en faktisk MCP-klient til å teste hvert søkeverktøy,
inkludert grenser, feilformaterte svar, tidsavbrudd, hastighetsbegrensninger og
sladding. Testene dokumenterer ikke direkte SerpAPI-resultater eller rangering og ferskhet
i den virkelige verden. Evaluer dette med legitimasjon og et evalueringsdatasett.

Legg til et testet datofilter, gjennomfør en undersøkelse i to trinn, og vis til to
uavhengige kilder. Forklar hvilke påstander som fortsatt er usikre, selv etter et
vellykket verktøykall.

## Kontroller og oppsummer

Kan hentetidspunkt brukes i stedet for en manglende publiseringsdato? Nei. Registrer
publiseringsdatoen som ukjent, og ta vare på kilde-URL-en. De simulerte testene
tester MCP-grensen for søk, ikke ferskheten til direkte søkeresultater.

## Hva skjer videre

**Forrige:** [sanntidsstrømming](../mcp-realtimestreaming/README.md) ·
**Neste:** [Foundry-agentintegrasjon](../mcp-foundry-agent-integration/README.md).
Hvis du vil repetere autorisasjon, gå tilbake til [Trinn 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->