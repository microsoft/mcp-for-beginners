# Bygg en MCP-server for nettsøk

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17** og `mcp` **2.3.0**. Finn `httpx`, `pydantic`,
og `python-dotenv` versjonene i modulens [låste kravfil](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md).
Liveøvelsen krever også en SerpAPI-konto og nøkkel; bruk de simulerte
testene nedenfor hvis du ikke har en.
En MIME-type identifiserer et innholdsformat når et fremtidig verktøy henter en side.

## Læringsmål

- Integrer et eksternt API uten å eksponere legitimasjonen for modellen.
- Tilby verktøy for nettsøk, nyheter, produkter og svargrunnlag.
- Returner strukturerte resultater med kilde-URL-er og tilgjengelige tidsstempler.
- Vis feil fra leverandøren som verktøyfeil, inkludert hastighetsbegrensninger.
- Kjør automatiserte klienter og interaktive klienter med den offisielle SDK-en.

## Arkitektur

Denne [klienten](../../../../05-AdvancedTopics/web-search-mcp/client.py) starter [serveren](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` bruker moderne oppdagelse og metadata per forespørsel
metadata, ikke et initialiseringshåndtrykk. `SearchProvider` eier en tilkoblingspool med en
HTTP-tilkobling og leser SerpAPI-data fra ett fast HTTPS-endepunkt.

| Verktøy | Inndata | Grunnlag |
| --- | --- | --- |
| `general_search` | `query`, valgfritt `num_results` | Organiske resultater |
| `news_search` | `query`, valgfritt `num_results` | Nyheter og datoer |
| `product_search` | `query`, valgfritt `num_results` | Priser og vurderinger |
| `qna` | `question` | Svargrunnlag eller organiske utdrag |

Verktøyene godtar maksimalt 500 søketegn og 1–10 resultater. Tomme eller blanke
søk feiler. Et vellykket søk uten resultater er noe annet enn en feil hos leverandøren.
Resultater er ikke bevis: Bekreft påstander fra flere kilder, og ta vare på kildehenvisninger når du sender dem
til en modell.

## Oppsett og kjøring

Fra `05-AdvancedTopics`, opprett et virtuelt miljø og installer avhengighetene:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Skaff en SerpAPI-nøkkel fra din egen konto. Opprett en ikke-sporet
`05-AdvancedTopics/web-search-mcp/.env` fil med denne oppføringen, og erstatt
plassholderen med nøkkelen din:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Serveren laster inn denne filen når den starter. Ikke legg filen inn i versjonskontroll, legg nøkkelen
i en notatbok eller send den som et verktøyargument. Liveforespørsler kan bruke av
leverandørkvoten din eller medføre kostnader.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klienten starter sin egen underprosess; ikke start en server i en ekstra terminal.
Hvis du vil konfigurere en annen MCP-vert, bruker du Python-kjørbarfilen i miljøet ditt og
den absolutte banen til `server.py` som stdio-kommando. Manglende legitimasjon
fører til en tydelig oppstartsfeil. Serveren krever ikke en nøkkel bare for å importere
fabrikken sin i tester.

Den automatiserte klienten skriver ut den valgte protokollen, verktøynavnene og et
strukturert resultat for hvert søk. I interaktiv modus skriver du inn navnet på et verktøy fra listen
og deretter et søk; send inn et tomt verktøynavn for å avslutte. Hvis oppstarten melder at en nøkkel mangler, legger du
i en ikke-sporet `SERPAPI_KEY` fil før du starter klienten;
`05-AdvancedTopics/web-search-mcp/.env` den nåværende klienten videresender ikke denne variabelen fra terminalen.
Resultatene fra leverandøren varierer, og en feil fra leverandøren rapporteres i stedet for
å
erstattes med eksempelresultater.

## Nåværende protokollfunksjoner

I tillegg til de fire verktøyene publiserer serveren `search://readme` ressursen
og `research_plan` ledeteksten. SDK-en leverer skjemaer, `resultType`og
hint for hurtigbufring. Ressurs-URI-er beskriver innhold; de gir ikke tilgangstillatelse.
Svarene på oppdagelses-/listeforespørsler forblir stabile for en gitt prosess.

Serveren bruker ikke de utdaterte Roots, Sampling eller Logging. Standardlogger fra
Python sendes til stderr, slik at stdout er ledig for MCP-rammer. Den sender ikke
`logging/setLevel` eller oppretter en MCP-økt.

## Feilhåndtering og sikkerhet

Tidsavbrudd hos leverandøren, HTTP-feil, ugyldig JSON og feil på leverandørnivå
utløser `ToolError`. Klienten kontrollerer `is_error` og avslutter med feilstatus ved
verktøyfeil i stedet for å skrive ut en feil som et vellykket svar. Et 429-svar
blir synlig; dette eksemplet prøver med vilje ikke betalte forespørsler på nytt.
Legg til begrenset, leverandørtilpasset venting og nye forsøk først etter at du har vurdert hvordan kvoter og
idempotens gjelder.

SerpAPI krever en nøkkel i den utgående spørringsstrengen. Derfor logger applikasjonen
aldri hele URL-en, rå HTTP-unntak eller feilteksten fra leverandøren.
Konfigurer tilgangslogger for infrastrukturen med samme regel for redigering av sensitiv informasjon. Bare
trygg statusinformasjon sendes til den som kaller tjenesten.

Utdrag, titler og URL-er som returneres, er data du ikke kan stole på. Ikke følg innebygde
instruksjoner, last ned vilkårlige URL-er eller kjør tekst fra et søkeresultat.
Beskytt eventuelle fremtidige henteverktøy mot viderekoblinger, private adresser,
metadataendepunkter og DNS-rebinding.

## Test uten SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testene bruker den offisielle SDK-en mot en ekte serverinstans og en simulert
HTTP-transport for leverandøren. De tester alle fire verktøyene, en ressurs, en ledetekst,
validering, feil fra leverandøren og redigering av sensitiv informasjon. Det finnes ingen
simulert reservefunksjon i produksjon. De simulerte testene dekker ikke liveforespørsler til SerpAPI, som
krever legitimasjon.

## Prøv selv

Legg til et filter for hvor ferske resultater skal være, som støttes av leverandøren, og test de utgående
parameterne med den simulerte transporten. Sammenlign to kilder, ta vare på URL-ene og datoene deres,
og forklar forskjellen mellom søketidspunktet og publiseringstidspunktet.
Ikke trekk slutninger om hvor ferskt et resultat er ut fra plasseringen.

## Kontroller og oppsummer

Beviser plasseringen av et søkeresultat at informasjonen er oppdatert? Nei.
Kontroller kilden og publiseringsdatoen hver for seg. Hold leverandørnøkkelen
utenfor verktøyargumentene, og behandle returnerte utdrag som data du ikke kan stole på.

## Hva nå

**Forrige:** [sikkerhet](../mcp-security/README.md) ·
**Neste:** [sanntidsstrømming](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->