# Bästa praxis och optimering

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfria Inspector **2.18.0**.
Slutför den [gemensamma lösningen](../solution/README.md) innan slutprojektet.
Avsätt 45–90 minuter, exklusive installation och provisionering. Läs igenom föregående
laborationer först. Uppgifterna med livehämtning, databaser, paketering och molntjänster kräver
respektive valfria beroenden.

## Lärandemål

- Tillämpa prestandaoptimeringar baserade på mätningar.
- Säkra gränserna för applikation, identitet, nätverk och databas.
- Utforma skalbara driftsättningsmönster.
- Etablera rutiner för övervakning, underhåll och återställning.
- Håll kostnaderna under kontroll utan att dölja fel.
- Bidra med reproducerbara förbättringar till MCP-communityn.

## Optimera utifrån belägg

Bevara gränserna för namngivna frågor och tenants när du finjusterar. Börja med
frågeplaner, väntetid för anslutningspoolen och leverantörens latens på en känd datamängd. Bevara exakta
resultat och tenantisolering när du jämför ett index, en cache eller en rankningsändring.

Inaktivera inte sekventiella genomsökningar globalt, ange inte privilegierade serverinställningar vid
vanliga anslutningar ur poolen och öka inte poolgränserna enbart utifrån antalet processorkärnor. Räkna med
varje replik, inläsningsprocess, underhållsuppgift och nedströmskvot.
Tidsgränser och avbrytningar måste återställa transaktionen och frigöra anslutningar.

Cachelagring skapar en ny datagräns. Nyckla resultaten efter tenant, behörighetsrelevant
identitet,/policyversion, frågeargument och modell-/korpusversion när det är relevant.
Begränsa cachestorlek och livslängd. Återkallelser och datauppdateringar kräver ogiltigförklaring.
Exempelappen undviker avsiktligt en processglobal resultat-/inbäddningscache,
så att ingen dold cache kan läcka resultat från en lagring till en annan.

## Bevara säkerhetsmodellen

Gå igenom [säkerhetslaborationen](../02-Security/README.md) innan du exponerar någon nätverks-
slutpunkt. En produktionschecklista omfattar aktuell OAuth-metadata,/PKCE,/resurs-
indikatorer, exakt validering av utfärdarens svar, målgruppskontroller, ingen
vidarebefordran av token, Host-/Origin-/och DNS-skydd, minsta privilegium, parametriserad SQL,
tenant-säkra nycklar och verkliga negativa RLS-tester.

Inga modell-/verktygsargument ger åtkomst till lagringen. En fortsättningsreferens måste vara
uttrycklig, knuten till anroparen, begränsad, tidsbegränsad och återkallelig, och behörigheten måste
kontrolleras igen vid varje användning. Gör aldrig requestState, discovery, en databasinställning
eller en beständig anslutning till en identitetsuppgift.

Håll identiteter för körning, inläsning, migrering, säkerhetskopiering och driftsättning åtskilda.
Rotera autentiseringsuppgifter enligt det godkända operatörsarbetsflödet och kontrollera att gamla
autentiseringsuppgifter/och referenser inte längre fungerar. Rotera inte verkliga autentiseringsuppgifter och försvaga inte
säkerhetsinställningar som del av en självstudies standardtestkommando.

## Planera för tillförlitlig drift

Driftsätt oföränderliga artefakter tillsammans med deras källrevision, beroendelösning,
körda testbevis och kända brister. Kontrollera protokollbeteendet på nytt efter SDK-
uppgraderingar: discovery, obligatoriska resultattyper, versionsfel, MRTR och begärans-
metadata är observerbart beteende, inte en kryssruta för paketversionen.

Upprätthåll en testad rutin för säkerhetskopiering/och återställning, en redundansplan, en återställningsartefakt,
ansvarig jourperson, lagringspolicy och begränsad återförsökspolicy. Budgetera för loggar,
databaslagring,/index, inbäddningar, nätverk och ledig kapacitet. Ett leverantörs-
fel ger inte rätt att returnera påhittade inbäddningar eller hävda att ett tomt resultat
är ett lyckat resultat.

Molndistribution, interoperabilitet med värdar och servicenivåmål kräver
kontroller i motsvarande miljö.

## Slutprojektets bedömning

| Uppgift | Godkännandebevis |
| --- | --- |
| Starta den officiella klienten | Aktuell discovery samt en strukturerad rapport med förväntade totalsummor för startdata |
| Demonstrera MRTR | Frågeomgång utan databasanrop; acceptera och avbryt resultat |
| Avvisa en obehörig lagring | Inget anrop till repository/providern och ett uttryckligt fel |
| Verifiera SQL-bindning/av kontext | Offlineavtalstester samt ett verkligt RLS-test med en anslutning i poolen |
| Jämför hämtning | Auktoriserade semantiska/hybridresultat och en uppmätt relevansmängd med verkliga inbäddningar |
| Finjustera en fråga | Före-/och efterplaner, samma korrekthet och realistiska latensdata |
| Paketera appen | Granskat image-innehåll, icke-root-körning, inga inbäddade autentiseringsuppgifter |
| Utforma fjärrdriftsättning | Test av token,/Origin och/tenantgräns före exponering via ingress |
| Öva på drift | Återställningsresultat, återställningskriterier, larmansvarig och redigerad telemetri |

Genomför varje relevant kontroll innan du betraktar slutprojektet som färdigt.
Att enbart klara offlinesviten fastställer inte beteendet för live-databas eller/moln
eller produktionsberedskap.

## Bidra ansvarsfullt

Skicka in ändringar med en minimal reproduktion, aktuell SDK-/specifikationsrevision, uttryckliga
testkommandon och källan till varje exempel. Använd arkivets
[bidragsguide](../../CONTRIBUTING.md) och
[säkerhetspolicy](../../SECURITY.md) för rätt rapporteringskanal.

Som nästa steg kan du lägga till en avgränsad verksamhetsrapport eller utvärdera en annan
hämtningsstrategi. Utöka inte servern så att den godtar godtycklig SQL bara för att göra
demonstrationen mer flexibel.

## Det här har du lärt dig

Hela flödet kombinerar aktuell MCP-mekanik, uttryckliga behörigheter, en sammanhängande
databasmodell, verkliga hämtningsadaptrar och evidensbaserad drift.
[Föregående: övervakning](../11-Monitoring/README.md) |
[Nästa: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->