# Säkra en avancerad MCP-applikation

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-exemplen använder **3.13.17** och `mcp` **2.3.0**. Det skyddade Java-exemplet
använder Java **25.0.5.1+2**, Spring AI **2.1.0**, och MCP Java SDK **2.2.0**.
Se [Python-versionerna](../../../../05-AdvancedTopics/requirements.txt) och
[OAuth-exemplet](../mcp-oauth2-demo/README.md) för en fullständig konfiguration.

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive konfiguration, nedladdningar
och molnprovisionering. Genomför först [säkerhetsmodul 02](../../02-Security/README.md),
[enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md),
och [OAuth-](../mcp-oauth2-demo/README.md) och
[Entra ID-](../mcp-security-entra/README.md) lektionerna i steg 3.

Ett auktoriseringsbeslut avgör om en autentiserad anropare får utföra
en åtgärd. Samtycke registrerar en persons tillåtelse; det ersätter inte
serverns auktoriseringskontroll. Serverförfalskning av begäranden ((SSRF)) inträffar
när en angripare får en server att hämta en oavsedd nätverksadress.
Förfalskning av begäranden mellan webbplatser ((CSRF)) lurar en webbläsare att skicka en oönskad
begäran med hjälp av en användares befintliga autentiseringsuppgifter.
En begäran med flera rundresor ((MRTR)) gör det möjligt för en server att be om indata innan klienten
försöker igen med ett svar.

## Lärandemål

- Skilj mellan autentisering, auktorisering, samtycke och modellsäkerhet.
- Tillämpa aktuell OAuth-identifiering och krav på token för resurser.
- Förhindra förväxlade ombudsroller, vidarebefordran av token, SSRF och missbruk av handtag.
- Begränsa verktygskörning och behandla hämtade instruktioner som ej betrodda data.
- Planera operativ övervakning och kontroller av leveranskedjan utan att överdriva täckningen.

## Identifiera förtroendegränserna

En MCP-värd innehåller klientkomponenter som kommunicerar med servrar. En modell kan
föreslå ett verktygsanrop, men värden och servern ansvarar fortfarande för policyn.
Verktygsbeskrivningar, promptar och utdatakommentarer är inte auktorisering.
Autentisera anroparen, kontrollera åtgärdens behörigheter, validera dess
argument, inhämta eventuellt nödvändigt samtycke och utför den först därefter.

För stdio startar värden en lokal process och tillhandahåller autentiseringsuppgifter via
dess miljö eller en hemlighetshantering. HTTP OAuth-flöden är inte autentiseringsmekanismen för stdio. En lokal process behöver fortfarande isolering av filsystemet,
minsta möjliga behörighet
och en granskad startkonfiguration.

## Checklista för HTTP-auktorisering

Använd den normativa
[auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
tillsammans med
[säkerhetsrekommendationerna](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Gräns | Obligatoriskt implementeringsbeteende |
| --- | --- |
| Resursidentifiering | RFC 9728-metadata och en offentlig 401-utmaning |
| Utfärdaridentifiering | Validera RFC 8414-/metadata för OpenID Connect-utfärdare |
| Webbläsarflöde | PKCE S256, state och exakt registrerade omdirigerings-URI:er |
| Tokenmål | RFC 8707 `resource` för den kanoniska MCP-resursen |
| Auktoriseringssvar | Knyt till den förväntade utfärdaren; validera eventuellt angivet `iss` |
| annonserat `iss` stöd | Avvisa om det saknas `iss` när stöd har annonserats |
| Tokenvalidering | Signatur, utfärdare, målgrupp, förfallodatum, omfång eller roller |
| Lagring av autentiseringsuppgifter | Isolera autentiseringsuppgifter per auktoriseringsserverns utfärdare |
| Klientregistrering | CIMD eller förhandsregistrering; DCR är föråldrat |

Använd auktoriseringskodflödet med PKCE S256 för interaktiva klienter. Skicka
RFC 8707 `resource` i både auktoriserings- och tokenförfrågningar. Registrera den
förväntade utfärdaren tillsammans med PKCE-transaktionen och jämför varje eventuellt svar
`iss` med en exakt strängjämförelse innan koden löses in. Om metadata anger
`authorization_response_iss_parameter_supported: true`, avvisa även om
`iss` saknas. Validera token och åtgärdsspecifika behörigheter vid varje
resursbegäran, inte bara under identifieringen.

Föredra klient-ID-metadatadokument ((CIMD)) när det stöds, eller
förhandsregistrering. Återanvänd inte klientautentiseringsuppgifter efter ett byte av utfärdare.

CIMD gör inte godtyckliga HTTPS-metadata säkra. Begränsa hämtningsstorlek och tid,
validera omdirigeringar, slå upp och validera destinationsadresser på nytt och blockera
privata mål, loopback-mål, länklokala mål och molnmetadatamål om de inte uttryckligen
tillåts av en separat policy för lokal utveckling. Tillämpa samma SSRF-
kontroller på resursmetadata, utfärdarmetadata och URL-hämtningar som verktyg initierar.

Offentliga klienter kan inte skydda en klienthemlighet. Konfidentiella klienter måste skydda
sina autentiseringsuppgifter, helst med hanterad identitet eller ett säkert arkiv för
autentiseringsuppgifter. Använd inte en modells förmåga att upprepa en hemlighet som autentisering.

## Ingen vidarebefordran av token

MCP-servern måste avvisa token som inte har utfärdats för dess egen resursmålgrupp.
Acceptera inte en token avsedd för Microsoft Graph eller Foundry och vidarebefordra den
oförändrad. Skaffa en separat autentiseringsuppgift för nedströmsbruk genom ett uttryckligen
auktoriserat utbyte, ett delegerat flöde eller en arbetsbelastningsidentitet. Upprätthåll både
auktoriseringen för MCP-åtgärden och auktoriseringen för nedströms-API:et.

När du agerar som OAuth-proxy ska du inhämta **samtycke per klient innan** du initierar
det uppströms flödet. Knyt samtycket till användaren, klient-ID:t, omfången och den exakta
omdirigerings-URI:n. En befintlig samtyckeskaka från en uppströmsleverantör auktoriserar inte
en nyregistrerad MCP-klient. Använd CSRF-skydd, engångs-state, säkra
kakor och skydd mot inbäddning i ramar vid samtycke i webbläsaren.

## Tillståndslös betyder inte behörighetsfri

Det finns ingen protokollsession eller initieringshandskakning i den aktuella kärnan.
Varje begäran innehåller version och funktioner i `_meta`; HTTP-routning använder
`Mcp-Method` och `Mcp-Name` där det krävs. Dessa fält är ej betrodda metadata,
inte identitet. Auktorisera aldrig utifrån klientnamn, ett anslutnings-ID eller en ihågkommen
session.

Exemplet med [kontext](../../../../05-AdvancedTopics/samples/advanced_server.py) visar uttryckligen
serverutfärdade handtag med utgångstid, återkallning och ägarkontroller. Kopplingen till OS-användaren
gäller endast för lokal stdio. En fjärrserver måste knyta handtag till den
validerade identiteten och auktorisera varje användning på nytt mot ett delat arkiv. Att göra
handtag svåra att gissa är inte i sig auktorisering.

MRTR `requestState` är kontrollerat av angriparen när det returneras av klienten.
Skydda tillstånd som påverkar affärslogik genom att binda det till integritet, identitet, åtgärd,
parametrar och utgångstid. Lägg till verkställighet på serversidan för engångsåtgärder.
Tolka inte formulärbaserad informationsinhämtning som en ersättning för
autentisering eller godkännande av en sidoeffekt.

## Kontroller för lokal transport

Den [HTTP-fixtureservern](../../../../05-AdvancedTopics/samples/http_server.py) lyssnar på `127.0.0.1`
och aktiverar uttryckliga tillåtelselistor för Host och Origin. Den exponerar bara aritmetik
och är **inte** en säkrad produktionsslutpunkt. Kontroller av loopback och Origin
minskar risken för DNS-ombindning; de ersätter inte autentisering.

Använd [OAuth-exemplet](../mcp-oauth2-demo/README.md) för skyddat lokalt maskin-till-maskin-flöde. Dess tester provar verklig utfärdning av token, avvisning av fel resurs,
kontroller av utfärdare och målgrupp samt verktygsanrop med officiella SDK:er.
Det är inte en auktoriseringsserver för produktion eller en implementering av webbläsarinloggning.
Det är inte en auktoriseringsserver för produktion eller en implementering av webbläsarinloggning.

## Modell- och verktygssäkerhet

Behandla sökutdrag, dokument, verktygsutdata och agentargument som
ej betrodda data. Håll instruktioner åtskilda, bevara proveniens, tillåt endast
godkända verktyg och destinationer och kräv uttryckligt godkännande för känsliga åtgärder.
Begränsa indatastorlek, utdatastorlek, samtidighet, körningstid och leverantörskostnad.
Använd process-/och containerisolering för körbara arbetsbelastningar; exponera inte ett
obegränsat skal- eller filskrivningsverktyg som ett nybörjarexempel.

Microsoft Prompt Shields och Azure AI Content Safety kan tillföra detektions-
signaler; de är inte ett bevis mot promptinjektion eller en auktoriserings-
gräns. Testa falska positiva och negativa resultat, avbrott och krav på datalagring
innan du aktiverar dem. Här påstås ingen aktiv integrering med Content Safety.
Här påstås ingen aktiv integrering med Content Safety.

## Övervakning och leveranskedja

Skriv stdio-loggar till stderr och använd OpenTelemetry eller din godkända telemetri-
pipeline för driftsättningar. Maskera token, API-nycklar i frågesträngar, personligt
innehåll och råa undantag från leverantörer. Registrera åtgärdsnamn, säkra status-
koder, varaktighet, korrelationsidentifierare och policybeslut. Begränsa
åtkomsten till telemetri och bestäm lagringstiden med omsorg.

Lås beroendeversioner, granska uppströmsutgåvor, kör inbyggd beroendeskanning
och behåll testade låsfiler när ekosystemet använder dem. Ett godkänt enhetstest
fastställer inte täckningen hos en beroendeskanning. Granska rapporterade
säkerhetsfynd via arkivets privata säkerhetsprocess.

## Testning och belägg

Kör från `05-AdvancedTopics`:

```powershell
python -m pytest tests -q
```

Granska de fokuserade testerna för fel ägare,/utgångna handtag, ogiltig Host och
Origin, protokollversionsfel, leverantörsfel och uttryckligt Foundry-
godkännande. Kör de separata testerna för Java-exemplet från dess katalog enligt dokumentationen.
Det här är beteendekontroller, inte ett penetrationstest eller ett säkerhetsgodkännande.
Dessa kontroller provar inte aktiva anrop till Entra, extern OAuth, Azure-driftsättning eller
säkerhetstjänster; det kräver konfigurerade resurser och autentiseringsuppgifter.

## Kontrollera och repetera

Räcker en OAuth-token för ett annat API för att anropa den här MCP-resursen? Nej.
Validera tokenens avsedda målgrupp och behörigheten för varje åtgärd.
Identifieringsmetadata och ett handtag som klienten tillhandahåller är inte identitetsbevis.

## Nästa steg

**Föregående:** [skalning](../mcp-scaling/README.md) ·
**Nästa:** [webbsökning](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->