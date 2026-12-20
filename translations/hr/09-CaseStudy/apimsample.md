# Studija slučaja: izložite REST API u API Managementu kao MCP poslužitelj

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Trajanje:** 20–40 minuta, ne uključujući postavljanje računa i
dodjelu resursa u oblaku. Najprije dovršite [dokumentacijsku studiju slučaja](./docs-mcp/README.md)
i najprije pregledajte [sigurnost](../02-Security/README.md) . Besplatna vježba
u nastavku zahtijeva samo ogledni scenarij; neobavezni vodič kroz portal
zahtijeva pretplatu na Azure, instancu API Managementa, uvezeni REST
API, VS Code i pristup Copilotu. Korištenje resursa Azurea može se naplaćivati.

Krajnja točka API-ja adresa je za neku operaciju. Pristupnik se nalazi ispred
API-ja i primjenjuje konfigurirana pravila na zahtjeve. JSON Web Token (JWT) može sadržavati
zahtjeve koji se koriste za autorizaciju; ograničenje brzine ograničava broj zahtjeva unutar vremenskog razdoblja.

## Ciljevi učenja

- Objasniti kako operacija API-ja postaje MCP alat putem pristupnika.
- Odabrati operaciju samo za čitanje i utvrditi njezine potrebe za pristupom i ograničenjem brzine.

Azure API Management postavlja pristupnik ispred API-ja. Ovisno o vašoj
konfiguraciji, može provjeravati vjerodajnice, ograničavati brzinu zahtjeva i usmjeravati
zahtjeve prema pozadinskim krajnjim točkama. Nudi i
[mogućnosti AI pristupnika](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Zašto MCP + Azure API Management?

MCP alat može koristiti postojeću operaciju API-ja. API Management izlaže odabrane
operacije putem MCP poslužitelja i pritom primjenjuje pravila pristupnika koja konfigurirate.

## Pregled

Ova studija slučaja istražuje kako izložiti odabrane operacije API-ja kao MCP alate.

Neobavezni tijek rada na portalu prati
[upute za API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Podršku implementacije za ciljanu reviziju potrebno je zasebno testirati.
Da biste provjerili podršku za MCP 2026-07-28 za krajnju točku Streamable HTTP,
upotrijebite strogi moderni SDK klijent
za slanje `server/discover`, pregled `supportedVersions`i testiranje
`tools/list` i operaciju samo za čitanje `tools/call`.
[dokumentacijski klijent](./docs-mcp/solution/python/README.md) pokazuje tu
granicu otkrivanja; implementacija APIM-a također zahtijeva vlastito postavljanje provjere autentičnosti.

## Ključne značajke

- Odabrati koje će se operacije izložiti kao alati.
- Konfigurirati pravila, kao što je ograničenje brzine, za te operacije.

## Vježbajte bez implementacije

Zamislite API s `GET /orders/{id}` i `DELETE /orders/{id}`. Odaberite operaciju
samo za čitanje `GET` za prvi alat. Zabilježite obavezni ID narudžbe,
potrebnu dozvolu pozivatelja i što bi se trebalo dogoditi ako narudžba
nedostaje. Ograničenje brzine štiti kapacitet, ali ne odobrava pristup; nemojte
izlagati operaciju brisanja bez izričite poslovne potrebe i odobrenja.

## Neobavezno: uvezite API

Ako vaša instanca API Managementa ne sadrži API, slijedite upute za
[uvoz i objavljivanje pozadinskog API-ja](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Neobavezno: izložite API kao MCP poslužitelj

Da biste izložili krajnje točke API-ja, slijedite ove korake:

1. Otvorite Azure Portal na sljedećoj adresi <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Otvorite svoju instancu API Managementa.

1. U lijevom izborniku odaberite APIs > MCP Servers > + Create new MCP Server.

1. U odjeljku API odaberite REST API koji želite izložiti kao MCP poslužitelj.

1. Odaberite jednu ili više operacija API-ja koje želite izložiti kao alate. Možete odabrati sve operacije ili samo određene.

    ![Odaberite metode za izlaganje](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Odaberite **Create**.

1. Otvorite stavku izbornika **APIs** i **MCP Servers**, trebali biste vidjeti sljedeće:

    ![Pogledajte MCP poslužitelj u glavnom oknu](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP poslužitelj je stvoren, a operacije API-ja izložene su kao alati. MCP poslužitelj naveden je u oknu MCP Servers. Stupac URL prikazuje krajnju točku MCP poslužitelja koju možete pozvati radi testiranja ili upotrijebiti u klijentskoj aplikaciji.

## Neobavezno: konfigurirajte pravila

Pravila su XML pravila koja se primjenjuju na zahtjeve. Sljedeći primjer ograničava pozive
prema IP adresi klijenta. Ograničenje brzine ne zamjenjuje provjeru autentičnosti ni autorizaciju.

Evo kako možete postaviti pravilo za ograničavanje brzine za MCP poslužitelj:

1. Na portalu, u odjeljku APIs, odaberite **MCP Servers**.

1. Odaberite MCP poslužitelj koji ste stvorili.

1. U lijevom izborniku, u odjeljku MCP, odaberite **Policies**.

1. U uređivaču pravila dodajte ili uredite pravila koja želite primijeniti na alate MCP poslužitelja. Pravila su definirana u XML formatu. Primjerice, možete dodati pravilo za ograničavanje poziva alatima MCP poslužitelja (u ovom primjeru, 5 poziva u 30 sekundi po IP adresi klijenta). Evo XML-a kojim ćete ograničiti brzinu:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Slijedi prikaz uređivača pravila:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Isprobajte

Provjerimo radi li naš MCP poslužitelj kako je predviđeno.

> [!NOTE]
> Azure API Management trenutačno izlaže ovaj poslužitelj putem krajnje točke Streamable
> HTTP `/mcp` . Stariji prijenos HTTP+SSE `/sse` zastarjel je i
> treba ga upotrebljavati samo sa zastarjelim klijentima.

VS Code s GitHub Copilotom aplikacija je domaćin; stvara MCP klijent
za svaki konfigurirani poslužitelj. Za izvorno postavljanje upotrijebite **MCP: Add Server** i spremite
poslužitelj u **Copilot Global** ili, ako je ponuđeno, u korijensku mapu radnog prostora `.mcp.json`.
Ta izvorna odredišta koriste shemu `mcpServers` :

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

Nemojte upotrebljavati `.vscode/mcp.json` za novo postavljanje Copilota. Ta datoteka kojom upravlja uređivač
upotrebljava `servers` shemu za zastarjeli lokalni alat. Pogledajte
[vodič za konfiguraciju MCP-a u VS Codeu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za aktualna odredišta i pojedinosti o kompatibilnosti.

Ako vaš proizvod APIM-a zahtijeva ključ pretplate, konfigurirajte
**Ocp-Apim-Subscription-Key**. Ovaj mehanizam pristupa specifičan za APIM nije
OAuth nosivi token. Navedite ključ bez `Bearer` prefiksa i nemojte ga pohranjivati
u zajedničkoj konfiguracijskoj datoteci. Izvorna konfiguracija može upućivati na
varijablu okruženja:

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

Postavite `APIM_KEY` u okruženju dostupnom domaćinu Copilota. Za implementaciju MCP-a zaštićenu OAuthom slijedite
upute za
[sigurnost MCP-a u APIM-u](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
i [trenutačnu specifikaciju autorizacije MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
ključ pretplate ne zamjenjuje autorizaciju korisnika.

Povezane snimke zaslona APIM-a prikazuju starije postavljanje kojim se upravljalo u uređivaču i možda se
ne podudaraju s trenutačnim korisničkim sučeljem Copilota. Koraci u korisničkom sučelju VS Codea i udaljena krajnja točka nisu
testirani u ovoj lekciji.

### Upotrijebite način Agent

Nakon dodavanja poslužitelja putem izvornog odredišta Copilota otvorite način Agent
i provjerite jesu li navedeni njegovi alati. Trenutačno korisničko sučelje može se razlikovati od
povezanih snimki zaslona koje prikazuju stariji tijek postavljanja.

Trebala bi se prikazati ikona Tools, kao ovdje, s popisom izloženih alata vašeg poslužitelja:

![Alati s poslužitelja](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kliknite ikonu alata i trebali biste vidjeti popis alata, kao ovdje:

    ![Alati](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Unesite upit u razgovor da biste pozvali alat. Primjerice, ako ste odabrali alat za dohvaćanje informacija o narudžbi, možete pitati agenta o narudžbi. Evo primjera upita:

    ```text
    get information from order 2
    ```

    Sada će se prikazati ikona alata koja traži da potvrdite poziv alata. Odaberite je da biste nastavili s pokretanjem alata; trebali biste vidjeti rezultat poput ovog:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Provjera i otklanjanje poteškoća

Za alat za narudžbe koji omogućuje samo čitanje očekujte odgovor za narudžbu koju je pozivatelj
ovlašten čitati ili izričitu pogrešku ako ne postoji. Točan odgovor
ovisi o pozadinskom sustavu; nije zajamčeno da ogledni ID narudžbe postoji.
Ako poslužitelj nije naveden u VS Codeu, provjerite URL i konfiguraciju prema
[vodiču za konfiguraciju MCP-a u VS Codeu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ako je zahtjev odbijen, provjerite pretplatu na APIM i pravilo autorizacije;
nikad nemojte lijepiti ključeve u datoteke koje se prate u sustavu za upravljanje izvornim kodom. Ako otkrivanje ne uspije, provjerite
podržanu verziju protokola implementiranog pristupnika umjesto da pretpostavite da je krajnja točka HTTP
aktualna.

## Sažetak

Pristupnik izlaže odabrane operacije API-ja kao alate i primjenjuje konfigurirana
pravila. Odabir, autorizacija i ograničavanje brzine zasebne su odluke.
Uklonite sve resurse stvorene za ovu vježbu kada vam više ne budu potrebni, u skladu s
pravilima vaše tvrtke o čišćenju i zadržavanju podataka.


## Reference

Dodatne informacije potražite ovdje:

- [Vodič o Azure API Managementu i MCP-u](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Primjer za Python: zaštita udaljenih MCP poslužitelja pomoću Azure API Managementa (eksperimentalno)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorijska vježba o autorizaciji MCP klijenta](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Upotreba proširenja Azure API Management za VS Code za uvoz i upravljanje API-jima](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registracija i otkrivanje udaljenih MCP poslužitelja u Azure API Centeru](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Izvrsno spremište koje prikazuje brojne mogućnosti umjetne inteligencije uz Azure API Management
- [Radionice AI Gatewaya](https://azure-samples.github.io/AI-Gateway/)  Sadrži radionice koje se služe Azure Portalom, što je odličan način za početak procjene mogućnosti umjetne inteligencije.

## Što slijedi

- Prethodna neobavezna studija slučaja: [Azure DevOps i YouTube](./UpdateADOItemsFromYT.md)
- Sljedeća neobavezna studija slučaja: [Objavljivanje na društvenim mrežama](./publora-social-publishing.md)
- Povratak na: [Pregled studija slučaja](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->