# Sisuturvalisuse kalkulaator

Selles õppetunnis kasutatakse [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Java 25 LTS-i (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 ja
LangChain4j 1.24.1. MCP-klient valib selgesõnaliselt `2026-07-28`, ilma
pärandvaruvariandita.

See on valikuline edasijõudnutele mõeldud haru
[praktilise teostuse õppetunnist](../../../README.md), mille kestuseks on hinnanguliselt 60–120
minutit, arvestamata seadistamist, allalaadimisi ja pilveteenuste ettevalmistamist. Sul peaks olema
Java kasutamise, HTTP MCP-serveri käivitamise ja keskkonnamuutujate kasutamise kogemus.
Võrguühenduseta testid ei vaja Azure'i ressursse; veebiharjutuse jaoks on vaja Microsoft
Foundry mudelijuurutust, Azure'i sisuturvalisuse ressurssi ja töötavat
kalkulaatoriserverit. Pilveteenused võivad olla tasulised.

Jälgid prompti läbimist kontrollist mudelini ja kalkulaatoritööriistani ning
teed kindlaks, millised kontrollid ei asenda autentimist ega autoriseerimist.
LangChain4j on Java teek, mis ühendab mudeli MCP-kliendiga. Lõpp-punkt
on aadress, mida rakendus kasutab teenuseni jõudmiseks. Mudeli
juurutus on mudel, mis on teenuse lõpp-punkti kaudu kättesaadavaks tehtud.

## Süsteemi arhitektuur

See projekt demonstreerib veebirakendust, mis kontrollib sisu ohutust enne kasutaja promptide edastamist kalkulaatoriteenusele Model Context Protocoli kaudu (MCP).

![Jadadiagramm, mis kujutab prompti kontrollimist, kalkulaatorikutseid ja vastuse kontrollimist.](../../../../../../translated_images/et/plant.b079fed84e945b7c.webp)

Diagrammi samm „Kuva hoiatus” ei ole ebaturvalise vastuse korral täielik:
kuvatud ohutusanalüüs sisaldab ka märgistatud vastuse teksti.

### Kuidas see töötab

1. **Kasutaja sisend**: Kasutaja sisestab veebiliideses arvutuspäringu
2. **Sisuturvalisuse kontroll (Sisend)**: Prompti analüüsib Azure'i sisuturvalisuse API
3. **Ohutuse otsus (Sisend)**:
   - Kui sisu on ohutu (raskusaste < on kõigis kategooriates alla 2), edastatakse see kalkulaatorile
   - Kui sisu märgitakse potentsiaalselt kahjulikuks, siis protsess peatub ja tagastatakse hoiatus
4. **Kalkulaatoriga integreerimine**: Ohutut sisu töötleb LangChain4j, mis suhtleb MCP kalkulaatoriserveriga
5. **Sisuturvalisuse kontroll (Väljund)**: Boti vastust analüüsib Azure'i sisuturvalisuse API
6. **Ohutuse otsus (Väljund)**:
   - Kui boti vastus on ohutu, kuvatakse see kasutajale
   - Kui boti vastus märgitakse potentsiaalselt kahjulikuks, kuvatakse vastuseväljal
     hoiatus, kuid kuvatud ohutusanalüüs sisaldab endiselt
     märgistatud vastuse teksti
7. **Vastus**: Tulemused (kui need on ohutud) kuvatakse kasutajale koos mõlema ohutusanalüüsiga

## Model Context Protocoli kasutamine kalkulaatoriteenustega

See projekt demonstreerib, kuidas kasutada Model Context Protocoli (MCP) kalkulaatori MCP-teenuste kutsumiseks LangChain4j-st. Teostuses kasutatakse kohalikku MCP-serverit, mis töötab pordil 8080 ja pakub kalkulaatoritoiminguid.

### Azure'i sisuturvalisuse seadistamine

Enne sisuturvalisuse funktsioonide kasutamist tuleb luua Azure'i sisuturvalisuse teenuse ressurss:

1. Logi sisse [Azure Portali](https://portal.azure.com)
2. Klõpsa „Create a resource” ja otsi „Content Safety”
3. Vali „Content Safety” ja klõpsa „Create”
4. Sisesta oma ressursile kordumatu nimi
5. Vali tellimus ja ressursirühm (või loo uus)
6. Vali toetatud regioon (vaata [Regioonide saadavus](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) lisateabe saamiseks)
7. Vali sobiv hinnastustase
8. Ressursi juurutamiseks klõpsa „Create”
9. Kui juurutamine on lõpetatud, klõpsa „Go to resource”
10. Vali vasakpoolses paanis jaotises „Resource Management” „Keys and Endpoint”
11. Kopeeri üks võtmetest ja lõpp-punkti URL järgmises etapis kasutamiseks

### Keskkonnamuutujate seadistamine

Määra Microsoft Foundry mudeli lõpp-punkt, API-võti ja olemasoleva
juurutuse nimi rakenduse käivitavas terminalis. Järgnev
näide on PowerShelli jaoks; asenda kohatäited kohalikus keskkonnas ja ära kunagi salvesta võtmeid versioonihaldusse:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

POSIX-i kestas kasuta `export` selle asemel:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Sisuturvalisuse funktsioonide jaoks määra:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Rakendus vajab kehtivaid autentimisandmeid. Kui sisuturvalisuse seaded puuduvad,
kasutatakse kohatäiteväärtusi, millega ei saa autentida; mudeli lõpp-punkti puudumine
takistab samuti käivitamist. Ära kleebi saladusi promptidesse ega
jaga terminaliväljundit, mis neid sisaldab.

### Kalkulaatori MCP-serveri käivitamine

Ava eraldi terminal ja järgi
[Java kalkulaatoriserveri juhiseid](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
serveri koostamiseks ja käivitamiseks aadressil localhost:8080. Hoia see rakenduse kasutamise ajal
töös. Klient loob ühenduse aadressiga `http://127.0.0.1:8080/mcp` Streamable
HTTP kaudu.

## Projekti kirjeldus

See projekt demonstreerib Model Context Protocoli (MCP) integreerimist LangChain4j-ga kalkulaatoriteenuste kutsumiseks. Peamised funktsioonid:

- MCP kasutamine kalkulaatoriteenusega ühenduse loomiseks ja lihtsate matemaatiliste tehete tegemiseks
- Kasutaja promptide ja boti vastuste kahetasandiline sisuturvalisuse kontroll
- LangChain4j kaudu juurutatud Microsoft Foundry mudeliga integreerimine
- MCP jaoks Streamable HTTP-edastuse kasutamine (LangChain4j `StreamableHttpMcpTransport`)
- Loodud Java 25 LTS-i, Spring Boot 4.1.2 ja LangChain4j 1.24.1 abil

## Koosta ja testi

```powershell
mvn clean verify
```

Käivita see kataloogist `04-PracticalImplementation/samples/java/containerapp` ja
oota Mavenilt väljundit `BUILD SUCCESS`. Kui Mavenit või Javat ei leita, kontrolli
installitud versioone ja terminali `PATH`; kui sõltuvuste allalaadimine ebaõnnestub, kontrolli
registriühendust ja proovi pärast vea diagnoosimist uuesti.

Võrguühenduseta testid käivitavad kohaliku testserveri ja kontrollivad, kas MCP-klient suudab
nõutud versiooni ja HTTP-päiste abil tööriistu avastada, loetleda ja kutsuda.
Teistes testides asendatakse mudeli- ja sisuturvalisuse teenused testtopeltitega,
et kontrollida sisendi ja väljundi kontrollimist Azure'ita. Kalkulaatori
tööriistade loend on fikseeritud; klient ei telli tööriistaloendi muudatusi.

Microsoft Entra ID on Microsofti identiteedi- ja juurdepääsuhaldusteenus.
Reaalajas sisuturvalisuse kontroll, Microsoft Foundry mudelikutsed, Entra ID ja Azure'i
juurutamine vajavad eraldi autentimisandmeid ning neid tuleb eraldi kontrollida.
Veebirakendus kuulab vaikimisi aadressil `127.0.0.1` ; enne selle avaldamist väljapoole oma arvutit vaata üle autentimine ja
HTTP-kaitsemeetmed.

## Sisuturvalisuse integreerimine

Projekt kontrollib nii kasutaja sisendeid kui ka süsteemi vastuseid:

1. **Sisendi kontrollimine**: Enne töötlemist analüüsitakse kõiki kasutajapromptide kahjuliku sisu kategooriaid, näiteks vaenukõnet, vägivalda, enesevigastamist ja seksuaalset sisu.

2. **Väljundi kontrollimine**: Süsteem kontrollib genereeritud vastuseid, kasutades
   samu sisuturvalisuse filtreid. Analüüsis kuvatakse kontrollitud tekst,
   sealhulgas märgistatud vastused.

Kontrollimine vähendab riski, kuid ei taga, et kogu kahjulik sisu
tuvastatakse. Vaata oma kasutusjuhtumi jaoks üle teenuse kategooriad ja lävendid.

## Veebiklient

Rakenduses on kasutajasõbralik veebiliides, mille kaudu saab suhelda sisuturvalisuse kalkulaatorisüsteemiga:

### Veebiliidese funktsioonid

- Lihtne ja arusaadav vorm arvutuspäringute sisestamiseks
- Kahetasandiline sisuturvalisuse kontrollimine (sisendi ja väljundi puhul)
- Reaalajas tagasiside prompti ja vastuse ohutuse kohta
- Värvikoodidega ohutusnäidikud hõlpsaks tõlgendamiseks
- Selge ja kohanduv kujundus, mis töötab mitmesugustes seadmetes
- Näited ohututest promptidest, mis aitavad kasutajal alustada

### Veebikliendi kasutamine

1. Käivita rakendus:
   ```sh
   mvn spring-boot:run
   ```

2. Ava brauser ja mine aadressile `http://localhost:8087`

3. Sisesta arvutuspäring selleks ette nähtud tekstiväljale (nt „Arvuta 24,5 ja 17,3 summa”)

4. Päringu töötlemiseks klõpsa „Submit”

5. Vaata tulemusi, mis sisaldavad järgmist:
   - Sinu prompti sisuturvalisuse analüüs
   - Arvutustulemus (kui prompt oli ohutu)
   - Boti vastuse sisuturvalisuse analüüs
   - Kõik ohutuse hoiatused, kui sisend või väljund märgistati

Ülaltoodud näite puhul peaks edukas vastus näitama tulemust `41.8`
ja mõlemat ohutusanalüüsi. Mudeli sõnastus võib erineda. Kui käivitamine ebaõnnestub,
kontrolli keskkonnamuutujaid ja veendu, et kalkulaator kuulab pordil
8080. Kui kontrollimine või mudelikutsed ebaõnnestuvad, kontrolli vastavat lõpp-punkti,
juurutust, autentimisandmeid ja teenuse juurdepääsu; ära avalda autentimisandmeid
veateateid jagades. Kohalike protsesside peatamiseks vajuta igas terminalis Ctrl+C.
Kui oled lõpetanud, kustuta kõik üksnes selle harjutuse jaoks loodud pilveressursid.

## Kontrolli ja jätka

**Kontrolli:** Kas sisendi kontrollimise läbimine tähendab, et genereeritud vastus on ohutu
või et kasutajal on õigus tööriista kutsuda? Ei. Rakendus kontrollib
vastust eraldi ning kontrollimine ei anna õigusi ega taga
ohutust.

Rakendus kontrollib prompti, kutsub sobiva sisendi korral mudelit ja kalkulaatorit
ning kontrollib vastust. Näidis on kohalik demonstratsioon, mitte
tootmiskeskkonna turvapiir.
Naase [õppetunni harjutuse juurde](../../../README.md#exercise) või jätka teemaga
[head tavad](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->