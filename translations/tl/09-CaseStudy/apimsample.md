# Pag-aaral ng Kaso: Ilantad ang REST API sa API Management bilang MCP server

Para sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Oras:** 20–40 minuto, hindi kasama ang pag-setup ng account at
paglalaan ng cloud resources. Kumpletuhin muna ang [pag-aaral ng kaso sa dokumentasyon](./docs-mcp/README.md)
at suriin muna ang [seguridad](../02-Security/README.md) Ang pagsasanay na walang bayad
sa ibaba ay nangangailangan lamang ng halimbawang sitwasyon; kailangan naman ng opsyonal na gabay sa portal
ng subscription sa Azure, instance ng API Management, na-import na REST
API, VS Code, at access sa Copilot. Maaaring magkaroon ng bayad ang mga resource ng Azure.

Ang endpoint ng API ay isang address para sa isang operasyon. Nasa harap ng isang
API ang gateway at inilalapat nito sa mga kahilingan ang mga naka-configure na panuntunan. Maaaring magdala ng (JWT) na mga claim na ginagamit para sa awtorisasyon ang isang JSON Web Token; nililimitahan ng rate limit ang
mga kahilingan sa loob ng isang takdang panahon.

## Mga layunin sa pagkatuto

- Ipaliwanag kung paano nagiging MCP tool ang isang operasyon ng API sa pamamagitan ng gateway.
- Pumili ng operasyong read-only at tukuyin ang mga pangangailangan nito sa access at rate limit.

Naglalagay ang Azure API Management ng gateway sa harap ng mga API. Depende sa iyong
configuration, maaari nitong suriin ang mga kredensyal, limitahan ang dami ng kahilingan, at iruta ang
mga kahilingan sa mga backend endpoint. Nag-aalok din ito ng
[mga kakayahan ng AI gateway](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Bakit MCP + Azure API Management?

Maaaring gumamit ang isang MCP tool ng kasalukuyang operasyon ng API. Inilalantad ng API Management ang mga piniling
operasyon sa pamamagitan ng MCP server habang inilalapat ang mga patakaran ng gateway na iko-configure mo.

## Pangkalahatang-ideya

Sinusuri sa kasong ito kung paano ilantad ang mga piniling operasyon ng API bilang MCP tools.

Sinusundan ng opsyonal na daloy ng trabaho sa portal ang mga
[tagubilin sa API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Kailangang hiwalay na subukan ang suporta ng deployment mo sa target na revision.
Para beripikahin ang suporta sa MCP 2026-07-28 para sa Streamable HTTP endpoint,
gumamit ng mahigpit na modernong SDK client
upang magpadala ng `server/discover`, magsuri ng `supportedVersions`, at subukan ang
`tools/list` at isang operasyong read-only `tools/call`. Ipinakikita ng
[client ng dokumentasyon](./docs-mcp/solution/python/README.md) ang hangganan ng pagtuklas; kailangan ding i-set up ang sarili nitong pagpapatotoo sa isang deployment ng APIM.
hangganan ng pagtuklas; kailangan ding i-set up ang sarili nitong pagpapatotoo sa isang deployment ng APIM.

## Mga Pangunahing Tampok

- Piliin kung aling mga operasyon ang ilalantad bilang mga tool.
- I-configure ang mga patakaran, gaya ng rate limit, para sa mga operasyong iyon.

## Magsanay nang hindi nagde-deploy

Ipagpalagay na may API na may `GET /orders/{id}` at `DELETE /orders/{id}`. Piliin ang
read-only `GET` na operasyon para sa unang tool. Itala ang kinakailangang order ID nito,
ang pahintulot na kailangan ng tumatawag, at kung ano ang dapat mangyari kapag wala ang order.
Pinoprotektahan ng rate limit ang kapasidad pero hindi nito pinapahintulutan ang access; huwag
ilantad ang operasyon para magtanggal nang walang hayagang pangangailangan at pag-apruba sa negosyo.

## Opsyonal: Mag-import ng API

Kung walang API sa iyong instance ng API Management, sundin ang
[Mag-import at mag-publish ng backend API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opsyonal: Ilantad ang API bilang MCP server

Para ilantad ang mga endpoint ng API, sundin natin ang mga hakbang na ito:

1. Pumunta sa Azure Portal at sa sumusunod na address <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Pumunta sa iyong instance ng API Management.

1. Sa kaliwang menu, piliin ang APIs > MCP Servers > + Create new MCP Server.

1. Sa API, pumili ng REST API na ilalantad bilang MCP server.

1. Pumili ng isa o higit pang API Operations na ilalantad bilang mga tool. Maaari mong piliin ang lahat ng operasyon o mga partikular na operasyon lamang.

    ![Pumili ng mga paraang ilalantad](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Piliin ang **Create**.

1. Pumunta sa opsyon ng menu na **APIs** at **MCP Servers**, at dapat mong makita ang sumusunod:

    ![Tingnan ang MCP Server sa pangunahing pane](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Nalilikha ang MCP server at inilalantad ang mga operasyon ng API bilang mga tool. Nakalista ang MCP server sa pane ng MCP Servers. Ipinapakita ng kolum na URL ang endpoint ng MCP server na matatawagan mo para subukan o gamitin sa isang client application.

## Opsyonal: I-configure ang mga patakaran

Mga XML na panuntunang inilalapat sa mga kahilingan ang mga patakaran. Nililimitahan ng sumusunod na halimbawa ang mga tawag
batay sa IP address ng client. Hindi kapalit ng pagpapatotoo o awtorisasyon ang rate limit.

Narito kung paano magtakda ng patakaran para limitahan ang rate ng MCP Server mo:

1. Sa portal, sa ilalim ng APIs, piliin ang **MCP Servers**.

1. Piliin ang MCP server na ginawa mo.

1. Sa kaliwang menu, sa ilalim ng MCP, piliin ang **Policies**.

1. Sa editor ng patakaran, idagdag o baguhin ang mga patakarang gusto mong ilapat sa mga tool ng MCP server. Tinutukoy ang mga patakaran sa XML format. Halimbawa, maaari kang magdagdag ng patakaran para limitahan ang mga tawag sa mga tool ng MCP server (sa halimbawang ito, 5 tawag kada 30 segundo bawat IP address ng client). Narito ang XML na maglilimita sa rate:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Narito ang larawan ng editor ng patakaran:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Subukan ito

Tiyakin natin na gumagana ang MCP Server ayon sa inaasahan.

> [!NOTE]
> Kasalukuyang inilalantad ng Azure API Management ang server na ito sa pamamagitan ng Streamable
> HTTP `/mcp` endpoint. Luma na at hindi na inirerekomenda ang transport na HTTP+SSE `/sse` at
> dapat lamang itong gamitin sa mga legacy client.

Ang VS Code na may GitHub Copilot ang host application; gumagawa ito ng MCP client
para sa bawat naka-configure na server. Para sa native na pag-setup, gamitin ang **MCP: Add Server** at i-save
ang server sa **Copilot Global** o, kung iniaalok, sa ugat ng workspace `.mcp.json`.
Ginagamit ng mga native na destinasyong ito ang `mcpServers` schema:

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

Huwag gamitin ang `.vscode/mcp.json` para sa bagong pag-setup ng Copilot. Ginagamit ng file na pinamamahalaan ng editor na iyon
ang `servers` schema para sa hindi na ginagamit na Local harness. Tingnan ang
[gabay sa MCP configuration ng VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa kasalukuyang mga destinasyon at detalye ng compatibility.

Kung nangangailangan ng subscription key ang produkto mong APIM, i-configure ang
**Ocp-Apim-Subscription-Key**. Hindi ito mekanismo ng access na partikular sa APIM na
OAuth bearer token. Ibigay ang key nang walang `Bearer` prefix, at huwag itong itago
sa configuration file na ibinabahagi. Maaaring sumangguni ang native configuration sa isang
environment variable:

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

Itakda ang `APIM_KEY` sa environment na magagamit ng Copilot host. Para sa MCP deployment na protektado ng
OAuth, sundin ang
[gabay sa seguridad ng MCP ng APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
at ang [kasalukuyang MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
hindi kapalit ng awtorisasyon ng user ang subscription key.

Ipinakikita ng mga naka-link na screenshot ng APIM ang mas lumang setup na pinamamahalaan ng editor at maaaring hindi
tumugma sa kasalukuyang UI ng Copilot. Hindi nasubukan sa araling ito ang mga hakbang sa UI ng VS Code at ang remote endpoint.
Hindi nasubukan sa araling ito ang mga hakbang sa UI ng VS Code at ang remote endpoint.

### Gamitin ang Agent mode

Pagkatapos idagdag ang server sa pamamagitan ng native na destinasyon ng Copilot, buksan ang Agent mode
at tingnan kung nakalista ang mga tool nito. Maaaring iba ang kasalukuyang UI sa
mga naka-link na screenshot, na nagpapakita ng mas lumang daloy ng pag-setup.

Dapat may Tools icon na gaya nito, kung saan nakalista ang mga inilantad na tool mula sa server mo:

![Mga tool mula sa server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. I-click ang tools icon at dapat kang makakita ng listahan ng mga tool na gaya nito:

    ![Mga Tool](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Maglagay ng prompt sa chat para gamitin ang tool. Halimbawa, kung pumili ka ng tool na kumukuha ng impormasyon tungkol sa isang order, maaari mong tanungin ang agent tungkol sa isang order. Narito ang halimbawang prompt:

    ```text
    get information from order 2
    ```

    May lalabas na tools icon na magtatanong kung magpapatuloy ka sa pagtawag sa isang tool. Piliin ito para magpatuloy sa pagpapatakbo ng tool; dapat ay makakita ka na ngayon ng output na gaya nito:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Suriin at i-troubleshoot

Para sa order tool na read-only, asahan ang tugon tungkol sa order na awtorisadong basahin ng tumatawag,
o tahasang error kung wala ito. Nakadepende sa backend ang eksaktong tugon; hindi garantisadong umiiral ang halimbawang order ID.
Nakadepende sa backend ang eksaktong tugon; hindi garantisadong umiiral ang halimbawang order ID.
Kung hindi nakalista ang server sa VS Code, suriin ang URL at configuration ayon sa
[gabay sa MCP configuration ng VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Para sa tinanggihang kahilingan, suriin ang subscription at patakaran sa awtorisasyon ng APIM;
huwag kailanman mag-paste ng mga key sa mga file na sinusubaybayan ng source control. Kung nabigo ang pagtuklas, beripikahin ang
bersiyon ng protocol na sinusuportahan ng naka-deploy na gateway sa halip na ipagpalagay na napapanahon ang isang HTTP
endpoint.

## Buod

Inilalantad ng gateway ang mga piniling operasyon ng API bilang mga tool at inilalapat ang mga naka-configure na
patakaran. Magkakahiwalay na pagpapasya ang pagpili, awtorisasyon, at paglilimita ng rate.
Alisin ang anumang resource na ginawa para sa pagsasanay na ito kapag hindi na kailangan, alinsunod sa
mga patakaran ng organisasyon mo sa paglilinis at pagpapanatili.


## Mga Sanggunian

Narito ang iba pang mapag-aaralan:

- [Tutorial tungkol sa Azure API Management at MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Halimbawa sa Python: Protektahan ang mga remote MCP server gamit ang Azure API Management (eksperimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratoryo sa awtorisasyon ng MCP client](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Gamitin ang extension ng Azure API Management para sa VS Code upang mag-import at mamahala ng mga API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Magrehistro at tumuklas ng mga remote MCP server sa Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Mahusay na repository na nagpapakita ng maraming kakayahan ng AI gamit ang Azure API Management
- [Mga workshop tungkol sa AI Gateway](https://azure-samples.github.io/AI-Gateway/)  May mga workshop itong gumagamit ng Azure Portal, na mahusay na paraan para simulang suriin ang mga kakayahan ng AI.

## Ano ang Susunod

- Nakaraang opsyonal na kaso: [Azure DevOps at YouTube](./UpdateADOItemsFromYT.md)
- Susunod na opsyonal na kaso: [Paglalathala sa social media](./publora-social-publishing.md)
- Bumalik sa: [Pangkalahatang-ideya ng mga pag-aaral ng kaso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->