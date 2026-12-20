# Explicit kontext och serverutfärdade handtag

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Exemplet använder Python **3.13.17** och det officiella `mcp` SDK:t **2.3.0**.

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive konfiguration, nedladdningar,
och molnprovisionering. Slutför [modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
Ett handtag är en ogenomskinlig identifierare som används för att hänvisa till tillstånd som lagras på servern. OS står för
operativsystem.

## Lärandemål

- Skicka kontext explicit som verktygsargument och resurs-URI:er.
- Skilj mellan kontextval och behörighet att komma åt data.
- Skapa, använda, låta gå ut och återkalla ett opakt kontexthandtag.
- Utforma tillstånd mellan anrop utan protokollsessioner.

## Varför detta ersätter Roots

Ett program behöver ofta flera anrop som hänvisar till samma dokument. Det
kräver inte att en klient annonserar filsystemsrötter eller att en server kommer ihåg
en initierad anslutning. Välj ett av tre aktuella mönster:

| Krav | Mönster |
| --- | --- |
| Liten kontext | Skicka ett tillåtet dokumentnamn som argument |
| Adresserbart innehåll | Läs `lesson://documents/weather` |
| Tillstånd mellan anrop | Skicka ett opakt handtag utfärdat av servern som argument |

Varken en URI eller ett handtag är ett behörighetsbeslut. En angiven filsökväg
ger inte behörighet att läsa den sökvägen.

## Kör exemplet

Från `05-AdvancedTopics`, installera [de låsta beroendena](../../../../05-AdvancedTopics/requirements.txt)
i en virtuell miljö och kör sedan:

```powershell
python samples\advanced_client.py
```

Servern [servern](../../../../05-AdvancedTopics/samples/advanced_server.py) använder en kort lista över offentliga dokument
i stället för att godta godtyckliga filsökvägar. Klienten
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py) öppnar `weather`, skickar det returnerade
handtaget till `read_context`och stänger det i ett `finally` block. Den använder
`Client(..., mode="2026-07-28")`; det finns ingen initieringshandskakning.

Servern `ContextStore` kopplar varje handtag till den lokala OS-identiteten, låter det gå ut
efter 60 sekunder och kontrollerar dokumentlistan på nytt vid varje läsning. Återkallning
tar bort handtaget. Okända, utgångna, felägarägda och återkallade handtag ger
samma fel så att anropare inte kan identifiera en annan användares handtag.

Det här är ett **kontextexempel som enbart använder stdio**. Dess koppling till OS-användaren är lämplig
för en lokalt startad underprocess, inte en delad fjärrserver med HTTP. En driftsatt
version måste hämta identiteten från validerad autentiseringsmiddleware,
inte från ett verktygsargument, klientmetadata eller en godtycklig begärandeheader.
Lagra handtag i en behörighetskontrollerad delad backend om flera repliker behöver dem.
Behåll utgångstid och behörighetskontroller för varje åtgärd även när handtaget är
kryptografiskt oförutsägbart.

## Visa att anropare A:s handtag nekas för anropare B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` i
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) kör två klienter i samma process
mot en gemensam `ContextStore`med identiteterna `alice` och `bob`,
och förhandlar om `2026-07-28`. Alice öppnar en kontext och får ett handtag. Bob
återspelar exakt samma handtag och får samma `Context unavailable` fel som för
ett förfalskat handtag, så felet avslöjar inte att handtaget finns. Bobs
`close_context` misslyckas också, och Alice kan fortfarande läsa efteråt. Ta bort kontrollen
`entry.principal != principal` i `ContextStore.read` så misslyckas det här testet
. Ett handtag namnger tillstånd; det ger aldrig anroparen behörighet.

## MRTR är ingen session

När ett verktyg behöver fler icke-känsliga indata ska det returnera en `InputRequiredResult`
och låta klienten försöka igen med den ursprungliga åtgärden och `inputResponses`.
Protokollövningen [protokollet](../mcp-protocol-features/README.md) övar på det flödet.
Om du använder `requestState`, koppla integritetsskyddat tillstånd till identiteten,
åtgärden, parametrarna och en kort giltighetstid; framtvinga användning endast en gång på serversidan när
åtgärden kräver det. Det här exemplet behöver ingen `requestState` eftersom dess
val av målgrupp bara påverkar en skrivskyddad sammanfattning.

## Övning

Kör kontexttesterna och lägg sedan till ett tredje dokument i serverns lista över tillåtna dokument.
Kontrollera att ett okänt namn, en sökväg med traversal, fel ägare, ett utgånget handtag
och ett stängt handtag misslyckas. Förklara var autentisering skulle tillhandahålla identitet i
en fjärrdriftsättning.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historik: så fungerade Roots tidigare

> [!NOTE]
> Innan `2026-07-28`kunde en server skicka en oombedd `roots/list` begäran
> för att ta reda på vilka kataloger klienten exponerade. Roots är föråldrat i
> `2026-07-28` och kan tas bort tidigast 2027-07-28; det
> datumet är inget löfte om borttagning. En server som fortfarande behöver Roots för
> kompatibilitet begär dem i ett MRTR- `input_required` resultat, inte som en
> serverinitierad begäran. Roots har aldrig varit en åtkomstkontrollgräns:
> klienten framtvingar dem inte, så servern måste fortfarande behörighetskontrollera varje sökväg.
> Lär i stället ut explicita argument, resurs-URI:er och serverutfärdade handtag,
> såsom den här lektionen gör.

## Kontroll och repetition

Bevisar innehav av ett handtag att anroparen får läsa ett dokument? Nej. Servern
måste kontrollera anroparen och giltighetstiden vid varje läsning. Det här lokala exemplet kopplar
handtag till operativsystemsanvändaren; en delad tjänst behöver en autentiserad
identitet och lämplig delad lagring.

## Referenser

- [Föråldrade funktioner och ersättningar](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Tillståndslös livscykel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Begäranden med flera turer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Vad händer härnäst

**Föregående:** [multimodalt innehåll](../mcp-multi-modality/README.md) ·
**Nästa:** [routning](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->