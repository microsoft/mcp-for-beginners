# Planera en OAuth-skyddad MCP-distribution med Azure

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps är värd för containern; Azure API Management (APIM) är
gatewayen framför dess MCP-slutpunkt.

**Etapp 5 · Avancerad · Beräknad tid: 60–120 minuter**, exklusive förberedelser, nedladdningar,
och molnprovisionering. Slutför först [Säkerhet i modul 02](../../02-Security/README.md),
den [lokala OAuth-lektionen](README.md)och [modul 09](../../09-CaseStudy/README.md).
APIM är en gateway som kan autentisera och dirigera begäranden innan de når
din backend; den ersätter inte backendens auktoriseringskontroller.
Delning av resurser mellan olika ursprung (CORS) styr vilka webbläsarursprung som får läsa
svar; det ersätter inte auktorisering.
OpenID Connect (OIDC) är ett identitetslager byggt ovanpå OAuth.

> [!IMPORTANT]
> Den här bilagan är en checklista för distributionsdesign, inte ett testat
> recept för Azure-distribution. Den oförändrade lokala demon är inte
> redo för offentlig inkommande trafik. Inga Container Apps, APIM-policyer, externa identitetsleverantörer
> eller molnuppgifter testades i de lokala testerna.

## Det här får du lära dig

- Identifiera den offentliga MCP-resursen och utfärdarens URL för auktoriseringsservern.
- Beskriv kontrollerna som krävs i gatewayen och backendmiljön.
- Planera acceptanstester innan du betraktar en distribution som produktionsklar.

## Målversioner och testad källkod

| Komponent | Mål |
|---|---|
| MCP-specifikation | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Se [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js för Inspector | 26.14.0 |

Börja med [anvisningarna för lokal installation och Inspector](README.md). Den faktiska
implementationen, inte ytterligare ett konfigurationsexempel, är referensen:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registrerar
  hälsningsverktyget och loopback-värden för Host/och Origin-tillåtelselistorna.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separerar filtren för auktoriseringsserver och resursserver, publicerar
  metadata för skyddade resurser och validerar utfärdare, resursmålgrupp och behörighetsomfång.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) definierar
  den lokala utfärdaren, resursen och porten.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testar lokal utfärdning av token, metadata, autentiserade MCP-anrop och
  fall där transporten avvisas.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kontrollerar klientkonfigurationen och avvisar JWT-token med felaktiga utfärdare och målgrupper.

De här testerna visar inte att en gateway bevarar samma beteende.
Den här övningen innehåller ingen distributionsklar APIM-policy.

## Välj den offentliga resursen och utfärdaren

Utfärdaren **utfärdare** identifierar auktoriseringsservern som signerar token.
Resursens **målgrupp** identifierar det API som en token får komma åt. Ett klient-ID
identifierar det anropande programmet; det är inte MCP-resursens målgrupp.

Följande är exempelvis platshållare för design, inte distribuerade slutpunkter:

| Inställning | Exempel | Krav på överensstämmelse |
|---|---|---|
| Offentlig MCP-resurs | `https://mcp.example.com/mcp` | Klientens `resource` parameter, JWT-målgrupp, APIM:s målgruppskontroll och backendens målgruppskontroll |
| Utfärdare för auktoriseringsserver | `https://login.example.com/tenant` | Leverantörens metadata, JWT-utfärdare, APIM:s förtroende och backendens förtroende |
| Obligatorisk behörighet | `mcp.access` | Tokenbehörigheter och auktoriseringsregler för både gatewayen/och backendmiljön |
| Metadata för skyddade resurser | En offentlig HTTPS-URL som anges i MCP-utmaningen | Metadatafältets `resource` är den offentliga MCP-resursen; `authorization_servers` anger den betrodda utfärdaren |

Använd den offentliga MCP-resursens URI som målgrupp även när APIM ansluter till ett
annat privat värdnamn i backendmiljön. Håll värdena konsekventa i stället för att
försvaga valideringen och godta ett klient-ID eller en token för ett orelaterat API.

Exemplet använder ett lokalt klientautentiseringsflöde, ett klientregister i minnet
och signeringsnycklar som skapas vid start. Om du ändrar `DEMO_OAUTH_ISSUER` eller
`DEMO_OAUTH_RESOURCE` ändras demoadresserna; det integrerar inte en extern
identitetsleverantör, sparar nycklar eller konfigurerar förtroende för produktion.

För produktion ska du implementera och validera en särskild integration med
auktoriseringsservern, med beständig nyckelrotation och hantering av autentiseringsuppgifter, före
distribution. Interaktiva klienter kräver OAuth 2.1-auktoriseringskodflöde med
PKCE, validering av utfärdaren i auktoriseringssvaret och aktuella krav för klientregistrering,
med CIMD i första hand framför det föråldrade DCR. Den lokala maskin-till-maskin-demon
implementerar inte dessa interaktiva flöden. Följ
[de aktuella kraven för MCP-auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Förbered gränsen för Container App

Använd en fristående containerapp för den här anpassade Java-servern. Att vara värd för en container
lägger inte automatiskt till eller uppgraderar MCP-auktorisering.

1. Bygg och verifiera projektet lokalt med hjälp av [README](README.md)och
   bygg [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) i en miljö med Docker. Körning av containern
   omfattas inte av de lokala Maven-testerna.
2. Planera ett inkommande målportnummer på **8081**, som matchar det här exemplet. Standardvärdet för
   `SERVER_ADDRESS=127.0.0.1` är inte åtkomligt via portvidarebefordran för containrar.
   Att binda inne i containern med `SERVER_ADDRESS=0.0.0.0` är nödvändigt för inkommande trafik,
   men gör inte programmet redo för offentlig användning.
3. Behåll SDK:ns kontroll av headers. Ersätt de lokala tillåtelselistorna med
   granskade, uttryckliga värden för backendens/gateway-Host och godkända Origin för webbläsare
   för den valda topologin. Ta inte bort valideringen och använd inte obegränsade
   jokertecken för att få routningen att fungera. Lita endast på vidarebefordrade headers från
   den gateway du kontrollerar.
4. Föredra en privat backend som APIM kan nå, eller begränsa inkommande trafik till backendmiljön till
   det avsedda gatewaynätverket. Gör inte Container App offentligt
   åtkomlig bara för att förenkla gatewaykonfigurationen.
5. Kräv HTTPS vid den offentliga gränsen och validera TLS-certifikat för backendmiljön.
   Lagra autentiseringsuppgifter i hanterade hemligheter eller Key Vault, inte i avbildningslager,
   kommandon eller källfiler.
6. Lös frågor om beständighet för nycklar och leverantörsintegration innan du lägger till repliker.
   Den oförändrade demon har signeringsnycklar per process; den är inte en delad identitetstjänst
   och nycklarna ändras vid omstart.

Information om vilka värdalternativ och val för inkommande trafik som stöds finns i
[MCP på Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
och [Inkommande trafik i Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Konfigurera gränsen för APIM

Använd APIM för att skydda och dirigera den befintliga MCP HTTP-slutpunkten. Utgå inte från
att aktivering av en hanterad MCP-funktion uppgraderar backendprotokollet.

**Validera vid båda gränserna.** Konfigurera en lämplig tokenvaliderings-
policy som kontrollerar den betrodda signaturen, utfärdaren, förfallotiden, den offentliga MCP-målgruppen
och obligatorisk behörighet innan verktygsanrop dirigeras. Anpassa efter leverantörens
faktiska format för omfångs- eller programbehörighetsanspråk. Behåll valideringen av JWT och
behörigheter i backendmiljön även när APIM validerar samma begäran.

APIM:s `validate-jwt` policy kan använda en OpenID Connect-discovery
dokument för att hitta signeringsnycklar. Använd den faktiska leverantörens metadata
och konfiguration för nyckelrotation. Den här demon har inte OIDC-discovery aktiverat:
utgå inte från att `/.well-known/openid-configuration` finns, och blanda inte ihop
discovery för auktoriseringsservern med MCP-metadata för skyddade resurser.

**Se till att discovery är åtkomlig.** Dirigera metadata för skyddade resurser utan att
kräva den åtkomsttoken som klienterna försöker få. Bevara 401-utmaningen
`WWW-Authenticate` och dess `resource_metadata` URL. Utmaningen
och metadata måste innehålla åtkomliga offentliga HTTPS-URL:er, inte loopback- eller
privata containeradresser. Om APIM avvisar en begäran innan den når
backendmiljön måste APIM:s egen 401 innehålla rätt metadatautmaning.
Låt discovery- och tokenändpunkterna för auktoriseringsservern ligga utanför MCP-verktygsruttens
krav på åtkomsttoken; tokenändpunkten kräver fortfarande
autentisering av klienten enligt leverantörens krav.

Den kombinerade lokala demon bygger sin metadatautmaning från sin lokala utfärdare
eftersom båda rollerna delar samma ursprung. Om auktoriseringsservern
separeras från MCP-resursen måste logiken anpassas och testas via
gatewayen; det räcker inte att bara ändra adressinställningarna.

**Bevara protokollet.** Vidarebefordra POST `/mcp`, JSON-innehållet inklusive
per begäran `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, och de
obligatoriska headers för innehållsförhandling. Bevara JSON-RPC-fel och strömmande
POST-svar utan att ersätta dem med HTML för inloggning, buffra förloppet tills
det är klart eller använda en olämplig tidsgräns. Lägg inte till en handskakning vid start,
en sessionsheader eller en återupptagningsbar GET-transport. Dela inte cachelagrade autentiserade
MCP-resultat mellan anropare.

**Vidarebefordra inte orelaterade token.** Samma bearer-token som är bunden till MCP-resursen
kan skickas via APIM till den egna MCP-backendmiljön, där den valideras igen.
Det är gatewayvidarebefordran för en och samma logiska resurs, inte tillåtelse att godta
en token utfärdad för ett annat API eller vidarebefordra den till en nedströms tjänst. Skaffa
separat auktoriserade autentiseringsuppgifter med korrekt mål för anrop till nedströms tjänster.
Inaktivera aldrig valideringen i backendmiljön och ersätt inte målgruppskontroller för att få en token
att godtas.

Se [skydda MCP-åtkomst i APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
och referensen för [validate-jwt-principen](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Checklista för godkännande av distribution

Kör dessa kontroller mot den offentliga gatewayen och dokumentera de faktiska kommandona
och utdata innan du beskriver distributionen som fungerande:

- En begäran utan token ger 401 med en åtkomlig utmaning med metadata för skyddade resurser;
  metadata identifierar den offentliga resursen och den betrodda utfärdaren.
- Fel utfärdare, målgrupp eller behörigheter, utgångna token och ogiltiga signaturer
  avvisas både av APIM och backendmiljön. Ingen alternativ rutt kringgår kontrollerna.
- En auktoriserad klient med stöd för det aktuella protokollet hittar servern, listar och anropar
  `hello`, och får den förväntade hälsningen via APIM.
- Råsvar behåller `resultType`; versioner som inte stöds avvisas;
  Origin-/och Host-skydd samt beteendet med endast POST förblir effektiva.
- Strömning, om den används, bevarar förlopp och slutförande. Gatewayens cachelagring,
  CORS, felpolicyer och tidsgränser ändrar inte MCP-kontraktet.
- Tester av omstart, signeringsnyckelrotation och repliker bevarar det avsedda
  auktoriseringsbeteendet utan att exponera token i loggar.

Resultat från lokal Java och Inspector gäller endast det lokala exemplet; de
visar inte hur distributionen fungerar på Azure. Verifiera Azure-resurser, routning, policyer,
leverantörsförtroende och distributionskostnader utifrån din egen konfigurerade distribution.

## Kontroll och nästa steg

Om en gateway validerar en token, får backendmiljön hoppa över sina egna kontroller av målgrupp och
behörighet? Nej. Tillämpa och verifiera auktorisering vid båda gränserna.
Den här bilagan är en designövning, inte ett distributionsrecept. Gå tillbaka till
[indexet över avancerade ämnen](../README.md) för att välja ett annat ämne i etapp 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->