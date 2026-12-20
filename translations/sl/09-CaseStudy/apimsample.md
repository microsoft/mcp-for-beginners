# Študija primera: izpostavljanje REST API-ja v API Managementu kot strežnika MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Čas:** 20–40 minut, brez priprave računa in
zagotavljanja virov v oblaku. Najprej dokončajte [dokumentacijski primer](./docs-mcp/README.md)
in najprej preglejte [varnost](../02-Security/README.md) . Spodnja brezplačna vaja
zahteva samo primer scenarija; izbirni vodeni postopek na portalu
zahteva naročnino Azure, primerek API Management, uvožen REST
API, VS Code in dostop do Copilota. Viri Azure lahko povzročijo stroške.

Končna točka API-ja je naslov za operacijo. Prehod stoji pred
API-jem in za zahteve uveljavlja konfigurirana pravila. Spletni žeton JSON (JWT) lahko vsebuje
zahtevke, uporabljene za avtorizacijo; omejitev hitrosti omejuje število zahtev v določenem časovnem obdobju.

## Učni cilji

- Pojasnite, kako operacija API-ja prek prehoda postane orodje MCP.
- Izberite operacijo samo za branje ter določite njene zahteve glede dostopa in omejitve hitrosti.

Azure API Management postavi prehod pred API-je. Glede na vašo
konfiguracijo lahko preverja poverilnice, omejuje hitrost zahtev in usmerja
zahteve do zalednih končnih točk. Ponuja tudi
[zmogljivosti prehoda za umetno inteligenco](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Zakaj MCP + Azure API Management?

Orodje MCP lahko uporablja obstoječo operacijo API-ja. API Management izbrane
operacije izpostavi prek strežnika MCP in pri tem uveljavlja pravilnike prehoda, ki jih konfigurirate.

## Pregled

Ta primer obravnava izpostavljanje izbranih operacij API-ja kot orodij MCP.

Izbirni potek dela na portalu sledi navodilom za
[API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Podporo uvedbe za ciljno revizijo je treba preizkusiti posebej.
Če želite preveriti podporo za MCP 2026-07-28 na končni točki Streamable HTTP,
uporabite sodoben odjemalec SDK s strogim preverjanjem
za pošiljanje `server/discover`, pregled `supportedVersions`in preizkus
`tools/list` ter operacijo samo za branje `tools/call`.
[Odjemalec iz dokumentacije](./docs-mcp/solution/python/README.md) prikaže mejo odkrivanja; uvedba APIM potrebuje tudi lastno nastavitev preverjanja pristnosti.
za preverjanje pristnosti.

## Ključne funkcije

- Izberite, katere operacije bodo izpostavljene kot orodja.
- Za te operacije konfigurirajte pravilnike, na primer omejitev hitrosti.

## Vadite brez uvedbe

Predstavljajte si API z operacijama `GET /orders/{id}` in `DELETE /orders/{id}`. Za prvo orodje izberite
operacijo samo za branje `GET` Zapišite zahtevani ID naročila,
zahtevano dovoljenje klicatelja in pričakovano ravnanje, če naročilo
manjka. Omejitev hitrosti varuje zmogljivost, vendar ne avtorizira dostopa; operacije brisanja ne
izpostavljajte brez izrecne poslovne potrebe in odobritve.

## Izbirno: uvoz API-ja

Če vaš primerek API Management ne vsebuje API-ja, upoštevajte navodila za
[uvoz in objavo zalednega API-ja](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Izbirno: izpostavitev API-ja kot strežnika MCP

Za izpostavitev končnih točk API-ja sledite tem korakom:

1. Pojdite na portal Azure in odprite ta naslov <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Pojdite do svojega primerka API Management.

1. V levem meniju izberite APIs > MCP Servers > + Create new MCP Server.

1. V razdelku API izberite REST API, ki ga želite izpostaviti kot strežnik MCP.

1. Izberite eno ali več operacij API-ja, ki jih želite izpostaviti kot orodja. Izberete lahko vse operacije ali samo določene.

    ![Izberite metode za izpostavitev](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Izberite **Create**.

1. Pomaknite se do možnosti menija **APIs** in **MCP Servers**, prikazati bi se moralo naslednje:

    ![Oglejte si strežnik MCP v glavnem podoknu](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Strežnik MCP je ustvarjen, operacije API-ja pa so izpostavljene kot orodja. Strežnik MCP je naveden v podoknu MCP Servers. V stolpcu URL je prikazana končna točka strežnika MCP, ki jo lahko pokličete za preizkušanje ali uporabite v odjemalski aplikaciji.

## Izbirno: konfiguracija pravilnikov

Pravilniki so pravila XML, ki se uporabljajo za zahteve. Naslednji primer omeji število klicev
glede na naslov IP odjemalca. Omejitev hitrosti ne nadomesti preverjanja pristnosti ali avtorizacije.

Tukaj je opisano, kako nastavite pravilnik za omejevanje hitrosti strežnika MCP:

1. Na portalu v razdelku APIs izberite **MCP Servers**.

1. Izberite ustvarjeni strežnik MCP.

1. V levem meniju v razdelku MCP izberite **Policies**.

1. V urejevalniku pravilnikov dodajte ali uredite pravilnike, ki jih želite uveljaviti za orodja strežnika MCP. Pravilniki so določeni v obliki XML. Dodate lahko na primer pravilnik za omejitev števila klicev orodij strežnika MCP (v tem primeru 5 klicev na 30 sekund za posamezen naslov IP odjemalca). Spodnji XML bo omejil hitrost:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Tukaj je prikazan urejevalnik pravilnikov:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Preizkusite

Preverimo, ali naš strežnik MCP deluje po pričakovanjih.

> [!NOTE]
> Azure API Management trenutno izpostavlja ta strežnik prek končne točke
> HTTP `/mcp` Streamable. Starejši prenos HTTP+SSE `/sse` je zastarel in
> ga je treba uporabljati samo z zastarelimi odjemalci.

VS Code z GitHub Copilot je gostiteljska aplikacija; ustvari odjemalca MCP
za vsak konfigurirani strežnik. Za izvorno nastavitev uporabite **MCP: Add Server** in shranite
strežnik v **Copilot Global** ali, če je na voljo, v koren delovnega prostora `.mcp.json`.
Te izvorne lokacije uporabljajo `mcpServers` shemo:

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

Za novo nastavitev Copilota ne uporabljajte `.vscode/mcp.json` . To datoteko upravlja urejevalnik, uporablja pa
shemo za zastareli lokalni izvajalnik. Oglejte si `servers` dokumentacijo o konfiguraciji MCP v VS Code
[za informacije o trenutnih lokacijah in združljivosti.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za trenutne lokacije in podrobnosti o združljivosti.

Če vaš izdelek APIM zahteva naročniški ključ, konfigurirajte
**Ocp-Apim-Subscription-Key**. . Ta mehanizem dostopa, specifičen za APIM, ni
žeton prenašalca OAuth. Ključ podajte brez `Bearer` predpone in ga ne shranjujte
v konfiguracijsko datoteko v skupni rabi. Izvorna konfiguracija se lahko sklicuje na
spremenljivko okolja:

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

Nastavite `APIM_KEY` v okolju, ki je na voljo gostitelju Copilot. Za uvedbo MCP, zaščiteno z
OAuth, upoštevajte
[varnostna navodila APIM za MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
in [trenutno specifikacijo avtorizacije MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; naročniški ključ ni nadomestilo za avtorizacijo uporabnika.

Povezani posnetki zaslona APIM prikazujejo starejšo nastavitev, ki jo upravlja urejevalnik, zato se morda ne ujemajo s trenutnim uporabniškim vmesnikom Copilota.
Koraki v uporabniškem vmesniku VS Code in oddaljena končna točka v tej lekciji niso bili preizkušeni.
niso bili preizkušeni v tej lekciji.

### Uporaba načina Agent

Ko dodate strežnik prek izvorne lokacije Copilota, odprite način Agent
in preverite, ali so njegova orodja navedena. Trenutni uporabniški vmesnik se lahko razlikuje od
povezanih posnetkov zaslona, ki prikazujejo starejši postopek nastavitve.

Prikazati bi se morala ikona Tools, kot je prikazano, na kateri so navedena orodja vašega strežnika:

![Orodja s strežnika](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kliknite ikono orodij in prikazal bi se seznam orodij, kot je prikazano:

    ![Orodja](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Vnesite poziv v klepet, da prikličete orodje. Če ste na primer izbrali orodje za pridobivanje informacij o naročilu, lahko agenta vprašate o naročilu. Primer poziva:

    ```text
    get information from order 2
    ```

    Zdaj se bo prikazala ikona orodij z zahtevo za potrditev klica orodja. Izberite nadaljevanje izvajanja orodja; prikazati bi se moral takšen izhod:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Preverjanje in odpravljanje težav

Pri orodju za naročila, ki omogoča samo branje, pričakujte odgovor za naročilo, ki ga je klicatelj
pooblaščen prebrati, ali izrecno napako, če naročilo ne obstaja. Natančen odgovor
je odvisen od zalednega sistema; ni zagotovljeno, da ID primernega naročila obstaja.
Če strežnik ni naveden v VS Code, preverite URL in konfiguracijo v skladu z
[dokumentacijo o konfiguraciji MCP v VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. Če je zahteva zavrnjena, preverite naročnino APIM in pravilnik avtorizacije;
ključev nikoli ne prilepite v datoteke, ki so pod nadzorom različic. Če odkrivanje ne uspe, preverite
podprto različico protokola uvedenega prehoda in ne predpostavljajte, da je končna točka HTTP
najnovejša.

## Povzetek

Prehod izpostavlja izbrane operacije API-ja kot orodja in uveljavlja konfigurirane
pravilnike. Izbira, avtorizacija in omejevanje hitrosti so ločene odločitve.
Ko ustvarjenih virov za to vajo ne potrebujete več, jih odstranite v skladu
s pravilniki svoje organizacije za čiščenje in hranjenje.


## Viri

Več informacij najdete tukaj:

- [Vadnica o Azure API Management in MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Primer v Pythonu: zaščita oddaljenih strežnikov MCP z Azure API Management (eksperimentalno)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorijska vaja za avtorizacijo odjemalca MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Uporaba razširitve Azure API Management za VS Code za uvoz in upravljanje API-jev](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registracija in odkrivanje oddaljenih strežnikov MCP v Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Prehod za umetno inteligenco](https://github.com/Azure-Samples/AI-Gateway) Odličen repozitorij s prikazom številnih zmogljivosti umetne inteligence v Azure API Management
- [Delavnice o prehodu za umetno inteligenco](https://azure-samples.github.io/AI-Gateway/)  Vključuje delavnice z uporabo portala Azure, kar je odličen način za začetek ocenjevanja zmogljivosti umetne inteligence.

## Kaj sledi

- Prejšnji izbirni primer: [Azure DevOps in YouTube](./UpdateADOItemsFromYT.md)
- Naslednji izbirni primer: [Objavljanje v družabnih omrežjih](./publora-social-publishing.md)
- Nazaj na: [Pregled primerov](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->