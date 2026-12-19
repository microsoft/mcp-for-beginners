# Itsenäiset MCP-asiakasesimerkit

Tämä oppitunti on suunnattu [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nämä itsenäiset esimerkit täydentävät [asiakasohjelman opasta](./README.md).
Valitse kieli nähdäksesi, miten asiakasohjelma löytää palvelimen ja kutsuu sen työkaluja.
Esimerkit eivät kaikki tarjoa samoja toimintoja.

## Mitä opit

Tunnista siirtotapa, käynnistä asiakasohjelma ja tutki sen työkalutuloksia.

## Edellytykset

Suorita ensin [ensimmäisen palvelimen](../01-first-server/README.md) ja
[ensimmäisen asiakasohjelman](./README.md) oppitunnit. Asenna esimerkkiä varten valitsemasi kielen ajonaikainen ympäristö ja
esimerkin riippuvuudet. Java muodostaa yhteyden jo
käynnissä olevaan palvelimeen; muut esimerkit käynnistävät palvelimensa vakiosyötteen ja
tulosteen (stdio).

## Saatavilla olevat asiakasohjelmat

### 1. Java-asiakasohjelma (`client_example_java.java`)

- **Siirtotapa**: Streamable HTTP
- **Kohdepalvelin**: `http://127.0.0.1:8080/mcp`
- **Ominaisuudet**:
  - Nykyaikainen palvelun etsintä ja palvelimen ominaisuudet
  - Työkalujen luettelo
  - Laskimen toiminnot (yhteenlasku, vähennyslasku, kertolasku, jakolasku, ohje)
  - Tulostaa työkalujen tulokset

**Suorittaminen:**

Tiedosto määrittää `SDKClient` ja käyttää virallista modernia Java SDK:ta 2.2.0.
Käynnistä Java-palvelimen ensimmäinen versio ja käännä sitten tämä itsenäinen kopio Java 25:llä
ja Maven 3.9.16:lla tästä hakemistosta. Tämä PowerShell-esimerkki käyttää väliaikaista
tuloshakemistoa korvaamatta ratkaisun lähdekoodia:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Poista kyseinen väliaikainen hakemisto, kun olet valmis.
Tuloste sisältää käytettävissä olevat työkalut ja laskimen toimintojen
sekä ohjetyökalun tulokset.

### 2. C# -asiakasohjelma (`client_example_csharp.cs`)

- **Siirtotapa**: Stdio (Vakiosyöte/tuloste)
- **Kohdepalvelin**: Käännetty .NET-palvelin, käynnistettynä komennolla `dotnet`
- **Ominaisuudet**:
  - Palvelimen automaattinen käynnistys stdio-siirtotavan kautta
  - Työkalujen luettelo
  - Työkalu `add` työkalu (C# SDK julkaisee metodin `Add` nimellä `add`)
  - Tekstituloksen poiminta `CallToolResult`

**Suorittaminen:** käytä .NET SDK:ta 10.0.404. Rakenna palvelin tästä hakemistosta
ja luo sitten konsoliprojekti esimerkin viereen:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Työkaluluettelo ja `Add 5 + 3 = Sum 8` näkyvät tulosteessa.
Valitse uusi `csharp-example` hakemisto, jotta et korvaa olemassa olevia tiedostoja.

### 3. TypeScript-asiakasohjelma (`client_example_typescript.ts`)

- **Siirtotapa**: Stdio (Vakiosyöte/tuloste)
- **Kohdepalvelin**: TypeScript-palvelin, joka on kohdassa `01-first-server/solution/typescript`
- **Ominaisuudet**:
  - Työkalujen luettelo ja `add` työkalu
  - Resurssimallien luettelointi ja lukeminen `greeting://World`
  - Kehotteiden luettelo ja `review-code` kehote
  - Sulkee yhteyden, jolloin prosessi päättyy

**Suorittaminen:** Node.js 26.14.0:lla asiakasohjelma käynnistää palvelimen komennolla
`node build/index.js`, joten suorita se first-server TypeScript -projektista.
Tarkista, ettei `src/client_example_typescript.ts` ole olemassa, ennen kuin kopioit:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Tuloste sisältää `Add 5 + 3 = 8`, tervehdyksen sisältävän resurssin ja tarkistuskehotteen.
Kopio jää first-server-projektin `src` hakemistoon.

### 4. Python-asiakasohjelma (`client_example_python.py`)

- **Siirtotapa**: Stdio (Vakiosyöte/tuloste)  
- **Kohdepalvelin**: Python-palvelin, joka on kohdassa `01-first-server/solution/python`
- **Ominaisuudet**:
  - Async/await-malli toiminnoille
  - Työkalujen etsintä sekä `add` ja `subtract` työkalut
  - Resurssimallien luettelointi ja lukeminen `greeting://World`

**Suorittaminen:** käytä tästä hakemistosta CPython 3.13.17:ää ja virtuaaliympäristöä
johon MCP Python SDK on asennettu. Katso
[Python-palvelimen ensimmäisen version opas](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Tulosteessa luetellaan työkalut sekä yhteen- ja vähennyslaskun tulokset ja tervehdys.
Jäsenneltyjen tulosten tarkka esitystapa riippuu SDK:sta.

## Toteutusten keskeiset erot

| Kieli | Siirtotapa | Palvelimen käynnistys | Suoritus | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Ulkoinen | Synkroninen | Java MCP SDK |
| C# | Stdio | Automaattinen | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Automaattinen | Async/await | Node MCP SDK |
| Python | Stdio | Automaattinen | AsyncIO | Python MCP SDK |

## Testaa ymmärrystäsi

Mikä esimerkki edellyttää erikseen käynnistettyä palvelinta? Java-asiakasohjelma; stdio-
asiakasohjelmat käynnistävät palvelimensa itse.

## Yhteenveto

Nämä asiakasohjelmat havainnollistavat palvelun etsintää ja työkalukutsuja HTTP:n tai stdion avulla.

## Seuraavaksi

Jatka [LLM-asiakasohjelman oppituntiin](../03-llm-client/README.md).

## Vianmääritys

### Yleisiä ongelmia

1. **Yhteyttä ei voitu muodostaa**: Tarkista Javaa käytettäessä palvelin ja päätepiste.
2. **Moduulia ei löydy**: Asenna kielellesi vaadittu MCP SDK
3. **Käyttö estetty**: Tarkista stdio-siirtotavan tiedosto-oikeudet
4. **Työkalua ei löydy**: Varmista, että palvelin toteuttaa odotetut työkalut

### Virheenkorjausvinkkejä

1. **Ota käyttöön yksityiskohtainen lokitus** MCP SDK:ssasi
2. **Tarkista palvelimen lokit** virheilmoitusten varalta
3. **Varmista, että työkalujen nimet ja allekirjoitukset** vastaavat toisiaan asiakasohjelmassa ja palvelimessa
4. **Testaa ensin MCP Inspectorilla** palvelimen toiminnan varmistamiseksi

## Aiheeseen liittyvä dokumentaatio

- [Asiakasohjelman pääopas](./README.md)
- [MCP-palvelinesimerkit](../01-first-server/README.md)
- [MCP ja LLM-integraatio](../03-llm-client/README.md)
- [Virallinen MCP-dokumentaatio](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->