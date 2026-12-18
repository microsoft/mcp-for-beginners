# ករណីសិក្សា៖ បង្ហាញ REST API ក្នុង API Management ជា MCP server

មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** មធ្យម។ **រយៈពេល:** ២០–៤០ នាទី ដោយមិនរាប់បញ្ចូលការដំឡើងគណនី និង
ការផ្តល់ធនធានលើពពក។ សូមបញ្ចប់ [ករណីសិក្សាឯកសារ](./docs-mcp/README.md)
និងពិនិត្យឡើងវិញអំពី [សុវត្ថិភាព](../02-Security/README.md) ជាមុនសិន។ លំហាត់ឥតគិតថ្លៃ
ខាងក្រោមត្រូវការតែសេណារីយ៉ូឧទាហរណ៍ប៉ុណ្ណោះ។ ដំណើរណែនាំតាម portal ជាជម្រើស
ត្រូវការ Azure subscription, API Management instance, REST API ដែលបាននាំចូល,
VS Code និងសិទ្ធិប្រើ Copilot។ ធនធាន Azure អាចបង្កើតការគិតថ្លៃ។

ចំណុចបញ្ចប់ API គឺជាអាសយដ្ឋានសម្រាប់ប្រតិបត្តិការមួយ។ Gateway ស្ថិតនៅពីមុខ
API ហើយអនុវត្តច្បាប់ដែលបានកំណត់រចនាសម្ព័ន្ធចំពោះសំណើ។ JSON Web Token (JWT) អាចផ្ទុក
claims ដែលប្រើសម្រាប់ការអនុញ្ញាត។ ការកំណត់អត្រាកំណត់ចំនួនសំណើក្នុងរយៈពេលជាក់លាក់មួយ។

## គោលបំណងសិក្សា

- ពន្យល់ពីរបៀបដែលប្រតិបត្តិការ API ក្លាយជាឧបករណ៍ MCP តាមរយៈ gateway។
- ជ្រើសរើសប្រតិបត្តិការដែលអាចអានបានតែប៉ុណ្ណោះ ហើយកំណត់តម្រូវការសិទ្ធិចូលប្រើ និងការកំណត់អត្រា។

Azure API Management ដាក់ gateway នៅពីមុខ APIs។ អាស្រ័យលើ
ការកំណត់រចនាសម្ព័ន្ធរបស់អ្នក វាអាចពិនិត្យព័ត៌មានសម្គាល់ កំណត់អត្រាសំណើ និងបញ្ជូន
សំណើទៅកាន់ចំណុចបញ្ចប់របស់ backend។ វាក៏ផ្តល់ជូន
[សមត្ថភាព AI gateway](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## ហេតុអ្វីប្រើ MCP + Azure API Management?

ឧបករណ៍ MCP អាចប្រើប្រតិបត្តិការ API ដែលមានស្រាប់។ API Management បង្ហាញប្រតិបត្តិការដែលបានជ្រើសរើស
តាមរយៈ MCP server ខណៈពេលអនុវត្តគោលការណ៍ gateway ដែលអ្នកកំណត់។

## ទិដ្ឋភាពទូទៅ

ករណីសិក្សានេះស្វែងយល់ពីរបៀបបង្ហាញប្រតិបត្តិការ API ដែលបានជ្រើសរើសជាឧបករណ៍ MCP។

ដំណើរការតាម portal ជាជម្រើស អនុវត្តតាម
[សេចក្តីណែនាំ API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
ត្រូវសាកល្បងដោយឡែកថា deployment របស់អ្នកគាំទ្រ revision គោលដៅឬអត់។
ដើម្បីផ្ទៀងផ្ទាត់ការគាំទ្រ MCP 2026-07-28 សម្រាប់ចំណុចបញ្ចប់ Streamable HTTP,
សូមប្រើ SDK client ទំនើបដែលមានលក្ខណៈតឹងរ៉ឹង
ដើម្បីបញ្ជូន `server/discover`ពិនិត្យ `supportedVersions`និងសាកល្បង
`tools/list` និងប្រតិបត្តិការដែលអាចអានបានតែប៉ុណ្ណោះ `tools/call`។
[client ឯកសារ](./docs-mcp/solution/python/README.md) បង្ហាញពី
ព្រំដែននៃការស្វែងរកឧបករណ៍។ deployment APIM ក៏ត្រូវមានការកំណត់អត្តសញ្ញាណផ្ទាល់ខ្លួនផងដែរ។

## លក្ខណៈពិសេសសំខាន់ៗ

- ជ្រើសរើសប្រតិបត្តិការដែលត្រូវបង្ហាញជាឧបករណ៍។
- កំណត់គោលការណ៍ ដូចជាការកំណត់អត្រា សម្រាប់ប្រតិបត្តិការទាំងនោះ។

## អនុវត្តដោយមិនចាំបាច់ដាក់ពង្រាយ

ស្រមៃថាមាន API មួយដែលមាន `GET /orders/{id}` និង `DELETE /orders/{id}`។ ជ្រើសរើស
ប្រតិបត្តិការ `GET` ដែលអាចអានបានតែប៉ុណ្ណោះ សម្រាប់ឧបករណ៍ដំបូង។ កត់ត្រាលេខសម្គាល់ការបញ្ជាទិញដែលវាត្រូវការ,
សិទ្ធិដែលអ្នកហៅត្រូវការ និងអ្វីដែលគួរកើតឡើងនៅពេលការបញ្ជាទិញ
មិនមាន។ ការកំណត់អត្រាជួយការពារសមត្ថភាព ប៉ុន្តែមិនផ្តល់សិទ្ធិចូលប្រើទេ។ កុំ
បង្ហាញប្រតិបត្តិការលុប លុះត្រាតែមានតម្រូវការអាជីវកម្មច្បាស់លាស់ និងការអនុម័ត។

## ជាជម្រើស៖ នាំចូល API

ប្រសិនបើ API Management instance របស់អ្នកមិនមាន API សូមអនុវត្តតាម
[នាំចូល និងបោះពុម្ពផ្សាយ backend API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## ជាជម្រើស៖ បង្ហាញ API ជា MCP server

ដើម្បីបង្ហាញចំណុចបញ្ចប់ API សូមអនុវត្តតាមជំហានទាំងនេះ៖

1. ចូលទៅកាន់ Azure Portal និងអាសយដ្ឋានខាងក្រោម <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
ចូលទៅកាន់ API Management instance របស់អ្នក។

1. នៅក្នុងម៉ឺនុយខាងឆ្វេង ជ្រើសរើស APIs > MCP Servers > + បង្កើត MCP Server ថ្មី។

1. នៅក្នុង API ជ្រើសរើស REST API ដែលត្រូវបង្ហាញជា MCP server។

1. ជ្រើសរើសប្រតិបត្តិការ API មួយ ឬច្រើន ដើម្បីបង្ហាញជាឧបករណ៍។ អ្នកអាចជ្រើសរើសប្រតិបត្តិការទាំងអស់ ឬតែប្រតិបត្តិការជាក់លាក់។

    ![ជ្រើសរើសវិធីសាស្ត្រដែលត្រូវបង្ហាញ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. ជ្រើសរើស **បង្កើត**.

1. ចូលទៅកាន់ជម្រើសម៉ឺនុយ **APIs** និង **MCP Servers**, អ្នកគួរតែឃើញដូចខាងក្រោម៖

    ![មើល MCP Server នៅក្នុងផ្ទាំងសំខាន់](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP server ត្រូវបានបង្កើត ហើយប្រតិបត្តិការ API ត្រូវបានបង្ហាញជាឧបករណ៍។ MCP server ត្រូវបានរាយនៅក្នុងផ្ទាំង MCP Servers។ ជួរឈរ URL បង្ហាញចំណុចបញ្ចប់របស់ MCP server ដែលអ្នកអាចហៅដើម្បីសាកល្បង ឬប្រើក្នុងកម្មវិធី client។

## ជាជម្រើស៖ កំណត់គោលការណ៍

គោលការណ៍គឺជាច្បាប់ XML ដែលអនុវត្តចំពោះសំណើ។ ឧទាហរណ៍ខាងក្រោមកំណត់ចំនួនការហៅ
តាមអាសយដ្ឋាន IP របស់ client។ ការកំណត់អត្រាមិនជំនួសការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ឬការអនុញ្ញាតទេ។

នេះជារបៀបកំណត់គោលការណ៍ដើម្បីកំណត់អត្រាសម្រាប់ MCP Server របស់អ្នក៖

1. នៅក្នុង portal ក្រោម APIs ជ្រើសរើស **MCP Servers**.

1. ជ្រើសរើស MCP server ដែលអ្នកបានបង្កើត។

1. នៅក្នុងម៉ឺនុយខាងឆ្វេង ក្រោម MCP ជ្រើសរើស **Policies**.

1. នៅក្នុងកម្មវិធីកែសម្រួលគោលការណ៍ បន្ថែម ឬកែសម្រួលគោលការណ៍ដែលអ្នកចង់អនុវត្តចំពោះឧបករណ៍របស់ MCP server។ គោលការណ៍ត្រូវបានកំណត់ជាទម្រង់ XML។ ឧទាហរណ៍ អ្នកអាចបន្ថែមគោលការណ៍ដើម្បីកំណត់ចំនួនការហៅទៅកាន់ឧបករណ៍របស់ MCP server (ក្នុងឧទាហរណ៍នេះ គឺ ៥ ដងក្នុងមួយ ៣០ វិនាទី សម្រាប់អាសយដ្ឋាន IP របស់ client នីមួយៗ)។ ខាងក្រោមជាកូដ XML ដែលនឹងកំណត់អត្រា៖

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    នេះជារូបភាពនៃកម្មវិធីកែសម្រួលគោលការណ៍៖

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## សាកល្បងប្រើ

សូមប្រាកដថា MCP Server របស់យើងដំណើរការដូចបំណង។

> [!NOTE]
> បច្ចុប្បន្ន Azure API Management បង្ហាញ server នេះតាមរយៈចំណុចបញ្ចប់
> HTTP `/mcp` ។ ការដឹកជញ្ជូន HTTP+SSE ចាស់ `/sse` ត្រូវបានលែងប្រើហើយ ហើយ
> គួរប្រើតែជាមួយ client ចាស់ប៉ុណ្ណោះ។

VS Code ជាមួយ GitHub Copilot គឺជាកម្មវិធី host។ វាបង្កើត MCP client
សម្រាប់ server នីមួយៗដែលបានកំណត់រចនាសម្ព័ន្ធ។ សម្រាប់ការដំឡើងតាមវិធីដើម សូមប្រើ **MCP: Add Server** ហើយរក្សាទុក
server ទៅក្នុង **Copilot Global** ឬ នៅពេលមានជម្រើស ទៅក្នុង workspace-root `.mcp.json`.
ទីតាំងដើមទាំងនេះប្រើ `mcpServers` schema៖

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

កុំប្រើ `.vscode/mcp.json` សម្រាប់ការដំឡើង Copilot ថ្មី។ ឯកសារដែលគ្រប់គ្រងដោយកម្មវិធីកែសម្រួលនោះ
ប្រើ `servers` schema សម្រាប់ Local harness ដែលលែងប្រើហើយ។ សូមមើល
[មគ្គុទ្ទេសក៍កំណត់រចនាសម្ព័ន្ធ MCP របស់ VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
សម្រាប់ទីតាំងបច្ចុប្បន្ន និងព័ត៌មានលម្អិតអំពីភាពឆបគ្នា។

ប្រសិនបើផលិតផល APIM របស់អ្នកតម្រូវឱ្យមាន subscription key សូមកំណត់
**Ocp-Apim-Subscription-Key**. យន្តការចូលប្រើជាក់លាក់របស់ APIM នេះមិនមែនជា
OAuth bearer token ទេ។ ផ្តល់សោដោយគ្មាន `Bearer` បុព្វបទ ហើយកុំរក្សាទុក
វានៅក្នុងឯកសារកំណត់រចនាសម្ព័ន្ធដែលចែករំលែក។ ការកំណត់រចនាសម្ព័ន្ធដើមអាចយោងទៅកាន់
អថេរបរិស្ថាន៖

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

កំណត់ `APIM_KEY` នៅក្នុងបរិស្ថានដែល Copilot host អាចប្រើបាន។ សម្រាប់
MCP deployment ដែលការពារដោយ OAuth សូមអនុវត្តតាម
[ការណែនាំអំពីសុវត្ថិភាព MCP របស់ APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
និង [លក្ខណៈបច្ចេកទេសបច្ចុប្បន្នស្តីពីការអនុញ្ញាត MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
subscription key មិនមែនជាការជំនួសការអនុញ្ញាតអ្នកប្រើប្រាស់ទេ។

រូបថតអេក្រង់ APIM ដែលបានភ្ជាប់បង្ហាញការដំឡើងតាមកម្មវិធីកែសម្រួលពីមុន ហើយអាច
មិនត្រូវគ្នានឹង UI បច្ចុប្បន្នរបស់ Copilot ទេ។ ជំហាន UI របស់ VS Code និងចំណុចបញ្ចប់ពីចម្ងាយ មិនទាន់
ត្រូវបានសាកល្បងក្នុងមេរៀននេះទេ។

### ប្រើ Agent mode

បន្ទាប់ពីបន្ថែម server តាមរយៈទីតាំង Copilot ដើម សូមបើក Agent mode
ហើយពិនិត្យមើលថាតើឧបករណ៍របស់វាត្រូវបានរាយឬអត់។ UI បច្ចុប្បន្នអាចខុសពី
រូបថតអេក្រង់ដែលបានភ្ជាប់ ដែលបង្ហាញលំហូរដំឡើងពីមុន។

អ្នកគួរឃើញរូបតំណាង Tools ដូចនេះ ដែលរាយឧបករណ៍ដែលបានបង្ហាញពី server របស់អ្នក៖

![ឧបករណ៍ពី server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. ចុចរូបតំណាងឧបករណ៍ នោះអ្នកគួរឃើញបញ្ជីឧបករណ៍ដូចនេះ៖

    ![ឧបករណ៍](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. បញ្ចូល prompt ក្នុងការជជែក ដើម្បីហៅឧបករណ៍។ ឧទាហរណ៍ ប្រសិនបើអ្នកបានជ្រើសរើសឧបករណ៍សម្រាប់ទទួលព័ត៌មានអំពីការបញ្ជាទិញ អ្នកអាចសួរ agent អំពីការបញ្ជាទិញមួយ។ នេះជាឧទាហរណ៍ prompt៖

    ```text
    get information from order 2
    ```

    ឥឡូវនេះអ្នកនឹងឃើញរូបតំណាងឧបករណ៍ដែលសួរឱ្យបន្តហៅឧបករណ៍។ ជ្រើសរើសដើម្បីបន្តដំណើរការឧបករណ៍ នោះអ្នកគួរតែឃើញលទ្ធផលដូចនេះ៖

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## ពិនិត្យ និងដោះស្រាយបញ្ហា

សម្រាប់ឧបករណ៍បញ្ជាទិញដែលអាចអានបានតែប៉ុណ្ណោះ រំពឹងថានឹងទទួលបានចម្លើយសម្រាប់ការបញ្ជាទិញដែលអ្នកហៅមានសិទ្ធិ
អាន ឬទទួលបានកំហុសច្បាស់លាស់ ប្រសិនបើវាមិនមាន។ ចម្លើយពិតប្រាកដ
អាស្រ័យលើ backend។ មិនធានាថាលេខសម្គាល់ការបញ្ជាទិញឧទាហរណ៍មានពិតទេ។
ប្រសិនបើ server មិនត្រូវបានរាយក្នុង VS Code សូមពិនិត្យ URL និងការកំណត់រចនាសម្ព័ន្ធតាម
[មគ្គុទ្ទេសក៍កំណត់រចនាសម្ព័ន្ធ MCP របស់ VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
ប្រសិនបើសំណើត្រូវបានបដិសេធ សូមពិនិត្យ subscription និងគោលការណ៍អនុញ្ញាតរបស់ APIM។
កុំបិទភ្ជាប់សោទៅក្នុងឯកសារដែលគ្រប់គ្រងដោយប្រព័ន្ធគ្រប់គ្រងកំណែជាដាច់ខាត។ ប្រសិនបើការស្វែងរកឧបករណ៍បរាជ័យ សូមផ្ទៀងផ្ទាត់
កំណែពិធីការដែល gateway ដែលបានដាក់ពង្រាយគាំទ្រ ជាជាងសន្មតថាចំណុចបញ្ចប់
HTTP គឺជាកំណែបច្ចុប្បន្ន។

## សេចក្តីសង្ខេប

Gateway បង្ហាញប្រតិបត្តិការ API ដែលបានជ្រើសរើសជាឧបករណ៍ និងអនុវត្ត
គោលការណ៍ដែលបានកំណត់។ ការជ្រើសរើស ការអនុញ្ញាត និងការកំណត់អត្រា គឺជាការសម្រេចចិត្តដាច់ដោយឡែកពីគ្នា។
លុបធនធានណាមួយដែលបានបង្កើតសម្រាប់លំហាត់នេះ នៅពេលលែងត្រូវការវា ដោយអនុវត្តតាម
គោលការណ៍សម្អាត និងរក្សាទុកទិន្នន័យរបស់ស្ថាប័នអ្នក។


## ឯកសារយោង

នេះជារបៀបស្វែងយល់បន្ថែម៖

- [មេរៀនណែនាំអំពី Azure API Management និង MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [គំរូ Python៖ ធានាសុវត្ថិភាព MCP servers ពីចម្ងាយដោយប្រើ Azure API Management (ពិសោធន៍)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [មន្ទីរពិសោធន៍ការអនុញ្ញាត MCP client](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [ប្រើផ្នែកបន្ថែម Azure API Management សម្រាប់ VS Code ដើម្បីនាំចូល និងគ្រប់គ្រង APIs](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [ចុះឈ្មោះ និងស្វែងរក MCP servers ពីចម្ងាយក្នុង Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) ឃ្លាំងកូដដ៏ល្អដែលបង្ហាញសមត្ថភាព AI ជាច្រើនជាមួយ Azure API Management
- [សិក្ខាសាលា AI Gateway](https://azure-samples.github.io/AI-Gateway/)  មានសិក្ខាសាលាដែលប្រើ Azure Portal ដែលជាវិធីដ៏ល្អសម្រាប់ចាប់ផ្តើមវាយតម្លៃសមត្ថភាព AI។

## បន្ទាប់ទៀត

- ករណីសិក្សាជម្រើសមុន៖ [Azure DevOps និង YouTube](./UpdateADOItemsFromYT.md)
- ករណីសិក្សាជម្រើសបន្ទាប់៖ [ការបោះពុម្ពផ្សាយលើបណ្ដាញសង្គម](./publora-social-publishing.md)
- ត្រឡប់ទៅ៖ [ទិដ្ឋភាពទូទៅនៃករណីសិក្សា](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->