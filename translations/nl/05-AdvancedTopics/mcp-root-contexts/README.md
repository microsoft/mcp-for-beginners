# Expliciete context en door de server uitgegeven handles

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Het voorbeeld gebruikt Python **3.13.17** en de officiële `mcp` SDK **2.3.0**.

**Fase 5 · Gevorderd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving](../README.md#run-and-validate).
Een handle is een ondoorzichtige identificatiecode die wordt gebruikt om te verwijzen naar status die op de server wordt bewaard. OS staat voor
besturingssysteem.

## Leerdoelen

- Geef context expliciet door via toolargumenten en resource-URI's.
- Maak onderscheid tussen contextselectie en toestemming om gegevens te openen.
- Maak, gebruik, laat verlopen en trek een ondoorzichtige context-handle in.
- Ontwerp status tussen aanroepen zonder protocolsessies.

## Waarom dit Roots vervangt

Een toepassing moet vaak meerdere aanroepen naar hetzelfde document laten verwijzen. Dat
vereist niet dat een client roots van het bestandssysteem bekendmaakt of dat een server zich
een geïnitialiseerde verbinding herinnert. Kies een van de drie huidige patronen:

| Vereiste | Patroon |
| --- | --- |
| Kleine context | Geef een documentnaam op de toelatingslijst door als argument |
| Adresseerbare inhoud | Lezen `lesson://documents/weather` |
| Status over meerdere aanroepen | Geef een door de server uitgegeven ondoorzichtige verwijzing door als argument |

Noch een URI, noch een handle is een autorisatiebeslissing. Een opgegeven bestandssysteem-
pad geeft geen toestemming om dat pad te lezen.

## Voer het voorbeeld uit

Vanuit `05-AdvancedTopics`, installeer de [vastgepinde vereisten](../../../../05-AdvancedTopics/requirements.txt)
in een virtuele omgeving en voer vervolgens uit:

```powershell
python samples\advanced_client.py
```

De [server](../../../../05-AdvancedTopics/samples/advanced_server.py) gebruikt een kleine toelatingslijst met openbare documenten
in plaats van willekeurige bestandssysteempaden te accepteren. De
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) opent `weather`, geeft de geretourneerde
handle door aan `read_context`, en sluit die in een `finally` blok. De client gebruikt
`Client(..., mode="2026-07-28")`; er is geen initialisatiehandshake.

De `ContextStore` koppelt elke handle aan de lokale OS-principal en laat deze verlopen
na 60 seconden, en controleert de document-allowlist opnieuw bij elke uitlezing. Intrekking
verwijdert de handle. Onbekende, verlopen, handles van de verkeerde eigenaar en ingetrokken handles geven
dezelfde foutmelding, zodat aanroepers een handle van een andere gebruiker niet kunnen onderscheiden.

Dit is een **voorbeeld van een context die uitsluitend stdio gebruikt**. De koppeling aan een OS-gebruiker is passend
voor een lokaal gestart subprocess, niet voor een gedeelde externe HTTP-server. Een geïmplementeerde
versie moet de principal verkrijgen via gevalideerde authenticatiemiddleware,
niet via een toolargument, clientmetadata of een willekeurige requestheader.
Sla handles op in een geautoriseerde gedeelde backend als meerdere replica's ze nodig hebben.
Behoud vervaltijden en autorisatiecontroles per bewerking, zelfs wanneer de handle
cryptografisch onvoorspelbaar is.

## Bewijs dat aanroeper B geen toegang krijgt tot de handle van aanroeper A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` in
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) voert twee in-process
clients tegen één gedeelde `ContextStore`, met principals `alice` en `bob`,
en onderhandelt `2026-07-28`. Alice opent een context en krijgt een handle. Bob
speelt die exacte handle opnieuw af en ontvangt dezelfde `Context unavailable` foutmelding als
een vervalste handle, dus de foutmelding verraadt niet dat de handle bestaat. Bobs
`close_context` mislukt ook, en Alice kan daarna nog steeds lezen. Verwijder de
`entry.principal != principal` controle in `ContextStore.read` en deze test
mislukt. Een handle benoemt status; hij geeft de aanroeper nooit toestemming.

## MRTR is geen sessie

Wanneer een tool meer niet-gevoelige invoer nodig heeft, geef dan een `InputRequiredResult`
en laat de client de oorspronkelijke bewerking opnieuw proberen met `inputResponses`.
De [protocolles](../mcp-protocol-features/README.md) demonstreert die stroom.
Als u `requestState`, koppel integriteitsbeschermde status aan de principal,
bewerking, parameters en een korte vervaltijd; dwing eenmalig gebruik aan de serverzijde af wanneer
de bewerking dat vereist. Dit voorbeeld heeft geen `requestState` omdat de keuze van de doelgroep
alleen van invloed is op een alleen-lezen briefing.

## Oefening

Voer de contexttests uit en voeg vervolgens een derde document toe aan de allowlist van de server.
Controleer of een onbekende naam, een padtraversalstring, een onjuiste eigenaar, een verlopen handle,
en een gesloten handle mislukken. Leg uit waar authenticatie de identiteit zou aanleveren in
een externe implementatie.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Geschiedenis: hoe Roots vroeger werkte

> [!NOTE]
> Vóór `2026-07-28`, kon een server een ongevraagd `roots/list` verzoek
> om te achterhalen welke mappen de client beschikbaar stelde. Roots is verouderd in
> `2026-07-28` en komt op of na 2027-07-28 in aanmerking voor verwijdering; die
> datum is geen belofte dat het wordt verwijderd. Een server die roots nog nodig heeft voor
> compatibiliteit vraagt ze op in een MRTR `input_required` resultaat, niet als een
> door de server geïnitieerd verzoek. Roots vormde nooit een grens voor toegangscontrole: de
> client dwingt ze niet af, dus de server blijft elk pad autoriseren.
> Leer in plaats daarvan expliciete argumenten, resource-URI's en door de server uitgegeven handles te gebruiken,
> zoals deze les doet.

## Controleren en samenvatten

Bewijst het bezit van een handle dat de aanroeper een document mag lezen? Nee. De
server moet de aanroeper en de vervaldatum bij elke lezing controleren. Dit lokale voorbeeld koppelt
handles aan de gebruiker van het besturingssysteem; een gedeelde service heeft een geverifieerde
principal en geschikte gedeelde opslag nodig.

## Referenties

- [Verouderde functies en vervangingen](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Statusloze levenscyclus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Verzoeken met meerdere roundtrips](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Wat nu?

**Vorige:** [multimodale inhoud](../mcp-multi-modality/README.md) ·
**Volgende:** [routering](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->