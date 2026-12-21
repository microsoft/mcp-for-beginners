# Suosittujen MCP-isäntäsovellusten käyttöönotto

Tämä oppitunti käsittelee [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija; valinnainen. **Arvioitu suunnitteluaika:** 45–90 minuuttia, pois lukien
asennus. **Edellytys:** [Ensimmäinen palvelimesi](../01-first-server/README.md).

**Valinnainen polku:** Aloita osiosta [ensimmäinen palvelimesi](../01-first-server/README.md);
ja palaa sitten [oppimispolulle](../README.md#your-learning-path).

> [!NOTE]
> Tämän oppaan HTTP-esimerkeissä käytetään **Streamable HTTP** -siirtotapaa, jota tarjotaan osoitteessa
> palvelimen `/mcp` päätepiste (esimerkiksi `http://localhost:8080/mcp`). Vanha
> HTTP+SSE-siirtotapa (`/sse` päätepistettä) ei enää suositella MCP-määrityksessä
> `2025-03-26`; käytä sitä vain vanhojen palvelinten kanssa, joita ei ole vielä siirretty uuteen siirtotapaan.
> Nämä `localhost` esimerkit ovat vain paikallisia. Etäpalvelimet tarvitsevat HTTPS:n ja
> asianmukaisen todennuksen ja valtuutuksen.

Tässä oppaassa käsitellään MCP-palvelinten määrittämistä ja käyttöä suosituissa tekoälyn isäntä-
sovelluksissa. Kullakin isännällä on oma määritystapansa. Tarkista sen
dokumentaatiosta, mitä palvelimen protokollaversioita ja ominaisuuksia se tukee.

## Mitä opit

Tunnista isäntä ja sen MCP-asiakkaat, valitse paikallinen tai HTTP-yhteys ja
tarkista palvelimen tarvitsemat käyttöoikeudet ennen yhdistämistä.

## Mikä on MCP-isäntä?

MCP- **isäntä** on tekoälysovellus, joka luo kullekin yhdistämälleen
palvelimelle MCP-asiakasohjelman. Isäntä on käyttämäsi käyttöliittymä; asiakkaat
vaihtavat viestejä palvelinten kanssa, jotka tarjoavat työkaluja ja tietoja.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Edellytykset

- MCP-palvelin, johon yhdistää (katso [Moduuli 3.1 – Ensimmäinen palvelin](../01-first-server/README.md))
- Isäntäsovellus asennettuna järjestelmääsi
- JSON-määritystiedostojen perusteiden tuntemus

---

## 1. Claude Desktop

**Claude Desktop** on Anthropicin virallinen työpöytäsovellus, joka tukee MCP:tä suoraan.

### Claude Desktopin asentaminen

1. Lataa Claude Desktop osoitteesta [claude.ai/download](https://claude.ai/download)
2. Asenna sovellus ja kirjaudu sisään Anthropic-tililläsi

### Claude Desktopin määrittäminen

Claude Desktop käyttää JSON-määritystiedostoa MCP-palvelinten määrittämiseen.
Alla olevat polut ja esimerkkipalvelinten nimet ovat paikkamerkkejä; korvaa ne
asentamiesi palvelinten komennoilla. Tarkista jokainen komento ennen sen suorittamista.

**Määritystiedoston sijainti:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Esimerkkimääritys:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Määritysasetukset

| Kenttä | Kuvaus | Esimerkki |
|-------|-------------|---------|
| `command` | Suoritettava ohjelma | `"python"`, `"node"`, `"npx"` |
| `args` | Komentoriviargumentit | `["-m", "my_server"]` |
| `env` | Ympäristömuuttujat | `{"API_KEY": "xxx"}` |
| `cwd` | Työhakemisto | `"/path/to/server"` |

> **Etäpalvelimet:** `claude_desktop_config.json` käynnistää paikallisia (stdio)
> -palvelimia. Yhdistä Claude Desktop etäkäyttöiseen Streamable HTTP -palvelimeen avaamalla
> **Asetukset → Liittimet → Lisää mukautettu liitin** ja antamalla palvelimen
> `https://.../mcp` URL-osoite. Katso [Yhdistä etä-MCP-palvelimiin](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Määrityksen testaaminen

1. Tallenna määritystiedosto
2. Käynnistä Claude Desktop kokonaan uudelleen (sulje sovellus ja avaa se uudelleen)
3. Avaa uusi keskustelu
4. Etsi 🔌-kuvaketta, joka ilmaisee yhdistetyt palvelimet
5. Pyydä Claudelta jotakin työkalua käyttävää toimintoa

### Claude Desktopin vianmääritys

**Palvelin ei näy:**
- Tarkista määritystiedoston syntaksi JSON-validaattorilla
- Varmista, että komentopolku on oikein
- Tarkista Claude Desktopin lokit: Ohje → Näytä lokit

**Palvelin kaatuu käynnistyksen yhteydessä:**
- Testaa ensin palvelin manuaalisesti päätteessä
- Tarkista, että ympäristömuuttujat on asetettu oikein
- Varmista, että kaikki riippuvuudet on asennettu

---

## 2. VS Code ja GitHub Copilot

VS Code tukee MCP:tä GitHub Copilot Chatin laajennusten kautta.

### VS Coden edellytykset

1. VS Code 1.99+ asennettuna
2. GitHub Copilot -laajennus asennettuna
3. GitHub Copilot Chat -laajennus asennettuna

### VS Coden määrittäminen

Uutta Copilot-istuntoa varten noudata [VS Code -oppituntia](../04-vscode/README.md)
ja käytä Copilotin omaa määritystä. Alla olevissa esimerkeissä käytetään vanhempaa
editorin hallinnoimaa muotoa vanhentunutta Local-harnessia varten; kelvolliset olemassa olevat
määritykset voidaan välittää Copilotille. Katso [määritysoppaasta](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
lisätietoja eri muodoista ja rajoituksista.

**Vanha työtilan määritys** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Käytä `"type": "http"` palvelimille, jotka käyttävät Streamable HTTP -siirtotapaa, ja `"type": "sse"` vain palvelimille, jotka käyttävät yhä vanhaa HTTP+SSE-siirtotapaa.

**Vanha käyttäjän määritys:** editorin hallinnoimat käyttäjämääritykset käyttävät samaa
`servers` muotoa, esimerkiksi:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Katso [MCP-palvelinten käyttö VS Codessa](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) kaikista vaihtoehdoista.

### MCP:n käyttö VS Codessa

1. Avaa keskusteluistunto ja valitse **Copilot** istunnon kohteeksi.
2. Valitse **Määritä työkalut** keskustelun syöttökentässä, niin näet MCP-työkalut ja voit ottaa ne käyttöön tai poistaa ne käytöstä
3. Käytä luonnollista kieltä työkalujen kutsumiseen: ”Laske 25 * 48 laskimella”

### VS Coden vianmääritys

**MCP-palvelimet eivät lataudu:**
- Tarkista tulostepaneelin MCP-kohta virhelokien varalta
- Lataa ikkuna uudelleen: Ctrl+Shift+P → ”Developer: Reload Window”
- Varmista ensin, että palvelin toimii itsenäisesti

---

## 3. Cursor

**Cursor** on tekoälyyn keskittyvä koodieditori, jossa on sisäänrakennettu MCP-tuki.

### Cursorin asentaminen

1. Lataa Cursor osoitteesta [cursor.com](https://cursor.com)
2. Asenna sovellus ja kirjaudu sisään

### Cursorin määrittäminen

Cursor käyttää Claude Desktopin kaltaista määritysmuotoa.

**Määritystiedoston sijainti:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Esimerkkimääritys:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Merkintä `github` käyttää GitHubin virallista etä-MCP-palvelinta ([github/github-mcp-server](https://github.com/github/github-mcp-server)); vanhempi `@modelcontextprotocol/server-github` npm-paketti on arkistoitu eikä sitä ylläpidetä. `${env:GITHUB_PAT}` lukee GitHubin henkilökohtaisen käyttöoikeustunnuksen ympäristöstäsi, joten tunnusta ei tallenneta tiedostoon.

### MCP:n käyttö Cursorissa

1. Avaa Cursorin tekoälykeskustelu (Ctrl+L / Cmd+L)
2. MCP-työkalut näkyvät automaattisesti ehdotuksissa
3. Pyydä tekoälyä suorittamaan tehtäviä yhdistettyjen palvelinten avulla

---

## 4. Cline

**Cline** on avoimen lähdekoodin koodausagentti, joka toimii VS Code -laajennuksena, JetBrains-lisäosana ja komentorivityökaluna. Kaikki käyttävät samaa MCP-tukea. Alla olevissa osioissa käytetään CLI:tä.

### Clinen asentaminen

```bash
npm install -g cline
```

### Clinen määrittäminen

Kirjaudu ensin sisään tai määritä mallintarjoaja:

```bash
cline auth
```

Lisää MCP-palvelimia vuorovaikutteisella ohjatulla toiminnolla. stdio-palvelimessa kaikki `--` on komento argumentteineen; etäpalvelimissa annetaan siirtotapa ja URL-osoite:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Ohjattu toiminto edellyttää vuorovaikutteista päätettä (TTY).

### Clinen käyttäminen

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Katso `cline --help` ja [cline.bot](https://cline.bot) kaikista vaihtoehdoista.

---

## 5. Windsurf

**Windsurf** on toinen tekoälypohjainen koodieditori, joka tukee MCP:tä.

### Windsurfin määrittäminen

Windsurf on nyt osa Devin Desktopia, ja sen MCP-määritys on muuttunut. MCP-palvelimet määritetään `mcp_config.json` tiedostossa, joko projektikohtaisesti (joka on lisätty versionhallintavarastoon) tai käyttäjäkohtaisesti. Tiedostojen sijainnit ja muoto kuvataan [MCP-dokumentaatiossa](https://docs.windsurf.com/windsurf/cascade/mcp). Se tukee stdio-, Streamable HTTP- ja SSE-siirtotapoja.

---

## Siirtotapojen vertailu

Tarkista isännän ajantasaisesta dokumentaatiosta tuetut siirtotavat ja protokolla-
versiot. MCP määrittelee kaksi vakiomuotoista siirtotapaa:

- **stdio** (vakiosyöte/vakiotuloste) yhdistää isännän sen käynnistämään paikalliseen prosessiin.
- **Streamable HTTP** voi yhdistää paikalliseen tai etäpalvelimeen (päätepiste on yleensä
  `/mcp`).

Vanha HTTP+SSE-siirtotapa (`/sse`) on vanhentunut. Jotkin isännät hyväksyvät sen edelleen vanhempia
palvelimia varten, mutta uusien palvelinten tulee käyttää Streamable HTTP:tä.

---

## Yleisiä vianmääritysohjeita

### Palvelin ei käynnisty

1. **Testaa ensin palvelin manuaalisesti:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Tarkista komentopolku:**
   - Käytä mahdollisuuksien mukaan absoluuttisia polkuja
   - Varmista, että suoritettava tiedosto löytyy PATH-muuttujasta

3. **Tarkista riippuvuudet:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Palvelin yhdistyy, mutta työkalut eivät toimi

1. **Tarkista palvelimen lokit** - Useimmissa isännissä on lokitusasetuksia
2. **Varmista työkalujen rekisteröinti** - Testaa MCP Inspectorilla
3. **Tarkista käyttöoikeudet** - Jotkin työkalut tarvitsevat tiedosto- ja/verkkokäyttöoikeuksia

### Ympäristömuuttujia ei välitetä

- Jotkin isännät suodattavat ympäristömuuttujia
- Käytä `env` määrityksen kenttää nimenomaisesti
- Älä säilytä arkaluonteisia tietoja määritystiedostoissa (käytä salaisuuksien hallintaa)

---

## Tietoturvan parhaat käytännöt

1. **Älä koskaan lisää API-avaimia** määritystiedostoihin
2. **Käytä ympäristömuuttujia** arkaluonteisten tietojen käsittelyyn
3. **Rajoita palvelinten käyttöoikeudet** vain välttämättömään
4. **Tarkista palvelimen koodi** ennen kuin annat sille pääsyn järjestelmääsi
5. **Käytä sallittujen luetteloita** tiedostojärjestelmän ja verkon käyttöä varten

## Tarkista, ymmärsitkö

Miksi palvelin kannattaa tarkistaa ennen sen lisäämistä isäntään? Palvelimen työkalut voivat käyttää
tiedostoja tai verkkoja koneellesi myönnetyillä käyttöoikeuksilla.

## Yhteenveto

MCP-isäntä yhdistää kuhunkin palvelimeen asiakkaan kautta. Valitse siirtotapa,
jota molemmat osapuolet tukevat, ja tarkista palvelimen käyttöoikeudet ennen yhdistämistä.

---

## Seuraavaksi

Palaa kohtaan [oppimispolku](../README.md#your-learning-path). Aiheeseen liittyvää
materiaalia löydät kohdista [MCP Inspector](../13-mcp-inspector/README.md),
[ensimmäinen palvelimesi](../01-first-server/README.md), tai
[edistyneet aiheet](../../05-AdvancedTopics/README.md).

---

## Lisäresurssit

- [Claude Desktopin MCP-dokumentaatio](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP-palvelinten käyttö VS Codessa](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-määritys – siirtotavat](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursorin MCP-dokumentaatio](https://cursor.com/docs/context/mcp)
- [Virallinen MCP-palvelinrekisteri](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->