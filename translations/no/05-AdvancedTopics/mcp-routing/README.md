# Ruting av MCP-verktøyforespørsler

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17** og `mcp` **2.3.0** fra modulens
[krav](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger,
og klargjøring av skytjenester. Fullfør [modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
Ruting velger destinasjonen som håndterer en forespørsel.
Tilbakepressing reduserer eller avviser nytt arbeid når en tjeneste når kapasitetsgrensen.
En idempotent operasjon kan gjentas uten å forårsake en ekstra virkning.

## Læringsmål

- Implementere innholdsbasert ruting til kjente tjenester.
- Skille mellom applikasjonsruting og HTTP-metode/navneruting.
- Planlegge lastbalansering med tidsfrister, helsesjekker og tilbakepressing.
- Bruke autorisering før en backend velges.

## Kjør eksempelet

Den [avanserte serveren](../../../../05-AdvancedTopics/samples/advanced_server.py) eksponerer
`route_query` verktøyet via den offisielle MCP SDK-en. Emumtypen for emner velger
én av to kjente backender, `weather` eller `security`, og returnerer både tekst og
en kildeidentifikator. Destinasjoner som ikke støttes, avvises ved skjemavalidering.

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klienten skriver ut protokolloppdagelsen og fixture-dokumentene; den kaller ikke
kalle `route_query`. Testen kaller verktøyet med `security` og kontrollerer at
resultatets `source` er `security`; den kontrollerer også at en vilkårlig URL blir
avvist. Forvent pytest-sammendraget for bestått/ikke bestått. Hvis/ikke bestått-sammendraget. Hvis `mcp` ikke kan importeres,
aktiverer du miljøet i [moduloppsettet](../README.md#run-and-validate).

Den [Foundry-broen](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
viser en modell som velger dette verktøyet, med en eksplisitt tillatelsesliste og godkjenning
før verten utfører kallet. Modellen kan ikke oppgi en vilkårlig
destinasjons-URL eller endre hvilke verktøy som er tillatt.

## Rutingslag

| Lag | Ansvar |
| --- | --- |
| MCP HTTP-transport | Koble `Mcp-Method`/`Mcp-Name` til operasjonen |
| Applikasjonspolicy | Kontroller identitet, tillatelser, inndata og destinasjoner |
| Innholdsruter | Velg en kvalifisert backend for det forespurte emnet |
| Lastbalanserer | Velg en frisk replika innenfor den autoriserte backenden |
| Klient for leverandør | Begrens forespørsler; bruk tjenestespesifikk legitimasjon |

Rutingheadere er ikke identitetsbekreftelser. Ikke bruk modellgenererte headere
til å omgå policyen. Et emne- eller dokumentnavn velger kontekst, ikke privilegier.

## Skaler beslutningen på en trygg måte

Bruk eksplisitte rutingsregler før du innfører en modellbasert klassifikator.
Mål klassifikatorens feilrate, ventetid og kostnad mot merkede forespørsler. Hvis en
klassifikator ikke kan velge med sikkerhet, returnerer du en tydelig melding om at forespørselen ikke støttes
eller ber om en avklaring gjennom en
[forespørsel med flere rundreiser (MRTR)](../mcp-protocol-features/README.md). I en
MRTR ber serveren om inndata, og klienten prøver på nytt med svaret.
Ikke send sensitive data i stillhet til en annen leverandør.

Bruk målt kødybde, ventetid og helsetilstand for lastbalansering innenfor en autorisert backend.
Begrens samtidighet og antall nye forsøk; et verktøykall med eksterne
bivirkninger krever idempotens før failover. Kretsbrytere må rapportere
at tjenesten er utilgjengelig, ikke returnere oppdiktede resultater.

MCP tilbyr ikke lenger en protokolløkt for tilknytning. Plasser påkrevd
tilstand på tvers av kall i en autorisert, delt backend og send en
[serveropprettet referanse](../mcp-root-contexts/README.md). Oppdagelses- og verktøy
katalogene må ikke variere med en tilkobling.

## Øv

Legg til et tredje emne på tillatelseslisten, og test deretter rutingen og avvisningen av en
vilkårlig URL. Utform en backend med to replikaer, og spesifiser tidsfristen,
grensen for samtidighet, helsepolicyen og reglene for nye forsøk. Det lokale eksempelet måler ikke
belastning eller tester distribuert failover; test dette mot
distribusjonen din før du baserer deg på det.

## Kontroller og oppsummer

Kan en modell velge en vilkårlig backend-URL i dette eksempelet? Nei. Verktøyet
godtar bare emnene `weather` og `security` . Rutingen velger en
destinasjon etter policykontroller; selve rutingsvalget er ikke autorisering.

## Hva nå

**Forrige:** [eksplisitt kontekst](../mcp-root-contexts/README.md) ·
**Neste:** [kalle en modell direkte](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->