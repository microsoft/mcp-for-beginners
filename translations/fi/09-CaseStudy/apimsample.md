# Tapaustutkimus: REST-rajapinnan tuominen saataville API Managementissa MCP-palvelimena

Tämä oppitunti käsittelee aihetta [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Aika:** 20–40 minuuttia, tilin määritystä ja
pilvipalvelujen käyttöönottoa lukuun ottamatta. Suorita [dokumentaatiotapaus](./docs-mcp/README.md)
ja tutustu [tietoturvaan](../02-Security/README.md) ensin. Maksuton harjoitus
alla edellyttää vain esimerkkiskenaariota; valinnainen portaalin esittely
edellyttää Azure-tilausta, API Management -instanssia, tuotua REST-
rajapintaa, VS Codea ja Copilot-käyttöoikeutta. Azure-resursseista voi aiheutua kuluja.

API-päätepiste on toiminnon osoite. Yhdyskäytävä sijaitsee API:n edessä ja
soveltaa pyyntöihin määritettyjä sääntöjä. JSON Web Token (JWT) voi sisältää
valtuutukseen käytettäviä claim-arvoja; nopeusrajoitus rajoittaa pyyntöjen määrää aikavälillä.

## Oppimistavoitteet

- Selitä, miten API-toiminnosta tulee MCP-työkalu yhdyskäytävän kautta.
- Valitse vain luku -toiminto ja määritä sen käyttöoikeus- ja nopeusrajoitustarpeet.

Azure API Management sijoittaa yhdyskäytävän API-rajapintojen eteen. Määrityksistäsi
riippuen se voi tarkistaa tunnistetiedot, rajoittaa pyyntötahtia ja reitittää
pyynnöt taustajärjestelmien päätepisteisiin. Se tarjoaa myös
[tekoäly-yhdyskäytävän ominaisuudet](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Miksi MCP + Azure API Management?

MCP-työkalu voi käyttää olemassa olevaa API-toimintoa. API Management tuo valitut
toiminnot saataville MCP-palvelimen kautta soveltaen samalla määrittämiäsi yhdyskäytäväkäytäntöjä.

## Yleiskatsaus

Tässä tapaustutkimuksessa tarkastellaan, miten valitut API-toiminnot tuodaan saataville MCP-työkaluina.

Valinnainen portaalin työnkulku noudattaa
[API Managementin ohjeita](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Käyttöönoton tuki kohdeversiolle on testattava erikseen.
MCP 2026-07-28 -tuen tarkistamiseksi Streamable HTTP -päätepisteessä
käytä tiukkaa, nykyaikaista SDK-asiakasohjelmaa
lähettämään `server/discover`, tarkastamaan `supportedVersions`ja testaamaan
`tools/list` sekä vain luku- `tools/call`toimintoa.
[dokumentaation asiakasohjelma](./docs-mcp/solution/python/README.md) osoittaa
löytämisen rajan; APIM-käyttöönotto tarvitsee lisäksi oman todennuksen määrityksensä.

## Keskeiset ominaisuudet

- Valitse, mitkä toiminnot tuodaan saataville työkaluina.
- Määritä näille toiminnoille käytäntöjä, kuten nopeusrajoitus.

## Harjoittele ilman käyttöönottoa

Kuvittele API, jossa on `GET /orders/{id}` ja `DELETE /orders/{id}`. Valitse
vain luku - `GET` toiminto ensimmäiseksi työkaluksi. Kirjaa ylös sen edellyttämä tilauksen tunnus,
soittajan edellyttämä käyttöoikeus ja se, mitä tapahtuu, jos tilausta
ei löydy. Nopeusrajoitus suojaa kapasiteettia mutta ei anna käyttöoikeutta; älä
tuo poistotoimintoa saataville ilman nimenomaista liiketoiminnallista tarvetta ja hyväksyntää.

## Valinnainen: tuo API

Jos API Management -instanssissasi ei ole API:a, noudata ohjetta
[Taustajärjestelmän API:n tuominen ja julkaiseminen](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Valinnainen: tuo API saataville MCP-palvelimena

Tuo API-päätepisteet saataville seuraavasti:

1. Siirry Azure-portaaliin ja seuraavaan osoitteeseen <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Siirry API Management -instanssiisi.

1. Valitse vasemmasta valikosta APIs > MCP Servers > + Create new MCP Server.

1. Valitse kohdassa API REST-API, jonka haluat tuoda MCP-palvelimena saataville.

1. Valitse yksi tai useampi API-toiminto, jotka tuodaan saataville työkaluina. Voit valita kaikki toiminnot tai vain tietyt.

    ![Valitse näytettävät menetelmät](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Valitse **Luo**.

1. Siirry valikkokohtaan **APIs** ja **MCP Servers**, Näkyviin pitäisi tulla seuraava näkymä:

    ![Katso MCP-palvelinta pääruudussa](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP-palvelin on luotu, ja API-toiminnot ovat saatavilla työkaluina. MCP-palvelin näkyy MCP Servers -ruudussa. URL-sarakkeessa näkyy MCP-palvelimen päätepiste, jota voit kutsua testausta tai asiakassovelluksen käyttöä varten.

## Valinnainen: määritä käytäntöjä

Käytännöt ovat pyyntöihin sovellettavia XML-sääntöjä. Seuraava esimerkki rajoittaa kutsuja
asiakkaan IP-osoitteen perusteella. Nopeusrajoitus ei korvaa todennusta tai valtuutusta.

Näin voit määrittää käytännön, joka rajoittaa MCP-palvelimesi pyyntötahtia:

1. Valitse portaalissa kohdasta APIs **MCP Servers**.

1. Valitse luomasi MCP-palvelin.

1. Valitse vasemmasta valikosta kohdasta MCP **Policies**.

1. Lisää tai muokkaa käytäntöeditorissa käytäntöjä, joita haluat soveltaa MCP-palvelimen työkaluihin. Käytännöt määritetään XML-muodossa. Voit esimerkiksi lisätä käytännön, joka rajoittaa MCP-palvelimen työkalujen kutsuja (tässä esimerkissä 5 kutsua 30 sekunnissa asiakaskohtaista IP-osoitetta kohden). Seuraava XML ottaa nopeusrajoituksen käyttöön:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Tässä on kuva käytäntöeditorista:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Kokeile

Varmistetaan, että MCP-palvelimemme toimii tarkoitetulla tavalla.

> [!NOTE]
> Azure API Management tuo tämän palvelimen tällä hetkellä saataville Streamable
> HTTP- `/mcp` päätepisteen kautta. Vanhempi HTTP+SSE- `/sse` siirtotapa on vanhentunut, ja sitä
> tulee käyttää vain vanhojen asiakasohjelmien kanssa.

VS Code ja GitHub Copilot toimivat isäntäsovelluksena; se luo MCP-asiakasohjelman
kutakin määritettyä palvelinta varten. Käytä natiivia määritystä varten komentoa **MCP: Add Server** ja tallenna
palvelin kohteeseen **Copilot Global** tai, jos vaihtoehto tarjotaan, työtilan juureen `.mcp.json`.
Nämä natiivikohteet käyttävät `mcpServers` skeemaa:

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

Älä käytä `.vscode/mcp.json` uutta Copilot-määritystä varten. Editorin hallitsema tiedosto
käyttää `servers` skeemaa, joka on tarkoitettu vanhentuneelle Local-harnessille. Katso
[VS Coden MCP-määritysoppaasta](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ajantasaiset kohteet ja yhteensopivuustiedot.

Jos APIM-tuotteesi edellyttää tilausavainta, määritä
**Ocp-Apim-Subscription-Key**. Tämä APIM-kohtainen käyttöoikeusmekanismi ei ole
OAuth bearer -tunnus. Anna avain ilman `Bearer` etuliitettä äläkä tallenna
sitä jaettuun määritystiedostoon. Natiivi määritys voi viitata
ympäristömuuttujaan:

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

Määritä `APIM_KEY` se Copilot-isäntäsovelluksen käytettävissä olevassa ympäristössä. Jos kyseessä on
OAuth-suojattu MCP-käyttöönotto, noudata
[APIM:n MCP-tietoturvaohjeita](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
ja [ajantasaista MCP-valtuutusmääritystä](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
tilausavain ei korvaa käyttäjän valtuutusta.

Linkitetyissä APIM-kuvakaappauksissa näkyy aiempi editorin hallitsema määritys, eivätkä ne välttämättä
vastaa nykyistä Copilot-käyttöliittymää. VS Code -käyttöliittymän ohjeita ja etäpäätepistettä ei ole
testattu tässä oppitunnissa.

### Käytä Agent-tilaa

Kun olet lisännyt palvelimen natiivin Copilot-kohteen kautta, avaa Agent-tila
ja tarkista, näkyvätkö sen työkalut luettelossa. Nykyinen käyttöliittymä voi poiketa
linkitetyistä kuvakaappauksista, joissa näkyy aiempi määritysprosessi.

Työkalut-kuvakkeen pitäisi olla näkyvissä, ja siinä luetellaan palvelimesi kautta saataville tuodut työkalut:

![Palvelimen työkalut](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Napsauta työkalukuvaketta, jolloin näkyviin pitäisi tulla työkaluluettelo, esimerkiksi:

    ![Työkalut](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Anna keskusteluun kehote, joka kutsuu työkalua. Jos esimerkiksi valitsit työkalun, jolla haetaan tilausta koskevia tietoja, voit kysyä agentilta tilauksesta. Esimerkki kehotteesta:

    ```text
    get information from order 2
    ```

    Näkyviin tulee nyt työkalukuvake, jossa pyydetään vahvistamaan työkalun kutsuminen. Valitse jatkaaksesi työkalun suorittamista. Tämän jälkeen näkyviin pitäisi tulla seuraavanlainen tulos:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Tarkista ja selvitä ongelmat

Vain luku -tilaustyökalun pitäisi palauttaa vastaus tilauksesta, jonka lukemiseen soittajalla on
valtuudet, tai selkeä virhe, jos tilausta ei ole. Tarkka vastaus
riippuu taustajärjestelmästä; esimerkin tilauksen tunnuksen olemassaoloa ei taata.
Jos palvelinta ei näy VS Codessa, tarkista URL-osoite ja määritys seuraavan ohjeen avulla:
[VS Coden MCP-määritysopas](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jos pyyntö hylätään, tarkista APIM-tilaus ja valtuutuskäytäntö;
älä koskaan liitä avaimia versionhallittuihin tiedostoihin. Jos etsintä epäonnistuu, varmista
käyttöönotetun yhdyskäytävän tukema protokollaversio sen sijaan, että olettaisit HTTP-
päätepisteen olevan ajantasainen.

## Yhteenveto

Yhdyskäytävä tuo valitut API-toiminnot saataville työkaluina ja soveltaa määritettyjä
käytäntöjä. Valinta, valtuutus ja nopeusrajoitus ovat erillisiä päätöksiä.
Poista tässä harjoituksessa luodut resurssit, kun niitä ei enää tarvita, noudattaen
organisaatiosi puhdistus- ja säilytyskäytäntöjä.


## Viitteet

Lue lisää seuraavista:

- [Azure API Managementin ja MCP:n opas](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-esimerkki: Suojatut etä-MCP-palvelimet Azure API Managementin avulla (kokeellinen)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP-asiakasohjelman valtuutusharjoitus](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Tuo ja hallitse API-rajapintoja VS Coden Azure API Management -laajennuksella](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Rekisteröi etä-MCP-palvelimia ja löydä ne Azure API Centerissä](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Erinomainen repositorio, jossa esitellään monia Azure API Managementin tekoälyominaisuuksia
- [AI Gateway -työpajat](https://azure-samples.github.io/AI-Gateway/)  Sisältää Azure-portaalia käyttäviä työpajoja, jotka ovat erinomainen tapa aloittaa tekoälyominaisuuksien arviointi.

## Seuraavaksi

- Edellinen valinnainen tapaus: [Azure DevOps ja YouTube](./UpdateADOItemsFromYT.md)
- Seuraava valinnainen tapaus: [Sosiaalisen median julkaiseminen](./publora-social-publishing.md)
- Takaisin: [Tapaustutkimusten yleiskatsaus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->