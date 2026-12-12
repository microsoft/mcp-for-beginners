# Azure ഉപയോഗിച്ച് OAuth-സംരക്ഷിത MCP വിന്യാസം ആസൂത്രണം ചെയ്യുക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28 ആണ്](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps കണ്ടെയ്‌നറിനെ ഹോസ്റ്റ് ചെയ്യുന്നു; Azure API Management (APIM) എന്നത്
അതിന്റെ MCP endpoint-ന് മുന്നിലുള്ള ഗേറ്റ്‌വേയാണ്.

**ഘട്ടം 5 · അഡ്വാൻസ്ഡ് · കണക്കാക്കിയ സമയം 60–120 മിനിറ്റ്**, സജ്ജീകരണം, ഡൗൺലോഡുകൾ,
ക്ലൗഡ് പ്രൊവിഷനിംഗ് എന്നിവ ഒഴികെ. ആദ്യം പൂർത്തിയാക്കുക [Module 02 security](../../02-Security/README.md),
എന്നതും [പ്രാദേശിക OAuth പാഠവും](README.md), കൂടാതെ [Module 09-ഉം](../../09-CaseStudy/README.md).
നിങ്ങളുടെ ബാക്കെൻഡിൽ എത്തുന്നതിന് മുമ്പ് അഭ്യർത്ഥനകൾക്ക് പ്രാമാണീകരണം നൽകാനും അവ റൂട്ട് ചെയ്യാനും കഴിയുന്ന ഗേറ്റ്‌വേയാണ് APIM; അത്
ബാക്കെൻഡിന്റെ അംഗീകാര പരിശോധനകൾക്ക് പകരമാകില്ല.
ക്രോസ്-ഒറിജിൻ റിസോഴ്‌സ് ഷെയറിംഗ് (CORS) ഏത് ബ്രൗസർ origin-കൾക്ക്
പ്രതികരണങ്ങൾ വായിക്കാമെന്ന് നിയന്ത്രിക്കുന്നു; ഇത് അംഗീകാരത്തിന് പകരമല്ല.
OpenID Connect (OIDC) OAuth-ന്റെ മുകളിൽ നിർമ്മിച്ച ഒരു ഐഡന്റിറ്റി ലെയറാണ്.

> [!IMPORTANT]
> ഈ അനുബന്ധം ഒരു വിന്യാസ രൂപകൽപ്പനാ ചെക്ക്‌ലിസ്റ്റാണ്; പരീക്ഷിച്ച Azure
> വിന്യാസത്തിനുള്ള നിർദ്ദേശമല്ല. മാറ്റമില്ലാത്ത പ്രാദേശിക ഡെമോ
> പൊതു ingress-നായി തയ്യാറല്ല. പ്രാദേശിക പരിശോധനകളിൽ Container App, APIM നയം, ബാഹ്യ ഐഡന്റിറ്റി
> ദാതാവ്, ക്ലൗഡ് ക്രെഡൻഷ്യലുകൾ എന്നിവ പരീക്ഷിച്ചിട്ടില്ല.

## നിങ്ങൾ പഠിക്കുന്നത്

- പൊതു MCP റിസോഴ്‌സും അംഗീകാര-സെർവർ issuer-ഉം തിരിച്ചറിയുക.
- ഗേറ്റ്‌വേയിലും ബാക്കെൻഡിലും ആവശ്യമായ പരിശോധനകൾ വിവരിക്കുക.
- ഒരു വിന്യാസത്തെ production-ready എന്ന് വിളിക്കുന്നതിന് മുമ്പ് സ്വീകരണ പരിശോധനകൾ ആസൂത്രണം ചെയ്യുക.

## ലക്ഷ്യ പതിപ്പുകളും പരീക്ഷിച്ച സോഴ്‌സും

| ഘടകം | ലക്ഷ്യം |
|---|---|
| MCP specification | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | കാണുക [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector-നുള്ള Node.js | 26.14.0 |

ഇതിൽ നിന്ന് ആരംഭിക്കുക [പ്രാദേശിക സജ്ജീകരണവും Inspector നിർദ്ദേശങ്ങളും](README.md). യഥാർഥ
നടപ്പാക്കലാണ്, രണ്ടാമതൊരു കോൺഫിഗറേഷൻ ഉദാഹരണമല്ല, ആധികാരിക റഫറൻസ്:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) രജിസ്റ്റർ ചെയ്യുന്നത്
  greeting ടൂളും loopback Host/Origin അനുവദനീയ പട്ടികകളും.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  authorization-server, resource-server ഫിൽട്ടറുകളെ വേർതിരിക്കുകയും
  സംരക്ഷിത-റിസോഴ്‌സ് മെറ്റാഡാറ്റ പ്രസിദ്ധീകരിക്കുകയും issuer, resource audience, scope എന്നിവ സാധൂകരിക്കുകയും ചെയ്യുന്നു.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) നിർവചിക്കുന്നത്
  പ്രാദേശിക issuer, resource, port എന്നിവയാണ്.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  പ്രാദേശിക token നൽകൽ, മെറ്റാഡാറ്റ, പ്രാമാണീകരിച്ച MCP കോളുകൾ,
  transport നിരസിക്കൽ സാഹചര്യങ്ങൾ എന്നിവ പരിശോധിക്കുന്നു.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  ക്ലയന്റ് കോൺഫിഗറേഷൻ പരിശോധിക്കുകയും തെറ്റായ JWT issuer-കളും audience-കളും നിരസിക്കുകയും ചെയ്യുന്നു.

ഒരു ഗേറ്റ്‌വേ അതേ പെരുമാറ്റം നിലനിർത്തുന്നുവെന്ന് ആ പരിശോധനകൾ തെളിയിക്കുന്നില്ല.
ഈ അഭ്യാസം വിന്യസിക്കാവുന്ന APIM നയം നൽകുന്നില്ല.

## പൊതു resource-ഉം issuer-ഉം തിരഞ്ഞെടുക്കുക

ഈ **issuer** token-ുകൾ ഒപ്പിടുന്ന authorization server-നെ തിരിച്ചറിയിക്കുന്നു.
ഈ **resource audience** ഒരു token-ന് ആക്‌സസ് ചെയ്യാവുന്ന API-യെ തിരിച്ചറിയിക്കുന്നു. Client ID
വിളിക്കുന്ന ആപ്ലിക്കേഷനെ തിരിച്ചറിയിക്കുന്നു; അത് MCP resource audience അല്ല.

ഉദാഹരണത്തിന്, താഴെ കൊടുത്തിരിക്കുന്നത് വിന്യസിച്ച endpoint-ുകളല്ല, രൂപകൽപ്പനയ്ക്കുള്ള placeholder-ുകളാണ്:

| ക്രമീകരണം | ഉദാഹരണം | ആവശ്യമായ പൊരുത്തം |
|---|---|---|
| പൊതു MCP resource | `https://mcp.example.com/mcp` | ക്ലയന്റിന്റെ `resource` parameter, JWT audience, APIM audience പരിശോധന, ബാക്കെൻഡ് audience പരിശോധന |
| Authorization-server issuer | `https://login.example.com/tenant` | ദാതാവിന്റെ മെറ്റാഡാറ്റ, JWT issuer, APIM-ലെയും ബാക്കെൻഡിലെയും വിശ്വാസം |
| ആവശ്യമായ അനുമതി | `mcp.access` | Token അനുമതികളും ഗേറ്റ്‌വേയിലെയും/ബാക്കെൻഡിലെയും അംഗീകാര നിയമങ്ങളും |
| സംരക്ഷിത-റിസോഴ്‌സ് മെറ്റാഡാറ്റ | MCP challenge-ൽ പരസ്യപ്പെടുത്തുന്ന പൊതു HTTPS URL | മെറ്റാഡാറ്റയിലെ `resource` പൊതു MCP resource ആണ്; `authorization_servers` വിശ്വസനീയമായ issuer-നെ സൂചിപ്പിക്കുന്നു |

APIM മറ്റൊരു സ്വകാര്യ ബാക്കെൻഡ് hostname-ലേക്കാണ് കണക്റ്റ് ചെയ്യുന്നതെങ്കിലും, audience ആയി പൊതു MCP resource URI ഉപയോഗിക്കുക.
ഈ മൂല്യങ്ങൾ സ്ഥിരതയോടെ പൊരുത്തപ്പെടുത്തുക; പകരം
client ID-യെയോ ബന്ധമില്ലാത്ത മറ്റൊരു API-യുടെ token-നെയോ സ്വീകരിക്കാൻ validation ദുർബലമാക്കരുത്.

ഉദാഹരണത്തിൽ പ്രാദേശിക client-credentials grant-ഉം, മെമ്മറിയിലുള്ള client registry-യും
സ്റ്റാർട്ടപ്പിൽ സൃഷ്ടിക്കുന്ന signing key-കളും ഉപയോഗിക്കുന്നു. മാറ്റുന്നത് `DEMO_OAUTH_ISSUER` അല്ലെങ്കിൽ
`DEMO_OAUTH_RESOURCE` ഡെമോ വിലാസങ്ങളാണ് മാറ്റുന്നത്; ഇതിലൂടെ ബാഹ്യ
identity provider സംയോജിപ്പിക്കുകയോ key-കൾ നിലനിർത്തുകയോ production trust ക്രമീകരിക്കുകയോ ചെയ്യുന്നില്ല.

Production-നായി, വിന്യാസത്തിന് മുമ്പ് സ്ഥിരമായ key rotation-ഉം credential മാനേജ്മെന്റും ഉൾപ്പെടുന്ന
പ്രത്യേക authorization-server സംയോജനം നടപ്പാക്കി സാധൂകരിക്കുക.
ഇന്ററാക്ടീവ് ക്ലയന്റുകൾക്ക് PKCE-യോടുകൂടിയ OAuth 2.1 authorization code-ഉം,
authorization-response issuer validation-ഉം, നിലവിലെ client-registration
ആവശ്യകതകളും വേണം; ഒഴിവാക്കപ്പെട്ട DCR-നേക്കാൾ CIMD-യ്ക്ക് മുൻഗണന നൽകുക. പ്രാദേശിക machine-to-machine
ഡെമോയിൽ ആ ഇന്ററാക്ടീവ് flow-കൾ നടപ്പാക്കിയിട്ടില്ല. പിന്തുടരുക
[നിലവിലെ MCP authorization ആവശ്യകതകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Container App-ന്റെ അതിർത്തി തയ്യാറാക്കുക

ഈ custom Java server-നായി വേറിട്ടൊരു container app ഉപയോഗിക്കുക. ഒരു കണ്ടെയ്‌നർ
ഹോസ്റ്റ് ചെയ്യുന്നതുകൊണ്ട് MCP authorization സ്വയമേവ ചേർക്കുകയോ അപ്‌ഗ്രേഡ് ചെയ്യുകയോ ഇല്ല.

1. ഉപയോഗിച്ച് പ്രോജക്റ്റ് പ്രാദേശികമായി നിർമ്മിക്കുകയും പരിശോധിക്കുകയും ചെയ്യുക [README](README.md); തുടർന്ന്
   നിർമ്മിക്കുക [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) Docker ഉള്ള ഒരു പരിതസ്ഥിതിയിൽ. കണ്ടെയ്‌നർ
   പ്രവർത്തിപ്പിക്കുന്നത് പ്രാദേശിക Maven പരിശോധനകളുടെ പരിധിയിൽപ്പെടുന്നില്ല.
2. ഈ ഉദാഹരണത്തിന് അനുയോജ്യമായ ingress ലക്ഷ്യ port ആയി **8081**, ആസൂത്രണം ചെയ്യുക. അതിന്റെ സ്ഥിരസ്ഥിതി
   `SERVER_ADDRESS=127.0.0.1` container port forwarding വഴി എത്തിച്ചേരാനാവില്ല.
   കണ്ടെയ്‌നറിനുള്ളിൽ bind ചെയ്യാൻ `SERVER_ADDRESS=0.0.0.0` ആവശ്യമാണ്
   ingress-ന്; എന്നാൽ അതുകൊണ്ട് ആപ്ലിക്കേഷൻ പൊതുജനങ്ങൾക്ക് ഉപയോഗിക്കാൻ തയ്യാറാകില്ല.
3. SDK header validator നിലനിർത്തുക. പ്രാദേശിക ഉപയോഗത്തിന് മാത്രമുള്ള അതിന്റെ അനുവദനീയ പട്ടികകൾ മാറ്റി
   പരിശോധിച്ചും വ്യക്തമായി നിർവചിച്ചും ഉള്ള ബാക്കെൻഡ്/തിരഞ്ഞെടുത്ത topology-ക്കായി gateway Host മൂല്യങ്ങളും അംഗീകരിച്ച browser Origin-കളും ഉപയോഗിക്കുക
   റൂട്ടിംഗ് പ്രവർത്തിപ്പിക്കാൻ validation നീക്കം ചെയ്യുകയോ നിയന്ത്രണമില്ലാത്ത
   wildcard-കൾ ഉപയോഗിക്കുകയോ അരുത്. നിങ്ങൾ നിയന്ത്രിക്കുന്ന
   ഗേറ്റ്‌വേയിൽ നിന്നുള്ള forwarded header-ുകൾ മാത്രം വിശ്വസിക്കുക.
4. APIM-ന് എത്തിച്ചേരാവുന്ന സ്വകാര്യ ബാക്കെൻഡ് തിരഞ്ഞെടുക്കുക, അല്ലെങ്കിൽ
   ബാക്കെൻഡ് ingress ഉദ്ദേശിച്ച gateway നെറ്റ്‌വർക്കിലേക്ക് മാത്രം പരിമിതപ്പെടുത്തുക. Gateway കോൺഫിഗറേഷൻ
   ലളിതമാക്കാനായി മാത്രം Container App-നെ പൊതുവായി എത്തിച്ചേരാവുന്നതാക്കരുത്.
5. പൊതു അതിർത്തിയിൽ HTTPS നിർബന്ധമാക്കുകയും ബാക്കെൻഡ് TLS സർട്ടിഫിക്കറ്റുകൾ സാധൂകരിക്കുകയും ചെയ്യുക.
   ക്രെഡൻഷ്യലുകൾ image layer-കളിലോ
   കമാൻഡുകളിലോ സോഴ്‌സ് ഫയലുകളിലോ അല്ല, managed secret-ുകളിലോ Key Vault-ലോ സൂക്ഷിക്കുക.
6. replica-കൾ ചേർക്കുന്നതിന് മുമ്പ് key-കളുടെ സ്ഥിരതയും provider സംയോജനവും ഉറപ്പാക്കുക.
   മാറ്റമില്ലാത്ത ഡെമോയിലെ ഓരോ process-ിന്റെയും signing key-കൾ പങ്കിട്ട identity
   service അല്ല; പുനരാരംഭിക്കുമ്പോൾ അവ മാറുകയും ചെയ്യും.

പിന്തുണയ്ക്കുന്ന hosting, ingress തിരഞ്ഞെടുപ്പുകൾക്കായി കാണുക
[Container Apps-ലെ MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
കൂടാതെ [Container Apps ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## APIM അതിർത്തി കോൺഫിഗർ ചെയ്യുക

നിലവിലുള്ള MCP HTTP endpoint സംരക്ഷിക്കാനും റൂട്ട് ചെയ്യാനും APIM ഉപയോഗിക്കുക. ഒരു managed MCP സവിശേഷത പ്രവർത്തനക്ഷമമാക്കുന്നത്
ബാക്കെൻഡ് protocol അപ്‌ഗ്രേഡ് ചെയ്യുമെന്ന് കരുതരുത്.

**രണ്ട് അതിർത്തികളിലും സാധൂകരിക്കുക.** അനുയോജ്യമായൊരു token-validation
നയം ക്രമീകരിച്ച്, tool അഭ്യർത്ഥനകൾ റൂട്ട് ചെയ്യുന്നതിന് മുമ്പ് വിശ്വസനീയമായ ഒപ്പ്, issuer, പൊതു MCP audience,
ആവശ്യമായ അനുമതി എന്നിവ പരിശോധിക്കുക. Provider-ന്റെ യഥാർഥ
scope അല്ലെങ്കിൽ application-permission claim ഫോർമാറ്റുമായി പൊരുത്തപ്പെടുത്തുക. APIM അതേ അഭ്യർത്ഥന സാധൂകരിച്ചാലും,
ബാക്കെൻഡിലെ JWT-യും permission validation-ഉം പ്രവർത്തനക്ഷമമായി നിലനിർത്തുക.

APIM-ന്റെ `validate-jwt` നയം signing key-കൾ കണ്ടെത്താൻ provider-ന്റെ OpenID Connect discovery
രേഖ ഉപയോഗിക്കാം. യഥാർഥ provider പിന്തുണയ്ക്കുന്ന മെറ്റാഡാറ്റയും
key-rotation കോൺഫിഗറേഷനും ഉപയോഗിക്കുക. ഈ ഡെമോ OIDC discovery പ്രവർത്തനക്ഷമമാക്കുന്നില്ല:
ഇത് ഉണ്ടെന്ന് `/.well-known/openid-configuration` കരുതരുത്;
authorization-server discovery-യെ MCP protected-resource മെറ്റാഡാറ്റയുമായി തെറ്റിദ്ധരിക്കരുത്.

**Discovery-യിലേക്കുള്ള പ്രവേശനം നിലനിർത്തുക.** ക്ലയന്റുകൾ നേടാൻ ശ്രമിക്കുന്ന access token
ആവശ്യപ്പെടാതെ protected-resource മെറ്റാഡാറ്റ റൂട്ട് ചെയ്യുക. 401
`WWW-Authenticate` challenge-ഉം അതിലെ `resource_metadata` URL-ഉം നിലനിർത്തുക. Challenge-ലും
മെറ്റാഡാറ്റയിലും loopback അല്ലെങ്കിൽ സ്വകാര്യ കണ്ടെയ്‌നർ വിലാസങ്ങളല്ല, എത്തിച്ചേരാവുന്ന പൊതു HTTPS URL-കളായിരിക്കണം. APIM
ബാക്കെൻഡിലേക്ക് എത്തുന്നതിന് മുമ്പ് അഭ്യർത്ഥന നിരസിച്ചാൽ, APIM നൽകുന്ന 401-ൽ അനുയോജ്യമായ മെറ്റാഡാറ്റ challenge ഉണ്ടായിരിക്കണം.
സ്വന്തം 401-ൽ ആവശ്യമായ മെറ്റാഡാറ്റ challenge നൽകണം.
Authorization-server discovery-യും token endpoint-ുകളും MCP tool
route-ന്റെ access-token ആവശ്യകതയ്ക്ക് പുറത്തു നിലനിർത്തുക; token endpoint-ിന് ഇപ്പോഴും അതിന്റെ
provider-ന്റെ client authentication ആവശ്യമാണ്.

സംയോജിപ്പിച്ച പ്രാദേശിക ഡെമോ, രണ്ട് ചുമതലകളും ഒരേ origin പങ്കിടുന്നതിനാൽ, പ്രാദേശിക issuer-ൽ നിന്നാണ് മെറ്റാഡാറ്റ challenge നിർമ്മിക്കുന്നത്.
Authorization server-നെ
MCP resource-ൽ നിന്ന് വേർതിരിക്കാൻ ആ logic മാറ്റിയൊരുക്കുകയും gateway വഴി പരീക്ഷിക്കുകയും വേണം;
വിലാസ ക്രമീകരണങ്ങൾ മാത്രം മാറ്റുന്നത് മതിയാകില്ല.

**പ്രോട്ടോക്കോൾ അതേപടി നിലനിർത്തുക.** POST `/mcp`ഫോർവേഡ് ചെയ്യുക; ഉൾപ്പെടെ JSON body
ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ഉം
ആവശ്യമായ content-negotiation header-ുകളും. JSON-RPC പിശകുകളും streaming
POST പ്രതികരണങ്ങളും അതേപടി നിലനിർത്തുക; login HTML-നാൽ പകരംവയ്ക്കരുത്,
പൂർത്തിയാകുന്നതുവരെ progress തടഞ്ഞുവയ്ക്കരുത്, അനുയോജ്യമല്ലാത്ത timeout ഏർപ്പെടുത്തരുത്. Startup handshake,
session header, പുനരാരംഭിക്കാവുന്ന GET transport എന്നിവ ചേർക്കരുത്. പ്രാമാണീകരിച്ച MCP ഫലങ്ങൾ വ്യത്യസ്ത
വിളിക്കുന്നവർക്കിടയിൽ shared-cache ചെയ്യരുത്.

**ബന്ധമില്ലാത്ത token-ുകൾ കൈമാറരുത്.** അതേ MCP-resource-നായി നൽകിയ bearer token
APIM വഴി അതിന്റെ സ്വന്തം MCP ബാക്കെൻഡിലേക്ക് കൈമാറാം; അവിടെ അത് വീണ്ടും സാധൂകരിക്കപ്പെടും.
അത് ഒരേ താർക്കിക resource-നുള്ള gateway forwarding ആണ്; മറ്റൊരു API-ക്കായി നൽകിയ token സ്വീകരിക്കാനോ
താഴെയുള്ളൊരു service-ലേക്ക് കൈമാറാനോ ഉള്ള അനുമതിയല്ല. താഴെയുള്ള കോളുകൾക്കായി
വേറിട്ട് അംഗീകൃതവും ശരിയായ ലക്ഷ്യത്തിനുള്ളതുമായ ക്രെഡൻഷ്യലുകൾ നേടുക.
ഒരു token സ്വീകരിക്കപ്പെടാൻ ബാക്കെൻഡ് validation ഒരിക്കലും പ്രവർത്തനരഹിതമാക്കുകയോ
audience പരിശോധനകൾ മാറ്റിസ്ഥാപിക്കുകയോ അരുത്.

കാണുക [APIM-ൽ MCP ആക്‌സസ് സുരക്ഷിതമാക്കൽ](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
കൂടാതെ [validate-jwt നയത്തിനുള്ള റഫറൻസ്](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## വിന്യാസ സ്വീകരണ ചെക്ക്‌ലിസ്റ്റ്

പൊതു gateway-ക്കെതിരെ ഈ പരിശോധനകൾ നടത്തി, വിന്യാസം പ്രവർത്തിക്കുന്നുവെന്ന് വിവരിക്കുന്നതിന് മുമ്പ് യഥാർഥ കമാൻഡുകളും
ഫലങ്ങളും രേഖപ്പെടുത്തുക:

- Token ഇല്ലാത്തപ്പോൾ, എത്തിച്ചേരാവുന്ന protected-resource മെറ്റാഡാറ്റ
  challenge സഹിതം 401 ലഭിക്കുന്നു; മെറ്റാഡാറ്റ പൊതു resource-ഉം വിശ്വസനീയമായ issuer-ഉം തിരിച്ചറിയിക്കുന്നു.
- തെറ്റായ issuer, audience, അനുമതികൾ, കാലഹരണപ്പെട്ട token-ുകൾ, അസാധുവായ ഒപ്പുകൾ എന്നിവ
  APIM-ഉം ബാക്കെൻഡും നിരസിക്കുന്നു. പരിശോധനകൾ മറികടക്കുന്ന മറ്റൊരു route ഇല്ല.
- അംഗീകൃതവും നിലവിലെ protocol ഉപയോഗിക്കുന്നതുമായ ക്ലയന്റ് server കണ്ടെത്തുകയും, പട്ടികപ്പെടുത്തുകയും വിളിക്കുകയും ചെയ്യുന്നു
  `hello`, കൂടാതെ APIM വഴി പ്രതീക്ഷിച്ച greeting സ്വീകരിക്കുന്നു.
- Raw പ്രതികരണങ്ങളിൽ `resultType`അതേപടി നിലനിൽക്കുന്നു; പിന്തുണയ്ക്കാത്ത പതിപ്പുകൾ നിരസിക്കപ്പെടുന്നു;
  Origin/യും Host സംരക്ഷണങ്ങളും POST-only പെരുമാറ്റവും ഫലപ്രദമായി തുടരുന്നു.
- ഉപയോഗിക്കുന്നിടത്ത് streaming, progress-ഉം completion-ഉം നിലനിർത്തുന്നു. Gateway caching,
  CORS, പിശക് നയങ്ങൾ, timeout-ുകൾ എന്നിവ MCP കരാർ മാറ്റുന്നില്ല.
- പുനരാരംഭിക്കൽ, signing-key rotation, replica പരിശോധനകൾ എന്നിവയിൽ ഉദ്ദേശിച്ച
  authorization പെരുമാറ്റം നിലനിൽക്കുന്നു; token-ുകൾ log-ുകളിൽ വെളിപ്പെടുന്നുമില്ല.

പ്രാദേശിക Java, Inspector ഫലങ്ങൾ പ്രാദേശിക ഉദാഹരണത്തിന് മാത്രം ബാധകമാണ്; അവ
Azure വിന്യാസത്തിന്റെ പെരുമാറ്റം തെളിയിക്കുന്നില്ല. നിങ്ങളുടെ കോൺഫിഗർ ചെയ്ത വിന്യാസത്തിലെ Azure വിഭവങ്ങൾ, റൂട്ടിംഗ്, നയങ്ങൾ,
provider trust, വിന്യാസ ചെലവുകൾ എന്നിവ പരിശോധിക്കുക.

## പരിശോധിച്ച് അടുത്ത ഘട്ടത്തിലേക്ക് പോകുക

ഒരു gateway token സാധൂകരിച്ചാൽ, ബാക്കെൻഡിന് സ്വന്തം audience,
permission പരിശോധനകൾ ഒഴിവാക്കാമോ? ഇല്ല. രണ്ട് അതിർത്തികളിലും authorization പ്രയോഗിച്ച് പരിശോധിക്കുക.
ഈ അനുബന്ധം ഒരു രൂപകൽപ്പനാ അഭ്യാസമാണ്; വിന്യാസ നിർദ്ദേശമല്ല. മറ്റൊരു Stage 5 വിഷയം തിരഞ്ഞെടുക്കാൻ
[അഡ്വാൻസ്ഡ് വിഷയങ്ങളുടെ സൂചികയിലേക്ക്](../README.md) മടങ്ങുക.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->