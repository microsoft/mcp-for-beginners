# Dirigér MCP-værktøjsanmodninger

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17** og `mcp` **2.3.0** fra modulets
[requirements](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloudressourcer. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør det [lokale testmiljø](../README.md#run-and-validate).
Routing vælger den destination, der håndterer en anmodning.
Backpressure bremser eller afviser nyt arbejde, når en tjeneste når sin kapacitet.
En idempotent handling kan gentages uden at medføre en yderligere effekt.

## Læringsmål

- Implementér indholdsbaseret routing til kendte tjenester.
- Skeln mellem applikationsrouting og routing efter HTTP-metodens/navn.
- Planlæg load balancing med deadlines, sundhedstjek og backpressure.
- Anvend autorisation, før du vælger en backend.

## Kør eksemplet

Den [avancerede server](../../../../05-AdvancedTopics/samples/advanced_server.py) eksponerer
`route_query` værktøjet via den officielle MCP SDK. Dens emneenum vælger
en af to kendte backends, `weather` eller `security`, og returnerer både tekst og
en kildeidentifikator. Destinationer, der ikke understøttes, afvises ved skemavalidering.

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klienten udskriver protokolopdagelsen og fixturedokumenterne; den
kalder ikke `route_query`. Testen kalder værktøjet med `security` og kontrollerer, at
resultatets `source` er `security`; den kontrollerer også, at en vilkårlig URL bliver
afvist. Forvent pytest's oversigt over beståede/og fejlede tests. Hvis `mcp` ikke kan importeres,
skal du aktivere miljøet i [modulopsætningen](../README.md#run-and-validate).

Foundry [broen](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
viser en model, der vælger dette værktøj, med en eksplicit tilladelsesliste og godkendelse
før værten udfører kaldet. Modellen kan ikke angive en vilkårlig
destinations-URL eller ændre, hvilke værktøjer der er tilladt.

## Routinglag

| Lag | Ansvar |
| --- | --- |
| MCP HTTP-transport | Match `Mcp-Method`/`Mcp-Name` med handlingen |
| Applikationspolitik | Kontrollér identitet, tilladelser, input og destinationer |
| Indholdsrouter | Vælg en egnet backend til det ønskede emne |
| Load balancer | Vælg en sund replika inden for den autoriserede backend |
| Udbyderklient | Begræns anmodninger; brug tjenestespecifikke legitimationsoplysninger |

Routingheadere er ikke identitetserklæringer. Brug ikke modelgenererede headere
til at omgå politikken. Et emne- eller dokumentnavn vælger kontekst, ikke privilegier.

## Skalér beslutningen sikkert

Brug eksplicitte routingregler, før du indfører en modelbaseret klassifikator.
Mål klassifikatorens fejl, latenstid og omkostninger i forhold til mærkede forespørgsler. Hvis en
klassifikator ikke kan vælge med sikkerhed, skal du returnere en tydelig anmodning om, at forespørgslen ikke understøttes,
eller bede om en afklaring via en
[forespørgsel med flere rundrejser (MRTR)](../mcp-protocol-features/README.md). I en
MRTR beder serveren om input, og klienten prøver igen med svaret.
Send ikke følsomme data videre til en anden udbyder uden at gøre opmærksom på det.

Brug målt kødybde, latenstid og sundhed til load balancing inden for en autoriseret backend.
Begræns samtidighed og gentagelser; et værktøjskald med eksterne
sideeffekter kræver idempotens før failover. Kredsløbsafbrydere skal rapportere
den utilgængelige tjeneste, ikke returnere opdigtede resultater.

MCP leverer ikke længere en protokolsession til affinitet. Placér påkrævet
tilstand på tværs af kald i en autoriseret delt backend, og videregiv et
[håndtag udstedt af serveren](../mcp-root-contexts/README.md). Opdagelse og værktøjs
kataloger må ikke variere fra forbindelse til forbindelse.

## Øvelse

Tilføj et tredje emne på tilladelseslisten, og test derefter dets route samt afvisning af en
vilkårlig URL. Udform en backend med to replikaer, og angiv dens deadline,
grænse for samtidighed, sundhedspolitik og regler for gentagelser. Det lokale eksempel måler ikke belastning og afprøver ikke
distribueret failover; test dette i din
installation, før du stoler på det.

## Kontrollér og opsummér

Kan en model vælge en vilkårlig backend-URL i dette eksempel? Nej. Værktøjet
accepterer kun emnerne `weather` og `security` . Routing vælger en
destination efter politikontroller; selve routingvalget er ikke autorisation.

## Hvad er det næste?

**Forrige:** [eksplicit kontekst](../mcp-root-contexts/README.md) ·
**Næste:** [kald en model direkte](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->