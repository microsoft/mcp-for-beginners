# Helista mudelile otse

See õppetund järgib [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta Pythonit **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, ja
`azure-identity` **1.27.1**, fikseeritud failis [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · Edasijõudnutele · Hinnanguliselt 60–120 minutit**, välja arvatud seadistamine, allalaadimised,
ja pilveressursside ettevalmistamine. Läbi [moodul 09](../../09-CaseStudy/README.md)
ja valmista ette [kohalik testkeskkond](../README.md#run-and-validate).
Mudelipakkuja pakub teenust, mis genereerib mudeli vastuseid.
Responses API on siin kasutatav teenusepakkuja liides, mille kaudu genereerimist küsitakse.

## Õpiväljundid

- Vali eraldamiseks, selgitamiseks ja ajurünnakuks sobivad genereerimisparameetrid.
- Piira sisendi suurust, väljundi suurust, viivitust ja kulu.
- Integreeri otse teenusepakkujaga, mitte aegunud MCP Samplingu kaudu.
- Erista reprodutseeritavuse eesmärgid garantiidest, mida mudeliteenus ei anna.
- Hoia inimese heakskiit ja teenusepakkuja mandaadid ebausaldusväärsest mudelisisendist lahus.

## Arhitektuur

Genereerimisserver [genereerimisserver](../../../../05-AdvancedTopics/samples/generation_server.py) pakub `generate`
tööriista ametliku MCP SDK kaudu. See kutsub konfigureeritud Microsoft Foundry
mudeli juurutust OpenAI-ga ühilduva Responses API kaudu. MCP edastab
tööriistapäringu ja tulemuse; see ei vali ega käivita mudelit.

| Ülesanne | Arutluse tase | Väljundi maksimaalne tokenite arv |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Need on rakenduse eelseadistused, mitte MCP väljad ega universaalselt toetatud mudeli
parameetrid. See näidis kasutab GPT-5 arutluse taset Responses API kaudu;
vali juurutus, mis toetab mõlemat. Kõrgem tase võib suurendada viivitust ja
arutlustokenite kasutust. Piirang `max_output_tokens` hõlmab arutlust ja
nähtavat väljundit, seega võib vastus jääda poolikuks, kui eelarve on liiga väike.
Toetamata parameetrid peavad põhjustama selgelt nähtava tõrke; ära proovi vaikselt uuesti mõne teise
mudeliga ega eemalda piiranguid.

Arutluse tase määrab, kui palju mudel arutleb; see ei ole juhuslikkuse
regulaator ega **taga deterministlikku väljundit**. Teenusepakkuja versiooni
muudatused, taristu ja mittedeterministlikud toimingud võivad vastuseid muuta.
Fikseeri juurutuse versioon, kui see on toetatud, salvesta hindamise sisendid ja teenusepakkuja
identifikaatorid ning võrdle kvaliteedimõõdikuid, selle asemel et lubada baidihaaval
taastatavust.

## Käivita oma juurutusega

Konfigureeritud mudeli kasutamine võib kaasa tuua tasusid; kasuta volitatud juurutust
ja eelarvet.

Lähtekataloogis `05-AdvancedTopics`, paigalda fikseeritud sõltuvused, logi sisse käsuga
`az login`, ning määra lõpp-punkt ja **oma tegelik juurutuse nimi**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Lõpp-punkt peab kasutama HTTPS-i ja lõppema `/openai/v1/`. `DefaultAzureCredential`
hangib Foundry teenuse jaoks juurdepääsutõendi; tööriista argumendis ei edastata API-võtit ega kasutaja juurdepääsutõendit.
Anna ainult mudeli käivitamiseks vajalik roll.
Käivita see stdio-protsess MCP hostist või seadista host seda käivitama.
Ära saada vabas vormis viipasid, mis sisaldavad mandaate või isikuandmeid.

Server valideerib sisendi pikkuse ja ülesande enum-väärtuse, edastab selgesõnaliselt määratud
juurutuse ja piiratud eelseadistuse ning lükkab tagasi puudulikud või tühjad teenusepakkuja
vastused. Teenusepakkuja tõrgetest saavad MCP tööriista tõrked, mitte väljamõeldud
vastus. Vaata tõrgete ja korduskatsete poliitika üle, enne kui lisad automaatsed korduskatsed
tasulisele toimingule.

## Testi pilveühenduseta

```powershell
python -m pytest tests\test_providers.py -q
```

Testid kasutavad võltsitud teenusepakkujat ja kontrollivad tegeliku SDK päringu parameetreid,
puuduliku vastuse käsitlemist ja tõrgete edastamist. Need ei testi aktiivset
Foundry genereerimist, mis nõuab konfigureeritud juurutust ja mandaate.
Võltsitud teenusepakkujaga tehtud testid ei tõesta piirkondlikku saadavust, mudeli tuge ega aktiivset
autoriseerimist.

## Inimese kontroll

Genereerimisseaded ei tähenda nõusolekut ja mudelikutse pole tasuta. Hoia kolm
muret lahus:

| Mure | Kus seda käsitletakse |
| --- | --- |
| **Kulu**: piira tokenite arvu, viivitust, samaaegsust ja teenusepakkuja kulusid | [Skaleerimine: teenusepakkuja kulupiirangud](../mcp-scaling/README.md) ja ülaltoodud eelseadistused |
| **Nõusolek**: kiida heaks enne, kui tööriist saadab sõnumeid, kulutab raha või muudab andmeid | [Turvatava: hinda tööriista päringut](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Puuduv sisend**: server vajab kasutajalt mittetundlikku väärtust | [3.18 mitme edasi-tagasi päringuga](../../03-GettingStarted/18-multi-round-trip/README.md) |

Kasuta 3.18 ainult puuduva sisendi kogumiseks. Server tagastab
`resultType: "input_required"` koos esilekutsumise päringuga ja klient
kordab algset kutset kasutaja vastusega. See vastus on sisend, mitte
luba raha kulutamiseks, ja see pole MCP Sampling: selles õppetunnis kutsutakse
teenusepakkujat ennast.
Kasuta operatiivlogide jaoks stderr-i või OpenTelemetryt; kui haldad protokolli
logimist, järgi kutsuja päringupõhist
`io.modelcontextprotocol/logLevel` ning ära väljasta protokollilogi ilma selleta.

## Harjutus

Lisa testitud kokkuvõtte eelseadistus väiksema väljundieelarvega. Hinda
seda samade sisenditega nagu `explain`ja mõõda viivitust ning vastuse kvaliteeti, ning
salvesta juurutuse versioon. Selgita, miks arutluse taseme muutmine ei taga
korrektsust ega deterministlikkust.

## Pärandmärkus

MCP Sampling on aegunud alates versioonist `2026-07-28`; uued teostused peaksid kutsuma
teenusepakkuja API-sid otse. Ühilduvuse hooldamisel kasutavad Samplingu päringud
MRTR-i, mitte soovimatuid `sampling/createMessage` kutseid. Ära lisa näitele
Samplingu võimekust.

## Kontrolli ja võta kokku

Kas arutluse taseme seadmine väärtusele `none` tagab iga kord sama vastuse?
Ei. Juurutus ja teenusepakkuja võivad siiski varieeruda. MCP edastab
tööriistapäringu; konfigureeritud teenusepakkuja genereerib vastuse ja peab jõustama
oma juurdepääsu- ja kulupiirangud.

## Viited

- [Aegunud funktsioonid](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI-ga ühilduv lõpp-punkt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Mis järgmiseks

**Eelmine:** [marsruutimine](../mcp-routing/README.md) ·
**Järgmine:** [skaleerimine](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->