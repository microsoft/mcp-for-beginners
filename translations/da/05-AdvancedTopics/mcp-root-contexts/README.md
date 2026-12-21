# Eksplicit kontekst og serverudstedte handles

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Eksemplet bruger Python **3.13.17** og den officielle `mcp` SDK **2.3.0**.

**Niveau 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloud. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør [det lokale testmiljø](../README.md#run-and-validate).
En handle er en uigennemsigtig identifikator, der bruges til at henvise til tilstand, som opbevares på serveren. OS betyder
operativsystem.

## Læringsmål

- Videregiv kontekst eksplicit via værktøjsargumenter og ressource-URI'er.
- Skeln mellem valg af kontekst og tilladelse til at få adgang til data.
- Opret, brug, udløb og tilbagekald en uigennemsigtig handle.
- Design tilstand på tværs af kald uden protokolsessioner.

## Hvorfor dette erstatter Roots

Et program har ofte brug for, at flere kald henviser til det samme dokument. Det
kræver ikke, at en klient annoncerer filsystemrødder, eller at en server husker
en initialiseret forbindelse. Vælg et af tre aktuelle mønstre:

| Krav | Mønster |
| --- | --- |
| Lille kontekst | Videregiv et tilladt dokumentnavn som argument |
| Indhold, der kan adresseres | Læs `lesson://documents/weather` |
| Tilstand på tværs af kald | Videregiv en serverudstedt uigennemsigtig handle som argument |

Hverken en URI eller en handle er en autorisationsbeslutning. En angivet filsystemsti
giver ikke tilladelse til at læse stien.

## Kør eksemplet

Fra `05-AdvancedTopics`skal du installere [de fastlåste afhængigheder](../../../../05-AdvancedTopics/requirements.txt)
i et virtuelt miljø og derefter køre:

```powershell
python samples\advanced_client.py
```

Den [server](../../../../05-AdvancedTopics/samples/advanced_server.py) bruger en lille offentlig liste over tilladte dokumenter
i stedet for at acceptere vilkårlige filsystemstier. Klienten
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py) åbner `weather`, videregiver den returnerede
handle til `read_context`, og lukker den i en `finally` blok. Den bruger
`Client(..., mode="2026-07-28")`; der er intet initialiseringshåndtryk.

Den `ContextStore` binder hver handle til den lokale OS-bruger, udløber
efter 60 sekunder og kontrollerer dokumentlisten igen ved hver læsning. Tilbagekaldelse
fjerner handlen. Ukendte, udløbne, forkert ejede og tilbagekaldte handles giver
samme fejl, så kaldere ikke kan skelne en anden brugers handle.

Dette er et **konteksteksempel, der kun bruger stdio**. Dets binding til OS-brugeren er passende
for en lokalt startet underproces, ikke en delt HTTP-server. En implementeret
version skal hente identiteten fra valideret autentificeringsmiddleware,
ikke fra et værktøjsargument, klientmetadata eller en vilkårlig request-header.
Opbevar handles i et autoriseret delt backend, hvis flere replikaer har brug for dem.
Bevar udløbstid og autorisationstjek for hver handling, selv når handlen er
kryptografisk uforudsigelig.

## Bevis, at kalders A's handle afvises for kalders B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` i
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) kører to klienter i samme proces
mod én delt `ContextStore`med identiteterne `alice` og `bob`,
og forhandler `2026-07-28`. Alice åbner en kontekst og får en handle. Bob
genafspiller præcis den handle og får den samme `Context unavailable` fejl som for
en forfalsket handle, så fejlen afslører ikke, at handlen findes. Bobs
`close_context` mislykkes også, og Alice kan stadig læse bagefter. Fjern
`entry.principal != principal` kontrollen i `ContextStore.read` og denne test
mislykkes. En handle identificerer tilstand; den autoriserer aldrig kaldere.

## MRTR er ikke en session

Når et værktøj har brug for flere ikke-følsomme oplysninger, skal det returnere en `InputRequiredResult`
og lade klienten prøve den oprindelige handling igen med `inputResponses`.
Den [protokollektion](../mcp-protocol-features/README.md) gennemgår dette forløb.
Hvis du bruger `requestState`skal du binde integritetsbeskyttet tilstand til identiteten,
handlingen, parametrene og en kort udløbstid; håndhæv brug én gang på serversiden, når
handlingen kræver det. Dette eksempel behøver ingen `requestState` fordi dets
valg af målgruppe kun påvirker en skrivebeskyttet brief.

## Øvelse

Kør konteksttestene, og føj derefter et tredje dokument til serverens tilladelsesliste.
Kontrollér, at et ukendt navn, en traversalstreng, forkert ejer, udløbet handle
og lukket handle afvises. Forklar, hvor autentificeringen leverer identiteten i
en fjernimplementering.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historik: sådan fungerede Roots tidligere

> [!NOTE]
> Før `2026-07-28`kunne en server sende en uopfordret `roots/list` anmodning
> for at finde ud af, hvilke mapper klienten havde eksponeret. Roots er forældet i
> `2026-07-28` og kan fjernes fra og med 2027-07-28; denne
> dato er ikke et løfte om fjernelse. En server, der stadig har brug for roots af
> hensyn til kompatibilitet, anmoder om dem i et MRTR- `input_required` resultat, ikke som en
> serverinitieret anmodning. Roots har aldrig været en grænse for adgangskontrol:
> klienten håndhæver dem ikke, så serveren autoriserer stadig hver sti.
> Undervis i stedet i eksplicitte argumenter, ressource-URI'er og serverudstedte handles,
> som denne lektion gør.

## Kontrol og opsummering

Beviser besiddelse af en handle, at kaldere må læse et dokument? Nej. Serveren
skal kontrollere kaldere og udløbstid ved hver læsning. Dette lokale eksempel binder
handles til operativsystemets bruger; en delt tjeneste kræver en autentificeret
identitet og passende delt lager.

## Referencer

- [Forældede funktioner og erstatninger](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Tilstandsløs livscyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Anmodninger med flere rundrejser](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Hvad nu?

**Forrige:** [multimodalt indhold](../mcp-multi-modality/README.md) ·
**Næste:** [routing](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->