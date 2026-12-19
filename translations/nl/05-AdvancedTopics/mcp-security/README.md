# Beveilig een geavanceerde MCP-applicatie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De Python-voorbeelden gebruiken **3.13.17** en `mcp` **2.3.0**. Het beveiligde Java-voorbeeld
gebruikt Java **25.0.5.1+2**, Spring AI **2.1.0**, en MCP Java SDK **2.2.0**.
Zie de [Python-versies](../../../../05-AdvancedTopics/requirements.txt) en
[OAuth-voorbeeld](../mcp-oauth2-demo/README.md) voor de volledige configuratie.

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en het inrichten van de cloud. Voltooi eerst [beveiliging van Module 02](../../02-Security/README.md),
[eenvoudige authenticatie](../../03-GettingStarted/11-simple-auth/README.md),
en de [OAuth](../mcp-oauth2-demo/README.md) en
[Entra ID](../mcp-security-entra/README.md) lessen in fase 3.

Een autorisatiebeslissing bepaalt of een geauthenticeerde aanroeper een bewerking mag uitvoeren
Een bewerking. Toestemming legt de toestemming van een persoon vast; die vervangt niet
de autorisatiecontrole aan de serverzijde. Server-side request forgery (SSRF) treedt op
wanneer een aanvaller een server ertoe brengt een onbedoelde netwerkbestemming op te vragen.
Cross-site request forgery (CSRF) haalt een browser ertoe over een ongewenst
verzoek te versturen met de bestaande inloggegevens van een gebruiker.
Een verzoek met meerdere retourrondes (MRTR) stelt een server in staat om om invoer te vragen voordat de client
de bewerking opnieuw probeert met een antwoord.

## Leerdoelen

- Scheid authenticatie, autorisatie, toestemming en modelveiligheid.
- Pas de actuele vereisten voor OAuth-discovery en resourcegebonden tokens toe.
- Voorkom confused-deputygedrag, het doorgeven van tokens, SSRF en misbruik van handles.
- Begrens de uitvoering van tools en behandel opgehaalde instructies als niet-vertrouwde gegevens.
- Plan operationele monitoring en maatregelen voor de toeleveringsketen zonder de dekking te overdrijven.

## Identificeer de vertrouwensgrenzen

Een MCP-host bevat clientcomponenten die met servers communiceren. Een model kan
een toolaanroep voorstellen, maar de host en server blijven verantwoordelijk voor het beleid.
Toolbeschrijvingen, prompts en uitvoerannotaties zijn geen autorisatie.
Verifieer de identiteit van de aanroeper, controleer de machtigingen voor de bewerking, valideer de
argumenten, verkrijg de vereiste toestemming en voer de bewerking pas daarna uit.

Voor stdio start de host een lokaal proces en verstrekt inloggegevens via
de omgeving of het mechanisme voor geheimen. HTTP OAuth-flows zijn niet het
authenticatiemechanisme voor stdio. Een lokaal proces heeft nog steeds bestandsysteemisolatie,
minimale bevoegdheden en een getoetste opstartconfiguratie nodig.

## Checklist voor HTTP-autorisatie

Gebruik de normatieve
[autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
naast de
[aanbevolen beveiligingspraktijken](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Afbakening | Vereist implementatiegedrag |
| --- | --- |
| Detectie van resources | RFC 9728-metadata en een openbare 401-challenge |
| Issuer-detectie | Valideer RFC 8414/OpenID Connect-issuer-metadata |
| Browserflow | PKCE S256, state en exact geregistreerde omleidings-URI's |
| Tokenbestemming | RFC 8707 `resource` voor de canonieke MCP-resource |
| Autorisatierespons | Koppel de verwachte issuer; valideer de aanwezige `iss` |
| Aangekondigde `iss` ondersteuning | Weiger ontbrekende `iss` wanneer ondersteuning is aangekondigd |
| Tokenvalidatie | Handtekening, issuer, audience, vervaldatum, scopes of rollen |
| Opslag van inloggegevens | Isoleer inloggegevens per issuer van de autorisatieserver |
| Clientregistratie | CIMD of voorafgaande registratie; DCR is verouderd |

Gebruik de autorisatiecodestroom met PKCE S256 voor interactieve clients. Verstuur
RFC 8707 `resource` zowel in autorisatie- als tokenverzoeken. Leg de
verwachte uitgever vast bij de PKCE-transactie en vergelijk elke aanwezige responsparameter
`iss` met een exacte tekenreeksvergelijking voordat je de code inwisselt. Als de metadata de parameter
`authorization_response_iss_parameter_supported: true`instelt, wijs een ontbrekende
`iss` eveneens af. Valideer het token en de bewerkingsspecifieke machtigingen bij elk
resourceverzoek, niet alleen tijdens discovery.

Geef de voorkeur aan Client ID Metadata Documents (CIMD) waar ondersteund, of
pre-registratie. Hergebruik clientreferenties niet nadat de issuer is gewijzigd.

CIMD maakt willekeurige HTTPS-metadata niet veilig. Beperk de omvang en duur van het ophalen,
valideer omleidingen, los bestemmingsadressen op en valideer ze opnieuw, en blokkeer
privé-, loopback-, link-local- en cloud-metadatadoelen, tenzij deze expliciet
zijn toegestaan volgens een afzonderlijk beleid voor lokale ontwikkeling. Pas dezelfde SSRF-
maatregelen toe op resourcemetadata, issuermetadata en URL-ophaalverzoeken die door tools worden uitgevoerd.

Publieke clients kunnen geen clientgeheim bewaren. Vertrouwelijke clients moeten beschermen
hun inloggegevens, bij voorkeur via een beheerde identiteit of een beveiligde referentie-
opslag. Gebruik het vermogen van een model om een geheim te herhalen niet als authenticatie.

## Geen tokenoverdracht

De MCP-server moet tokens weigeren die niet zijn uitgegeven voor zijn eigen resource-doelgroep.
Accepteer geen token dat bedoeld is voor Microsoft Graph of Foundry en stuur het
ongewijzigd door. Verkrijg een afzonderlijk downstream-inloggegeven via een expliciet
geautoriseerde uitwisseling, gedelegeerde flow of workloadidentiteit. Handhaaf zowel de
autorisatie voor de MCP-bewerking als die voor de downstream-API.

Wanneer u als OAuth-proxy optreedt, verkrijg **toestemming per client voordat u** de upstream-flow start
Koppel toestemming aan de gebruiker, client-ID, scopes en de exacte
omleidings-URI. Een bestaande toestemmingscookie van een upstream-provider geeft geen toestemming aan
een nieuw geregistreerde MCP-client. Gebruik CSRF-bescherming, eenmalig te gebruiken state, veilige
cookies en anti-framingmaatregelen voor browsertoestemming.

## Staatloos betekent niet toestemmingsloos

Er is geen protocolsessie of initialisatiehandshake in de huidige core.
Elke aanvraag bevat versie en mogelijkheden in `_meta`; HTTP-routering gebruikt
`Mcp-Method` en `Mcp-Name` waar vereist. Deze velden zijn niet-vertrouwde metadata,
geen identiteit. Autoriseer nooit op basis van een clientnaam, een verbindings-ID of een onthouden
sessie.

Het [contextvoorbeeld](../../../../05-AdvancedTopics/samples/advanced_server.py) toont expliciete
door de server uitgegeven handles met vervaldatum, intrekking en eigenaarcontroles. De binding aan een OS-gebruiker
geldt alleen voor lokale stdio. Een externe server moet handles koppelen aan de
gevalideerde principal en elk gebruik opnieuw autoriseren aan de hand van een gedeelde opslag. Weerstand tegen raden
alleen is geen autorisatie.

MRTR `requestState` wordt door de client beheerd wanneer het wordt teruggestuurd.
Bescherm de status die van invloed is op bedrijfslogica met binding aan integriteit, principal, bewerking,
parameter en vervaldatum. Voeg server-side afdwinging van eenmalig gebruik toe voor
eenmalige acties. Beschouw het opvragen van gegevens via een formulier niet als vervanging voor
authenticatie of goedkeuring van een neveneffect.

## Lokale transportbedieningen

De [HTTP-fixtureserver](../../../../05-AdvancedTopics/samples/http_server.py) bindt aan `127.0.0.1`
en maakt expliciete allowlists voor Host en Origin mogelijk. Het biedt uitsluitend rekenkundige
en is **niet** een beveiligd productie-eindpunt. Loopback- en Origin-controles
gaan DNS-rebinding tegen; ze vervangen geen authenticatie.

Gebruik de [OAuth-begroeting](../mcp-oauth2-demo/README.md) voor de beveiligde lokale
machine-to-machine-flow. De tests ervan voeren echte tokenuitgifte, afwijzing van onjuiste
resources, controles van uitgever en doelgroep, en aanroepen van officiële SDK-tools uit.
Het is geen autorisatieserver voor productie of implementatie van browseraanmelding.

## Model- en toolveiligheid

Behandel zoekfragmenten, documenten, tooluitvoer en argumenten van agents als
niet-vertrouwde gegevens. Houd instructies gescheiden, behoud de herkomst, gebruik een toelatingslijst voor
tools en bestemmingen, en vereis expliciete goedkeuring voor gevoelige acties.
Beperk de invoergrootte, uitvoergrootte, gelijktijdigheid, uitvoeringstijd en providerkosten.
Gebruik proces/containerisolatie voor uitvoerbare workloads; stel geen
onbeperkte shell- of bestandsschrijftool beschikbaar als beginnersvoorbeeld.

Microsoft Prompt Shields en Azure AI Content Safety kunnen detectie-
signalen toevoegen; ze zijn geen bewijs tegen promptinjectie of een autorisatie-
grens. Test fout-positieven, fout-negatieven, storingen en vereisten voor gegevensbewaring
voordat u deze inschakelt. Er wordt hier geen live-integratie met Content Safety
geclaimd.

## Monitoring en toeleveringsketen

Schrijf stdio-logboeken naar stderr en gebruik OpenTelemetry of je goedgekeurde telemetrie
pijplijn voor implementaties. Maskeer tokens, API-sleutels in querystrings, persoonlijke
inhoud en onbewerkte uitzonderingen van providers. Leg namen van bewerkingen, veilige status
codes, tijdsduren, correlatie-identificatoren en beleidsbeslissingen vast. Beperk
de toegang tot telemetrie en stel de bewaartermijn bewust in.

Leg afhankelijkheden vast, beoordeel upstream-releases, voer native scans van afhankelijkheden uit,
en behoud geteste lockbestanden wanneer het ecosysteem die gebruikt. Een geslaagde unitt test
stelt de dekking van een afhankelijkheidsscan niet vast. Beoordeel gemelde
beveiligingsbevindingen via het besloten beveiligingsproces van de repository.

## Oefening en bewijs

Vanuit `05-AdvancedTopics`, voer uit:

```powershell
python -m pytest tests -q
```

Inspecteer de gerichte tests voor een onjuiste eigenaar,/verlopen handles, een ongeldige Host en
Origin, fouten in protocolversies, providerfouten en expliciete Foundry-goedkeuring.
Voer de afzonderlijke Java-voorbeeldtests uit vanuit de bijbehorende map, zoals gedocumenteerd.
Dit zijn gedragscontroles, geen penetratietest of beveiligingsgoedkeuring.
Deze controles testen geen live Entra, externe OAuth, Azure-implementatie of
aanroepen van beveiligingsservices; daarvoor zijn geconfigureerde resources en inloggegevens vereist.

## Controleren en samenvatten

Is een OAuth-token voor een andere API voldoende om deze MCP-resource aan te roepen? Nee.
Controleer de beoogde doelgroep van het token en de machtiging voor elke bewerking.
Discoverymetadata en een door de client aangeleverde handle zijn geen bewijs van identiteit.

## Wat nu

**Vorige:** [Schalen](../mcp-scaling/README.md) ·
**Volgende:** [Zoeken op het web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->