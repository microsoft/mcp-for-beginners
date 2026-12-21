# Byg en MCP-server til websøgning

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17** og `mcp` **2.3.0**. Find versionerne af `httpx`, `pydantic`,
og `python-dotenv` i modulets fastlåste krav [fastlåste krav](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloudmiljø. Gennemfør [Modul 09](../../09-CaseStudy/README.md).
Den praktiske øvelse kræver også en SerpAPI-konto og en nøgle; brug de simulerede
tests nedenfor, hvis du ikke har en.
En MIME-type identificerer et indholdsformat, når et fremtidigt værktøj henter en side.

## Læringsmål

- Integrer et eksternt API uden at eksponere dets legitimationsoplysninger for modellen.
- Stil værktøjer til web-, nyheds-, produkt- og svarbelæg til rådighed.
- Returner strukturerede resultater med kilde-URL'er og tilgængelige tidsstempler.
- Vis fejl fra udbyderen som værktøjsfejl, herunder hastighedsbegrænsninger.
- Kør automatiserede og interaktive klienter med det officielle SDK.

## Arkitektur

Klienten [klienten](../../../../05-AdvancedTopics/web-search-mcp/client.py) starter [serveren](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` bruger moderne opdagelse og metadata pr. anmodning
i stedet for et initialiseringshåndtryk. `SearchProvider` ejer en samlet
HTTP-forbindelse og læser SerpAPI-data fra ét fast HTTPS-slutpunkt.

| Værktøj | Input | Belæg |
| --- | --- | --- |
| `general_search` | `query`, valgfrit `num_results` | Organiske resultater |
| `news_search` | `query`, valgfrit `num_results` | Nyheder og datoer |
| `product_search` | `query`, valgfrit `num_results` | Priser og bedømmelser |
| `qna` | `question` | Svarbelæg eller organiske uddrag |

Værktøjerne accepterer forespørgsler på højst 500 tegn og 1-10 resultater. Tomme forespørgsler eller forespørgsler, der kun indeholder mellemrum,
afvises. En tom søgning, der lykkes, er noget andet end en fejl fra udbyderen.
Resultater er ikke beviser: efterprøv påstande, og bevar kildehenvisninger, når du sender dem
til en model.

## Opsætning og kørsel

Fra `05-AdvancedTopics`, opret et virtuelt miljø, og installér afhængighederne:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Hent en SerpAPI-nøgle fra din egen konto. Opret en fil, der ikke spores af versionsstyringen,
`05-AdvancedTopics/web-search-mcp/.env` fil med denne post, og erstat
pladsholderen med din nøgle:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Serveren indlæser denne fil ved opstart. Indsend ikke filen til versionsstyring, læg ikke nøglen
i en notesbog, og send den ikke som et værktøjsargument. Live-anmodninger kan bruge af din
udbyders kvote eller medføre gebyrer.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klienten starter sin egen underproces; start ikke en anden server i et separat terminalvindue.
Hvis du vil konfigurere en anden MCP-vært, skal du bruge dit miljøs Python-eksekverbare fil og
den absolutte sti til `server.py` som stdio-kommando. Manglende legitimationsoplysninger
medfører en tydelig fejl ved opstart. Serveren kræver ikke en nøgle blot for at importere
dens fabrik til tests.

Den automatiserede klient udskriver den valgte protokol, værktøjsnavnene og et
struktureret resultat for hver søgning. I interaktiv tilstand skal du indtaste navnet på et værktøj fra listen
og derefter en forespørgsel; indsend et tomt værktøjsnavn for at afslutte. Hvis opstarten melder, at en nøgle mangler, skal du lægge
i en fil, der ikke spores af versionsstyringen, `SERPAPI_KEY` fil
`05-AdvancedTopics/web-search-mcp/.env` før du starter klienten;
den aktuelle klient videresender ikke denne variabel fra terminalen.
Resultaterne fra udbyderen varierer, og en fejl fra udbyderen rapporteres i stedet for
at blive erstattet med eksempelresultater.

## Aktuelle protokolfunktioner

Ud over de fire værktøjer offentliggør serveren ressourcen `search://readme` ressource
og `research_plan` prompten. SDK'et leverer skemaer, `resultType`, og
cachetip. Ressource-URI'er beskriver indhold; de giver ikke adgangstilladelse.
Opdagelses/listesvarene forbliver stabile for en given proces.

Serveren bruger ikke de forældede Roots, Sampling eller Logging. Standard
Python-logfiler sendes til stderr, så stdout er fri til MCP-rammer. Den sender ikke
`logging/setLevel` eller opretter en MCP-session.

## Fejlhåndtering og sikkerhed

Timeouts hos udbyderen, HTTP-fejl, ugyldig JSON og fejl på udbyderniveau
udløser `ToolError`. Klienten kontrollerer `is_error` og afslutter med en fejlkode ved
værktøjsfejl i stedet for at udskrive en fejl som et vellykket svar. Et 429-svar
vises; dette eksempel gentager bevidst ikke betalingsbelagte anmodninger.
Tilføj begrænset, udbydertilpasset backoff, men først efter at have afklaret, hvordan kvoter og
idempotens gælder.

SerpAPI kræver en nøgle i den udgående forespørgselsstreng. Derfor logger applikationen
aldrig den fulde URL, den rå HTTP-undtagelse eller fejlindholdet fra udbyderen.
Konfigurer infrastrukturens adgangslogfiler efter samme regel for redigering af følsomme oplysninger. Kun
sikre statusoplysninger når frem til kalderen.

Returnerede uddrag, titler og URL'er er data, der ikke er til at stole på. Følg ikke indlejrede
instruktioner, download vilkårlige URL'er, og kør ikke tekst fra et søgeresultat.
Beskyt eventuelle fremtidige værktøjer til hentning mod omdirigeringer, private adresser,
metadata-slutpunkter og DNS-rebinding.

## Test uden SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Tests bruger det officielle SDK mod en ægte serverinstans og en simuleret
HTTP-transport fra udbyderen. De afprøver alle fire værktøjer, en ressource, en prompt,
validering, fejl fra udbyderen og redigering af følsomme oplysninger. Der findes ingen
reservefunktion med produktionssimulering. De simulerede tests afprøver ikke live-anmodninger til SerpAPI, som
kræver legitimationsoplysninger.

## Afprøv

Tilføj et aktualitetsfilter, som din udbyder understøtter, og test dets udgående
parametre med den simulerede transport. Sammenlign to kilder, bevar deres
URL'er og datoer, og forklar forskellen mellem søgetidspunkt og offentliggørelses
tidspunkt. Udled ikke aktualitet ud fra et resultats placering.

## Kontrollér og opsummér

Beviser et søgeresultats placering, at oplysningerne er aktuelle? Nej.
Kontrollér kilden og offentliggørelsesdatoen uafhængigt. Hold udbydernøglen
uden for værktøjsargumenterne, og behandl returnerede uddrag som data, du ikke kan stole på.

## Hvad er det næste?

**Forrige:** [sikkerhed](../mcp-security/README.md) ·
**Næste:** [streaming i realtid](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->