# Een transport aanpassen zonder MCP te wijzigen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik Python **3.13.17** en de officiële `mcp` SDK **2.3.0**, vastgelegd in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en cloudinrichting. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving](../README.md#run-and-validate).
Een transport draagt MCP-berichten over tussen een client en een server.
Een vergiftigd bericht mislukt herhaaldelijk bij de verwerking en vereist een bewust
afhandelingsbeleid in plaats van een eindeloze reeks nieuwe pogingen.
Een idempotente bewerking kan worden herhaald zonder een extra effect te veroorzaken.
Server-sent events (SSE) zijn een manier waarop een server gebeurtenissen via HTTP kan versturen.
JSON-RPC is de berichtindeling die wordt gebruikt voor aanvragen en antwoorden.
Een aanvraag met meerdere retourrondes (MRTR) stelt een server in staat om om invoer te vragen voordat de client
de bewerking opnieuw probeert met een antwoord.

## Leerdoelen

- Scheid JSON-RPC/MCP-semantiek van het bezorgmechanisme van een transport.
- Implementeer begrensde wachtrijen, antwoordcorrelatie en opruiming na annulering.
- Behoud metagegevens per aanvraag en het huidige ontdekkingsgedrag.
- Evalueer ontwerpen met Event Grid/en Event Hubs zonder SDK-interfaces te verzinnen.
- Geef de voorkeur aan standaardtransporten wanneer een interoperabele client verbinding moet maken.

## Het voorbeeld uitvoeren

Het [wachtrijtransport](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstreert
de adaptergrens. Het gebruikt openbare low-level `Server` callbacks,
officiële SDK-geheugenstreams en `ClientSession`.

Vanuit `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Het wachtrijvoorbeeld vermeldt een `echo` tool en drukt `Bounded queue transport`.
De tests geven een overzicht van geslaagde en/mislukte tests. Als `mcp` niet kan worden geïmporteerd, activeer dan
de omgeving vanuit de [module-instellingen](../README.md#run-and-validate).

Twee begrensde wachtrijen met elk één bericht dragen `SessionMessage` objecten over tussen de
client en server. De SDK verwerkt aanvraag-ID's, ontdekking, versiegegevens,
schema's en antwoordomhulsels. De adapter start de server in een taakgroep
en annuleert hem en wacht/erop wanneer de verbinding wordt gesloten. Payloadvalidatie
beperkt de echo-invoer tot 1.000 tekens.

Dit is een **transport voor onderwijsdoeleinden binnen één proces,**, geen broker-draadindeling,
duurzame wachtrij of gedistribueerd autorisatiemechanisme. Het beweert niet
dat het verbinding kan maken met Event Grid, Event Hubs, Kafka of Pulsar. Een echte netwerkadapter
moet frames onafhankelijk serialiseren en valideren, en de peers ervan verifiëren.

## Behoud het huidige contract

Elke aanvraag is zelfstandig; ontdekking maakt geen sessie aan.
Gebruik `server/discover`, de versie en clientmogelijkheden per aanvraag, en
`resultType` voor resultaten. Stabiele lijsten bevatten actuele cachehints. Houd de
berichtidentiteit van het transport gescheiden van de JSON-RPC-aanvraag-ID.

Verstuur voortgangs- en diagnostische meldingen die bij een aanvraag horen samen met de
oorspronkelijke bewerking. Geef MRTR `input_required` resultaten terug en verwerk de
nieuwe poging van de client in plaats van ongevraagde omgekeerde RPC-aanroepen te doen. Valideer elke
vervolgstatus en leid geen autorisatie af uit een wachtrijpartitie.

Bezorging met minstens-één-keer-garantie door een duurzame broker maakt een tool met neveneffecten niet
exact-één-keer uitvoerbaar. Definieer idempotentie op applicatieniveau, dubbele-berichtonderdrukking, begrensde
bewaartermijnen, deadlines, annulering en afhandeling van vergiftigde berichten. Herbezorging
na een onzekere uitkomst mag een betaalde bewerking niet ongemerkt tweemaal uitvoeren.

## Standaardalternatief voor HTTP

Het [HTTP-voorbeeld](../../../../05-AdvancedTopics/samples/http_server.py) gebruikt het officiële Streamable HTTP-
transport en loopbackcontroles van de Host-/en Origin-headers. Voer het uit vanuit de modulemap:

```powershell
python samples\http_server.py
```

Huidige POST-aanvragen bevatten `Mcp-Method` en `Mcp-Name` waar vereist.
`MCP-Protocol-Version` en de metagegevens in de body moeten overeenkomen. GET-streams, SSE-gebeurtenis-
ID's, `Last-Event-ID` herbezorging en protocolsessieheaders maken geen deel uit van
het huidige transport. Wijzigingsmeldingen met een lange looptijd gebruiken een expliciet ingeschakelde
`subscriptions/listen` POST-stream.

De lokale rekenserver is bewust niet geauthenticeerd en bevat geen
afgeschermde gegevens. Gebruik het [OAuth-voorbeeld](../mcp-oauth2-demo/README.md) voordat je
een beschermde externe implementatie ontwerpt.

## Ontwerpoefening voor Event Grid en Event Hubs

Houd een standaard MCP-eindpunt aan de rand en gebruik de broker achter een tool,
tenzij zowel de client als de server bewust hetzelfde aangepaste
transport implementeren. Zo blijft de client interoperabel en worden de
bezorgsemantiek van de broker gescheiden van het protocolgedrag.

Bepaal voor Event Grid hoe een webhook de ontvangst bevestigt, los van
de voltooiing van de tool, hoe dubbele gebeurtenissen worden gedetecteerd en waar een antwoord kan worden
opgehaald. Definieer voor Event Hubs partitiesleutels, controlepunten van consumenten,
volgorde en bewaartermijn. Gebruik in beide ontwerpen beheerde referenties, minimale
bevoegdheden, versleuteling, veilige telemetrie en autorisatie per bewerking.

Test levering in de verkeerde volgorde, dubbele levering, te grote berichten,
annulering, verlopen aanvragen en verloren antwoorden. Meet de latentie en wachtrij-
diepte bij een begrensde werklast. De tests van het wachtrijvoorbeeld bewijzen geen live
bezorging via een Azure-broker, implementatie of prestaties; daarvoor zijn ingerichte
resources en afzonderlijke tests nodig.

## Controleren en samenvatten

Biedt het wachtrijvoorbeeld binnen één proces duurzame bezorging? Nee. De begrensde
wachtrijen demonstreren berichtuitwisseling en opruiming binnen één proces. Een gedistribueerde
adapter vereist onafhankelijk geverifieerde authenticatie, bezorging en herhalings-
gedrag, met behoud van het MCP-contract voor aanvragen en antwoorden.

## Referenties

- [Transportvereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Wat volgt

**Vorige:** [contextengineering](../mcp-contextengineering/README.md) ·
**Volgende:** [protocolfuncties](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->