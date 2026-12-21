# Labor 2: brauseriagendi ühendamine kaasaegsete MCP-tööriistadega

Loo brauseri automatiseerimise agent, mis avastab tööriistu, navigeerib lehel, kasutades
Playwrighti, ning saadab soovi korral tööriistade tulemused Microsoft Foundry mudelile.
See õppetund kasutab sihtversioonina [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tase:** Kesktase. **Aeg:** 45–90 minutit, ilma häälestuse, allalaadimiste
ja pilvetaristu ettevalmistuseta.

## Õpieesmärgid

- Erista agendi hosti, MCP klienti, serverit ja mudelipakkuja API-t.
- Avasta serveri võimalused ilma pärand- lähtestuskäepigistuseta.
- Navigeeri lehel ja eralda nähtavat sisu päris peata brauseri abil.
- Teisenda tüübistatud MCP tööriistaskeemid ja tulemused mudelipakkuja sõnumiteks.
- Piira õigusi, kulusid ja tööriistakutsete tsükleid.

## Eeltingimused

Läbi [Labor 1](../lab1/README.md), seejärel installi CPython **3.13.17**.
Näidis määrab MCP SDK versiooniks **2.3.0**, Playwrighti **1.65.2**, OpenAI SDK versiooniks **3.59.0**,
ja valikulise debugpy versiooniks **1.8.22**. Installimiskäsud, mõlemad transpordid ja testid
on leitavad [käivitatavast näidisest](code/README.md).

## Kuidas brauseritööriist töötab

See [brauseriserver](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) kasutab Pythoni SDK-d ja ümbritseb
Playwrighti Chromiumi API-t. Playwright juhib brauserit Pythonist. Serveri
ainus tööriist, `inspect_lesson_page`, laadib komplektis oleva lehe
Playwrighti päringute vahendamise kaudu; kõik muud brauseripäringud
katkestatakse. Kontot, veebisaitidelt kraapimist, failide üleslaadimist ega päris saitide muutmist
pole vaja. See on teadlikult piiratud brauseriadapter, mitte asendus
kõigile välise Playwright MCP projekti tööriistadele.

## Käivita agent ja uuri seda

1. Järgi [näidise häälestamise juhiseid](code/README.md#install-and-run) ja käivita `agent.py`
   ilma `--model`.
2. Leia väljundist `MCP 2026-07-28` ja `"resultType": "complete"` .
   Struktureeritud tulemus sisaldab pealkirja `MCP browser lesson` ja kolme
   pealkirja: `Browser automation with MCP`, `Discover`, ja `Inspect`.
3. Võrdle tagastatud teksti failiga [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Muuda
   teksti oma kohalikus koopias, käivita agent uuesti ja vaata, kuidas väljund muutub.
   Seejärel taasta algne tekst.

Ava [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Ühendus määrab versiooniks
`mode="2026-07-28"` ja saadab `client.session.send_discover("2026-07-28")`
need selgesõnaliselt, seejärel valideerib ja kasutab vastust. Vahemällu salvestatud või sünteetiline
avastamistulemus pole piisav tõend serverilt saadud vastuse kohta.
SDK lisab igale päringule protokolli versiooni ja kliendi võimalused;
lähtestuskäepigistust ega kaudset protokolliseanssi pole.

Mudeliga integreerimine loetleb tööriistad ja edastab iga tööriista `input_schema` teenusepakkujale,
salvestab assistendi tööriistakutse ID-d, kutsub välja valitud tööriista ja tagastab seejärel
täieliku struktureeritud tulemuse vastava tööriistasõnumina. Tundmatud tööriistad ja
vigased argumendid põhjustavad selgesõnalise tõrke. Kaheksa mudeliringi piiravad tsüklit.

## Ühenda mudel või visuaalne host

Valikuline [mudelitee](code/README.md#optional-microsoft-foundry-inference)
kasutab Azure OpenAI-d teenuses Microsoft Foundry Models oleva `/openai/v1/` API kaudu. Määra oma
juurutuse nimi käsuga `AZURE_OPENAI_DEPLOYMENT`. Käivitamine koos sellega `--model`
lubab kasutada mudelit ja tekitab kulusid; vaikimisi käivitamine seda ei tee.

Töölaua visuaalse hosti kasutamiseks käivita `browser_server.py http` ja lisa kohandatud
Streamable HTTP server aadressil `http://127.0.0.1:3001/mcp`. Kasuta
[Inspector 2.18.0](../inspector/README.md) või tööriistakomplekti versiooni, mis toetab
praegust protokolli. Ära vali ühenduse toimima saamiseks lihtsalt kõiki välise kataloogi tööriistu.
Kontrolli, kas tööriistade avastamine toimib, ja luba ainult selle ülesande jaoks vajalik tööriist.
selle harjutuse jaoks.

Kui host saadab endiselt `initialize`, ei tõesta see selle labori praeguse
protokollitee kasutamist. Kasuta vaikselt vanemale versioonile ülemineku asemel kindla versiooniga Pythoni klienti.
Foundrys majutatud kaugagendid ei pääse sellele loopback-aadressile ligi.

## Testi ja mõtle järele

Kasuta mooduli kataloogis [täielikku testikäsku](../README.md#install-and-test-the-complete-module).
Brauseritest käivitab komplektis oleva näidislehe jaoks päris Chromiumi; teenusepakkuja testid
kasutavad päris OpenAI SDK-d tüübistatud HTTP-vastuste ja tegeliku MCP tööriistamarsruutimisega.
Pilvemandaate ei kasutata.

Selgita, milline piir takistab lehe sisu muutumist juhisteks,
miks sellel tööriistal pole suvalise URL-i parameetrit ja kuidas selle
`resultType`/`structuredContent` väljad erinevad teenusepakkuja vestlussõnumitest.

**Kontroll:** Mudel saab lehe teksti ebausaldusväärsete tööriistaandmetena, samal ajal kui
server piirab navigeerimise komplektis oleva lehega. MCP tulemus kirjeldab
tööriistakutset; teenusepakkuja sõnumid kannavad vestlust ja tööriista vastust.
Ainuüksi mudelijuhised ei taga piirangute jõustamist.

Kui Chromium puudub, käivita näidise
keskkonnas brauseri installikäsk uuesti. Ühenduse või teenusepakkuja tõrgete korral vaata
[näidise tõrkeotsingu juhendit](code/README.md#troubleshooting).

Avastasid serveri ja uurisid piiratud ulatusega lehte. Naase
eelmise õppetunni juurde: [Labor 1: ühenda brauseriagent](../lab1/README.md), või jätka teemaga
[Labor 3: loo ja silu ilmaserverit](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->