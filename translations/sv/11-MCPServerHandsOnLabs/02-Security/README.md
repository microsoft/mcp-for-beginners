# Säkerhet och flerklientstöd

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd CPython **3.13.17**, **mcp 2.3.0**, och valfri Inspector **2.18.0**.
Läs de aktuella [auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
och [säkerhetsrekommendationerna](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
tillsammans med den [körbara appen](../solution/README.md).
Avsätt 45–90 minuter, exklusive installation och nedladdningar. Läs
[arkitekturlabben](../01-Architecture/README.md) först; isoleringskontrollen i praktiken
kräver också den särskilda databasen från [lab 04](../04-Database/README.md).

## Lärandemål

- Implementera och verifiera RLS för isolering av data mellan klienter.
- Utforma autentisering och auktorisering med Microsoft Entra ID.
- Konfigurera granskningloggning med lämpligt dataskydd.
- Tillämpa försvar på djupet i hela appen och databasen.
- Validera kontroller genom systematiska tester.
- Övervaka säkerhetshändelser och definiera en åtgärdsprocedur.

## Fastställ tillitsgränsen

Den levererade appen använder endast **stdio**. Den betrodda lokala operatören anger
`DATABASE_URL` och `ALLOWED_STORES`. Verktygsargument, svar på begäranden om kompletterande information,
klientmetadata och hämtad produkttext är obetrodda. Inget av detta kan lägga till en butik
i huvudmannens tillåtelselista. Använd en separat process och begränsade databasuppgifter
för varje lokal säkerhetsgräns.

`Principal.authorize` körs före databasåtkomst vid varje verktygsåtgärd. MRTR hämtar endast ett butiksval som saknas; det ger aldrig åtkomst./leverantören
för varje verktygsåtgärd. MRTR hämtar endast ett butiksval som saknas; det ger aldrig åtkomst.
Anroparen kan skicka ett godtyckligt svar på begäran om kompletterande information, så auktoriseringen körs
igen efter valet. Inget tidigare verktygsanrop, upptäcktssvar, anslutning
eller ogenomskinligt fortsättningstillstånd utgör ett identitetsbevis.

## Lägg databasregler i flera lager

Granska [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) och
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Använd en inloggning för körning som inte är ägare eller superanvändare och som ärver `mcp_reader`,
   har ingen `BYPASSRLS`, och saknar skrivbehörighet och behörighet att skapa schema.
1. Aktivera och framtvinga RLS på varje tabell som ägs av en klient, inklusive inbäddningar
   och radposter. Sammansatta främmande nycklar inkluderar klientnyckeln.
1. Använd SELECT-policyer där ett saknat/butiksinställning har tomt värde och åtkomst nekas som standard.
1. Öppna en skrivskyddad transaktion innan kontexten anges med
   `set_config('app.store_id', $1, true)`.
1. Bind varje frågevärde. Exponera namngivna åtgärder, inte SQL från anroparen eller godtyckliga
   tabell-/och kolumnidentifierare.
1. Begränsa datumintervallet, antalet resultat, poolstorleken och körtiden.

En anpassad PostgreSQL-inställning är **ingen autentiseringsmekanism**. Alla som har
databasinloggningen kan eventuellt ange den. Appen måste hålla sina
databasuppgifter hemliga, avvisa obehöriga butiker och inte exponera någon godtycklig
SQL-väg. För starkare skydd mot en komprometterad app använder du
separata klientuppgifter,/databaser eller en databasframtvingad identitetsmappning.

`FORCE ROW LEVEL SECURITY` begränsar inte superanvändare eller `BYPASSRLS` roller.
Etablering och inläsning använder separata operatörsbehörigheter. Lägg aldrig dessa
uppgifter i MCP-värdens konfiguration. Exemplet läser endast syntetiska kundnamn;
om personuppgifter läggs till krävs en granskning av dataklassificering och lagringstid.

## Utforma en auktoriseringsgräns för fjärråtkomst via HTTP

Den lokala huvudmannen räcker inte för Azure Container Apps eller en delad HTTP
server. OAuth delegerar åtkomst med hjälp av token; en **utfärdare** skapar en token och dess
målgrupp **identifierar den avsedda mottagaren. Proof Key for Code** Exchange
PKCE (binder en auktoriseringskod till klienten som begärde den.) Förfalskning av begäranden mellan webbplatser
CSRF (lurar en webbläsare att göra en oönskad begäran;) förfalskning av begäranden på serversidan
SSRF (lurar en server att hämta en oönskad) destination. DNS-rebinding ändrar namnuppslagningens resultat så att en
begäran omdirigeras till en oavsedd adress. Transport Layer Security
TLS (skyddar) nätverkstrafik. Slutför dessa kontroller innan en slutpunkt exponeras:
nätverkstrafik. Slutför dessa kontroller innan en slutpunkt exponeras:

| Område | Obligatorisk utformning |
| --- | --- |
| Identifiering av skyddade resurser | Publicera RFC 9728-metadata och en användbar `WWW-Authenticate` utmaning; klienter hittar betrodda auktoriseringsservermetadata via RFC 8414 eller OpenID Connect-identifiering. |
| Flöde med auktoriseringskod | Använd OAuth 2.1, PKCE med S256, exakt matchning av omdirigerings-URI, CSRF-skydd och kortlivat tillstånd som bara kan användas en gång. |
| Resursindikatorer | Inkludera RFC 8707 `resource` i både auktoriserings- och tokenbegäranden, med den kanoniska MCP-server-URI:n som identifierare. |
| Tokenverifiering | Validera signatur/algoritm, betrodd utfärdare, MCP-serverns målgrupp, utgångstid/not-before och åtgärdsspecifika omfång vid varje begäran; mappa verifierad identitet till butiker på serversidan. |
| Validering av utfärdarsvar | Registrera den validerade förväntade utfärdaren med PKCE-begäran. Jämför eventuell förekomst av `iss` exakt, även i felsvar, innan koden skickas till en token-slutpunkt. Avvisa en saknad `iss` om metadata anger `authorization_response_iss_parameter_supported=true`; om den inte anges i metadata och saknas är det enligt specifikationen tillåtet att fortsätta. Normalisera inte utfärdarsträngen. |
| Klientregistrering | Föredra Client ID Metadata Documents (CIMD) eller förhandsregistrering där detta stöds. Dynamic Client Registration är föråldrat, inte standardvalet i det nya exemplet. Behandla hämtade metadata som obetrodda och skydda mot SSRF och DNS-rebinding. |
| Nedströmsuppgifter | Skicka aldrig vidare klientens MCP-åtkomsttoken till PostgreSQL eller Foundry. Skaffa en separat nedströmstoken med lämpligt begränsad behörighet/uppgift. |
| Nätverksgräns | Använd TLS, validera Host och Origin mot uttryckliga tillåtelselistor, avvisa ogiltiga ursprung, skydda DNS-uppslagningen och bind lokala lyssnare till loopback. Saknat Origin är inte autentisering. |
| Samtycke och omfång | Begär minsta möjliga behörighet och utöka endast för den aktuella åtgärden. En proxy behöver varje klients samtycke innan auktorisering från tredje part. |

Använd SDK:ns aktuella tillståndslösa stöd för Streamable HTTP och klienter för det aktuella protokollet.
Råa HTTP-begäranden kräver matchande routningshuvuden (`Mcp-Method`,
och `Mcp-Name` för namngivna åtgärder), versionsmetadata och Authorization på
varje begäran. Återinför inte en handskakning, ett sessions-ID, en äldre SSE-slutpunkt
eller en beständig `logging/setLevel` inställning.

Den här lektionen beskriver fjärrgränsen; appen innehåller ingen token
verifierare eller molnslutpunkt. Testa samverkan med auktoriseringsserver, gateway och Entra
i en faktisk driftsättning, inklusive negativa tester.

## Granska och validera

Spara granskningshändelser för operatörer som omfattar nekad auktorisering, verktygsresultat, varaktighet
och en korrelationsidentifierare utan känslig information. Begränsa åtkomst och lagringstid.
Logga inte bearer-token, anslutningssträngar, fullständiga argument, produkt
inbäddningar eller kunddata. Ett loggmeddelande är bevismaterial för utredning,
inte bevis för att PostgreSQL nekade åtkomst.

Kör de [offline-testerna](../solution/README.md#run-without-external-services)
för nekade butiker och avbruten MRTR. Kör
[live-databastestet](../solution/README.md#verify-real-postgresql-isolation)
för riktig RLS, återanvändning av pooler, återställning och skrivskyddade behörigheter. Mockar testar endast
appens kontrakt; tester av SQL-tolkning testar endast syntax.

## Testa

Skapa en hotmodellstabell med en obetrodd verktygsanropare, komprometterad värd, skadlig
produktbeskrivning, läckta databasuppgifter och felaktig operatörsroll.
Ange för varje hot förebyggande åtgärder, upptäckt, kvarstående risk och ansvarig.

För fjärrauktorisering lägger du till negativa testplaner för fel målgrupp, utgången
token, fel utfärdare, utfärdare som finns men inte matchar `iss`, saknad annonserad `iss`,
obetrodd Origin, återkallad butiksåtkomst och återanvändning av handtag mellan klienter. Anteckna
förväntat HTTP-/protokollfel och bekräfta att inget nedströmsanrop gjordes.

Kontrollera hotmodellstabellen: läckta databasuppgifter för körning är en kvarstående
risk eftersom en databasinställning i sig inte autentiserar en butik. Ett nekat
verktygsanrop ska inte nå databasen eller leverantören.

Vid en incident begränsar du åtkomsten, bevarar sanerat bevismaterial, återkallar berörda
uppgifter/och handtag enligt den godkända processen, verifierar klientgränserna,
och följer kodarkivets [säkerhetspolicy](../../SECURITY.md). Publicera inte
uppgifter om en ännu inte offentliggjord sårbarhet.

## Det här har du lärt dig

Autentisering fastställer vem som anropar; auktorisering begränsar åtgärderna;
RLS ger ytterligare en kontroll i databasen.
[Föregående: arkitektur](../01-Architecture/README.md) |
[Nästa: miljökonfiguration](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->