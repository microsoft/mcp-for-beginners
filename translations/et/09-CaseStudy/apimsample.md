# Juhtumiuuring: REST API avaldamine API Managementis MCP-serverina

Selles õppetükis käsitletakse [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Aeg:** 20–40 minutit, arvestamata konto seadistamist ja
pilvekeskkonna ettevalmistamist. Läbige esmalt [dokumentatsiooni juhtum](./docs-mcp/README.md)
ja tutvuge [turvalisusega](../02-Security/README.md) . Tasuta harjutuse
jaoks piisab allpool toodud näidisstsenaariumist; valikuline portaali juhend
eeldab Azure'i tellimust, API Managementi eksemplari, imporditud REST-
API-t, VS Code'i ja Copiloti kasutusõigust. Azure'i ressursid võivad olla tasulised.

API lõpp-punkt on toimingu aadress. Lüüs asub API ees ja rakendab päringutele
seadistatud reegleid. JSON Web Token (JWT) võib sisaldada
autoriseerimiseks kasutatavaid väiteid; päringupiirang seab päringute arvu ülempiiri kindla ajavahemiku jooksul.

## Õpieesmärgid

- Selgitage, kuidas API toimingust saab lüüsi kaudu MCP-tööriist.
- Valige kirjutuskaitstud toiming ja tehke kindlaks selle juurdepääsu- ning päringupiirangu vajadused.

Azure API Management paigutab API-de ette lüüsi. Olenevalt teie
konfiguratsioonist saab see kontrollida identimisteavet, piirata päringute arvu ja suunata
päringud taustateenuse lõpp-punktidesse. See pakub ka
[AI-lüüsi võimalusi](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Miks MCP + Azure API Management?

MCP-tööriist saab kasutada olemasolevat API toimingut. API Management avaldab valitud
toimingud MCP-serveri kaudu, rakendades samal ajal teie seadistatud lüüsipoliitikaid.

## Ülevaade

Selles juhtumiuuringus vaadeldakse, kuidas avaldada valitud API toimingud MCP-tööriistadena.

Valikuline portaali töövoog järgib
[API Managementi juhiseid](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Teie juurutuse tuge sihtversioonile tuleb eraldi testida.
MCP 2026-07-28 toe kontrollimiseks Streamable HTTP lõpp-punktis
kasutage rangelt nõuetele vastavat kaasaegset SDK-klienti
edastamiseks `server/discover`, kontrollimiseks `supportedVersions`ja katsetamiseks
`tools/list` ning kirjutuskaitstud `tools/call`.
[Dokumentatsiooni klient](./docs-mcp/solution/python/README.md) näitab
avastamise piiri; APIM-i juurutus vajab ka eraldi autentimise seadistamist.

## Põhifunktsioonid

- Valige, millised toimingud tööriistadena avaldatakse.
- Seadistage neile toimingutele poliitikad, näiteks päringupiirang.

## Harjutamine ilma juurutamata

Kujutlege API-t, millel on `GET /orders/{id}` ja `DELETE /orders/{id}`. Valige
kirjutuskaitstud `GET` toiming esimese tööriista jaoks. Pange kirja nõutav tellimuse ID,
helistaja nõutav õigus ja see, mis peaks juhtuma, kui tellimus
puudub. Päringupiirang kaitseb läbilaskevõimet, kuid ei anna juurdepääsuõigust; ärge
avalikustage kustutamistoimingut ilma selgesõnalise ärilise vajaduse ja heakskiiduta.

## Valikuline: API importimine

Kui teie API Managementi eksemplaris pole API-t, järgige juhiseid
[Taustateenuse API importimine ja avaldamine](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Valikuline: API avaldamine MCP-serverina

API lõpp-punktide avaldamiseks tehke järgmist:

1. Avage Azure'i portaal ja minge järgmisele aadressile <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Avage oma API Managementi eksemplar.

1. Valige vasakpoolses menüüs APIs > MCP Servers > + Create new MCP Server.

1. Valige jaotises API REST API, mille soovite MCP-serverina avaldada.

1. Valige üks või mitu API toimingut, mida tööriistadena avaldada. Saate valida kõik toimingud või ainult kindlad toimingud.

    ![Valige avaldatavad meetodid](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Valige **Create**.

1. Avage menüüvalik **APIs** ja **MCP Servers**, peaksite nägema järgmist:

    ![Vaadake MCP-serverit põhipaanil](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP-server on loodud ja API toimingud on tööriistadena avaldatud. MCP-server on loetletud paanil MCP Servers. Veeru URL väärtus näitab MCP-serveri lõpp-punkti, mida saate testimiseks või klientrakenduses kasutada.

## Valikuline: poliitikate seadistamine

Poliitikad on päringutele rakendatavad XML-reeglid. Järgmine näide piirab päringuid
kliendi IP-aadressi alusel. Päringupiirang ei asenda autentimist ega autoriseerimist.

MCP-serveri päringupiirangu seadistamiseks toimige järgmiselt:

1. Valige portaalis jaotises APIs **MCP Servers**.

1. Valige loodud MCP-server.

1. Valige vasakpoolses menüüs jaotises MCP **Policies**.

1. Lisage poliitikaredaktoris MCP-serveri tööriistadele rakendatavad poliitikad või muutke neid. Poliitikad määratletakse XML-vormingus. Näiteks saate lisada poliitika, mis piirab MCP-serveri tööriistadele tehtavaid päringuid (selles näites 5 päringut 30 sekundi jooksul kliendi IP-aadressi kohta). Järgmine XML seab päringupiirangu:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Siin on poliitikaredaktori pilt:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Proovige järele

Veendume, et meie MCP-server töötab ootuspäraselt.

> [!NOTE]
> Azure API Management avaldab selle serveri praegu Streamable
> HTTP `/mcp` lõpp-punkti kaudu. Vanem HTTP+SSE `/sse` transport on aegunud ja
> seda tuleks kasutada ainult pärandklientidega.

VS Code koos GitHub Copilotiga on hostrakendus; see loob iga konfigureeritud serveri jaoks MCP-kliendi
algupäraseks seadistamiseks kasutage käsku **MCP: Add Server** ja salvestage
server asukohta **Copilot Global** või, kui see valik on saadaval, tööruumi juurkausta `.mcp.json`.
Need algupärased sihtkohad kasutavad `mcpServers` skeemi:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Ärge kasutage `.vscode/mcp.json` uue Copiloti seadistuse jaoks. Redaktori hallatav fail
kasutab `servers` aegunud Local-harnessi skeemi. Vt
[VS Code'i MCP konfiguratsioonijuhendit](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kehtivate sihtkohtade ja ühilduvuse üksikasjade kohta.

Kui teie APIM-i toode nõuab tellimuse võtit, seadistage
**Ocp-Apim-Subscription-Key**. See APIM-ile omane juurdepääsumehhanism ei ole
OAuthi kandjatõend. Sisestage võti ilma `Bearer` prefiksita ja ärge salvestage seda
jagatud konfiguratsioonifaili. Algupärane konfiguratsioon saab viidata
keskkonnamuutujale:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Seadistage `APIM_KEY` Copiloti hostrakendusele kättesaadavas keskkonnas. OAuthiga kaitstud
MCP juurutuse korral järgige
[APIM-i MCP turbe juhiseid](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
ja [kehtivat MCP autoriseerimise spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
tellimuse võti ei asenda kasutaja autoriseerimist.

Lingitud APIM-i ekraanipildid näitavad varasemat redaktori hallatavat seadistust ega pruugi
vastata praegusele Copiloti kasutajaliidesele. Selle õppetüki raames pole VS Code'i kasutajaliidese juhiseid ega kaug-lõpp-punkti
testitud.

### Agendirežiimi kasutamine

Pärast serveri lisamist algupärase Copiloti sihtkoha kaudu avage agendirežiim
ja kontrollige, kas selle tööriistad on loetletud. Praegune kasutajaliides võib erineda
lingitud ekraanipiltidest, mis kujutavad varasemat seadistusvoogu.

Peaksite nägema tööriistade ikooni, mille kaudu kuvatakse teie serveri avaldatud tööriistad:

![Serveri tööriistad](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klõpsake tööriistade ikooni; peaksite nägema tööriistade loendit, nagu siin:

    ![Tööriistad](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Sisestage vestlusse viip, et tööriist käivitada. Näiteks kui valisite tööriista tellimuse kohta teabe hankimiseks, võite agendilt tellimuse kohta küsida. Siin on viiba näide:

    ```text
    get information from order 2
    ```

    Nüüd kuvatakse tööriistaikoon, mis palub teil tööriista käivitamist jätkata. Valige jätkamine; seejärel peaksite nägema järgmist väljundit:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrollimine ja tõrkeotsing

Kirjutuskaitstud tellimustööriist peaks tagastama vastuse tellimuse kohta, mida helistajal on
õigus lugeda, või selgesõnalise vea, kui seda pole olemas. Täpne vastus
oleneb taustateenusest; näidistellimuse ID olemasolu pole garanteeritud.
Kui serverit VS Code'is loendis pole, kontrollige URL-i ja konfiguratsiooni vastavust juhendile
[VS Code'i MCP konfiguratsioonijuhend](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Tagasilükatud päringu korral kontrollige APIM-i tellimust ja autoriseerimispoliitikat;
ärge kunagi kleepige võtmeid lähtekoodihoidlasse lisatud failidesse. Kui avastamine nurjub, kontrollige
juurutatud lüüsi toetatud protokolliversiooni, selle asemel et eeldada, et HTTP
lõpp-punkt on ajakohane.

## Kokkuvõte

Lüüs avaldab valitud API toimingud tööriistadena ja rakendab konfigureeritud
poliitikaid. Valik, autoriseerimine ja päringupiirang on eraldi otsused.
Eemaldage selle harjutuse jaoks loodud ressursid, kui neid enam vaja pole, järgides
oma organisatsiooni puhastus- ja säilituspoliitikaid.


## Viited

Lisateavet leiate siit:

- [Azure API Managementi ja MCP õpetus](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Pythoni näidis: kaug-MCP-serverite turvamine Azure API Managementi abil (eksperimentaalne)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP-kliendi autoriseerimise labor](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API-de importimiseks ja haldamiseks kasutage VS Code'i Azure API Managementi laiendust](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Kaug-MCP-serverite registreerimine ja avastamine Azure API Centeris](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI-lüüs](https://github.com/Azure-Samples/AI-Gateway) Suurepärane hoidla, kus tutvustatakse Azure API Managementi paljusid AI-võimalusi
- [AI-lüüsi töötoad](https://azure-samples.github.io/AI-Gateway/)  Sisaldab Azure'i portaali kasutavaid töötubasid, mis on suurepärane viis AI-võimaluste hindamise alustamiseks.

## Mis järgmiseks?

- Eelmine valikuline juhtum: [Azure DevOps ja YouTube](./UpdateADOItemsFromYT.md)
- Järgmine valikuline juhtum: [Sotsiaalmeedias avaldamine](./publora-social-publishing.md)
- Tagasi: [Juhtumiuuringute ülevaade](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->