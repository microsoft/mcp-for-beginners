# Fallstudie: Publicera på sociala nätverk från en agent med en fjärransluten MCP-server

> **Ansvarsfriskrivning:** Flera tjänster och projekt med öppen källkod kan publicera på sociala nätverk, och ett team kan också integrera varje nätverks API direkt. Scenariot nedan är ett genomarbetat exempel på hur en **fjärransluten MCP-server med skrivbehörighet** kan utformas och användas. Publora är en kommersiell tjänst med en kostnadsfri nivå; mönstren som beskrivs här gäller alla MCP-servrar som utför oåterkalleliga åtgärder på en användares vägnar.

## Översikt

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medelsvår. **Tid:** 20–40 minuter, exklusive kontokonfiguration.
Gå igenom [dokumentationsfallet](./docs-mcp/README.md) och läs
[säkerhetsavsnittet](../02-Security/README.md). Det här är en skrivbordsövning; den
kräver varken ett Publora-konto eller åtkomst till ett socialt nätverk.

Ett *skrivbehörigt* verktyg ändrar data eller utför en extern åtgärd. Ett utkast är
inte detsamma som en godkännandegräns som upprätthålls av systemet. *Idempotens* innebär att en upprepning av
samma begäran får avsedd effekt endast en gång enligt ett dokumenterat kontrakt.
OAuth är ett sätt för en användare att ge en applikation begränsad åtkomst utan att
dela ett lösenord. PKCE (Proof Key for Code Exchange) hjälper till att skydda en OAuth-
auktoriseringskod mot avlyssning.

## Lärandemål

- Skilja ett utkast från en godkännandegräns som upprätthålls av servern.
- Identifiera säkert beteende när resultatet av en publiceringsbegäran är osäkert.

Produktfunktionerna nedan är hämtade från leverantörens
[README vid revision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Källkodsversionen och den driftade tjänsten skiljer sig åt. Protokollet, publiceringen,
återförsök och testbeteende för den driftade tjänsten har inte verifierats här; ingen av
versionerna har bekräftats här som en MCP 2026-07-28-implementation.

En agent kan utforma ett inlägg för flera nätverk, vart och ett med sitt eget API och sina egna
medieregler. Ett publiceringsverktyg kan utföra nästa steg, men ett felaktigt anrop
kan göra innehållet offentligt. Den här fallstudien fokuserar på skyddsåtgärder för den skrivningen.

## Scenario

Ett litet team för utvecklarrelationer utformar inlägg i en agent (Claude, VS Code, Cursor – klienten spelar ingen roll). De vill att agenten ska kunna:

- se vilka sociala konton teamet har anslutit,
- utforma ett inlägg och behålla det som ett utkast som en människa kan godkänna,
- bifoga en bild,
- schemalägga det till flera nätverk vid en vald tidpunkt,
- och senare rapportera hur det presterade.

Avgörande är att de vill att agenten ska vara *oförmögen* att publicera av misstag medan de fortfarande experimenterar.

## Verktyg som används

- [Publora MCP Server](https://github.com/publora/mcp-server) – leverantören
  dokumenterar en driftad Streamable HTTP-tjänst med verktyg för publicering, schemaläggning,
  media och konton. I den aktuella README-filen står det att LinkedIn-analys
  är tillgänglig via dess REST API, **inte** via den driftade MCP-tjänsten. Registerposter och
  verktygsnamn är inte bevis för protokollöverensstämmelse eller säker auktorisering.

## Konceptuellt arbetsflöde

Sekvensen nedan beskriver ett avsett arbetsflöde, inte en verifierad körning i den driftade
tjänsten. Kontrollera aktuella verktygsscheman och behörigheter innan du förlitar dig på
någon åtgärd. Anslut inget konto och publicera inget inlägg i den här lektionen.

1. **Anslut servern.** Leverantören dokumenterar webbläsarbaserad inloggning för klienter med stöd för
   OAuth och API-nycklar för andra miljöer. Huvudlös körning innebär inte automatiskt att OAuth saknar stöd.
   Verifiera klientens och
   serverns faktiska funktioner; lägg inte in autentiseringsuppgifter i versionshanterad konfiguration.
2. **Lista anslutningar.** Agenten anropar `list_connections` och får tillbaka de anslutna kontona med deras identifierare.
3. **Skapa utkast.** Agenten anropar `create_post` *utan* en schemalagd tid. Inlägget sparas som ett utkast – ingenting publiceras.
4. **Bifoga media.** Offentliga bild-URL:er skickas med i samma anrop; servern hämtar och validerar dem.
5. **Schemalägg.** Efter att en människa har godkänt inlägget `update_post` anges statusen till schemalagd med en tid enligt ISO 8601.
6. **Mät.** Ta reda på vilka statistikverktyg som finns tillgängliga för ditt nätverk.
   Leverantören dokumenterar `post_stats` för konton på Mastodon och Bluesky som stöds;
   använd dokumentationen för dess REST API för LinkedIn-analys i stället för att anta
   att det äldre `linkedin_post_stats` MCP-verktyget fortfarande finns i den driftade tjänsten.

## Exempelprompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid-flödesschema

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Teknisk implementation

Lektionerna nedan är designkrav att utvärdera i en integration med skrivbehörighet,
inte påståenden om att leverantörens beteende har verifierats genom körning.

### Öppen upptäckt, autentiserad körning

En implementation kan göra verktygsscheman offentliga men kräva auktorisering
för körning, eller skydda båda. Anta inte att Publora tillåter
anonym åtkomst `tools/list`: den publicerade källkodsversionen kontrollerar en API-nyckel innan den hanterar
MCP-begäranden
([källkod](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

För en implementation som följer det aktuella protokollet ska metadata skickas med varje begäran
`server/discover`i stället för en `initialize` handskakning. För OAuth-skyddade åtgärder ska du
följa kraven i den aktuella specifikationen för `401` utmaningar, metadata för skyddade resurser
och identifiering av auktoriseringsserver. Öppen upptäckt är ett distributionsval,
inte ett tillstånd att anropa ett verktyg.

### Registrering: dynamisk klientregistrering och vad som ersätter den

Leverantören dokumenterar OAuth-inloggning i webbläsaren, men metadata för den driftade tjänsten, PKCE,
beteende för uppdateringstoken och registreringsmekanismer har inte verifierats här.
Granska faktiska metadata för skyddade resurser och den tillhörande auktoriseringsservern
innan du väljer ett registreringsflöde.

Dynamisk klientregistrering (DCR) låter en klient registrera sig hos en auktoriserings-
server. I MCP 2026-07-28 ska den betraktas som ett föråldrat kompatibilitetsbeteende.
Det rekommenderade alternativet är ett klient-ID-metadata-dokument (CIMD): klienten
lagrar sina metadata på en HTTPS-URL som används som dess `client_id`. Förregistrering
stöds också. Klienter validerar auktoriseringssvarens utfärdare, använder PKCE
och begär token för avsedd resurs. Kontrollera den faktiska servern innan du
antar att den stöder CIMD.

### Verktygsannoteringar är inte dekoration

Ge dina verktyg användbara titlar och tillämpliga ledtrådar:
`readOnlyHint`, `destructiveHint`, `idempotentHint`och `openWorldHint`.

Klienter kan använda dessa ledtrådar när de visar val för bekräftelse. De är
otillförlitliga ledtrådar, inte auktorisering eller godkännande som upprätthålls av systemet; en server måste upprätthålla
sina egna regler. Kontrollera de aktuella granskningskraven för varje anslutningskatalog
i stället för att anta att det finns en universell policy.

### Gör identifierare omöjliga att hitta på

Kopiera plattformsidentifierare från `list_connections` i stället för att gissa dem.
Validera identifierarna och deras ägarskap på servern innan du ändrar
eller publicerar ett inlägg. Leverantörens beteende vid avvisning har inte verifierats här.

Avvisa okända eller obehöriga identifierare i stället för att agera utifrån ett gissat värde.

### Misslyckas innan publicering, med ett användbart meddelande

Vissa nätverk kräver media. Validera plattformsspecifika krav före
schemaläggning och returnera ett fel som anger vilket krav som saknas.

Exempelvis är ”Instagram kräver media – bifoga en bild eller video” mer
användbart än ett generiskt `400` fel.

### Gör återförsök säkra

Anta inte att `create_post` eller `update_post` accepterar eller upprätthåller en
idempotensnyckel: beteendet i den driftade tjänsten har inte verifierats. Ta reda på aktuella
scheman och läs leverantörens kontrakt för återförsök. Om en tidsgräns överskrids och resultatet av en publicering
är osäkert, kontrollera det befintliga inlägget innan du försöker igen i stället för att skapa
ett till.

Acceptera en idempotensnyckel på en server du kontrollerar, knyt den till anroparen och
begäran, avvisa motstridig återanvändning och återspela det registrerade resultatet vid identiska
återförsök. Testa dubblerade och samtidiga begäranden med en injicerad publiceringsleverantör
innan du förlitar dig på den garantin.

### Tillhandahåll ett sätt att testa utan att publicera något

Använd en sandlåda som dokumenterats av leverantören eller en injicerad publicerare när du testar skrivvägar.
En påhittad måladress är ingen säkerhetsgräns; anta inte att den
förhindrar publicering.

Isolera testuppgifter och destinationer från produktion på en server du kontrollerar,
testa godkännandehantering och hantering av dubbla begäranden och säkerställ att
publiceraren inte tog emot någon begäran från ett verkligt konto. Kör inte ändringstester enbart
för att ta reda på om en odokumenterad no-op-funktion finns.

## Öva och kontrollera

Skriv utifrån scenariot ovan ett förslag i tre steg: visa utkastet och
destinationen för en människa, registrera godkännandet och schemalägg sedan det godkända innehållet.
Anta nu att schemaläggningsanropet får timeout. Skicka inte blint en andra skrivbegäran:
kontrollera först det befintliga inlägget och leverantörens kontrakt för återförsök. En prompt
upprätthåller inte godkännande; ett policylager eller separata autentiseringsuppgifter måste
upprätthålla det.

Om en skrivskyddad upptäcktsbegäran misslyckas, kontrollera leverantörens dokumentation om autentisering och
protokoll. Testa inte behörigheter genom att publicera på ett verkligt
konto. Om det saknas en dokumenterad sandlåda ska du hålla övningen på papper.

## Sammanfattning

- Publiceringssteget flyttades från en webbläsare till samma konversation där innehållet skrivs, och vanan att börja med ett utkast håller en människa med i processen. Var noga med vad det innebär: ett utkast är en konvention, inte en gräns. Samma autentiseringsuppgifter kan schemalägga eller publicera, så den som behöver en verklig godkännandegräns måste upprätthålla den utanför verktygsytan – med separata autentiseringsuppgifter eller ett policylager framför servern.
- Skillnader mellan nätverk – krav på media, trådar och svarsinställningar – hanteras en gång på servern i stället för i varje agent som använder den.
- Leverantören dokumenterar integrationer med flera klienter. Om en viss
  integration stöder upptäckt enligt det aktuella protokollet eller CIMD måste kontrolleras
  oberoende; ingetdera har verifierats här.

## Referenser

- [Publora MCP Server (källkod)](https://github.com/publora/mcp-server)
- [Publoras API- och MCP-dokumentation](https://docs.publora.com)
- [MCP-registerpost: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP-specifikation – auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP-specifikation – verktyg och annoteringar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Nästa steg

- Föregående valfria fallstudie: [API-hantering](./apimsample.md)
- Tillbaka till: [Översikt över fallstudier](./README.md)
- Efter fallstudierna: [Avancerade ämnen](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->