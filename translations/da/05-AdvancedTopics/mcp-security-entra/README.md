# Microsoft Entra ID og MCP-autorisation

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De lokale Python-øvelser bruger Python **3.13.17**, `mcp` **2.3.0**, og
`azure-identity` **1.27.0**. Det beskyttede
[Java-eksempel](../mcp-oauth2-demo/README.md) bruger Java **25.0.5.1+2**,
Spring AI **2.1.0**, og MCP Java SDK **2.2.0**.

**Trin 3 · Mellemniveau · Anslået 60–120 minutter**, eksklusive opsætning,
downloads og klargøring af cloudressourcer. Gennemfør først [sikkerhed i modul 02](../../02-Security/README.md),
[enkel autentificering](../../03-GettingStarted/11-simple-auth/README.md),
og [den lokale OAuth-lektion](../mcp-oauth2-demo/README.md).

Microsoft Entra ID er en identitetsudbyder. Den udsteder tokens, som en separat
konfigureret MCP-server kan validere. Det beskytter ikke et endpoint blot at registrere
et program.

Flowet nedenfor bruger disse begreber:

| Begreb | Betydning |
| --- | --- |
| Udsteder | Den autorisationsserver, der udstedte et token |
| Målgruppe | Den ressource, som tokenet er beregnet til |
| Omfang eller rolle | En tilladelse, der anmodes om eller gives til en handling |
| JWT | Et JSON Web Token, der indeholder signerede claims såsom udsteder og målgruppe |
| OIDC | OpenID Connect, et identitetslag bygget på OAuth |
| SSRF | Server-side request forgery, hvor en server foranlediges til at hente en utilsigtet destination |
| PKCE | Proof Key for Code Exchange, som knytter en autorisationskode til den klient, der anmodede om den |
| CIMD | Client ID Metadata Documents, en metode til at offentliggøre oplysninger om klientregistrering |
| DCR | Dynamic Client Registration, en forældet registreringsmekanisme i den aktuelle MCP-specifikation |

## Læringsmål

- Skeln mellem offentlige og fortrolige OAuth-klienter og MCP-servere.
- Planlæg Entra-registreringer for en ekstern MCP-ressource.
- Validér målgruppe, udsteder, scopes og programroller ved hver handling.
- Adskil MCP-autorisation fra Foundry-legitimationsoplysninger til efterfølgende ressourcer.
- Test lokale autorisationsgrænser, før du foretager en udrulning, der kræver legitimationsoplysninger.

## Roller og flow

MCP-serveren er en beskyttet ressource. MCP-klienten henter et adgangstoken
til denne ressource. Entra ID er den eksterne identitets- og autorisations
udbyder; modellen er ingen af disse komponenter.

En desktop- eller browserapplikation er normalt en **offentlig klient**, uanset om dens
MCP-server er lokal eller ekstern. Den kan ikke opbevare en klienthemmelighed sikkert.
En dæmon med beskyttede legitimationsoplysninger er en **fortrolig klient**. Serverens
placering afgør ikke i sig selv klienttypen.

For en interaktiv HTTP-klient:

1. Læs serverens 401-udfordring og RFC 9728 Protected Resource Metadata.
2. Find den valgte autorisationsserver via validerede OAuth-/OIDC-metadata.
3. Brug en forhåndsregistreret klient eller CIMD, hvor udbyderen understøtter det.
4. Anmod om en autorisationskode med PKCE S256, state-beskyttelse og
   RFC 8707 `resource` indikatoren for denne MCP-ressource.
5. Sammenlign eventuel autorisationsrespons, før koden indløses,
   `iss` nøjagtigt med den registrerede udsteder. Hvis metadata annoncerer understøttelse af udsteder, skal en manglende
   afvises `iss` også.
6. Medtag den samme ressourceindikator i tokenanmodningen.
7. Send det målgruppebundne adgangstoken med hver MCP HTTP-anmodning.

Normalisér ikke en autorisationsrespons' udsteder før sammenligning.
Gem legitimationsoplysninger under den udstedende autorisationsserver, ikke kun under
serverens viste navn. DCR er forældet; hvis du vedligeholder det af hensyn til kompatibilitet,
skal du bruge den korrekte `application_type` og udstederbundne registrering.

Entra-appregistreringer og understøttede tokenparametre afhænger af din
lejer og det valgte flow. Validér integrationen i forhold til den aktuelle
vejledning til Entra og MCP; hævd ikke, at protokollen overholdes, blot fordi et
generisk OAuth-bærertoken fungerer.

## Konfigurér en ekstern ressource med omtanke

Registrér en ressourceapplikation, og eksponér snævert afgrænsede delegerede
tilladelser og/eller programroller. Registrér klienten separat med den
relevante offentlige/eller fortrolige type og præcise omdirigerings-URI'er. Brug en
lejer-specifik, betroet udsteder, medmindre du udtrykkeligt har implementeret og
testet en politik for tillid på tværs af flere lejere.

Ressourceserveren skal validere JWT-signaturen ved hjælp af udstederens
betroede nøgler, udstederen, den forventede målgruppe, tidsclaims og de scopes eller roller,
der kræves af hvert værktøj. Det er ikke
tilstrækkeligt at acceptere et hvilket som helst token fra en velkendt lejer. Cachelagr nøgler sikkert, og understøt rotation; deaktivér ikke signatur-
eller levetidsvalidering, hvis hentning af metadata mislykkes.

Offentliggør korrekte metadata for beskyttede ressourcer og en nyttig udfordring via
din MCP-applikation eller gateway. En Entra-appregistrering alene
offentliggør ikke RFC 9728-metadata for dit MCP-endpoint.

## Transport- og applikationskontroller

Servér eksterne endpoints via HTTPS. For lokal HTTP skal du binde til `127.0.0.1` og
validere Host og Origin mod eksplicitte tilladelseslister for at afbøde DNS
rebinding. Behandl hentning af OAuth-/CIMD-metadata som en SSRF-grænse, herunder kontroller af
omdirigeringer og ny DNS-opløsning.

Videregiv ikke et indgående Foundry- eller Graph-token til MCP, og videregiv heller ikke et MCP-token
uændret til en efterfølgende ressource. Hent separate, autoriserede
legitimationsoplysninger til den efterfølgende ressource. Hvis du fungerer som en OAuth-proxy, skal du håndhæve samtykke fra hver klients bruger
før det opstrøms flow; en eksisterende opstrøms samtykkecookie er ikke nok.

MCP er statsløs: klientmetadata er ikke identitet. Når en applikation gemmer
tilstand mellem anmodninger, skal adgang knyttes til den validerede kalder, og
autorisation skal kontrolleres igen ved hver brug. Trin 5's [sikkerhedstjekliste](../mcp-security/README.md)
går mere i dybden med handles og anmodninger med flere rundture.

## Øv dig i autorisationsgrænsen

Brug [den OAuth-beskyttede MCP-hilsen](../mcp-oauth2-demo/README.md) til at lære om metadata,
ressourcebundne tokens, udsteder-/og målgruppehåndhævelse samt moderne værktøjskald.
Den autorisationsserver, der kører i processen, er en lokal maskine-til-maskine-testopsætning,
**ikke Entra ID**, og implementerer ikke browser-PKCE eller CIMD.

Den [Foundry-bro](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
bruger `DefaultAzureCredential` til den separate cloudforbindelse og en
officiel, moderne MCP-klient til en lokal underproces. Testene efterligner Foundry
og afprøver grænserne for godkendelse og oprydning uden legitimationsoplysninger.

Den lokale øvelse dækker ikke live Entra-logon, samtykke fra lejer, ekstern
opdagelse af autorisationsservere eller Azure-udrulning. Dette kræver en
konfigureret lejer og ressourcer. Gennemfør disse test, før du beskriver en
udrulning som sikret af Entra ID.

## Øvelse

Dokumentér den tilsigtede udsteder, MCP-ressource-URI/målgruppe, delegerede scopes eller
programroller, omdirigerings-URI og klienttype. Test forkert udsteder, forkert
målgruppe, udløbet token, manglende scope, ændrede metadata og afvist samtykke.
Indsæt aldrig rigtige tokens i kildekode, notesbøger, testdata eller sagsbeskrivelser.

Gå tilbage til OAuth-eksemplets `mvn clean verify` kommando
til en lokal kontrol. Testene bør afsluttes med `BUILD SUCCESS` og demonstrere ressourcebunden
autorisation uden en Entra-lejer. Hvis en lokal kontrol mislykkes, skal du bruge Maven-
fejlen og OAuth-lektionens fejlfindingstrin, før du fortsætter.

## Test din forståelse

Giver et gyldigt token fra din lejer automatisk adgang til alle MCP-værktøjer?
Nej. Serveren skal også validere den tilsigtede målgruppe og kontrollere de scopes
eller roller, der kræves for hver handling. Den lokale øvelse verificerer ikke en
live Entra-udrulning.

## Referencer

- [MCP-autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Bedste praksis for MCP-sikkerhed](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft-identitetsplatformen](https://learn.microsoft.com/entra/identity-platform/)
- [Entra-godkendelse i Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Hvad nu?

**Forrige:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Næste:** [test af MCP-implementeringer](../../03-GettingStarted/08-testing/README.md),
og derefter udrulning.
Gå tilbage til [Foundry-agentintegration](../mcp-foundry-agent-integration/README.md)
i trin 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->