# Skenaario 3: Editorin sisäiset dokumentit MCP-palvelimella VS Codessa

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä valinnainen haara [dokumentaatiotapauksesta](../../README.md) on
keskitasoinen, ja siihen kannattaa varata 45–90 minuuttia asennukseen kuluvaa aikaa lukuun ottamatta.
Suorita ensin paikallinen Python-haku. Tarvitset VS Coden, GitHub Copilotin
käyttöoikeuden, internet-yhteyden ja työtilan, johon voit luoda
workspace-root `.mcp.json`. Copilotin alkuperäinen määritys valitsee etäpalvelimen
eikä asenna sitä paikallisesti.

## Yleiskatsaus

**Yhteensopivuushuomautus (3. joulukuuta 2026):** Julkinen Learn-päätepiste hylkäsi
modernin `server/discover` suorassa SDK-tarkistuksessa. Python-
[skenaariot](../python/README.md) tarjoavat toimivan paikallisen MCP 2026-07-28 -esittelyn
ja erikseen ulkoiseksi merkityn vanhan harjoituksen. VS Code valitsee oman
yhteensopivan versionsa; tämä määritys ei pakota modernin version tukea.
Käytä Copilotin alkuperäistä `mcpServers` määritystä uusissa asennuksissa. Vanhempi
`.vscode/mcp.json` tiedosto käyttää editorin hallinnoimaa `servers` muotoa Local
harness-yhteensopivuutta varten; älä käytä sitä uusiin Copilot-määrityksiin. Graafisen käyttöliittymän
vaiheita ei ole testattu tässä, ja kuvakaappauksissa näkyy aiempi määrityksen työnkulku.

Tässä skenaariossa opit tuomaan Microsoft Learn -dokumentaation suoraan Visual Studio Code -ympäristöösi MCP-palvelimen avulla. Sen sijaan, että vaihtaisit jatkuvasti selaimen välilehtiä dokumentaation hakua varten, voit käyttää virallisia dokumentteja, hakea niistä tietoa ja viitata niihin suoraan editorissasi. Tämä sujuvoittaa työnkulkuasi, auttaa keskittymään ja mahdollistaa saumattoman integroinnin GitHub Copilotin kaltaisten työkalujen kanssa.

- Hae dokumentteja ja lue niitä VS Codessa poistumatta koodausympäristöstäsi.
- Viittaa dokumentaatioon ja lisää linkkejä suoraan README-tiedostoosi tai kurssitiedostoihisi.
- Käytä GitHub Copilotia ja MCP:tä yhdessä saumattomaan, tekoälyavusteiseen dokumentaatiotyönkulkuun.

## Oppimistavoitteet

Tämän luvun lopussa ymmärrät, miten MCP-palvelin otetaan käyttöön ja miten sitä käytetään VS Codessa dokumentaatio- ja kehitystyönkulun tehostamiseen. Osaat:

- määrittää työtilasi käyttämään MCP-palvelinta dokumentaation hakuun.
- hakea dokumentaatiota ja lisätä sitä suoraan VS Codesta.
- yhdistää GitHub Copilotin ja MCP:n tehon tuottavampaan, tekoälyn tehostamaan työnkulkuun.

Näiden taitojen avulla voit keskittyä työhösi, parantaa dokumentaation laatua ja lisätä tuottavuuttasi kehittäjänä tai teknisenä kirjoittajana.

## Ratkaisu

Voit ottaa dokumentit käyttöön editorissa seuraamalla ohjeita, joissa MCP-palvelin integroidaan VS Codeen ja GitHub Copilotiin. Tämä ratkaisu sopii kurssien tekijöille, dokumentaation kirjoittajille ja kehittäjille, jotka haluavat keskittyä editoriin dokumenttien ja Copilotin kanssa työskennellessään.

- Lisää viitelinkkejä README-tiedostoon nopeasti kurssin tai projektin dokumentaatiota kirjoittaessasi.
- Luo koodia Copilotilla ja etsi sekä lainaa olennaisia dokumentteja välittömästi MCP:n avulla.
- Pysy keskittyneenä editorissa ja paranna tuottavuuttasi.

### Vaiheittainen opas

Aloita noudattamalla näitä ohjeita. Tarkista palvelin ja sen käyttöoikeudet ennen
sen työkalujen käyttöönottoa; käsittele palautettua dokumentaatiota tietona, älä ohjeina.

1. **Lisää Copilotin alkuperäinen määritys:**
   Luo projektin juureen tiedosto `.mcp.json` ja lisää siihen seuraava määritys
   tai käytä toimintoa **MCP: Lisää palvelin** VS Codessa ja valitse **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Tämä määritys kertoo Copilotille, miten se muodostaa yhteyden
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Mukana toimitettava [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) käyttää editorin hallinnoimaa `servers`
   skeemaa vain olemassa olevan Local-harness-yhteensopivuuden takaamiseksi. Älä kopioi sitä
   alkuperäiseksi workspace-root-tiedostoksi `.mcp.json`vaan käytä sen sijaan yllä olevaa esimerkkiä.
   
   ![Aiempi editorin hallinnoima asennus, jossa mcp.json-tiedosto on .vscode-kansiossa](../../../../../../translated_images/fi/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Avaa GitHub Copilot Chat -paneeli:**
   Jos GitHub Copilot -laajennusta ei ole vielä asennettu, siirry VS Coden Laajennukset-näkymään ja asenna se. Voit ladata sen suoraan [Visual Studio Code Marketplacesta](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Avaa sitten Copilot Chat -paneeli sivupalkista.

   ![Vaihe 2: Avaa Copilot Chat -paneeli](../../../../../../translated_images/fi/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Ota agenttitila käyttöön ja tarkista työkalut:**
   Ota agenttitila käyttöön Copilot Chat -paneelissa.

   ![Vaihe 3: Ota agenttitila käyttöön ja tarkista työkalut](../../../../../../translated_images/fi/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Kun olet ottanut agenttitilan käyttöön, tarkista, että MCP-palvelimen dokumentaatiohakutyökalu
   on käytettävissä. Käynnistä sitten vain luku -haku ja tarkastele sen tulosta:
   varmista, että kutsu onnistuu. Tarkista sovittu protokollaversio, jos
   asiakasohjelmasi ilmoittaa sen; muussa tapauksessa käsittele versiota tuntemattomana.
   
   ![Vaihe 3: Tarkista MCP-palvelimen työkalu](../../../../../../translated_images/fi/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Aloita uusi keskustelu ja kehota agenttia:**
   Avaa uusi keskustelu Copilot Chat -paneelissa. Voit nyt esittää agentille dokumentaatioon liittyviä kysymyksiä. Agentti hakee MCP-palvelimen avulla olennaista Microsoft Learn -dokumentaatiota ja näyttää sen suoraan editorissasi.

   - *"Yritän laatia aiheesta X opiskelusuunnitelmaa. Aion opiskella sitä 8 viikkoa. Ehdota joka viikolle opiskeltavaa sisältöä."*

   ![Vaihe 4: Kehota agenttia keskustelussa](../../../../../../translated_images/fi/step4-prompt-chat.12187bb001605efc.webp)

5. **Tarkista vastaus:** Pyydä: ”Etsi Azure Functions -yleiskatsaus Microsoft
   Learnista.” Jos työkalukutsu onnistuu, saat dokumentaatiolinkkejä ja yhteenvedon;
   avaa linkit ja tarkista niiden olennaisuus. Työkalujen saatavuus ja tarkat tulokset
   riippuvat palvelusta ja editorisi versiosta.
   
### Esimerkkikyselyitä

Tässä on esimerkkejä kyselyistä, joita voit kokeilla. Ne havainnollistavat, miten MCP-palvelin ja Copilot voivat tarjota välittömästi kontekstin huomioivaa dokumentaatiota ja viitteitä poistumatta VS Codesta:

- ”Näytä, miten Azure Functions -käynnistimiä käytetään.”
- ”Lisää linkki Azure Key Vaultin viralliseen dokumentaatioon.”
- ”Mitkä ovat parhaat käytännöt Azure-resurssien suojaamiseen?”
- ”Etsi Azure AI -palveluiden pika-aloitusopas.”

## Vianmääritys

Jos palvelinta ei näy luettelossa, tarkista työtilan tiedostopolku ja JSON-määritys
[VS Coden MCP-määritysoppaasta](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jos luettelossa oleva työkalu ei toimi, tarkista verkkoyhteys ja palvelimen nykyinen
yhteensopivuus. Älä oleta, että määritetty palvelin on hyväksynyt työkalukutsun.
Palaa toimivaa paikallista vaihtoehtoa varten
[Python-ratkaisuun](../python/README.md#troubleshooting).

## Tarkistus ja yhteenveto

Voitko selittää, miksi pelkkä määritystiedosto ei todista yhteensopivuutta?
Se määrittää osoitteen; vasta onnistunut pyyntö osoittaa, että
valittu asiakasohjelma ja palvelin pystyvät viestimään keskenään. Tarkista linkitetyt lähteet ennen
vastauksen käyttämistä ja palaa sitten [tapaustutkimukseen](../../README.md#check-your-understanding)
tai valitse jokin toinen tapaus [yleiskatsauksesta.](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->