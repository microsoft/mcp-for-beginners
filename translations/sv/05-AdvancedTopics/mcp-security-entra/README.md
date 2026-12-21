# Microsoft Entra ID och MCP-auktorisering

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De lokala Python-övningarna använder Python **3.13.17**, `mcp` **2.3.0**, och
`azure-identity` **1.27.0**. Det skyddade
[Java-exemplet](../mcp-oauth2-demo/README.md) använder Java **25.0.5.1+2**,
Spring AI **2.1.0**, och MCP Java SDK. **2.2.0**.

**Steg 3 · Mellannivå · uppskattad tid 60–120 minuter**, exklusive installation,
nedladdningar och molnprovisionering. Slutför först [Modul 02-säkerhet](../../02-Security/README.md),
[enkel autentisering](../../03-GettingStarted/11-simple-auth/README.md),
och den [lokala OAuth-lektionen.](../mcp-oauth2-demo/README.md).

Microsoft Entra ID är en identitetsleverantör. Den utfärdar token som en separat
konfigurerad MCP-server kan validera; att enbart registrera ett program
skyddar inte en slutpunkt.

Flödet nedan använder dessa termer:

| Term | Betydelse |
| --- | --- |
| Utfärdare | Auktoriseringsservern som utfärdade en token |
| Målgrupp | Resursen som token är avsedd för |
| Omfång eller roll | En behörighet som begärs eller beviljas för en åtgärd |
| JWT | En JSON Web Token som innehåller signerade anspråk som utfärdare och målgrupp |
| OIDC | OpenID Connect, ett identitetslager byggt på OAuth |
| SSRF | Server-side request forgery, där en server förmås att hämta en oavsedd destination |
| PKCE | Proof Key for Code Exchange, som knyter en auktoriseringskod till klienten som begärde den |
| CIMD | Client ID Metadata Documents, ett sätt att publicera klientregistreringsinformation |
| DCR | Dynamic Client Registration, en registreringsmekanism som är föråldrad i den aktuella MCP-specifikationen |

## Lärandemål

- Skilja mellan offentliga och konfidentiella OAuth-klienter och MCP-servrar.
- Planera Entra-registreringar för en fjärrbaserad MCP-resurs.
- Validera målgrupp, utfärdare, omfång och programroller vid varje åtgärd.
- Hålla MCP-auktorisering åtskild från autentiseringsuppgifter för nedströms Foundry.
- Testa lokala auktoriseringsgränser innan en distribution som kräver autentiseringsuppgifter.

## Roller och flöde

MCP-servern är en skyddad resurs. MCP-klienten hämtar en åtkomsttoken
för den resursen. Entra ID är den externa identitets- och auktoriserings-
leverantören; modellen är ingen av dessa komponenter.

En skrivbords- eller webbläsarapplikation är vanligtvis en **offentlig klient**, oavsett om dess
MCP-server är lokal eller fjärrbaserad. Den kan inte lagra en klienthemlighet på ett säkert sätt.
En daemon med skyddade autentiseringsuppgifter är en **konfidentiell klient**. Serverns
placering avgör inte ensam klienttypen.

För en interaktiv HTTP-klient:

1. Läs serverns 401-utmaning och RFC 9728 Protected Resource Metadata.
2. Identifiera den valda auktoriseringsservern via validerade OAuth-/OIDC-metadata.
3. Använd en förregistrerad klient eller CIMD där leverantören stöder det.
4. Begär auktoriseringskod med PKCE S256, med skydd för state och
   RFC 8707 `resource` indikatorn för den här MCP-resursen.
5. Innan du löser in koden ska du jämföra eventuell auktoriseringssvars-
   `iss` issuer exakt med den registrerade utfärdaren. Om metadata anger stöd för
   issuer ska du avvisa en saknad `iss` också.
6. Inkludera samma resursindikator i tokenbegäran.
7. Skicka den målgruppsbundna åtkomsttokenen med varje MCP HTTP-begäran.

Normalisera inte en auktoriseringssvars issuer före jämförelsen.
Spara autentiseringsuppgifter under den utfärdande auktoriseringsservern, inte bara
serverns visningsnamn. DCR är föråldrat; om du behåller det av kompatibilitetsskäl,
använd korrekt `application_type` och utfärdaravgränsad registrering.

Entra-appregistreringar och tokenparametrar som stöds beror på din
klientorganisation och det valda flödet. Validera integreringen mot aktuell
Entra- och MCP-vägledning; påstå inte att protokollet följs enbart för att en
generisk OAuth-bearertoken fungerar.

## Konfigurera en fjärrresurs medvetet

Registrera en resursapplikation och exponera snävt avgränsade delegerade
behörigheter och/eller programroller. Registrera klienten separat med
lämplig offentlig/eller konfidentiell typ och exakta omdirigerings-URI:er. Använd en
klientspecifik betrodd utfärdare om du inte uttryckligen har implementerat och
testat en policy för förtroende över flera klientorganisationer.

Resursservern måste validera JWT-signaturen mot utfärdarens
betrodda nycklar, utfärdare, förväntad målgrupp, tidsanspråk samt de omfång eller roller
som krävs av varje verktyg. Att godta vilken token som helst från en välbekant klientorganisation är
otillräckligt. Cachelagra nycklar säkert och stöd nyckelrotation; inaktivera inte signatur-
eller giltighetstidsvalidering när hämtning av metadata misslyckas.

Publicera korrekta metadata för skyddade resurser och en användbar utmaning via
ditt MCP-program eller din gateway. Enbart en Entra-appregistrering
publicerar inte RFC 9728-metadata för din MCP-slutpunkt.

## Transport- och programkontroller

Servera fjärrbaserade slutpunkter via HTTPS. För lokal HTTP ska du binda till `127.0.0.1` och
validera Host och Origin mot uttryckliga tillåtelselistor för att motverka DNS-
omdirigering. Behandla hämtning av OAuth-/eller CIMD-metadata som en SSRF-gräns, inklusive
kontroller av omdirigeringar och DNS-omuppslagningar.

Skicka inte en inkommande Foundry- eller Graph-token vidare till MCP, och skicka inte heller en MCP-token
oförändrad till en nedströmsresurs. Skaffa en separat auktoriserad nedströms-
autentiseringsuppgift. Om du agerar som OAuth-proxy ska du kräva användarsamtycke per klient
före uppströmsflödet; en befintlig samtyckescookie uppströms räcker inte.

MCP är tillståndslöst: klientmetadata är inte identitet. När ett program lagrar
tillstånd mellan begäranden ska åtkomst knytas till den validerade anroparen och
auktorisering kontrolleras på nytt vid varje användning. Steg 5:s [säkerhetschecklista](../mcp-security/README.md)
går igenom handtag och förfrågningar med flera rundresor mer i detalj.

## Öva på auktoriseringsgränsen

Använd [den OAuth-skyddade MCP-hälsningen](../mcp-oauth2-demo/README.md) för att lära dig om metadata,
resursbundna token, utfärdar-/och målgruppsvalidering samt moderna verktygsanrop.
Dess auktoriseringsserver i processen är en lokal maskin-till-maskin-fixture,
**inte Microsoft Entra ID**, och implementerar inte webbläsarbaserad PKCE eller CIMD.

Den [Foundry-bryggan](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
använder `DefaultAzureCredential` för den separata molnanslutningen och en
officiell modern MCP-klient för en lokal underprocess. Testerna mockar Foundry
och testar gränserna för godkännande och rensning utan autentiseringsuppgifter.

Den lokala övningen omfattar inte live-inloggning till Entra, samtycke i klientorganisationen eller extern
identifiering av auktoriseringsserver eller Azure-distribution. Detta kräver en
konfigurerad klientorganisation och resurser. Slutför dessa tester innan du beskriver en
distribution som skyddad av Entra ID.

## Övning

Dokumentera avsedd utfärdare, MCP-resurs-URI,/målgrupp, delegerade omfång eller
programroller, omdirigerings-URI och klienttyp. Testa felaktig utfärdare, felaktig
målgrupp, utgången token, saknat omfång, ändrade metadata och nekat samtycke.
Klistra aldrig in riktiga token i källkod, notebooks, testfixturer eller ärendetext.

För en lokal kontroll kan du gå tillbaka till OAuth-exemplets `mvn clean verify` kommando.
Dess tester bör avslutas med `BUILD SUCCESS` och demonstrera resursbunden
auktorisering utan en Entra-klientorganisation. Om en lokal kontroll misslyckas använder du Maven-
felet och felsökningsstegen i OAuth-lektionen innan du fortsätter.

## Kontrollera din förståelse

Ger en giltig token från din klientorganisation automatiskt behörighet till alla MCP-verktyg?
Nej. Servern måste också validera avsedd målgrupp och kontrollera de omfång
eller roller som krävs för varje åtgärd. Den lokala övningen verifierar inte en
live Entra-distribution.

## Referenser

- [MCP-auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bästa praxis för MCP-säkerhet](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsofts identitetsplattform](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry-autentisering med Entra](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Nästa steg

**Föregående:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Nästa:** [testning av MCP-implementationer](../../03-GettingStarted/08-testing/README.md),
och därefter distribution.
Gå tillbaka till [Foundry-agentintegrering](../mcp-foundry-agent-integration/README.md)
i steg 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->