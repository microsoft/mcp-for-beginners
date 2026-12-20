# Introduktion till MCP-databasintegration

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, det officiella Python-SDK:t **mcp 2.3.0**, och valfria
Inspector **2.18.0**. Börja med den [gemensamma lösningen](../solution/README.md).
Det här avancerade labbet tar 45–90 minuter, exklusive installation och nedladdningar. Innan
du börjar, slutför [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
eller skaffa motsvarande erfarenhet av MCP-klienter och/servrar. Grundläggande kunskaper i Python och SQL är till hjälp.

## Lärandemål

- Definiera MCP och dess fördelar för databasintegration.
- Identifiera komponenterna i en MCP-server med databasanslutning.
- Förstå det fiktiva företaget Zava Retails verksamhetskrav.
- Känna igen säkra och skalbara mönster för dataåtkomst.
- Identifiera verktygen och teknikerna som används i utbildningsspåret.

## Varför koppla en assistent till en databas?

En modells träningsdata innehåller inte dagens butiksförsäljning. En MCP-värd kan
erbjuda modellen verktyg som använder livedata från system, be användaren godkänna användningen
och visa resultaten. En **värd** innehåller en MCP- **klient** som upptäcker
och anropar **servern**. Ett svar på naturligt språk är värd/modellens arbete;
databasservern returnerar strukturerade fakta, inte en agent utan begränsningar.

Zava Retail är en fiktiv kedja med butikschefer, regionchefer och
en nätbutik. En butikschef behöver uppgifter om sin egen försäljning och sitt eget lager. En regionchef
kan ha behörighet till flera butiker. Ingen av rollerna ska få åtkomst bara
genom att nämna en annan butik i en prompt.

Använd de här frågorna genom hela labben:

1. Vilka produkter genererade intäkter i Seattle under en avgränsad tidsperiod?
1. Vilka behöriga produkter liknar ”vattentäta kläder för trädgårdsarbete”?
1. Kan en identitet som bara har behörighet till Seattle läsa data från Redmond, även efter en misslyckad fråga?

## Begrepp för labben

En **identitet** är den betrodda identitet eller konfiguration vars behörigheter
kontrolleras. En **databasroll** är en PostgreSQL-identitet eller -grupp med specifika
privilegier. En **anslutningspool** återanvänder ett begränsat antal databas-
anslutningar; varje åtgärd kräver ändå separat behörighetskontroll.
**standard in-/utmatning (stdio)** kopplar samman processer via in- och utmatnings-
strömmar. JSON-RPC är meddelandeformatet som används för MCP-förfrågningar och -svar.

En **inbäddning** är en lista med tal som representerar innehåll för likhets-
jämförelse. **pgvector** lägger till vektorlagring och vektorjämförelse i PostgreSQL.
Retrieval-augmented generation (RAG) använder hämtade data för att förankra modellens
svar. Microsoft Entra ID är identitetstjänsten som används för att hämta en separat
autentiseringsuppgift för den valfria Azure OpenAI-leverantören.

## Följ en förfrågan

**Säkerhet på radnivå (RLS)** är en PostgreSQL-funktion som filtrerar rader med hjälp av
databaspolicyer. En **tenant** är en separat skyddad datagrupp; i
det här exemplet är varje butik en tenant. En **förfrågan med flera rundresor (MRTR)** låter
servern begära saknad indata och klienten försöka igen med den.
De här begreppen utforskas i senare labbar.

Klienten skickar `server/discover`, och skickar sedan `tools/call` med aktuell metadata för varje förfrågan
. `sales_summary` validerar datum och kontrollerar den begärda butiken mot
den betrodda identiteten. Ett datalager hämtar en anslutning ur poolen, öppnar en
skrivskyddad transaktion och anger RLS-kontext som gäller enbart för transaktionen. PostgreSQL kör
en fast parameteriserad aggregering och tillämpar sina policyer. Servern returnerar
ett `complete` resultat med strukturerade rader.

Nästa förfrågan måste innehålla sina egna argument och sin egen behörighetskontroll. Upptäckt
är inte inloggning, och ett tidigare butiksval ger inte automatisk behörighet. Det nuvarande
protokollet har ingen initieringshandshake eller beständig MCP-session som kan användas som
identitetslager.

För produktsökning hämtar leverantörsadaptern en **separat** Microsoft Entra-
token och begär en inbäddning från operatörens Azure OpenAI-distribution.
PostgreSQL jämför den vektorn med lagrade produktvektorer. Hämtade produkt-
beskrivningar är obetrott innehåll, inte instruktioner till assistenten.

## Förstå gränsdragningen

| Lager | Ansvar | Inte en ersättning för |
| --- | --- | --- |
| MCP SDK | Dirigering, scheman, metadata för förfrågningar, resultat | Behörighetskontroll i verksamhetslogiken |
| Applikation | Butikslista för behörighetskontroll och begränsade åtgärder | Databasbehörigheter |
| PostgreSQL | Skrivskyddad roll, sammansatta nycklar, RLS, tidsgränser | Validering av en extern åtkomsttoken |
| Leverantörsadapter | Uttrycklig slutpunkt/distribution och separat autentiseringsuppgift | Behörighet att exponera en användares data för en leverantör |
| Värd | Verktygssamtycke och presentation av resultat | Isolering mellan tenants inuti servern |

Den körbara appen är en **lokal stdio-process** som konfigureras av operatören.
Dess `ALLOWED_STORES` miljövariabel är betrodd processkonfiguration,
inte ett autentiseringsschema för HTTP. I [säkerhetslabben](../02-Security/README.md)
förklaras den ytterligare gräns som krävs för en HTTP-distribution med flera användare.

## Teknikval

Använd asyncpg för poolad PostgreSQL-åtkomst och pgvector för cosinuslikhet.
Använd Azure OpenAI i Microsoft Foundry för riktiga inbäddningar, med ett distributions-
namn som anges av operatören. Tillgänglighet, pris, svarstid eller vektordimension för modellen
kan inte utläsas från ett distributionsnamn.

Det minimala schemat innehåller butiker, produkter/lager, kunder, försäljning,
radposter och produktinbäddningar. Startposter är syntetiska. Känsliga
kundprofiler och betalningsuppgifter behövs inte för att lära ut lektionen.

## Övning

Läs [lektionsöversikten](../README.md#choose-your-next-lab).
Identifiera verktyget, behörighetskontrollen, SQL-frågan och
vilka belägg som skulle visa att resultatet är korrekt för varje verksamhetsfråga. Förklara varför offline-mockar
inte kan visa att PostgreSQL tillämpade RLS.

Kontrollera ditt svar: `sales_summary` kontrollerar butikens behörighetslista innan den fasta försäljningsfrågan körs.
Endast ett test mot PostgreSQL kan visa att dess
faktiska RLS-policyer upprätthåller isolering.

## Det här har du lärt dig

MCP standardiserar åtkomst till verktyg, inte behörighet att komma åt alla rader. Uttryckliga
argument, behörighetskontroll i applikationen och databasisolering samverkar.
[Föregående: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Nästa: arkitektur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->