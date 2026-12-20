# Studiu de caz: Expunerea unui API REST în API Management ca server MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 20–40 de minute, fără configurarea contului și
furnizarea resurselor cloud. Parcurgeți [cazul din documentație](./docs-mcp/README.md)
și consultați [securitatea](../02-Security/README.md) mai întâi. Exercițiul gratuit
de mai jos necesită doar scenariul demonstrativ; parcurgerea opțională a portalului
necesită un abonament Azure, o instanță API Management, un API REST importat,
VS Code și acces la Copilot. Resursele Azure pot genera costuri.

Un punct final API este o adresă pentru o operațiune. Un gateway se află în fața unui
API și aplică reguli configurate solicitărilor. Un token web JSON (JWT) poate conține
revendicări utilizate pentru autorizare; o limită de rată plafonează solicitările într-un interval de timp.

## Obiective de învățare

- Explicați cum devine o operațiune API un instrument MCP prin intermediul unui gateway.
- Selectați o operațiune doar pentru citire și identificați cerințele acesteia privind accesul și limitele de rată.

Azure API Management plasează un gateway în fața API-urilor. În funcție de
configurația dvs., acesta poate verifica acreditările, limita ratele solicitărilor și direcționa
solicitările către punctele finale din backend. De asemenea, oferă capabilități de
[gateway AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## De ce MCP + Azure API Management?

Un instrument MCP poate utiliza o operațiune API existentă. API Management expune operațiunile selectate
printr-un server MCP, aplicând în același timp politicile gateway-ului pe care le configurați.

## Prezentare generală

Acest studiu de caz explorează cum să expuneți operațiunile API selectate ca instrumente MCP.

Fluxul opțional prin portal urmează
[instrucțiunile API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Compatibilitatea implementării dvs. cu revizia țintă trebuie testată separat.
Pentru a verifica compatibilitatea cu MCP 2026-07-28 pentru punctul final Streamable HTTP,
utilizați un client SDK modern strict
pentru a transmite `server/discover`, a inspecta `supportedVersions`și a testa
`tools/list` și unul doar pentru citire `tools/call`. Clientul de
[documentare](./docs-mcp/solution/python/README.md) demonstrează că
limita de descoperire; o implementare APIM necesită și propria configurare a autentificării.

## Caracteristici cheie

- Selectați operațiunile care vor fi expuse ca instrumente.
- Configurați politici, cum ar fi o limită de rată, pentru operațiunile respective.

## Exersați fără a implementa

Imaginați-vă un API cu `GET /orders/{id}` și `DELETE /orders/{id}`. Alegeți operațiunea
doar pentru citire `GET` pentru primul instrument. Notați ID-ul comenzii necesar,
permisiunea necesară pentru apelant și ce ar trebui să se întâmple dacă lipsește
comanda. O limită de rată protejează capacitatea, dar nu autorizează accesul; nu
expuneți operațiunea de ștergere fără o necesitate comercială și o aprobare explicite.

## Opțional: Importați un API

Dacă instanța dvs. API Management nu conține niciun API, urmați
[instrucțiunile pentru importul și publicarea unui API backend](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opțional: Expuneți un API ca server MCP

Pentru a expune punctele finale ale API-ului, urmați acești pași:

1. Accesați Portalul Azure și următoarea adresă <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Accesați instanța API Management.

1. În meniul din stânga, selectați APIs > MCP Servers > + Create new MCP Server.

1. În API, selectați un API REST pe care să-l expuneți ca server MCP.

1. Selectați una sau mai multe operațiuni API pe care să le expuneți ca instrumente. Puteți selecta toate operațiunile sau doar anumite operațiuni.

    ![Selectați metodele de expus](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Selectați **Creare**.

1. Navigați la opțiunea de meniu **APIs** și **MCP Servers**, ar trebui să vedeți următoarele:

    ![Vedeți serverul MCP în panoul principal](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Serverul MCP este creat, iar operațiunile API sunt expuse ca instrumente. Serverul MCP este listat în panoul MCP Servers. Coloana URL afișează punctul final al serverului MCP, pe care îl puteți apela pentru testare sau dintr-o aplicație client.

## Opțional: Configurați politici

Politicile sunt reguli XML aplicate solicitărilor. Următorul exemplu limitează apelurile
în funcție de adresa IP a clientului. O limită de rată nu înlocuiește autentificarea sau autorizarea.

Iată cum puteți configura o politică pentru a limita rata solicitărilor către serverul MCP:

1. În portal, la APIs, selectați **MCP Servers**.

1. Selectați serverul MCP pe care l-ați creat.

1. În meniul din stânga, la MCP, selectați **Policies**.

1. În editorul de politici, adăugați sau editați politicile pe care doriți să le aplicați instrumentelor serverului MCP. Politicile sunt definite în format XML. De exemplu, puteți adăuga o politică pentru a limita apelurile către instrumentele serverului MCP (în acest exemplu, 5 apeluri la fiecare 30 de secunde per adresă IP a clientului). Iată XML-ul care va limita rata solicitărilor:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Iată o imagine a editorului de politici:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Încercați

Să ne asigurăm că serverul MCP funcționează conform așteptărilor.

> [!NOTE]
> Azure API Management expune în prezent acest server prin punctul final
> HTTP `/mcp` . Transportul mai vechi HTTP+SSE `/sse` este depreciat și
> ar trebui utilizat doar cu clienți vechi.

VS Code cu GitHub Copilot este aplicația gazdă; aceasta creează un client MCP
pentru fiecare server configurat. Pentru configurarea nativă, utilizați **MCP: Add Server** și salvați
serverul în **Copilot Global** sau, dacă este oferită, într-o destinație la rădăcina spațiului de lucru `.mcp.json`.
Aceste destinații native folosesc schema `mcpServers` :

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

Nu utilizați `.vscode/mcp.json` pentru o configurare Copilot nouă. Fișierul gestionat de acel editor
utilizează schema `servers` pentru Local harness depreciat. Consultați
[ghidul de configurare MCP din VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru destinațiile actuale și detalii despre compatibilitate.

Dacă produsul APIM necesită o cheie de abonament, configurați
**Ocp-Apim-Subscription-Key**. Acest mecanism de acces specific APIM nu este un token
OAuth bearer. Furnizați cheia fără un `Bearer` prefix și nu o stocați
într-un fișier de configurare partajat. Configurația nativă poate face referire la o
variabilă de mediu:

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

Setați `APIM_KEY` în mediul disponibil pentru gazda Copilot. Pentru o
implementare MCP protejată prin OAuth, urmați
[recomandările APIM privind securitatea MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
și [specificația actuală de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
o cheie de abonament nu înlocuiește autorizarea utilizatorului.

Capturile de ecran APIM către care se face trimitere prezintă o configurare mai veche, gestionată de editor, și este posibil să nu
corespundă interfeței Copilot actuale. Pașii din interfața VS Code și punctul final la distanță nu au
fost testați în această lecție.

### Utilizați modul Agent

După ce adăugați serverul printr-o destinație Copilot nativă, deschideți modul Agent
și verificați dacă sunt listate instrumentele sale. Interfața actuală poate fi diferită de
capturile de ecran menționate, care prezintă un flux de configurare mai vechi.

Ar trebui să existe o pictogramă Instrumente ca aceasta, unde sunt listate instrumentele expuse de serverul dvs.:

![Instrumente de la server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Faceți clic pe pictograma instrumentelor și ar trebui să vedeți o listă de instrumente, ca aceasta:

    ![Instrumente](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Introduceți o solicitare în chat pentru a invoca instrumentul. De exemplu, dacă ați selectat un instrument pentru a obține informații despre o comandă, puteți întreba agentul despre o comandă. Iată un exemplu de solicitare:

    ```text
    get information from order 2
    ```

    Acum vi se va afișa o pictogramă de instrument care vă va solicita să confirmați apelarea unui instrument. Selectați-o pentru a continua rularea instrumentului; ar trebui să vedeți acum un rezultat ca acesta:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Verificare și depanare

Pentru un instrument de comenzi doar pentru citire, așteptați-vă să primiți un răspuns pentru o comandă pe care apelantul este
autorizat să o consulte sau o eroare explicită dacă aceasta nu există. Răspunsul exact
depinde de backend; nu este garantat că ID-ul de comandă din exemplu există.
Dacă serverul nu este listat în VS Code, verificați adresa URL și configurația comparându-le cu
[ghidul de configurare MCP din VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Dacă o solicitare este respinsă, verificați abonamentul APIM și politica de autorizare;
nu lipiți niciodată chei în fișiere urmărite de controlul versiunilor. Dacă descoperirea eșuează, verificați
versiunea de protocol acceptată de gateway-ul implementat, în loc să presupuneți că un
punct final HTTP este actual.

## Rezumat

Gateway-ul expune operațiunile API selectate ca instrumente și aplică politicile
configurate. Selectarea, autorizarea și limitarea ratei sunt decizii distincte.
Eliminați toate resursele create pentru acest exercițiu atunci când nu mai sunt necesare, respectând
politicile organizației dvs. privind curățarea și păstrarea.


## Referințe

Iată ce puteți consulta pentru a afla mai multe:

- [Tutorial despre Azure API Management și MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Exemplu Python: Securizarea serverelor MCP la distanță cu Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laborator de autorizare a clientului MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Utilizați extensia Azure API Management pentru VS Code pentru a importa și gestiona API-uri](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Înregistrați și descoperiți servere MCP la distanță în Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gateway AI](https://github.com/Azure-Samples/AI-Gateway) Un depozit excelent care prezintă numeroase capabilități AI cu Azure API Management
- [Ateliere despre gateway-ul AI](https://azure-samples.github.io/AI-Gateway/)  Include ateliere care utilizează Portalul Azure, o modalitate excelentă de a începe să evaluați capabilitățile AI.

## Ce urmează

- Studiul de caz opțional anterior: [Azure DevOps și YouTube](./UpdateADOItemsFromYT.md)
- Următorul studiu de caz opțional: [Publicare pe rețelele sociale](./publora-social-publishing.md)
- Înapoi la: [Prezentarea generală a studiilor de caz](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->