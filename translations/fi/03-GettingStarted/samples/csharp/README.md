# Peruslaskimen MCP-palvelu

Tässä oppaassa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) virallisen C# SDK:n 2.4.1 kanssa.

Tämä palvelu tarjoaa peruslaskutoimituksia Model Context Protocol -protokollan kautta (MCP). Se on suunniteltu yksinkertaiseksi esimerkiksi MCP-toteutuksia opetteleville aloittelijoille.

Lisätietoja on kohdassa [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Mitä opit

Yhdistä isäntä paikalliseen laskimeen ja tarkastele työkalun tulosta.

## Edellytykset ja automaattiset testit

Käytä [.NET 10 SDK:ta 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ajonaikaista versiota 10.0.15). Koko repositorion kloonista alkaen noudata [.NET-testiohjeita](../../tests/dotnet/README.md) rakentaaksesi esimerkin ja suorittaaksesi aritmetiikan yksikkötestit sekä tiukan `2026-07-28` stdio-savuketestin.
Tutustu [ensimmäisen palvelimen oppaaseen](../../01-first-server/README.md).

SDK hoitaa etsinnän, pyyntökohtaiset metatiedot ja tuloskuoret. Savutesti kutsuu jokaista työkalua ja varmistaa, että nollalla jakaminen palauttaa työkalun virheen.

## Ominaisuudet

Tämä laskinpalvelu tarjoaa seuraavat ominaisuudet:

1. **Peruslaskutoimitukset**:
   - Kahden luvun yhteenlasku
   - Yhden luvun vähentäminen toisesta
   - Kahden luvun kertolasku
   - Yhden luvun jakaminen toisella (nollalla jakamisen tarkistuksella)

## Määritys

Aloita uusi Copilot-istunto noudattamalla ohjetta [VS Code -opas](../../04-vscode/README.md)
lisätäksesi **komento- (stdio-)** palvelimen. Käytä `dotnet run --project` ja sen jälkeen
absoluuttista polkua kohteeseen `03-GettingStarted/samples/csharp/src/calculator.csproj`
checkoutissasi. Lainaa polku, jos se sisältää välilyöntejä.

Seuraava editorin hallinnoima määritys koskee vanhentunutta Local
-testialustaa. Sen syötekehotetta ei voi välittää Copilotille. Katso
[määrityksen viite](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ennen kuin käytät sitä uudelleen.

1. **Vanhan MCP-palvelimen määrittäminen**:
   - Avaa työtilasi VS Codessa.
   - Luo `.vscode/mcp.json` tiedosto työtilakansioosi MCP-palvelimien määrittämistä varten. Esimerkkimääritys:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Sinua pyydetään antamaan GitHub-repositorion juurihakemisto, jonka saat komennolla `git rev-parse --show-toplevel`.

## Palvelun käyttäminen

Palvelu tarjoaa seuraavat API-päätepisteet MCP-protokollan kautta:

- `add(numberA, numberB)`: Laske kaksi lukua yhteen
- `subtract(numberA, numberB)`: Vähennä toinen luku ensimmäisestä
- `multiply(numberA, numberB)`: Kerro kaksi lukua
- `divide(numberA, numberB)`: Jaa ensimmäinen luku toisella (nollan tarkistuksella)
- `is_prime(number)`: Tarkista, onko luku alkuluku

## Testaus Github Copilot Chatilla VS Codessa

1. Kokeile lähettää palvelulle pyyntö MCP-protokollan kautta. Voit esimerkiksi pyytää:
   - ”Laske 5 ja 3 yhteen”
   - ”Vähennä 10:stä 4”
   - ”Kerro 6 ja 7”
   - ”Jaa 8 kahdella”
   - ”Onko 37854 alkuluku?”
2. Valitse Copilotissa määritetyn laskinpalvelimen työkalut. Tarkastele
   työkalukutsun tietoja ja tulosta varmistaaksesi, että työkalu suoritettiin.


## Konttiversio

Edellinen ratkaisu sopii hyvin, kun .NET SDK on asennettuna ja kaikki riippuvuudet ovat valmiina. Jos kuitenkin haluat jakaa ratkaisun tai suorittaa sen toisessa ympäristössä, voit käyttää konttiversiota.

1. Käynnistä Docker ja varmista, että se on käynnissä.
1. Siirry päätteessä kansioon `03-GettingStarted\samples\csharp\src` 
1. Rakenna laskinpalvelulle paikallinen Docker-kuva suorittamalla:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Kuvan julkaiseminen on valinnaista ja edellyttää rekisteriä sekä asianmukaisia käyttöoikeuksia.
Paikallinen esimerkki ei edellytä kuvan lataamista.

## Docker-version käyttäminen vanhan määrityksen kanssa

Seuraava `servers` ja `envFile` esimerkki on editorin hallinnoima eikä ole
Copilotin natiivi määritys. Aloita uusi Copilot-istunto lisäämällä komento
`docker run --rm -i mcp-calculator` käyttämällä toimintoa **MCP: Lisää palvelin** sen sijaan.

1. Korvaa `.vscode/mcp.json` tiedostossa palvelimen määritys seuraavalla:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Lippu `--rm` poistaa kontin sen pysähdyttyä, ja `-i` pitää
   vakiosyötteen avoinna MCP-viestejä varten. Viimeinen argumentti on paikallinen kuva.

## Docker-version testaaminen

Käynnistä palvelin vanhassa editorin hallinnoimassa määrityksessä sen
**Käynnistä** -toiminnolla. Käytä Copilot-istunnossa sen sijaan määritettyä komentoa.
Pyydä sitten laskinta suorittamaan laskutoimitus ja tarkastele työkalun tulosta.

## Vianmääritys

Jos palvelin ei käynnisty, tarkista projektin polku ja valittu .NET SDK.
Konttivaihtoehdossa varmista, että Docker on käynnissä ja paikallinen kuva
on rakennettu onnistuneesti.

## Testaa ymmärrystäsi

Miksi Docker-komennossa käytetään lippua `-i`? Se pitää vakiosyötteen avoinna MCP-
viestejä varten.

## Yhteenveto

Paikallinen laskin tarjoaa aritmetiikka- ja alkulukutarkistustyökaluja stdio-yhteyden kautta.

## Seuraavaksi

Jatka oppaaseen [ensimmäisen asiakkaasi rakentamisesta](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->