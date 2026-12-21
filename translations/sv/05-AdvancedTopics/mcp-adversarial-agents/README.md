# Adversariellt resonemang med flera agenter och MCP

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17**, `mcp` **2.3.0**, och `openai` **3.44.0**, låsta i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid: 60–120 minuter**, exklusive installation, nedladdningar,
och molnprovisionering. Slutför [modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
Här betyder adversariellt att agenterna medvetet överväger motstridiga argument;
det innebär inte att de får kringgå verktygsskydd.
En baslinje är en jämförelsemetod, till exempel att besvara samma frågor
med en agent, som du utvärderar debatten mot.

## Lärandemål

- Ge oberoende agenter motsatta resonemangsroller med gemensamma MCP-belägg.
- Bevara proveniens och håll varje agents konversation separat.
- Lägg till ett begränsat domarsteg som redovisar osäkerhet.
- Skilj mellan enighet i debatten och korrekthet, och tillämpa verktygspolicyn centralt.

## Utforska exemplet

Funktionen [debate](../../../../05-AdvancedTopics/samples/debate.py) använder det aktuella SDK:t för providern och en
officiell MCP `Client`. Den hämtar samma skrivskyddade belägg via
`route_query`och skickar dem sedan till två oberoende Responses-anrop:

| Roll | Instruktion |
| --- | --- |
| För | Argumentera för påståendet, hänvisa till källan och ange osäkerhet |
| Emot | Argumentera mot påståendet med samma belägg |
| Domare | Jämför båda argumenten med beläggen; enighet är inget bevis |

`asyncio.TaskGroup` begränsar de två parallella argumentationsuppgifterna och avbryter
den andra uppgiften om en av dem misslyckas. Ett tredje, separat anrop till providern bedömer resultaten.
Varje argument har en utdata­gräns på 400 token; domaren har en gräns på 500 token.
Ingen rekursiv start av agenter eller obegränsad debattloop förekommer.

Beläggen kommer från den uttryckliga syntetiska testfixturen i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Den presenteras inte som
aktuellt väder eller som ersättning efter ett fel hos providern. För en övning i
liveforskning kan du medvetet ersätta den med den
[testade sökservern](../web-search-mcp/README.md)och behålla URL:er och datum.

## Kör och testa

Från `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testet anropar `debate` med en faktisk modern MCP-klient och en simulerad
provider. Det kontrollerar de gemensamma beläggen, de motsatta rollerna, separata anrop,
domarens indata, utdata­gränser och felhantering.
[Foundry-bryggan](../mcp-foundry-agent-integration/README.md) tillhandahåller mönstret för
distribution och autentiseringsuppgifter för ett värdprogram i drift.

Om du vill anropa debatten från värdprogrammet anger du dess konfigurerade providerklient,
`Client(..., mode="2026-07-28")`, distributionsnamn och ett begränsat påstående.
Håll providerautentiseringsuppgifter utanför prompter och verktygsargument.
De lokala testerna omfattar inte debatter med live-modeller eller fastställer
kvalitetsförbättringar och molnfaktureringsbeteende. För att utvärdera detta krävs autentiseringsuppgifter
och en utvärderingsdatauppsättning.

## Begränsningar och säkerhet

Två agenter kan dela samma felaktiga premiss. En domare kan föredra välformulerad text
framför belägg. Utvärdera mönstret mot en baslinje med en agent genom att använda
frågor med kända svar, kontroller av källhänvisningar och mänsklig granskning. Mät även
ökad latens och kostnad, utöver felfrekvensen.

Verktygsåtkomst förblir ett beslut om värd/serverpolicy. Motsatta roller ger inte
tillstånd att köra kod, bläddra bland privata resurser eller kringgå godkännanden.
Det här exemplet tillhandahåller avsiktligt inget godtyckligt kodkörningsverktyg.
Hämtad text förblir obetrodda data, även när båda agenterna citerar den.

MCP har ingen protokollsession som implicit delar agenternas historik. Den här
funktionen skickar ett uttryckligt beläggspaket till separata anrop till providern.
Om du sparar debattartefakter ska du knyta referenser till den autentiserade användaren,
begränsa lagringstiden och auktorisera läsningar på nytt.

## Övning

Skapa en liten utvärderingsuppsättning med tvetydiga och falska påståenden. Jämför
resultat från en agent, debatt och mänsklig granskning. Lägg till ett fall där providern misslyckas
och bekräfta att programmet rapporterar felet i stället för att hitta på ett
argument eller förklara att det råder enighet.

## Kontroll och sammanfattning

Om båda agenterna är överens, är påståendet bevisat? Nej. De kan dela en felaktig premiss
eller vilseledande belägg. Kontrollera källorna oberoende och jämför debatten
med en baslinje; värden tillämpar fortfarande samma verktygsbehörigheter.

## Nästa steg

**Föregående:** [protokollfunktioner](../mcp-protocol-features/README.md) ·
**Nästa:** gå tillbaka till [översikten över avancerade ämnen](../README.md) för att välja ett annat ämne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->