# Atvejo analizė: REST API pateikimas API Management kaip MCP serverio

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių, neįskaitant paskyros konfigūravimo ir
debesijos išteklių parengimo. Pirmiausia užbaikite [dokumentacijos atvejo analizę](./docs-mcp/README.md)
ir peržiūrėkite [saugumo informaciją](../02-Security/README.md) Šiai nemokamai praktinei užduočiai
užtenka toliau pateikto pavyzdinio scenarijaus; pasirenkamai darbo eigai portale
reikia Azure prenumeratos, API Management egzemplioriaus, importuotos REST
API, VS Code ir prieigos prie Copilot. Už Azure išteklius gali būti taikomi mokesčiai.

API galinis punktas yra operacijos adresas. Šliuzas yra priešais
API ir taiko užklausoms sukonfigūruotas taisykles. JSON žiniatinklio žetonas (JWT) gali pernešti
autorizacijai naudojamas pretenzijas; dažnio ribojimas apriboja užklausų skaičių per tam tikrą laikotarpį.

## Mokymosi tikslai

- Paaiškinti, kaip API operacija per šliuzą tampa MCP įrankiu.
- Pasirinkti tik skaitymo operaciją ir nustatyti jai reikalingą prieigos lygį bei dažnio ribojimą.

Azure API Management priešais API įdiegia šliuzą. Atsižvelgiant į jūsų
konfigūraciją, jis gali tikrinti kredencialus, riboti užklausų dažnį ir nukreipti
užklausas į galinius komponentus. Jis taip pat siūlo
[DI šliuzo galimybes](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Kodėl MCP ir Azure API Management?

MCP įrankis gali naudoti esamą API operaciją. API Management pateikia pasirinktas
operacijas per MCP serverį ir taiko jūsų sukonfigūruotas šliuzo strategijas.

## Apžvalga

Šiame atvejo tyrime nagrinėjama, kaip pasirinktas API operacijas pateikti kaip MCP įrankius.

Pasirenkama darbo eiga portale atliekama pagal
[API Management instrukcijas](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Jūsų diegimo palaikymą numatytai versijai reikia patikrinti atskirai.
Norėdami patikrinti, ar Streamable HTTP galinis punktas palaiko MCP 2026-07-28,
naudokite griežtą, šiuolaikinę SDK kliento programą
duomenims perduoti `server/discover`, patikrinkite `supportedVersions`ir išbandykite
`tools/list` bei tik skaitymo `tools/call`.
[dokumentacijos klientas](./docs-mcp/solution/python/README.md) parodo
aptikimo ribas; APIM diegimui taip pat reikia atskirai sukonfigūruoti autentifikavimą.

## Pagrindinės funkcijos

- Pasirinkti, kurios operacijos bus pateikiamos kaip įrankiai.
- Sukonfigūruoti šių operacijų strategijas, pavyzdžiui, dažnio ribojimą.

## Praktikuokitės nieko neįdiegę

Įsivaizduokite API su `GET /orders/{id}` ir `DELETE /orders/{id}`. Pirmajam įrankiui pasirinkite
tik skaitymo `GET` operaciją. Užsirašykite, kokio užsakymo ID reikia,
kokio leidimo reikia skambinančiajam ir kas turėtų nutikti, jei užsakymo
nerandama. Dažnio ribojimas apsaugo pajėgumus, bet nesuteikia prieigos teisių;
nepateikite naikinimo operacijos, jei nėra aiškaus verslo poreikio ir patvirtinimo.

## Pasirenkama: API importavimas

Jei jūsų API Management egzemplioriuje nėra API, vadovaukitės instrukcijomis
[Importuoti ir publikuoti galinę API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Pasirenkama: API pateikimas kaip MCP serverio

Norėdami pateikti API galinius punktus, atlikite šiuos veiksmus:

1. Eikite į Azure Portal ir nurodytą adresą <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Eikite į savo API Management egzempliorių.

1. Kairiajame meniu pasirinkite APIs > MCP Servers > + Create new MCP Server.

1. Lauke API pasirinkite REST API, kurią norite pateikti kaip MCP serverį.

1. Pasirinkite vieną ar daugiau API operacijų, kurias norite pateikti kaip įrankius. Galite pasirinkti visas operacijas arba tik konkrečias.

    ![Pasirinkite pateiktinus metodus](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Pasirinkite **Create**.

1. Eikite į meniu punktą **APIs** ir **MCP Servers**, turėtumėte matyti tai, kas parodyta toliau:

    ![Pagrindinėje srityje peržiūrėkite MCP serverį](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP serveris sukurtas, o API operacijos pateiktos kaip įrankiai. MCP serveris rodomas MCP Servers srityje. Stulpelyje URL pateikiamas MCP serverio galinis punktas, kurį galite iškviesti bandymams arba naudoti kliento programoje.

## Pasirenkama: strategijų konfigūravimas

Strategijos – tai XML taisyklės, taikomos užklausoms. Toliau pateiktame pavyzdyje skambučiai ribojami
pagal kliento IP adresą. Dažnio ribojimas nepakeičia autentifikavimo ar autorizavimo.

Štai kaip galite nustatyti MCP serverio dažnio ribojimo strategiją:

1. Portale, dalyje APIs, pasirinkite **MCP Servers**.

1. Pasirinkite sukurtą MCP serverį.

1. Kairiajame meniu, dalyje MCP, pasirinkite **Policies**.

1. Strategijų rengyklėje pridėkite arba redaguokite strategijas, kurias norite taikyti MCP serverio įrankiams. Strategijos apibrėžiamos XML formatu. Pavyzdžiui, galite pridėti strategiją, kuri riboja skambučius į MCP serverio įrankius (šiame pavyzdyje – iki 5 skambučių per 30 sekundžių vienam kliento IP adresui). Toliau pateiktas XML kodas nustatys dažnio ribojimą:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Toliau pateiktame paveikslėlyje parodyta strategijų rengyklė:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Išbandykite

Patikrinkime, ar mūsų MCP serveris veikia taip, kaip numatyta.

> [!NOTE]
> Šiuo metu Azure API Management pateikia šį serverį per Streamable
> HTTP `/mcp` galinį punktą. Senesnis HTTP+SSE `/sse` transportas yra nebenaudojamas ir
> turėtų būti naudojamas tik su senais klientais.

VS Code su GitHub Copilot yra pagrindinė programa; ji sukuria MCP klientą
kiekvienam sukonfigūruotam serveriui. Norėdami nustatyti jį naudojant integruotą sąsają, naudokite **MCP: Add Server** ir įrašykite
serverį į **Copilot Global** arba, jei siūloma, į darbo srities šakninį aplanką `.mcp.json`.
Šiose integruotos sąsajos vietose naudojama `mcpServers` schema:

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

Nenaudokite `.vscode/mcp.json` naujai Copilot konfigūracijai. Ši redaktoriaus valdoma rinkmena
naudoja `servers` nebenaudojamo Local rinkinio schemą. Žr.
[VS Code MCP konfigūravimo vadovą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
dabartinėms vietoms ir suderinamumo informacijai.

Jei jūsų APIM produktui reikalingas prenumeratos raktas, sukonfigūruokite
**Ocp-Apim-Subscription-Key**. Šis konkrečiai APIM skirtas prieigos mechanizmas nėra
OAuth nešiklio žetonas. Pateikite raktą be `Bearer` prefikso ir nesaugokite jo bendrinamoje konfigūracijos rinkmenoje. Integruotoje konfigūracijoje galima nurodyti
aplinkos kintamąjį:
Aplinkos kintamasis:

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

Nustatykite `APIM_KEY` Copilot pagrindiniam procesui prieinamoje aplinkoje. Jei MCP diegimas apsaugotas
OAuth, vadovaukitės
[APIM MCP saugumo rekomendacijomis](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
ir [dabartine MCP autorizavimo specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; prenumeratos raktas nepakeičia naudotojo autorizavimo.

Susietuose APIM ekrano vaizduose rodoma ankstesnė redaktoriaus valdoma konfigūracija, todėl jie gali
neatitikti dabartinės Copilot sąsajos. Šios pamokos metu VS Code sąsajos veiksmai ir nuotolinis galinis punktas
nebuvo išbandyti.

### Naudokite Agent režimą

Pridėję serverį per integruotą Copilot vietą, atidarykite Agent režimą
ir patikrinkite, ar rodomi jo įrankiai. Dabartinė sąsaja gali skirtis nuo
susietuose ekrano vaizduose rodomos ankstesnės konfigūravimo eigos.

Turėtų būti įrankių piktograma, panaši į parodytą toliau; joje pateikiami jūsų serverio įrankiai:

![Serverio įrankiai](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Spustelėkite įrankių piktogramą – turėtumėte pamatyti įrankių sąrašą, panašų į parodytą toliau:

    ![Įrankiai](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Pokalbyje įveskite raginimą, kad iškviestumėte įrankį. Pavyzdžiui, jei pasirinkote įrankį, kuris pateikia informaciją apie užsakymą, galite paklausti agento apie užsakymą. Štai raginimo pavyzdys:

    ```text
    get information from order 2
    ```

    Dabar pamatysite įrankių piktogramą su prašymu patvirtinti įrankio iškvietimą. Pasirinkite tęsti įrankio vykdymą – turėtumėte matyti tokį rezultatą:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Tikrinti ir šalinti triktis

Tik skaitymo užsakymo įrankis turėtų pateikti atsakymą apie užsakymą, kurį skambinantysis
turi teisę peržiūrėti, arba aiškų pranešimą apie klaidą, jei užsakymo nėra. Tikslus atsakymas
priklauso nuo galinės sistemos; negarantuojama, kad pavyzdyje nurodytas užsakymo ID egzistuoja.
Jei serveris nerodomas VS Code, patikrinkite URL ir konfigūraciją pagal
[VS Code MCP konfigūravimo vadovą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jei užklausa atmetama, patikrinkite APIM prenumeratą ir autorizavimo strategiją;
niekada neįklijuokite raktų į versijų valdymo sistemoje saugomas rinkmenas. Jei aptikimas nepavyksta, patikrinkite
diegto šliuzo palaikomos protokolo versijos numerį, o ne manykite, kad HTTP
galinis punktas yra naujausias.

## Santrauka

Šliuzas pateikia pasirinktas API operacijas kaip įrankius ir taiko sukonfigūruotas
strategijas. Pasirinkimas, autorizavimas ir dažnio ribojimas yra atskiri sprendimai.
Nebereikalingus šios praktinės užduoties išteklius pašalinkite laikydamiesi
savo organizacijos valymo ir saugojimo strategijų.


## Nuorodos

Daugiau informacijos rasite čia:

- [Azure API Management ir MCP mokymo vadovas](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python pavyzdys: nuotolinių MCP serverių apsauga naudojant Azure API Management (eksperimentinis)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP kliento autorizavimo praktinis darbas](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [API importavimas ir tvarkymas naudojant Azure API Management plėtinį, skirtą VS Code](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Nuotolinių MCP serverių registravimas ir aptikimas Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [DI šliuzas](https://github.com/Azure-Samples/AI-Gateway) Puikus saugyklos projektas, kuriame parodyta daug Azure API Management DI galimybių
- [DI šliuzo praktiniai užsiėmimai](https://azure-samples.github.io/AI-Gateway/)  Juose pateikiami praktiniai užsiėmimai naudojant Azure Portal – puikus būdas pradėti vertinti DI galimybes.

## Kas toliau

- Ankstesnis pasirenkamas atvejo tyrimas: [Azure DevOps ir YouTube](./UpdateADOItemsFromYT.md)
- Kitas pasirenkamas atvejo tyrimas: [Socialinių tinklų publikavimas](./publora-social-publishing.md)
- Grįžti į: [Atvejų analizių apžvalgą](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->