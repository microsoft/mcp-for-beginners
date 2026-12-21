# Beveiliging en multi-tenancy

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
Lees de actuele [autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en [aanbevolen beveiligingsmaatregelen](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
naast de [uitvoerbare app](../solution/README.md).
Reken op 45–90 minuten, exclusief installatie en downloads. Lees eerst het
[architectuurlab](../01-Architecture/README.md) ; de live-isolatiecontrole
vereist ook de speciale database uit [lab 04](../04-Database/README.md).

## Leerdoelen

- Implementeer en verifieer RLS voor isolatie van gegevens tussen tenants.
- Ontwerp authenticatie en autorisatie met Microsoft Entra ID.
- Configureer auditregistratie met passende gegevensbescherming.
- Pas defense in depth toe in de applicatie en database.
- Valideer maatregelen met systematische tests.
- Monitor beveiligingsgebeurtenissen en definieer een responsprocedure.

## De vertrouwensgrens vaststellen

De geleverde app is **alleen voor stdio**. De vertrouwde lokale operator levert
`DATABASE_URL` en `ALLOWED_STORES`. Toolargumenten, antwoorden op verzoeken om informatie,
clientmetadata en opgehaalde productteksten zijn niet vertrouwd. Geen ervan kan een winkel
toevoegen aan de allowlist van de principal. Gebruik voor elke lokale beveiligingsgrens een apart proces en beperkte database
inloggegevens.

`Principal.authorize` wordt uitgevoerd voor elke toolbewerking vóór database/provider
toegang. MRTR haalt alleen een ontbrekende winkelkeuze op; het verleent nooit toegang.
De aanroeper kan een willekeurig antwoord op een verzoek om informatie versturen, dus de autorisatie wordt
na de selectie opnieuw uitgevoerd. Geen eerdere toolaanroep, ontdekkingreactie, verbinding
of ondoorzichtige voortzettingsstatus is een identiteitsbewijs.

## Databasebeveiligingsmaatregelen stapelen

Bekijk [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) en
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Gebruik een runtime-aanmelding die geen eigenaar of superuser is en die overerft `mcp_reader`,
   heeft geen `BYPASSRLS`, en geen schrijf- of schema-aanmaakbevoegdheid heeft.
1. Schakel RLS in en dwing deze af op elke tabel die bij een tenant hoort, inclusief embeddings
   en regelitems. Samengestelde foreign keys bevatten de tenantsleutel.
1. Gebruik SELECT-beleidsregels met een fail-closed instelling voor een ontbrekende/lege winkel.
1. Open een alleen-lezen transactie voordat je de context instelt met
   `set_config('app.store_id', $1, true)`.
1. Koppel elke querywaarde. Stel benoemde bewerkingen beschikbaar, geen SQL van de aanroeper of willekeurige
   tabel-/kolomidentificaties.
1. Beperk het datumbereik, het aantal resultaten, de poolgrootte en de uitvoeringstijd.

Een aangepaste PostgreSQL-instelling is **geen authenticatiemechanisme**. Elke houder
van de databaseaanmelding kan deze mogelijk instellen. De applicatie moet de
database-inloggegevens geheimhouden, niet-geautoriseerde winkels weigeren en geen willekeurige
SQL-route beschikbaar stellen. Gebruik voor sterkere bescherming tegen een gecompromitteerde applicatie
afzonderlijke tenant-inloggegevens,/databases of een door de database afgedwongen identiteitskoppeling.

`FORCE ROW LEVEL SECURITY` beperkt superusers of `BYPASSRLS` rollen niet.
Inrichting en opname gebruiken afzonderlijke operatorbevoegdheden. Zet die
inloggegevens nooit in de MCP-hostconfiguratie. Het voorbeeld leest alleen synthetische klantnamen;
voor het toevoegen van PII zijn een gegevensclassificatie- en bewaarbeoordeling nodig.

## Een autorisatiegrens voor externe HTTP ontwerpen

De lokale principal volstaat niet voor Azure Container Apps of een gedeelde HTTP-
server. OAuth delegeert toegang met behulp van tokens; een **uitgever** maakt een token aan en
de **doelgroep** identificeert de beoogde ontvanger. Proof Key for Code
Exchange (PKCE) koppelt een autorisatiecode aan de client die deze heeft aangevraagd.
Cross-site request forgery (CSRF) misleidt een browser zodat deze een ongewenst verzoek verstuurt;
server-side request forgery (SSRF) misleidt een server zodat deze een ongewenste
bestemming ophaalt. DNS-rebinding wijzigt de naamomzettingsresultaten om een
verzoek om te leiden naar een onbedoeld adres. Transport Layer Security (TLS) beschermt
netwerkverkeer. Voer deze maatregelen uit voordat je een endpoint beschikbaar maakt:

| Gebied | Vereist ontwerp |
| --- | --- |
| Ontdekking van beschermde resources | Publiceer RFC 9728-metadata en een bruikbare `WWW-Authenticate` challenge; clients ontdekken vertrouwde metadata van autorisatieservers via RFC 8414 of OpenID Connect-discovery. |
| Autorisatiecodestroom | Gebruik OAuth 2.1, PKCE met S256, exacte overeenkomst van redirect-URI's, CSRF-bescherming en eenmalige, kort geldige status. |
| Resource-indicatoren | Neem RFC 8707 op `resource` in zowel autorisatie- als tokenverzoeken, met daarin de canonieke URI van de MCP-server. |
| Tokenverificatie | Valideer bij elk verzoek de handtekening,/het algoritme, de vertrouwde uitgever, de MCP-serverdoelgroep, de vervaldatum,/de not-before-tijd en de scopes die bij de bewerking horen; koppel de geverifieerde identiteit server-side aan winkels. |
| Validatie van uitgeversreacties | Leg de gevalideerde verwachte uitgever vast bij het PKCE-verzoek. Vergelijk elke aanwezige `iss` exact, ook bij foutreacties, voordat je de code naar een tokenendpoint stuurt. Wijs een ontbrekende `iss` af als metadata `authorization_response_iss_parameter_supported=true`dit adverteert; als dit niet wordt geadverteerd en ontbreekt, staat de specificatie toe om door te gaan. Normaliseer de uitgeversreeks niet. |
| Clientregistratie | Geef de voorkeur aan Client ID Metadata Documents (CIMD) of voorafgaande registratie, indien ondersteund. Dynamic Client Registration is verouderd en niet de standaard van het nieuwe voorbeeld. Beschouw opgehaalde metadata als niet vertrouwd en bescherm tegen SSRF en DNS-rebinding. |
| Downstream-inloggegevens | Geef het MCP-toegangstoken van de client nooit door aan PostgreSQL of Foundry. Verkrijg een afzonderlijk downstream-token met passende beperkte/referentie. |
| Netwerkgrens | Gebruik TLS, valideer Host en Origin aan de hand van expliciete allowlists, weiger ongeldige origins, bescherm DNS-resolutie en houd lokale listeners op loopback. Een ontbrekende Origin is geen authenticatie. |
| Toestemming en scope | Vraag zo min mogelijk bevoegdheden aan en verhoog deze alleen voor de huidige bewerking. Een proxy vereist toestemming van de gebruiker per client vóór autorisatie door derden. |

Gebruik de actuele stateless Streamable HTTP-ondersteuning van de SDK en clients die het huidige protocol gebruiken.
Ruwe HTTP-verzoeken vereisen overeenkomende routeringsheaders (`Mcp-Method`,
en `Mcp-Name` voor benoemde bewerkingen), versiegegevens en Authorization bij
elk verzoek. Voer geen handshake, sessie-ID, verouderd SSE-endpoint
of persistente `logging/setLevel` instelling opnieuw in.

Deze les beschrijft de externe grens; de app bevat geen tokenverifier
of cloudeindpunt. Test de interoperabiliteit van autorisatieserver, gateway en Entra
in een daadwerkelijke implementatie, inclusief negatieve tests.

## Auditen en valideren

Houd auditgebeurtenissen van operators bij voor autorisatieweigeringen, toolresultaten, duur
en een niet-gevoelige correlatie-ID. Beperk toegang en bewaartermijn.
Leg geen bearer tokens, verbindingsreeksen, volledige argumenten, product-
embeddings of klantgegevens vast. Een logbericht is bewijsmateriaal voor onderzoek,
geen bewijs dat toegang door PostgreSQL is geweigerd.

Voer de [offline tests](../solution/README.md#run-without-external-services)
uit voor geweigerde winkels en het annuleren van MRTR. Voer de
[live-databasetest](../solution/README.md#verify-real-postgresql-isolation)
uit voor echte RLS, hergebruik van de pool, rollback en alleen-lezenbevoegdheden. Mocks testen alleen het contract van de
applicatie; SQL-parsertests controleren alleen de syntaxis.

## Oefen

Maak een dreigingentabel met een niet-vertrouwde toolaanroeper, gecompromitteerde host, kwaadwillende
productbeschrijving, gelekte database-inloggegevens en onjuiste operatorrol.
Bepaal voor elk geval preventie, detectie, restrisico en een verantwoordelijke.

Voeg voor externe autorisatie negatieve testplannen toe voor een verkeerde doelgroep, verlopen
token, verkeerde uitgever, aanwezige maar niet-overeenkomende `iss`, ontbrekende geadverteerde `iss`,
niet-vertrouwde Origin, ingetrokken winkeltoegang en hergebruik van handles tussen tenants. Noteer
de verwachte HTTP-/protocolfout en bevestig dat er geen downstream-aanroep heeft plaatsgevonden.

Controleer je dreigingentabel: een gelekte runtime-database-inloggegeven is een restrisico,
omdat een database-instelling op zichzelf geen winkel authenticeert. Een geweigerde
toolaanroep mag de repository of provider niet bereiken.

Beperk bij een incident de toegang, bewaar opgeschoond bewijsmateriaal, trek getroffen
inloggegevens/en handles in volgens de goedgekeurde procedure, verifieer tenantgrenzen,
en volg het [beveiligingsbeleid](../../SECURITY.md)van de repository. Publiceer geen
niet-openbaar gemaakte kwetsbaarheidsdetails.

## Wat je hebt geleerd

Authenticatie stelt vast wie er belt; autorisatie beperkt bewerkingen;
RLS biedt een aanvullende databasebeveiliging.
[Vorige: architectuur](../01-Architecture/README.md) |
[Volgende: omgevingsconfiguratie](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->